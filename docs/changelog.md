# Change Log — Process Phase (Phase 3) COMPLETE

All cleaning/transformation decisions documented as they happen. Reverse chronological.

---

## 2026-11-21 — Dataset 07 (WB macro indicators): pulled, master table built — PHASE 3 CLOSED

**(a) Macro indicators via World Bank API**
- Pulled 4 indicators for Syria (1960–2025): GDP (current US$), GDP per capita, total population, CPI inflation.
- Output: `data_raw/07_WB_macro_indicators.csv` (66 years).
- Caveat: GDP series stops at 2022 (latest World Bank estimate ~$23.7B); population continues to 2025 (~25.6M). Note the WB population figure is considerably lower than the IOM DTM counted total (28.4M) — different vintages/methodologies (WB 2022 mid-year projection vs. IOM Aug-2026 field count including returnees and IDPs). Flag for the brief; use IOM figures as operational denominators, WB for time-series context.
- Key context stat: reconstruction cost (~$216B) ≈ 9.1× the latest WB GDP estimate.

**(b) Master analysis table built — the Phase 3 capstone**
- Script: `scripts/01_build_master_table.py` (committed to repo).
- Joins all four processed datasets on P-code: 01b (damage/recon), 04b (IOM rollup), 05b (HNRP PiN), 06c (NTL monthly).
- Bug found and fixed on first run: `Damascus city` missing from the WB alias map → added `Damascus city→SY01`. This was exactly the naming hazard predicted in the earlier changelog entry.
- Output: `data_raw/master_governorate_analysis.csv` — 14 rows × 29 columns.

**Validation performed (end-to-end totals after the join):**
- recon total: 215,558 M USD ✅ (matches WB report)
- pop total: 28,415,514 ✅ (matches IOM rollup)
- PiN total: 15,598,267 ✅ (matches HNRP)
- All four sources joined 14/14. ✅

**Derived metrics computed:**
- `recon_cost_per_capita_usd` — Homs highest ($15,235), then Ar-Raqqa ($11,330), Aleppo ($10,892); Tartous lowest ($221).
- `returnee_share_pct` — Idleb 22.3%, Hama 18.9% lead; Al-Hasakeh 0.9%, Tartous 0.8%, Dar'a 1.0% lag.
- `pin_share_pct` — Ar-Raqqa 96.8% worst; Tartous 24.8% lowest.
- `ntl_rebound_ratio` (recent 2021-22 mean ÷ 2015-16 trough): Deir-ez-Zor 5.84, Idleb 3.87, Al-Hasakeh 3.02 (flaring caveat), Aleppo 2.53; Tartous 0.38, Lattakia 0.41 still declining.
- `ntl_collapse_pct` (2015-16 trough vs 2012-13 baseline).

**Analytical preview (Phase 4 input):** the three axes now coexist in one table — investment need (recon/capita), human recovery momentum (returnee share), humanitarian need (PiN share), plus the historical economic-trajectory context (NTL). Headline tensions visible immediately:
- Homs: highest per-capita cost ($15,235) but ALSO strong recovery (12.0% returnee share) — big-ticket, worth funding.
- Idleb: huge momentum (22.3% returnees, 3.87 NTL rebound) + high PiN (76.2%) — recovery winner but needs sustained support.
- Ar-Raqqa: worst PiN (96.8%), high per-capita cost, weak returnee flow (2.1%) — highest-risk allocation.
- Tartous/Lattakia coast: low damage, low need — minimal allocation.

**Status: Phase 3 COMPLETE.** All 7 datasets acquired, processed, validated, documented. Analysis-ready master table exists.

---

## 2026-11-21 — Files 06a/06b (Nighttime Lights): processed rasters to governorate monthly series

**Action:** (1) Inspected `06b_NTL_SyriaLebanon_border_crossings.csv` — 6 Syria–Lebanon crossing points, monthly NTL (mean/sum, Syria-side and Lebanon-side splits), Jan 2012–Aug 2022, 3 buffer radii (2/5/10 km). Classified **context-only** (wrong unit of analysis for the index; potential smuggling/trade sidebar).

(2) Computed zonal statistics from the 128 monthly Black Marble rasters in `06a_NTL_BlackMarble_monthly_rasters_2012-2022.zip`:
- **Technical obstacle found and solved:** 123 of 128 GeoTIFFs fail to decode when read in-memory via GDAL `/vsimem/` (TIFFReadEncodedStrip errors) but read perfectly from disk. Resolution: extracted the full zip to `data_raw/ntl_monthly/monthly_rasters/` (~1.5 GB) and read from disk.
- Governorate polygons (OCHA COD-AB `syr_admin1.geojson`) rasterized onto the 4800×2400 grid (EPSG:4326, bounds lon 30–50°E, lat 30–40°N, ~0.0042° pixels) with `rasterio.features.rasterize`; per-governorate sum of radiance computed for each of 128 months. NODATA (-3.4e38) and NaNs converted to 0 before summation.

**Output:** `data_raw/06c_NTL_governorate_monthly.csv`
- 128 rows (2012_01 → 2022_08) × 15 columns: `month` + one column per P-code (SY01–SY14), values = sum of VIIRS Black Marble radiance (nW/cm²/sr) per governorate per month.

**Validation performed:**
- Sample month (2022_08) hand-checked against WB published figures — magnitudes consistent. ✅
- Coverage: all 14 P-codes non-zero every month; national totals plausible. ✅

