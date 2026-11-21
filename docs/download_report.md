# Download Report — Syria Reconstruction Capstone
**Session date:** Nov 20, 2026 · **Target folder:** local `data_raw/` (not tracked in git)

## Status at a glance

| # | File | Size | Verified | Source |
|---|---|---|---|---|
| 1 | `WB_Syria_Damage_Assessment_2011-2024.pdf` | 5.3 MB | ✅ Valid PDF | World Bank (P510947) |
| 2 | `HDX_Syria_AdminBoundaries.geojson.zip` | 5.4 MB | ✅ Valid zip, contains admin1 geojson | UN OCHA HDX (COD-AB) |
| 3 | `HDX_Syria_RefugeeSites.csv` | 3.9 KB | ✅ Valid CSV, 42 rows | US Dept. of State via HDX |
| 4 | `HDX_IOM_DTM_Baseline_Aug2026.xlsx` | 4.2 MB | ⚠️ Downloaded, unverified | IOM DTM via HDX |
| 5 | `HDX_HNRP_Needs_2026.xlsx` | 96 KB | ⚠️ Downloaded, unverified | OCHA via HDX |

---

## 1. WB Syria Damage Assessment 2011–2024 — ✅
- **What it is:** The anchor dataset. Per-governorate damage and reconstruction cost estimates (all 14 governorates, sector breakdowns, USD). Headline: ~$216B reconstruction cost.
- **Verification:** First bytes read `%PDF-1.4` — valid PDF, 5.3 MB.
- **Source URL:** https://documents1.worldbank.org/curated/en/099102025095540101/pdf/P510947-f30bd5f6-78d5-4712-9f1e-a558b5c8ba75.pdf
- **Citation:** World Bank (2025). *The Syrian Conflict: Physical Damage and Reconstruction Assessment Report.* Washington, D.C.: World Bank Group.
- **Next step:** Extract annex tables into a clean spreadsheet (Phase 3).

## 2. Syria Administrative Boundaries — ✅
- **What it is:** Official COD-AB boundary package. Needed for governorate-level mapping and spatial joins.
- **Verification:** Zip listing confirmed contents, including `syr_admin1.geojson` (the 14 governorates), `syr_admin0.geojson`, plus populated places and neighborhood layers.
- **Source URL:** https://data.humdata.org/dataset/356a63e9-90aa-4b9c-a938-58ef24469c00/resource/ab4b6f19-3854-4b2b-8f5c-b5dc474a4c0c/download/syr_admin_boundaries.geojson.zip
- **Citation:** UN OCHA / Fieldmaps, *Syrian Arab Republic — Subnational Administrative Boundaries (COD-AB).* CC BY 4.0.
- **Note:** Shapefile and geodatabase variants available at the same dataset page if Tableau prefers SHP.

## 3. Syria Refugee Sites — ✅
- **What it is:** Point locations of official refugee camps in Iraq, Jordan, Türkiye (2016 vintage). Context layer for a regional map, or for a displacement-flow visual.
- **Verification:** Parsed clean — 42 data rows, columns: Country, Designation, AdministrativeDivision, Name, Lat, Long, ISO codes.
- **Source URL:** https://data.humdata.org/dataset/ff383a8b-396a-4d78-b403-687b0a783769/resource/cc3e9e48-e363-404e-948b-e42d13c316d9/download/syria_refugeesites_2016jan21_hiu_dos.csv
- **Citation:** U.S. Department of State (HIU) via UN OCHA HDX.

## 4. IOM DTM Syria Baseline Assessment, Round 19 (Aug 2026) — ⚠️
- **What it is:** The big upgrade to the plan — governorate-level population and internal-displacement figures as of August 2026, from IOM's Displacement Tracking Matrix. Near-current denominators instead of 2024-vintage estimates.
- **Status:** 4.2 MB downloaded; xlsx integrity not yet checked (session interrupted before verification).
- **Source URL:** https://data.humdata.org/dataset/cec958be-72a7-4ef3-a98b-84dfbbf6639c/resource/8b83de92-9edc-4e7f-b054-837fcf27ca63/download/2026_10_aug-baseline-2026-public-dataset_vf.xlsx
- **Citation:** IOM Displacement Tracking Matrix, *Syrian Arab Republic — Baseline Assessment, Round 19, August 2026.* Via UN OCHA HDX.
- **Also available (not downloaded):** Rounds 1–18 (Feb 2025–July 2026) at the same dataset page — a full time series if you want return/displacement trends over time.

## 5. HNRP Needs & Severity 2026 — ⚠️
- **What it is:** People-in-need and severity figures by governorate for the 2026 Humanitarian Needs and Response Plan. Direct replacement for the failed HPC needs files.
- **Status:** 96 KB downloaded; integrity unverified.
- **Source URL:** https://data.humdata.org/dataset/bae87b26-a97f-4f7e-8aa1-78a628229d12/resource/13899e52-5d6e-4b05-b8a1-2b378b5b2cda/download/syria_hnrp_needs_severity_target_2026.xlsx
- **Citation:** UN OCHA, *Syrian Arab Republic: JIAF Humanitarian Needs and Response Plan 2026.* Via HDX.

---

## Failed / pending downloads

| Item | Problem | Fix |
|---|---|---|
| HPC Needs API 2025 + 2026 CSVs | Server returned tiny error stubs (130–279 bytes) instead of data; files deleted | Likely a broken/renamed resource — skip; the HNRP 2026 xlsx covers the same need |
| Syria Earthquake 2023 RDNA PDF | ReliefWeb page is HTML; the actual PDF link wasn't extracted before the session ended | Grab the direct attachment link from the ReliefWeb page |
| Nighttime-lights (VIIRS Black Marble) tabular data | Not attempted yet | Explore the Data Partnership repo's pre-processed download links; prioritize the 2026 "Nightlights after Regime Change" update |
| World Bank macro indicators (API) | Not attempted yet | Trivial pull: api.worldbank.org/v2/country/SYR/indicator/NY.GDP.MKTP.CD |
| CPIN population fallback PDF | Not attempted (superseded by IOM DTM) | Optional |

## Verification checklist for next session
1. Open both xlsx files (IOM DTM, HNRP) in Excel — confirm sheets load and governorate columns exist.
2. Unzip boundaries, confirm `syr_admin1.geojson` opens in Tableau/other tool.
3. Scan the WB PDF annexes; locate the per-governorate damage table (likely behind "Annex" sections).
4. Re-check the failed HPC CSVs' dataset page for a renamed resource.

**Folder total:** ~15 MB downloaded, 5 files, 3 fully verified, 2 pending verification, 0 corrupt-but-kept files.
