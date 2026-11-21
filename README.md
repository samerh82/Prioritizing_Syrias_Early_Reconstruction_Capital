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
- Assessed and classified supplementary datasets (refugee sites 2016, border-crossing NTL) as context-only.
- Every transformation decision logged in `docs/changelog.md`.

**Key methodological decision:**
- The recovery-momentum signal is **IDP returnee share since Dec 2024** (behavior-based, current), with nighttime lights (historical collapse depth + trend) as the corroborating variable — NTL ends Aug 2022 and contains gas-flaring artifacts, so it is used for trends, not cross-sectional levels.

**Pending:** master analysis table (join of 01b + 04b + 05b + 06c), macro-indicator API pull (dataset 7).

## 4. Analyze

Building the composite index and testing its robustness.

- [ ] Build master 14-governorate analysis table (damage/cost, population, returnees, PiN, NTL trend)
- [ ] Compute reconstruction cost per capita
- [ ] Compute recovery-momentum score (returnee share primary; NTL trend corroborating)
- [ ] Need-vs-momentum quadrant analysis
- [ ] Sensitivity check: re-rank under alternative weights

## 5. Share

Communicating the findings.

- [ ] Dashboard: governorate map + ranking bars + trend lines
- [ ] Two-page investment-style brief: Situation → Method → Findings → Recommendation → Limitations

## 6. Act

Turning the analysis into a decision.

- [ ] Sequenced allocation recommendation with explicit assumptions
- [ ] Statement of what better data would change the recommendation

---

## Repository layout

```
├── README.md            # this file — project plan + progress
├── data-sources.md      # dataset inventory, statuses, derived outputs, citations
├── docs/
│   ├── changelog.md     # every Phase-3 processing decision, validated
│   └── download_report.md  # Phase-2 acquisition + verification report
├── scripts/             # cleaning and analysis scripts (added in Phase 4)
└── data_raw/            # NOT tracked in git (see .gitignore); reproducible per changelog
```

## Note on privacy

This repository is private by design. Publication decisions are deferred to the author.
