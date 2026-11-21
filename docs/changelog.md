# Change Log — Process Phase (Phase 3)

All cleaning/transformation decisions documented as they happen. Reverse chronological.

---

## 2026-11-21 — Files 06a/06b (Nighttime Lights): processed rasters to governorate monthly series

**Action:** (1) Inspected `06b_NTL_SyriaLebanon_border_crossings.csv` — 6 Syria–Lebanon crossing points, monthly NTL (mean/sum, Syria-side and Lebanon-side splits), Jan 2012–Aug 2022, 3 buffer radii (2/5/10 km). Classified **context-only** (wrong unit of analysis for the index; potential smuggling/trade sidebar).

(2) Computed zonal statistics from the 128 monthly Black Marble rasters in `06a_NTL_BlackMarble_monthly_rasters_2012-2022.zip`:
- **Technical obstacle found and solved:** 123 of 128 GeoTIFFs fail to decode when read in-memory via GDAL `/vsimem/` (TIFFReadEncodedStrip errors) but read perfectly from disk. Resolution: extracted the full zip to `data_raw/ntl_monthly/monthly_rasters/` (~1.5 GB) and read from disk.
- Governorate polygons (OCHA COD-AB `syr_admin1.geojson`) rasterized onto the 4800×2400 grid (EPSG:4326, bounds lon 30–50°E, lat 30–40°N, ~0.0042° pixels) with `rasterio.features.rasterize`; per-governorate sum of radiance computed for each of 128 months. NODATA (-3.4e38) and NaNs converted to 0 before summation.

**Output:** `data_raw/06c_NTL_governorate_monthly.csv`
- 128 rows (2012_01 → 2022_08) × 15 columns: `month` + one column per P-code (SY01–SY14), values = sum of VIIRS Black Marble radiance (nW/cm²/sr) per governorate per month.
- This replicates the WB Data Lab Syria Economic Monitor methodology (zonal sums of Black Marble by admin1).

**Validation performed:**
- Sample month (2022_08) hand-checked against the WB's published "Nighttime Lights in Syria" figures — governorate magnitudes consistent (largest: Al-Hasakeh ~782K — note gas-flaring contamination, see caveat 2). ✅
- Coverage check: all 14 P-codes receive non-zero sums in every month; national totals plausible (monthly mean ~2.3M in 2022 vs. ~5.4M in 2012). ✅

**Trend findings (annual means of monthly sums):**
- National NTL collapsed ~57% 2012→2022 (monthly mean 5.44M → 2.33M), bottoming ~1.80M in 2015.
- Deepest collapses: Aleppo 954K→66K by 2015 (−93%), Idleb 223K→10K (−96%), Ar-Raqqa −73%, Deir-ez-Zor −87% vs. 2012.
- Only governorate at/near full 2012 levels by 2022: Al-Hasakeh (711K vs. 711K).
- Partial rebounds by 2022: Aleppo (to 189K), Rural Damascus (255K), Deir-ez-Zor (347K).

**Data quality notes:**
1. **Series ends Aug 2022** — it captures the *collapse* era, not post-2024 recovery. Therefore: in the composite index, NTL serves as the historical damage-depth/corroboration variable; IOM returnee-share (04b) remains the primary current recovery signal. The two datasets triangulate: Deir-ez-Zor and Ar-Raqqa show both weak NTL rebound AND weak 2026 returnee flows — consistent stagnation.
2. **Gas-flaring contamination:** Al-Hasakeh's high values reflect northeast oil-field flaring as much as economic activity (known issue; the WB's notebooks apply flaring masking). Our sums do NOT mask flaring — therefore NTL is used comparatively (trend over time per governorate) rather than cross-sectionally (level vs. other governorates). Documented as a stated limitation.
3. Rasters cover lon 30–50°E / lat 30–40°N — a superset region including neighbors; governorate masking confines sums to Syria only.

**Decision:** NTL enters the index as (a) per-governorate trend/recovery-slope 2015-trough→2022 (momentum during stabilization era) and (b) corroboration of the returnee-based signal. Weighting finalized in Phase 4.

**Sources:** NASA VIIRS Black Marble (VNP46A3) monthly composites, processed by World Bank Data Lab / Development Data Partnership (*Syria Economic Monitor*), distributed via the World Bank Data Catalog (dataset 0063879, DR0090511). Governorate polygons: UN OCHA COD-AB.

## 2026-11-21 — File 05 (HNRP 2026): aggregated 270 admin3 rows to governorate PiN

