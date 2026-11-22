#!/usr/bin/env python3
"""
04_ntl_trend_export.py - Phase 4, Step 4b (data-viz prep)
Reshape the NTL monthly series from wide to long/tidy for Tableau trend lines.

Input : data_raw/06c_NTL_governorate_monthly.csv  (128 rows wide: month + 14 P-code cols)
Output: data_raw/08b_tableau_ntl_monthly_long.csv (1792 rows long:
        month, date, admin1Pcode, name, ntl_radiance)

Validation: 128 months x 14 governorates = 1792 rows; radiance grand total
must match the wide source exactly; per-P-code totals match; no nulls.
"""

import sys
import pandas as pd

SRC = "data_raw/06c_NTL_governorate_monthly.csv"
OUT = "data_raw/08b_tableau_ntl_monthly_long.csv"

PCODE_NAME = {
    "SY01": "Damascus", "SY02": "Aleppo", "SY03": "Rural Damascus", "SY04": "Homs",
    "SY05": "Hama", "SY06": "Lattakia", "SY07": "Idleb", "SY08": "Al-Hasakeh",
    "SY09": "Deir-ez-Zor", "SY10": "Tartous", "SY11": "Ar-Raqqa", "SY12": "Dar'a",
    "SY13": "As-Sweida", "SY14": "Quneitra",
}


def main() -> int:
    wide = pd.read_csv(SRC)
    assert len(wide) == 128, f"expected 128 months, got {len(wide)}"
    pcodes = [c for c in wide.columns if c != "month"]
    assert set(pcodes) == set(PCODE_NAME), f"unexpected P-code columns: {pcodes}"

    long_df = wide.melt(
        id_vars="month", value_vars=pcodes,
        var_name="admin1Pcode", value_name="ntl_radiance")
    long_df["date"] = pd.to_datetime(long_df["month"], format="%Y_%m")
    long_df["name"] = long_df["admin1Pcode"].map(PCODE_NAME)
    long_df = long_df.sort_values(["admin1Pcode", "date"])
    long_df = long_df[["month", "date", "admin1Pcode", "name", "ntl_radiance"]]

    # --- validation ---
    assert len(long_df) == 1792, f"row count {len(long_df)} != 1792"
    assert long_df["ntl_radiance"].notna().all(), "nulls in radiance"
    assert long_df["date"].notna().all(), "date parse failure"
    src_grand = wide[pcodes].sum().sum()
    assert abs(long_df["ntl_radiance"].sum() - src_grand) < 1e-3, "grand-total drift"
    src_per_p = wide[pcodes].sum()
    got_per_p = long_df.groupby("admin1Pcode")["ntl_radiance"].sum()
    assert ((src_per_p - got_per_p).abs() < 1e-3).all(), "per-P-code total drift"

    long_df.to_csv(OUT, index=False, date_format="%Y-%m-%d")
    print("[validate] 1792 rows, no nulls, grand total and per-P-code totals match wide source")
    print(f"[write] {OUT}")
    print(long_df.head(3).to_string(index=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
