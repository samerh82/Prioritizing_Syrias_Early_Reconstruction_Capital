#!/usr/bin/env python3
"""
03_tableau_export.py — Phase 4, Step 4a (data-viz prep)
Build the single tidy table the Tableau dashboard consumes.

Input : data_raw/master_governorate_analysis.csv   (14x29 metrics)
        data_raw/02_composite_index_results.csv   (14 rows: scores, composite, rank, quadrant)
Output: data_raw/08_tableau_governorate_master.csv (one row per governorate,
        metrics + index results joined on admin1Pcode)

The geojson join (map shapes) happens in Tableau on adm1_pcode — the OCHA
`syr_admin1.geojson` field name differs from our `admin1Pcode`, which is
documented in the changelog rather than renamed here.
"""

import sys
import pandas as pd

MASTER = "data_raw/master_governorate_analysis.csv"
INDEX = "data_raw/02_composite_index_results.csv"
OUT = "data_raw/08_tableau_governorate_master.csv"


def main() -> int:
    m = pd.read_csv(MASTER)
    i = pd.read_csv(INDEX)

    # --- validation gates ---
    assert len(m) == 14 and len(i) == 14, f"expected 14/14 rows, got {len(m)}/{len(i)}"
    assert m["admin1Pcode"].is_unique and i["admin1Pcode"].is_unique
    df = m.merge(i.drop(columns=["name"]), on="admin1Pcode", validate="one_to_one")
    assert len(df) == 14, "join lost rows"
    # totals must survive the join untouched
    assert abs(df["recon_total_musd"].sum() - 215558) < 1, "recon total drift"
    assert df["pop_total"].sum() == 28415514, "population total drift"
    assert df["pin_intersector"].sum() == 15598267, "PiN total drift"
    assert df["composite"].notna().all() and df["quadrant"].notna().all()
    print("[validate] 14/14 one-to-one join; recon/pop/PiN totals intact; no nulls in index cols")

    df = df.sort_values("rank")
    df.to_csv(OUT, index=False)
    print(f"[write] {OUT}: {len(df)} rows x {len(df.columns)} cols")
    print("columns:", ", ".join(df.columns))
    return 0


if __name__ == "__main__":
    sys.exit(main())