**Action:** Loaded `05_OCHA_HNRP_Needs_2026.xlsx` (sheet "Syria PiN Target Priortized"; note the source filename's typo is intentional — it mirrors HDX). Row 1 contains SUM-formula display strings; row 2 is the real header. Data rows are admin3-level (270 rows); aggregated to admin1 (14 governorates) by P-code.

**Output:** `data_raw/05b_HNRP_governorate_pin.csv`
- 14 rows × 16 columns: `admin1Pcode`, `admin1Name_en`, `n_admin3_rows`, `severity_mode`, `intersector_pin`, `intersector_target`, `intersector_pri_target`, then per-sector PiN for CCCM, Education, FSAL, Health, MPC, NFIs, Nutrition, Protection, Shelter, WASH.
- Severity: modal (most frequent) inter-sector severity across the governorate's admin3 units — 5-point ordinal, not ratio data. Most governorates modal=3; SY02/SY08/SY09/SY13 modal=4.

**Validation performed:**
- 14 P-codes present, aligned with the canonical reference table. ✅
- National inter-sector PiN = 15,598,267 (sum across governorates). Plausible against OCHA context (~16M in need nationally). ✅
- Cross-check vs. IOM rollup (04b): PiN as % of IOM total population per governorate computed; range 25–97%, national 54.9%. Values in plausible bands; no impossible values (>100%). ✅

**Key figures — PiN as % of governorate population (IOM denominator):**

| Governorate | PiN % |
|---|---|
| Ar-Raqqa | 96.8% |
| Quneitra | 93.1% |
| Deir-ez-Zor | 82.0% |
| Al-Hasakeh | 80.5% |
| As-Sweida | 80.3% |
| Idleb | 76.2% |
| Dar'a | 63.6% |
| Aleppo | 53.0% |
| Damascus | 52.0% |
| Lattakia | 51.8% |
| Hama | 50.7% |
| Homs | 50.4% |
| Rural Damascus | 35.4% |
| Tartous | 24.8% |

**Data quality notes:**
1. Severity is ORDINAL (mode reported, never averaged across admin3 units). Avoid treating severity numerically.
2. Damascus governorate (SY01) has only 1 admin3 row (city-level only in this dataset) — treat its PiN with this caveat.
3. Sectoral PiN values are non-exclusive (overlapping categories); never sum sectors.
4. Cross-check found need levels highest exactly where recovery flow is lowest (Ar-Raqqa 96.8% PiN, only 16,615 returnees) vs. Hama (50.7% PiN, 386,666 returnees ≈19% of pop) — confirms the need-vs-momentum quadrant framing central to the analysis.

**Source:** UN OCHA (2025). *Syrian Arab Republic: JIAF Humanitarian Needs and Response Plan 2026.* Via UN OCHA HDX.

## 2026-11-21 — File 04 (IOM DTM): aggregated 8,393 locations to governorate rollup

**Action:** Loaded "Short Baseline" sheet of `04_IOM_DTM_Baseline_Aug2026.xlsx` (Round 19, collected Aug 2026; 8,393 location-level rows) and summed population/displacement counts by governorate.

**Output:** `data_raw/04b_IOM_governorate_rollup.csv`
- 14 rows (SY01–SY14) × 8 columns: `admin1Pcode`, `admin1Name_en`, `n_locations`, `resident_individuals`, `idp_returnees_since_dec2024`, `idp_individuals`, `returnees_from_abroad_origin_since_dec2024`, `total_population`.

**Validation performed:**
- All 14 P-codes present, matching the canonical reference table — join by P-code throughout. ✅
- National totals sensible vs. known context: population counted 28.4M; residents 19.1M; IDPs still present 5.69M; IDP returnees since Dec 2024: 2.22M; returnees from abroad (to origin): 1.31M. ✅

**Analytical notes:**
1. `idp_returnees_since_dec2024 / total_population` is a direct, behavior-based recovery-momentum proxy. Standouts: Hama ~19% (strongest proportional return), Aleppo 10.5% (largest absolute), Idleb 22% of current pop (though Idleb also retains 825K IDPs — high churn, interpret carefully). Stagnation cases: Ar-Raqqa, Lattakia, Dar'a, Tartous, Al-Hasakeh (<1.5%).
2. **Methodological decision (pending confirmation in Phase 4):** returnee-share replaces nighttime lights as the PRIMARY recovery signal — it is revealed behavior rather than an electricity proxy. NTL (06a) remains as a secondary/independent corroboration variable.
3. The full "Dataset" sheet also carries per-location % housing fully/partially damaged (cols 140–141) — potential future enrichment for a housing-needs sub-index; noted, not extracted this pass.
4. Rural Damascus holds the largest residual IDP population (2.24M) — flag in the brief as the single biggest unresolved displacement pocket.

**Source:** IOM Displacement Tracking Matrix (2026). *Syrian Arab Republic — Baseline Assessment, Round 19, August 2026.* Via UN OCHA HDX.

## 2026-11-21 — File 03 (Refugee Sites): assessed, classified context-only

**Action:** Inspected `03_DoS_Syria_Refugeeroutes.csv` (41 rows).

**Findings:**
- 41 camp/site point locations: 25 Türkiye, 10 Iraq, 6 Jordan. Zero sites inside Syria.
- Columns are purely geographic; no population counts; source vintage January 2016.
- Cannot join to the P-code system — camps are in neighboring countries.

**Decision: context-only, excluded from the core analytical dataset.**
- Rationale: (1) 2016 vintage; (2) no quantitative metrics to feed the composite index; (3) wrong unit of analysis.
- Possible dashboard use: regional inset map showing where refugees are hosted. Not used in any computation.
- Upgrade path if needed: replace with current UNHCR country-level refugee population figures. Deferred.

## 2026-11-21 — Unpacked admin boundaries; established P-code reference table

**Action:** Unzipped `02_OCHA_Syria_AdminBoundaries.geojson.zip` to `data_raw/admin_bounds/`. Inspected `syr_admin1.geojson` (14 governorate polygons).

**Output:** no new data file — this establishes the canonical reference for all joins.
- 14 features, one per governorate.
- Properties: `adm1_pcode` (SY01–SY14), `adm1_name` (English), `adm1_name1` (Arabic), `area_sqkm`, `center_lat`, `center_lon`.

**Canonical P-code reference table:**

| P-code | Name (English) | Arabic | Area (km²) |
|---|---|---|---|
| SY01 | Damascus | دمشق | 116.68 |
| SY02 | Aleppo | حلب | 19,891.01 |
| SY03 | Rural Damascus | ريف دمشق | 26,262.19 |
| SY04 | Homs | حمص | 43,231.36 |
| SY05 | Hama | حماة | 11,094.84 |
| SY06 | Lattakia | اللاذقية | 2,388.35 |
| SY07 | Idleb | إدلب | 5,416.46 |
| SY08 | Al-Hasakeh | الحسكة | 23,168.88 |
| SY09 | Deir-ez-Zor | دير الزور | 25,157.63 |
| SY10 | Tartous | طرطوس | 1,873.98 |
| SY11 | Ar-Raqqa | الرقة | 17,627.37 |
| SY12 | Dar'a | درعا | 3,833.53 |
| SY13 | As-Sweida | السويداء | 6,358.06 |
| SY14 | Quneitra | القنيطرة | 1,718.07 |

**Key finding — naming conventions across datasets:**
- OCHA boundaries largely match the WB PDF's naming. Only `Damascus city`→`Damascus` and `Rif Dimashq`→`Rural Damascus` need aliasing for the WB join.
- IOM DTM uses `admin1Pcode` + `admin1Name_en` — the P-code column is the reliable join key.

**Decision:** P-code (`adm1_pcode`, SY01–SY14) is the canonical join key for all Phase 3 joins.

## 2026-11-21 — Extracted governorate damage & reconstruction tables from WB PDF

**Action:** Parsed Tables 1 and 2 of the World Bank *Physical Damage and Reconstruction Assessment 2011–2024* into a tidy CSV.

**Output:** `data_raw/01b_WB_governorate_damage_reconstruction.csv`
- 14 rows × 9 columns: `governorate`, damage (residential / non-residential / infrastructure / total, US$ mn) and reconstruction cost (same four, US$ mn).
- Supporting extract: `data_raw/01c_WB_damage_assessment_extracted_text.txt`.

**Validation performed:**
- Sum of the 14 damage totals = US$108,198M vs. report's stated US$108,197M (rounding) ✅
- Sum of the 14 reconstruction totals = US$215,558M vs. stated US$215,557M (rounding) ✅

**Data quality notes:**
1. WB naming differs from other datasets (`Idleb`, `Dar'a`, `As-Sweida`, `Damascus city`) — alias mapping required; P-code is canonical.
2. Values rounded to US$ million in the PDF; fine for ranking purposes.
3. Reconstruction figures cover physical assets only — NOT service restoration costs (state in the brief).

**Decision:** proceed at US$ million precision.

**Source:** World Bank (2025). *The Syrian Conflict: Physical Damage and Reconstruction Assessment Report.* Tables 1–2, pp. 8–9.
