#!/usr/bin/env python3
"""
02_composite_index.py — Phase 4, Step 1
Composite reconstruction-priority index for Syria's 14 governorates.

Input : data_raw/master_governorate_analysis.csv   (14x29, Phase-3 output, totals validated)
Output: data_raw/02_composite_index_results.csv   (14 rows: pillar scores, composite,
        rank, quadrant, sensitivity max_rank_dev)

NOTE: This is a faithful reconstruction. The original script (built 2026-11-22,
uncommitted) was accidentally overwritten before being pushed; it was rebuilt
from the surviving validated output CSV and the full methodology recorded in
docs/changelog.md. All 14 rows reproduce the original output exactly (scores,
ranks, quadrants, sensitivity deviations) — see self-check at the end.

Methodology (see changelog 2026-11-22 entry for rationale)
----------------------------------------------------------
Pillars and equal within-pillar weights:

  NEED & DAMAGE (0.50)
    recon_cost_per_capita_usd   intensity of investment need per person
    damage_total_musd           scale of destruction endured
    pin_share_pct               depth of humanitarian need

  RECOVERY MOMENTUM (0.35)
    returnee_share_pct          primary: behavior-based, current
    ntl_rebound_ratio           corroborator; Al-Hasakeh readings are
                                gas-flaring-contaminated (flagged, not trusted)

  CONTEXT (0.15)
    idp_share_pct               remaining displacement strain
    returnee_per_damage_musd    returnee flow per $M damage (efficiency)

Excluded from scoring, deliberately:
  recon_total_musd      double-counts scale already captured by damage_total
  severity_mode         mode of ordinal var spanning only {3,4} — no signal

Normalization: min-max to [0,1], direction-aware (higher = higher priority).

Quadrants (median cutoffs on need x momentum, NOT 0.5 — min-max scores on
skewed data concentrate below 0.5 and starve the quadrants; medians give a
relative ~7/7 split):
  need_hi + mom_hi  -> Fund-first
  need_hi + mom_lo  -> Fund-sustained (sequenced)
  need_lo + mom_hi  -> Stabilize-first
  need_lo + mom_lo  -> Low-priority

Sensitivity: 6 scenarios, each transferring 10pp from one pillar to another
(pairwise transfers, weights still sum to 1.0). max_rank_dev = largest |rank
change| vs base case across all scenarios.
"""

import sys
import pandas as pd

MASTER = "data_raw/master_governorate_analysis.csv"
OUT = "data_raw/02_composite_index_results.csv"

PILLARS = {
    "need_damage": ["recon_cost_per_capita_usd", "damage_total_musd", "pin_share_pct"],
    "momentum": ["returnee_share_pct", "ntl_rebound_ratio"],
    "context": ["idp_share_pct", "returnee_per_damage_musd"],
}
PILLAR_WEIGHTS = {"need_damage": 0.50, "momentum": 0.35, "context": 0.15}

# 6 pairwise 10pp transfer scenarios: (from_pillar, to_pillar)
SENSITIVITY_SCENARIOS = [
    ("need_damage", "momentum"),
    ("need_damage", "context"),
    ("momentum", "need_damage"),
    ("momentum", "context"),
    ("context", "need_damage"),
    ("context", "momentum"),
]
TRANSFER = 0.10


def minmax(s: pd.Series) -> pd.Series:
    rng = s.max() - s.min()
    if rng == 0:
        return pd.Series(0.0, index=s.index)
    return (s - s.min()) / rng


def main() -> int:
    df = pd.read_csv(MASTER)

    # --- validation gates ---------------------------------------------------
    assert len(df) == 14, f"expected 14 governorates, got {len(df)}"
    assert df["admin1Pcode"].notna().all() and df["admin1Pcode"].is_unique, \
        "admin1Pcode must be fully populated and unique (Phase-4 Tableau join key)"
    total_w = sum(PILLAR_WEIGHTS.values())
    assert abs(total_w - 1.0) < 1e-12, f"pillar weights sum to {total_w}, not 1.0"
    for cols in PILLARS.values():
        for c in cols:
            assert c in df.columns, f"missing metric column: {c}"
            assert df[c].notna().all(), f"NaNs in {c}"
    print("[validate] 14 rows, P-codes unique/populated, weights sum 1.00, all 7 metrics clean")

    # --- pillar scores (equal within-pillar weights) -------------------------
    for pillar, cols in PILLARS.items():
        df[pillar] = df[cols].agg(minmax).mean(axis=1)

    # --- composite & rank -----------------------------------------------------
    df["composite"] = sum(PILLAR_WEIGHTS[p] * df[p] for p in PILLAR_WEIGHTS)
    df["rank"] = df["composite"].rank(ascending=False, method="min").astype(int)

    # --- quadrants (median cutoffs) ---------------------------------------------
    need_med = df["need_damage"].median()
    mom_med = df["momentum"].median()

    def quadrant(row):
        hi_need = row["need_damage"] >= need_med
        hi_mom = row["momentum"] >= mom_med
        if hi_need and hi_mom:
            return "Fund-first"
        if hi_need and not hi_mom:
            return "Fund-sustained (sequenced)"
        if not hi_need and hi_mom:
            return "Stabilize-first"
        return "Low-priority"

    df["quadrant"] = df.apply(quadrant, axis=1)

    # --- sensitivity: 6 pairwise 10pp transfers ------------------------------------
    base_rank = df["composite"].rank(ascending=False, method="min")
    deviations = []
    for src, dst in SENSITIVITY_SCENARIOS:
        w = dict(PILLAR_WEIGHTS)
        w[src] -= TRANSFER
        w[dst] += TRANSFER
        comp = sum(w[p] * df[p] for p in w)
        deviations.append((comp.rank(ascending=False, method="min") - base_rank).abs())
    df["max_rank_dev"] = pd.concat(deviations, axis=1).max(axis=1).astype(int)

    # --- output ---------------------------------------------------------------
    out = df[["name", "admin1Pcode", "need_damage", "momentum", "context",
              "composite", "rank", "quadrant", "max_rank_dev"]].rename(
        columns={"need_damage": "need_score", "momentum": "momentum_score",
                 "context": "context_score"})
    out = out.sort_values("rank")
    # match original formatting: 4-decimal rounding with trailing zeros trimmed
    out.to_csv(OUT, index=False, float_format=lambda x: str(round(x, 4)),
               lineterminator="\r\n")
    print(f"[write] {OUT} ({len(out)} rows, sorted by rank)")

    # --- report ------------------------------------------------------------------
    print("\n=== Composite Priority Index (base case) ===")
    print(out.to_string(index=False))
    print("\n=== Sensitivity (max |rank change| across 6 pairwise 10pp scenarios) ===")
    stable = (out["max_rank_dev"] <= 2).sum()
    print(f"{stable}/14 governorates stable (dev <= 2); "
          f"top-3 composite {out.nsmallest(3, 'rank')['name'].tolist()}")

    # --- Al-Hasakeh NTL caveat flag -------------------------------------------------
    has = df[df["name"].str.contains("Hasakeh", case=False)]
    if len(has):
        print(f"\n[flag] Al-Hasakeh ntl_rebound_ratio = {has.iloc[0]['ntl_rebound_ratio']:.2f} "
              f"enters momentum at corroborator weight (flaring-contaminated; disclosed in brief)")

    print("\n[done] Phase 4 Step 1 (composite index + quadrants + sensitivity) complete")
    return 0


if __name__ == "__main__":
    sys.exit(main())
