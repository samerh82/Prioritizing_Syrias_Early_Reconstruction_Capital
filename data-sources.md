# Data Sources

Inventory of all datasets used in the case study, with verification status and derived outputs. All datasets are public. Raw downloads live locally in `data_raw/` (not tracked in git — this document plus `docs/changelog.md` allow full reproduction).

Updated: Nov 21, 2026, after Phase 3 processing of all source files.

| # | Dataset | Provider | Role | Status | Local file(s) |
|---|---|---|---|---|---|
| 1 | The Syrian Conflict: Physical Damage and Reconstruction Assessment (2011–2024) | World Bank (P510947, Oct 2025) | **Core** — damage severity + reconstruction cost per governorate (damage/cost axis) | ✅ Processed: Tables 1–2 extracted to tidy CSV, totals validated against report (±$1M) | `01_WB_Damage_Assessment_2011-2024.pdf` → **`01b_WB_governorate_damage_reconstruction.csv`** (14 rows × 9 cols), `01c_...extracted_text.txt` |
| 2 | Subnational Administrative Boundaries (COD-AB) | UN OCHA HDX / Fieldmaps | **Core** — canonical join spine (P-codes SY01–SY14) + map layer | ✅ Processed: `syr_admin1.geojson` inspected; P-code reference table established | `02_OCHA_Syria_AdminBoundaries.geojson.zip` → `admin_bounds/` |
| 3 | Syria Refugee Sites | U.S. Dept. of State (HIU) via HDX | **Context only** — regional camp locations (TR/IQ/JO), 2016 vintage, no metrics; excluded from analysis | ⚪ Classified, not used computationally | `03_DoS_Syria_RefugeeSites.csv` (41 rows) |
| 4 | Syria Baseline Assessment, Round 19 (Aug 2026) | IOM DTM via HDX | **Core** — population denominators + recovery signal (IDP returnees since Dec 2024) | ✅ Processed: 8,393 locations aggregated to 14 governorates; totals validated | `04_IOM_DTM_Baseline_Aug2026.xlsx` → **`04b_IOM_governorate_rollup.csv`** |
| 5 | JIAF Humanitarian Needs and Response Plan 2026 | UN OCHA via HDX | **Core** — people-in-need + severity per governorate (need axis) | ✅ Processed: 270 admin3 rows aggregated to 14 governorates; cross-checked vs. IOM populations | `05_OCHA_HNRP_Needs_2026.xlsx` → **`05b_HNRP_governorate_pin.csv`** |
| 6a | VIIRS Black Marble monthly rasters (VNP46A3), Jan 2012–Aug 2022 | NASA, processed by WB Data Lab; via World Bank Data Catalog (0063879, DR0090511) | **Core** — historical economic-collapse proxy (corroborates returnee signal) | ✅ Processed: zonal sums per governorate per month (128 months); `/vsimem/` decode issue solved by disk extraction | `06a_NTL_BlackMarble_monthly_rasters_2012-2022.zip` (491 MB) → **`06c_NTL_governorate_monthly.csv`** |
| 6b | Nighttime lights, Syria–Lebanon border crossings | Same as 6a | Context only — 6 crossing points, monthly series; potential trade sidebar | ⚪ Classified, not used in index | `06b_NTL_SyriaLebanon_border_crossings.csv` |
| 7 | Macro indicators (GDP, population, migration) | World Bank Open Data API | Brief context | ⏳ Pending — small API pull | not yet downloaded |

**Derived analysis-ready outputs (all in `data_raw/`, documented in `docs/changelog.md`):**
- `01b_WB_governorate_damage_reconstruction.csv` — damage & recon cost, US$ mn, by governorate and sector class
- `04b_IOM_governorate_rollup.csv` — residents, IDPs, returnees-since-Dec-2024, total population by governorate
- `05b_HNRP_governorate_pin.csv` — inter-sector PiN/target + per-sector PiN + modal severity
- `06c_NTL_governorate_monthly.csv` — 128 monthly NTL sums per governorate (P-code columns)

Join key: `admin1Pcode` (SY01–SY14) across all datasets.

## Citations

1. World Bank (2025). *The Syrian Conflict: Physical Damage and Reconstruction Assessment Report.* Washington, D.C.: World Bank Group.
2. UN OCHA / Fieldmaps. *Syrian Arab Republic — Subnational Administrative Boundaries (COD-AB).* Via Humanitarian Data Exchange. CC BY 4.0.
3. U.S. Department of State, Humanitarian Information Unit. *Syria Refugee Sites.* Via HDX.
4. IOM Displacement Tracking Matrix (2026). *Syrian Arab Republic — Baseline Assessment, Round 19, August 2026.* Via HDX.
5. UN OCHA (2025). *Syrian Arab Republic: JIAF Humanitarian Needs and Response Plan 2026.* Via HDX. CC BY 4.0.
6. NASA VIIRS Black Marble (VNP46A3) monthly composites, processed by World Bank Data Lab / Development Data Partnership, *Syria Economic Monitor.* Via World Bank Data Catalog, dataset 0063879.

## Source URLs

Detailed URLs and verification notes in `docs/download_report.md`; all processing decisions in `docs/changelog.md`.
