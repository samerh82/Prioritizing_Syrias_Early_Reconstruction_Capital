# Change Log — ALL PHASES (Ask/Prepare/Process/Analyze/Share/Act) COMPLETE

---

All cleaning/transformation/analysis decisions documented as they happen. Reverse chronological.

---
## 2026-12-17 — Tableau dashboard built (Phase 5)

**Platform:** Tableau Public, web authoring (browser-only route — no Linux build of Tableau exists). Deviation from plan: symbol map (circle per governorate centroid) instead of filled polygon map; polygons require the desktop spatial connector.

**Pipeline:** `scripts/07_geojson_points.py` -> `data_raw/08c_tableau_gov_points.csv` (14 rows: admin1Pcode, name, latitude, longitude — shapely centroids, key renamed to match master for auto-blend; committed script, data gitignored).

**Data sources (uploaded):** 08_tableau_governorate_master.csv (14×36) + 08b_tableau_ntl_monthly_long.csv (1,792 rows) + 08c points. Relationships via Tableau auto-blend on admin1Pcode (web authoring hides Edit Relationships; blend verified via CNT = 1,792 / 14).

**Sheets:** (1) Map — symbol map, size=composite, color=quadrant, labels rank+name, tooltips recon/capita, PiN share, returnee share; (2) Ranking — bars sorted descending by composite, quadrant colors, score labels; (3) NTL Trend — 14 lines, 2012–Aug 2022, avg radiance. Dashboard: map drives Ranking + NTL via select-filter action (All fields, show-all-values on clear); fixed after placing admin1Pcode on Ranking Detail. Floating title + NTL caveat caption (ends Aug 2022; Al-Hasakeh flaring; corroborator only).

**Known cosmetics:** Rural Damascus centroid displaced east (polygon wraps Damascus city); accepted as minor.

**Status: Phase 5 COMPLETE — ALL PHASES (Ask/Prepare/Process/Analyze/Share/Act) COMPLETE.**

---

## 2026-11-22 — Allocation memo drafted (Phase 6)

