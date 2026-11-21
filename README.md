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
- Selected 7 public datasets across four dimensions — damage/cost, nighttime lights, population/displacement, macro context (see `data-sources.md` for the full inventory with citations and licenses).
- Downloaded and verified the anchor dataset: World Bank *Physical Damage and Reconstruction Assessment 2011–2024* (Oct 2025) — per-governorate damage and reconstruction cost estimates (~$216B headline).
- Downloaded official administrative boundaries (COD-AB) for governorate-level mapping.
- Upgraded population data to near-current: IOM DTM Syria Baseline Round 19 (Aug 2026) — governorate-level population and displacement.
- Downloaded 2026 Humanitarian Needs and Response Plan data (people-in-need, severity by governorate).
- Recorded every source URL, license, and verification status in `docs/download_report.md`.

**Pending:** nighttime-lights tabular data (2026-updated Black Marble) — identified, not yet downloaded.

## 3. Process

Standardizing and joining datasets; documenting every cleaning decision.

- [ ] Extract per-governorate damage/cost tables from the WB PDF annexes
- [ ] Standardize governorate names across all datasets (spelling/language variants)
- [ ] Join damage ↔ lights ↔ population ↔ needs by governorate
- [ ] Log every transformation in a changelog

## 4. Analyze

Building the composite index and testing its robustness.

- [ ] Compute reconstruction cost per capita
- [ ] Compute recovery-momentum score from nighttime-lights trend
- [ ] Damage-density vs. recovery-momentum quadrant analysis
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
├── data-sources.md      # dataset inventory + citations
├── docs/                # download report, working notes
├── scripts/             # cleaning and analysis scripts (added in Phase 3)
└── data/                # NOT tracked in git (see .gitignore)
```

## Note on privacy

This repository is private by design. Publication decisions are deferred to the author.