**Trend findings:** national NTL collapsed ~57% 2012→2022 (bottom 2015); deepest collapses Aleppo (−93% to 2015), Idleb (−96%); only Al-Hasakeh near full 2012 recovery (gas-flaring caveat).

**Data quality notes:**
1. Series ends Aug 2022 — captures collapse era, not post-2024 recovery; NTL = historical damage-depth/corroboration, IOM returnee-share = primary current signal.
2. Gas-flaring contamination (Al-Hasakeh) — use NTL comparatively over time, not cross-sectionally.

**Sources:** NASA VIIRS Black Marble (VNP46A3), processed by WB Data Lab / Development Data Partnership, via World Bank Data Catalog (0063879, DR0090511). Polygons: UN OCHA COD-AB.

## 2026-11-21 — File 05 (HNRP 2026): aggregated 270 admin3 rows to governorate PiN

**Action:** Loaded `05_OCHA_HNRP_Needs_2026.xlsx` (sheet "Syria PiN Target Priortized"). Data rows are admin3-level (270 rows); aggregated to admin1 (14 governorates) by P-code.

**Output:** `data_raw/05b_HNRP_governorate_pin.csv`
- 14 rows × 16 columns: `admin1Pcode`, `admin1Name_en`, `n_admin3_rows`, `severity_mode`, `intersector_pin`, `intersector_target`, `intersector_pri_target`, per-sector PiN (CCCM, Education, FSAL, Health, MPC, NFIs, Nutrition, Protection, Shelter, WASH).

**Validation performed:**
- 14 P-codes present. ✅ National PiN = 15,598,267 — plausible. ✅
- Cross-check vs. IOM: PiN % of population range 25–97%, national 54.9%; no impossible values. ✅

**Key figures (PiN % of population):** Ar-Raqqa 96.8%, Quneitra 93.1%, Deir-ez-Zor 82.0%, Al-Hasakeh 80.5%, As-Sweida 80.3%, Idleb 76.2% … Tartous 24.8% lowest.

**Data quality notes:** severity is ordinal (modal, never averaged); Damascus has only 1 admin3 row (city-level); sectoral PiN non-exclusive (never sum sectors).

**Source:** UN OCHA (2025). *JIAF Humanitarian Needs and Response Plan 2026.* Via HDX.

## 2026-11-21 — File 04 (IOM DTM): aggregated 8,393 locations to governorate rollup

**Output:** `data_raw/04b_IOM_governorate_rollup.csv` — 14 rows × 8 columns: residents, IDP returnees since Dec 2024, current IDPs, returnees from abroad (to origin), total population.

**Validation:** all 14 P-codes present; totals: population 28.4M, residents 19.1M, IDPs 5.69M, IDP returnees 2.22M, returnees from abroad 1.31M — all plausible. ✅

**Analytical notes:**
1. `idp_returnees_since_dec2024 / total_population` = behavior-based recovery-momentum proxy (primary recovery signal in the index).
2. IOM "Dataset" sheet also carries % housing damaged per location — possible future enrichment, not extracted.
3. Rural Damascus holds the largest residual IDP population (2.24M).

**Source:** IOM DTM (2026). *Baseline Assessment, Round 19, August 2026.* Via HDX.

## 2026-11-21 — File 03 (Refugee Sites): assessed, classified context-only

41 camp locations (Türkiye 25, Iraq 10, Jordan 6), 2016 vintage, geographic only, no metrics, no P-code join possible. **Excluded from analysis; dashboard-inset candidate only.**

**Source:** U.S. Dept. of State HIU. Via HDX.

## 2026-11-21 — Unpacked admin boundaries; established P-code reference table

**Output:** canonical reference — 14 features in `syr_admin1.geojson` with `adm1_pcode` (SY01–SY14), English/Arabic names, area km².

| P-code | Name | P-code | Name |
|---|---|---|---|
| SY01 | Damascus | SY08 | Al-Hasakeh |
| SY02 | Aleppo | SY09 | Deir-ez-Zor |
| SY03 | Rural Damascus | SY10 | Tartous |
| SY04 | Homs | SY11 | Ar-Raqqa |
| SY05 | Hama | SY12 | Dar'a |
| SY06 | Lattakia | SY13 | As-Sweida |
| SY07 | Idleb | SY14 | Quneitra |

**Key finding:** OCHA naming largely matches WB's; only `Damascus city`→`Damascus` and `Rif Dimashq`→`Rural Damascus` aliased (confirmed necessary during master-table build). IOM/HNX join by P-code.

**Decision:** P-code (SY01–SY14) is the canonical join key for all joins.

**Source:** UN OCHA / Fieldmaps, COD-AB. CC BY 4.0.

## 2026-11-21 — Extracted governorate damage & reconstruction tables from WB PDF

**Output:** `data_raw/01b_WB_governorate_damage_reconstruction.csv` — 14 rows × 9 columns (damage and reconstruction cost, US$ mn, by residential/non-residential/infrastructure/total). Supporting text extract: `01c_...txt`.

**Validation:** damage total 108,198M vs. stated 108,197M ✅; recon total 215,558M vs. stated 215,557M ✅.

**Notes:** WB naming quirks (`Damascus city`, `Rif Dimashq`) alias-mapped; values at US$-million precision; physical assets only (not service restoration).

**Source:** World Bank (2025). *The Syrian Conflict: Physical Damage and Reconstruction Assessment Report.* Tables 1–2, pp. 8–9.
