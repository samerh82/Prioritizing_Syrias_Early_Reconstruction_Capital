#!/usr/bin/env python3
"""
06_percentile_sensitivity.py - Phase 4, final analysis step
Normalization sensitivity: rebuild the composite index using PERCENTILE RANKS
instead of min-max scores, compare rankings.

Question answered: does the base-case ranking depend on the min-max
normalization choice, or is it robust to the alternative standard method?

Input : data_raw/master_governorate_analysis.csv (raw metrics)
        data_raw/02_composite_index_results.csv   (base-case min-max ranks)
Output: data_raw/06_percentile_sensitivity.csv (14 rows: both ranks + shift)
        Console comparison table.

Method: same pillars, same metrics, same weights as 02_composite_index.py.
Each metric -> percentile rank across the 14 governorates (rank / (n-1) scaled
to 0-1, i.e. pandas .rank(pct=True) on ascending order * rescaled), equal
within-pillar averaging, pillar weights 0.50/0.35/0.15.
"""

import sys
import pandas as pd

MASTER = "data_raw/master_governorate_analysis.csv"
BASE = "data_raw/02_composite_index_results.csv"
OUT = "data_raw/06_percentile_sensitivity.csv"

PILLARS = {
    "need_damage": ["recon_cost_per_capita_usd", "damage_total_musd", "pin_share_pct"],
    "momentum": ["returnee_share_pct", "ntl_rebound_ratio"],
    "context": ["idp_share_pct", "returnee_per_damage_musd"],
}
PILLAR_WEIGHTS = {"need_damage": 0.50, "momentum": 0.35, "context": 0.15}


def pct_rank(s: pd.Series) -> pd.Series:
    """Percentile rank in [0,1]: best = 1.0."""
    return (s.rank(method="average") - 1) / (len(s) - 1)


def main() -> int:
    df = pd.read_csv(MASTER)
    base = pd.read_csv(BASE).set_index("admin1Pcode")

    # --- validation gates ---
    assert len(df) == 14 and df["admin1Pcode"].is_unique
    for cols in PILLARS.values():
        for c in cols:
            assert df[c].notna().all(), f"NaNs in {c}"
    print("[validate] 14 rows, unique P-codes, all 7 metrics clean")

    # --- percentile-rank composite ---
    for pillar, cols in PILLARS.items():
        df[pillar] = df[cols].agg(pct_rank).mean(axis=1)
    df["composite_pct"] = sum(PILLAR_WEIGHTS[p] * df[p] for p in PILLAR_WEIGHTS)
    df["rank_pct"] = df["composite_pct"].rank(ascending=False, method="min").astype(int)

    # --- compare against base case ---
    df["rank_minmax"] = df["admin1Pcode"].map(base["rank"])
    df["shift"] = (df["rank_pct"] - df["rank_minmax"]).abs()
    df["name"] = df["name"]

    out = df[["admin1Pcode", "name", "rank_minmax", "rank_pct", "shift",
              "composite_pct", "need_damage", "momentum", "context"]].rename(
        columns={"need_damage": "need_pct", "momentum": "momentum_pct",
                 "context": "context_pct"})
    out = out.sort_values("rank_pct")
    out.to_csv(OUT, index=False)

    print("\n=== Normalization sensitivity: min-max vs percentile-rank ===")
    print(out[["name", "rank_minmax", "rank_pct", "shift"]].to_string(index=False))

    top3_pct = out.nsmallest(3, "rank_pct")["name"].tolist()
    top3_base = base.nsmallest(3, "rank")["name"].tolist()
    stable = (out["shift"] <= 2).sum()
    spearman = out["rank_minmax"].corr(out["rank_pct"], method="pearson")  # Pearson on ranks == Spearman
    print(f"\nTop-3 min-max:  {top3_base}")
    print(f"Top-3 pct-rank: {top3_pct}")
    print(f"Governorates with |shift| <= 2: {stable}/14")
    print(f"Spearman rho (full ranking): {spearman:.3f}")

    big = out[out["shift"] > 2]
    if len(big):
        print(f"Largest movers (>2): {big[['name','rank_minmax','rank_pct']].values.tolist()}")
    print(f"\n[write] {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
