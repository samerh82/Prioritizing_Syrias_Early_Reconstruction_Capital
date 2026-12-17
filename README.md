# Prioritizing Syria's Early Reconstruction Capital

**Google Data Analytics Certificate — Capstone (Track 2)**

**Guiding question:** Given limited early-stage capital, which of Syria's 14 governorates should be prioritized for reconstruction investment, based on damage severity and economic-recovery signals?

**Stakeholder (hypothetical):** A MENA-focused development investment fund evaluating early reconstruction allocations.

---

## 1. Ask

Defining the business task before touching any data.

**Completed:**
- Defined the business task: rank all 14 governorates by reconstruction priority for an early-stage capital allocator.
- Defined the deliverables: a governorate ranking with quantified rationale, an investment-style executive brief, and a public-facing dashboard.
- Defined success metrics: the ranking must be reproducible (documented data + code) and robust (stable under alternative weightings).
- Scoped the analysis to economic/allocation logic; kept the framing apolitical.

## 2. Prepare

Acquiring and verifying the public datasets the analysis depends on.

**Completed:**
- Selected 7 public datasets across four dimensions — damage/cost, nighttime lights, population/displacement, humanitarian need, macro context (see `data-sources.md` for the full inventory with citations and licenses).
- Downloaded and verified the anchor dataset: World Bank *Physical Damage and Reconstruction Assessment 2011–2024* (Oct 2025) — per-governorate damage and reconstruction cost estimates (~$216B headline).
- Downloaded official administrative boundaries (COD-AB) for governorate-level mapping and joins.
- Upgraded population data to near-current: IOM DTM Syria Baseline Round 19 (Aug 2026) — governorate-level population and displacement.
- Downloaded 2026 Humanitarian Needs and Response Plan data (people-in-need, severity by governorate).
- Downloaded NASA Black Marble monthly nighttime-light rasters, 2012–2022 (491 MB, 128 months).
- Recorded every source URL, license, and verification status in `docs/download_report.md`.

## 3. Process

Standardizing, aggregating, and validating datasets; documenting every decision in `docs/changelog.md`.

**Completed:**
- Established P-code (SY01–SY14) as the canonical join key across all datasets.
- Extracted WB Tables 1–2 (per-governorate damage and reconstruction cost, US$ mn) → `01b` CSV; totals validated to ±$1M against the report.
- Aggregated IOM DTM (8,393 locations → 14 governorates): residents, IDPs, returnees since Dec 2024 → `04b` CSV.
- Aggregated HNRP 2026 (270 admin3 rows → 14 governorates): inter-sector PiN, targets, per-sector PiN, modal severity → `05b` CSV; cross-checked PiN % of population (range 25–97%, national 54.9%).
- Processed 128 monthly NTL rasters into per-governorate monthly sums → `06c` CSV (zonal-statistics replication of the WB Data Lab methodology).
- Pulled WB macro indicators via API (GDP, GDP/capita, population, inflation, 1960–2025) → `07` CSV.
- **Built the master analysis table** (`scripts/01_build_master_table.py` → `data_raw/master_governorate_analysis.csv`): joined all four core datasets 14/14, computed derived metrics (recon cost per capita, damage density, returnee share, IDP share, PiN share, NTL collapse/rebound), end-to-end totals validated (recon $215,558M ✅, pop 28,415,514 ✅, PiN 15,598,267 ✅).
- Assessed and classified supplementary datasets (refugee sites 2016, border-crossing NTL) as context-only.
- Every transformation decision logged in `docs/changelog.md`.

**Key methodological decision:**
- The recovery-momentum signal is **IDP returnee share since Dec 2024** (behavior-based, current), with nighttime lights (historical collapse depth + trend) as the corroborating variable — NTL ends Aug 2022 and contains gas-flaring artifacts, so it is used for trends, not cross-sectional levels.
- IOM field-count population (28.4M, Aug 2026) is the operational denominator; WB API population (25.6M, 2025) is time-series context only — different methodologies, discrepancy flagged.

## 4. Analyze

Building the composite index and testing its robustness.

- [x] Master 14-governorate analysis table built and validated (damage/cost, population, returnees, PiN, NTL trend)
- [x] Reconstruction cost per capita computed (leader: Homs $15,235; laggard: Tartous $221)
- [x] Composite priority index built (`scripts/02_composite_index.py`): need 50% (recon/capita, damage, PiN) · momentum 35% (returnee share, NTL rebound) · context 15% (IDP share, returnee efficiency). Base-case top-3: Idleb, Aleppo, Deir-ez-Zor.
- [x] Recovery-momentum composite score (returnee share primary; NTL trend corroborating)
- [x] Need-vs-momentum quadrant analysis (`scripts/05_quadrant_plot.py`, median cutoffs): Fund-first = Aleppo, Deir-ez-Zor, Homs, Al-Hasakeh; Ar-Raqqa sequenced; Idleb stabilize-first; coast low-priority.
- [x] Sensitivity check — weights: 6 pairwise 10pp pillar-transfer scenarios, top-3 order invariant, 12/14 within ±2 rank (`02_composite_index_results.csv`).
- [x] Sensitivity check — normalization: percentile-rank rebuild, Spearman ρ = 0.969 vs base case, all 14 within ±2 places (`scripts/06_percentile_sensitivity.py`). Ranking is not an artifact of min-max.
- [x] Tableau data prep: governorate master table 14×36 (`scripts/03_tableau_export.py` → `08_tableau_governorate_master.csv`) + NTL monthly long format (`scripts/04_ntl_trend_export.py` → `08b_tableau_ntl_monthly_long.csv`).

## 5. Share

Communicating the findings.

- [x] Dashboard: governorate map + ranking bars + trend lines
- [x] Two-page investment-style brief: Situation → Method → Findings → Recommendation → Limitations (`docs/investment_brief.md`)

**Live dashboard:** [Interactive Tableau Public viz]
(https://public.tableau.com/views/Syria_17953492585280/Dashboard)

## 6. Act

Turning the analysis into a decision.

- [x] Sequenced allocation recommendation with explicit assumptions
- [x] Statement of what better data would change the recommendation

---

## Repository layout

```
├── README.md            # this file — project plan + progress
├── data-sources.md      # dataset inventory, statuses, derived outputs, citations
├── docs/
│   ├── changelog.md     # every Phase-3/4 processing & analysis decision, validated
│   ├── download_report.md  # Phase-2 acquisition + verification report
│   └── figures/         # generated locally (per .gitignore); scripts reproduce them
├── scripts/
│   ├── 01_build_master_table.py     # Phase-3 master join (runs end-to-end, self-validating)
│   ├── 02_composite_index.py        # Phase-4 composite index + weight sensitivity + quadrants
│   ├── 03_tableau_export.py         # Phase-4 Tableau tidy export (14×36)
│   ├── 04_ntl_trend_export.py       # Phase-4 NTL monthly long format (1,792 rows)
│   ├── 05_quadrant_plot.py          # Phase-4 quadrant scatter (PNG to docs/figures/)
│   └── 06_percentile_sensitivity.py # Phase-4 normalization sensitivity check
└── data_raw/            # NOT tracked in git (see .gitignore); reproducible per changelog
```

## Note on privacy

This repository is private by design. Publication decisions are deferred to the author.