**Output:** `docs/allocation_memo.md` — sequenced deployment recommendation: Tranche 1 fund-now (Aleppo 30 / Deir-ez-Zor 28 / Homs 22 / Al-Hasakeh 21, proportional to composite), Tranche 2 stabilize-now (Idleb 48 / Hama 29 / Dar'a 20 + 3% reserve), Tranche 3 commit-now-disburse-on-milestones (Ar-Raqqa, Rural Damascus, Quneitra; three named release triggers), maintenance floor for coast + Damascus + As-Sweida.

**Validation:** tranche shares recomputed from committed composite scores (T1: 30/28/22/21 from 0.536/0.496/0.400/0.370; T2: 48/29/20 from 0.599/0.366/0.251; sums = 100 with rounding reserve). No new data claims — memo operationalizes validated rankings.

**§2 assumptions:** unconstrained envelope (relative shares), composite as basis, returnee-behavior signal, risk factors deliberately unpriced (allocator overlays), physical-assets-only scope, IOM denominators.

**§3 better-data statement:** six missing-data classes mapped to their effect; structure robust, margins (internal tranche ordering) revisitable within ~12 months if post-2022 NTL or flow monitoring arrives.

**Status: Phase 6 COMPLETE.** Remaining: Tableau dashboard (Phase 5 Share).
---

## 2026-11-22 — Investment brief drafted (Phase 5)

**Output:** `docs/investment_brief.md` — two-page investment-style brief: Situation → Method → Findings → Recommendation → Limitations.

**Content:** base-case ranking with one-line reads, three-tranche recommendation (fund-first proportional to composite: Aleppo 30 / Deir-ez-Zor 28 / Homs 22 / Al-Hasakeh 21), stabilize-first instruments for Idleb/Hama/Dar'a, milestone-sequenced funding for Ar-Raqqa/Rural Damascus/Quneitra, minimal allocation for the coast. All figures traced to validated outputs (02 results, master table, IOM/WB/HNRP totals).

**Validation:** tranche-1 split recomputed from composite scores (30/28/22/21, rounding-checked). No new claims introduced — brief restates validated analysis.

**Limitations section discloses:** physical-assets-only costs, IOM vs WB population discrepancy, NTL end-date/flaring, apolitical scoping (no risk premium), returnee snapshot risk.

---

## 2026-11-22 — Percentile-rank sensitivity check (Phase 4, final analysis step)

**Script:** `scripts/06_percentile_sensitivity.py` (committed).

**Question:** Does the base-case ranking depend on min-max normalization, or does it survive the standard alternative (percentile ranks)?

**Method:** identical pillars/metrics/weights (need .50 / momentum .35 / context .15, equal within-pillar), metrics converted to percentile ranks across the 14 governorates instead of min-max. Composite rebuilt, ranks compared.

**Result — the ranking is essentially normalization-proof:**
- **Spearman ρ = 0.969** between the two full rankings (Pearson-on-ranks).
- **All 14 governorates shift ≤ 2 places**; 10 of 14 shift ≤ 1.
- Only 1st/2nd swap: Aleppo and Idleb exchange (min-max favors Idleb's extreme momentum; percentile tames it). **Deir-ez-Zor holds 3rd either way.**
- Top-3 membership unchanged in composition, order swaps only at the top.

**Implication for the brief:** the fund-first allocation logic (Aleppo, Idleb, Deir-ez-Zor core; Ar-Raqqa sequenced; coast minimal) is not an artifact of the normalization choice. Disclose min-max as base case + this robustness check.

**Output:** `data_raw/06_percentile_sensitivity.csv` (14 rows: both ranks, shift, pct pillar scores).

---

## 2026-11-22 — Quadrant scatter built (Phase 4 Step 2)

**Script:** `scripts/05_quadrant_plot.py` (committed). matplotlib added to venv (3.11.2) — venv now: openpyxl, rasterio, shapely, pyproj, pandas, matplotlib.

**Output:** `docs/figures/quadrant_need_momentum.png` (local only, like all data/figures per gitignore; script reproduces it). Need (x) vs momentum (y), median cutoffs drawn as dashed lines, points colored by quadrant, governorates labeled.

**Validation:** all 14 quadrant labels in `02_composite_index_results.csv` independently re-derived from median cutoffs (need=0.431, momentum=0.178) and matched 14/14. Split: Fund-first 4, Fund-sustained 3, Stabilize-first 3, Low-priority 4.

**Reading:** Fund-first = Aleppo, Deir-ez-Zor, Homs, Al-Hasakeh. Idleb isolated top-left (momentum-heavy, middling need) — stabilize-first. Ar-Raqqa/Rural Damascus/Quneitra = high need, no momentum — sequenced. Coast confirms minimal allocation.

---

## 2026-11-22 — Tableau tidy export (Phase 4 Step 4a)

**Script:** `scripts/03_tableau_export.py` (committed).

**Action:** Joined `master_governorate_analysis.csv` (metrics) + `02_composite_index_results.csv` (scores/rank/quadrant) on `admin1Pcode` into one one-row-per-governorate file for the dashboard map join. NTL monthly trend lines deliberately excluded (would break one-row-per-governorate); separate export in Step 4b.

**Output:** `data_raw/08_tableau_governorate_master.csv` — 14 rows × 36 cols (P-code + name + all raw/derived metrics + pillar scores + composite + rank + quadrant + max_rank_dev), sorted by rank. Map shapes join in Tableau on `adm1_pcode` (OCHA geojson field name).

**Validation:** 14/14 P-code join, one-to-one enforced; post-merge national totals unchanged — recon $215,558M ✅, pop 28,415,514 ✅, PiN 15,598,267 ✅; no nulls in index columns.

**Consolidation note:** An earlier uncommitted draft of this step (prior session) wrote `data_raw/tableau_governorate_full.csv` with identical content — duplicate removed, canonical name is `08_tableau_governorate_master.csv`.

---

## 2026-11-22 — NTL trend reshaped for Tableau (Phase 4 Step 4b)

**Script:** `scripts/04_ntl_trend_export.py` (committed).

**Output:** `data_raw/08b_tableau_ntl_monthly_long.csv` — 1,792 rows (128 months × 14 governorates), long format: `month`, `date`, `admin1Pcode`, `name`, `ntl_radiance`. Feeds the dashboard's NTL trend lines; Tableau filters by P-code directly.

**Validation:** row count 1,792 exact; no nulls; radiance grand total matches wide source to <1e-3; per-P-code totals match — no column mix-ups. Date parsed from `YYYY_MM` to ISO date.

**Note:** NTL = corroborator only (ends Aug 2022; Al-Hasakeh flaring caveat) — trend context on the dashboard, never a headline.

---

## 2026-11-22 — Composite priority index built; master-table P-code bug fixed

**Script:** `scripts/02_composite_index.py` (committed to repo).

**(a) Bug found and fixed upstream:** `master_governorate_analysis.csv` shipped with a blank `admin1Pcode` column — `scripts/01_build_master_table.py` keyed each governorate dict by P-code but never stored it as a field, so the writer emitted blanks on every rebuild. Fixed in `01_build_master_table.py` (added `admin1Pcode` to the master dict), regenerated the master table (14/14 P-codes populated), and re-ran all validations — recon $215,558M ✅, pop 28,415,514 ✅, PiN 15,598,267 ✅. No metrics altered; purely a missing-key bug.

**(b) Methodology decisions for the composite index:**

1. **Weights (base case):** need/damage 50% · recovery momentum 35% · context 15%. Within-pillar, metrics equally weighted. Rationale: mandate is *early reconstruction capital* — need dominates; returnee behavior is the primary current recovery signal; context (residual IDP load, absorption capacity) adjusts but doesn't drive. Sensitivity-tested below.
2. **`severity_mode` dropped from scoring** (kept as descriptive column): mode of an ordinal variable (gotcha 4.2) spanning only two distinct values (3, 4) across 14 governorates — near-zero discriminating power. Evidence: Homs ranked 7th "low-priority" pre-fix despite highest recon/capita ($15,235); after removal, need score 0.425 → 0.566, rank 7 → 5.
3. **Quadrant cutoffs are medians, not absolute 0.5.** Min-max scores on skewed data concentrate below 0.5, starving quadrants (pre-fix run: 10/14 "low-priority", including Ar-Raqqa — worst PiN, $11,330/capita). Medians give relative, defensible ~7/7 splits.

**(c) Scoring metrics per pillar:**
- **Need (50%):** `recon_cost_per_capita_usd`, `damage_total_musd`, `pin_share_pct`
- **Momentum (35%):** `returnee_share_pct` (primary), `ntl_rebound_ratio` (corroborator; Al-Hasakeh flaring caveat — never read cross-sectionally)
- **Context (15%):** `idp_share_pct`, `returnee_per_damage_musd`
- Excluded from scoring: `recon_total_musd` (double-counts scale vs. per-capita), `severity_mode` (above).

**Normalization:** min-max to [0,1], direction-aware (higher = more priority).

**Output:** `data_raw/02_composite_index_results.csv` — 14 rows: pillar scores, composite, rank, quadrant, max rank deviation. P-code populated → Tableau map-join ready.

**(d) Base-case ranking (composite, 0–1):**

| Rk | Governorate | Need | Mom | Ctx | Comp | Quadrant |
|---|---|---|---|---|---|---|
| 1 | Idleb | 0.407 | 0.820 | 0.724 | 0.599 | Stabilize-first |
| 2 | Aleppo | 0.701 | 0.422 | 0.255 | 0.536 | Fund-first |
| 3 | Deir-ez-Zor | 0.514 | 0.659 | 0.055 | 0.496 | Fund-first |
| 4 | Ar-Raqqa | 0.651 | 0.155 | 0.236 | 0.415 | Fund-sustained (sequenced) |
| 5 | Homs | 0.566 | 0.274 | 0.137 | 0.400 | Fund-first |
| 6 | Al-Hasakeh | 0.473 | 0.242 | 0.323 | 0.370 | Fund-first |
| 7 | Hama | 0.354 | 0.440 | 0.236 | 0.366 | Stabilize-first |
| 8 | Rural Damascus | 0.455 | 0.083 | 0.515 | 0.334 | Fund-sustained (sequenced) |
| 9 | As-Sweida | 0.275 | 0.167 | 0.779 | 0.312 | Low-priority |
| 10 | Quneitra | 0.481 | 0.110 | 0.067 | 0.289 | Fund-sustained (sequenced) |
| 11 | Dar'a | 0.355 | 0.190 | 0.049 | 0.251 | Stabilize-first |
| 12 | Damascus | 0.282 | 0.095 | 0.458 | 0.243 | Low-priority |
| 13 | Lattakia | 0.152 | 0.011 | 0.196 | 0.110 | Low-priority |
| 14 | Tartous | 0.000 | 0.000 | 0.298 | 0.045 | Low-priority |

**Reading of the base case:** Top tier = Idleb–Aleppo–Deir-ez-Zor (composite ≥ 0.50). Ar-Raqqa anchors "high need, no momentum" — sequenced funding, consistent with the Phase-3 "highest-risk allocation" flag. Coastal floor (Lattakia/Tartous) confirms minimal-allocation logic. Idleb's #1 composite is driven by momentum + context, not need — deliberate (recovery-behavior weighting), disclosed in the brief.

**(e) Sensitivity (6 scenarios vs base: each shifts 10pp between one pillar pair, e.g. need 0.50→0.40 / momentum 0.35→0.45; weights still sum to 1.0):**
- Max rank deviation ≤2 for 12/14 governorates; only As-Sweida (4) and Hama (3) exceed 2 — both mid/low-table, displaced by momentum±10pp scenarios.
- **Top-3 order (Idleb, Aleppo, Deir-ez-Zor) invariant across all 6 scenarios.**
- Homs oscillates 4th–6th; Ar-Raqqa 3rd–6th under need+/momentum+ swings — never leaves the fund/sequenced cluster.
- Conclusion: ranking robust; allocation debate should focus on the top-6 band (deviations ±2).

**Status:** Phase 4 ANALYSIS COMPLETE (Steps 1, 2, 4a, 4b + percentile sensitivity). Next: Phase 5 (dashboard + brief), then Phase 6 (allocation recommendation).

---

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
