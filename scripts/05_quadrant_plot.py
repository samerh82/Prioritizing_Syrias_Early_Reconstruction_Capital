#!/usr/bin/env python3
"""
05_quadrant_plot.py - Phase 4, Step 2 (viz)
Need x Momentum quadrant scatter for the 14 governorates.

Input : data_raw/02_composite_index_results.csv (pillar scores + quadrant labels)
Output: docs/figures/quadrant_need_momentum.png  (static, 150 dpi)

Quadrant cutoffs are the MEDIANS of need and momentum (see changelog
02 entry: medians chosen over 0.5 absolute). Quadrant meaning:
  need_hi + mom_hi  -> Fund-first
  need_hi + mom_lo  -> Fund-sustained (sequenced)
  need_lo + mom_hi  -> Stabilize-first
  need_lo + mom_lo  -> Low-priority
"""

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

SRC = "data_raw/02_composite_index_results.csv"
OUT = Path("docs/figures/quadrant_need_momentum.png")


def main() -> int:
    df = pd.read_csv(SRC)
    assert len(df) == 14, f"expected 14 rows, got {len(df)}"

    need_med = df["need_score"].median()
    mom_med = df["momentum_score"].median()

    # --- cross-check: quadrant labels must match the medians we plot ---
    def expected(row):
        hi_n = row["need_score"] >= need_med
        hi_m = row["momentum_score"] >= mom_med
        if hi_n and hi_m:
            return "Fund-first"
        if hi_n and not hi_m:
            return "Fund-sustained (sequenced)"
        if not hi_n and hi_m:
            return "Stabilize-first"
        return "Low-priority"

    mismatches = df[df.apply(lambda r: expected(r) != r["quadrant"], axis=1)]
    assert mismatches.empty, f"quadrant labels disagree with median cutoffs: {mismatches['name'].tolist()}"
    print(f"[validate] all 14 quadrant labels consistent with median cutoffs "
          f"(need={need_med:.3f}, momentum={mom_med:.3f})")

    colors = {
        "Fund-first": "#c0392b",
        "Fund-sustained (sequenced)": "#e67e22",
        "Stabilize-first": "#2980b9",
        "Low-priority": "#7f8c8d",
    }

    fig, ax = plt.subplots(figsize=(9, 7))
    for q, grp in df.groupby("quadrant"):
        ax.scatter(grp["need_score"], grp["momentum_score"],
                   s=90, color=colors[q], label=q, edgecolor="white", linewidth=0.8, zorder=3)

    for _, r in df.iterrows():
        ax.annotate(r["name"], (r["need_score"], r["momentum_score"]),
                    xytext=(6, 4), textcoords="offset points", fontsize=8)

    ax.axvline(need_med, color="#999999", linestyle="--", linewidth=1, zorder=1)
    ax.axhline(mom_med, color="#999999", linestyle="--", linewidth=1, zorder=1)

    ax.set_xlabel("Need & damage score (min-max, 0-1)")
    ax.set_ylabel("Recovery momentum score (min-max, 0-1)")
    ax.set_title("Syria reconstruction priority: need x momentum\n(median cutoffs; quadrant labels from composite index run)")
    ax.legend(loc="upper left", fontsize=8, framealpha=0.9)
    ax.set_xlim(-0.05, 1.0)
    ax.set_ylim(-0.05, 1.0)
    ax.grid(alpha=0.15, zorder=0)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT, dpi=150, bbox_inches="tight")
    print(f"[write] {OUT}")
    print(df[["name", "quadrant"]].groupby("quadrant")["name"].count().to_string())
    return 0


if __name__ == "__main__":
    sys.exit(main())
