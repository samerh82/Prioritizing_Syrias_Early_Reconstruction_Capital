# Prioritizing Syria's Early Reconstruction Capital

**Google Data Analytics Certificate — Capstone (Track 2)**

## Guiding question

Given limited early-stage capital, which of Syria's 14 governorates should be prioritized for reconstruction investment, based on damage severity and economic-recovery signals?

## Stakeholder (hypothetical)

A MENA-focused development investment fund evaluating early reconstruction allocations.

## Method

Follows the six phases of the data analysis process:

| Phase | Focus |
|---|---|
| Ask | Define business task and success metrics |
| Prepare | Acquire public datasets (see `data-sources.md`) |
| Process | Standardize governorate names, join datasets, document cleaning |
| Analyze | Composite index: reconstruction cost per capita x recovery momentum (nighttime lights) |
| Share | Dashboard + 2-page investment-style brief |
| Act | Ranked, sequenced allocation recommendations with assumptions |

## Status

- [x] Phase 1 — Ask
- [x] Phase 2 — Prepare (datasets downloaded, see `docs/download_report.md`)
- [ ] Phase 3 — Process
- [ ] Phase 4 — Analyze
- [ ] Phase 5 — Share
- [ ] Phase 6 — Act

## Repository layout

```
├── data-sources.md      # dataset inventory + citations
├── docs/                # working notes, download report
├── scripts/             # cleaning and analysis scripts (added in Phase 3)
└── data/                # NOT tracked in git (see .gitignore)
```

## Note on privacy

This repository is private by design. The analysis is economic/allocation-focused; publication decisions are deferred to the author.
