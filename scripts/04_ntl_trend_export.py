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
        id_vars="month", value_vars=p codes_placeholder,
        var_name="admin1Pcode", value_name="ntl_radiance")
