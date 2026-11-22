# Investment Brief — Prioritizing Syria's Early Reconstruction Capital

**Prepared for:** A MENA-focused development investment fund (hypothetical stakeholder)
**Prepared by:** Sam [surname withheld] — Google Data Analytics Capstone, Track 2
**Date:** November 2026 · **Basis:** composite priority index v1.0 (see `docs/changelog.md` for full audit trail)

---

## 1. Situation

Syria's reconstruction bill is estimated at **US$215.6 billion** (World Bank, Oct 2025) — roughly **9.1× the country's last measured GDP** (~$23.7B, 2022). Damage is heavily concentrated: four governorates (Aleppo, Rural Damascus, Idleb, Homs) account for the majority of the total, and per-capita reconstruction needs range from **$15,235 (Homs)** down to **$221 (Tartous)**.

At the same time, a recovery is measurably underway: since December 2024, **2.22M internally displaced people have returned** (IOM DTM Round 19, Aug 2026), with returnee shares ranging from **22.3% of population (Idleb)** to under 1% (Al-Hasakeh, Tartous). Humanitarian need remains massive — **15.6M people in need (54.9% of the counted population)**, peaking at **96.8% in Ar-Raqqa**.

Early capital is limited. The question is not whether Syria needs everything rebuilt — it does — but **where the first dollars compound fastest**, and where they would sit idle or founder.

## 2. Method

A composite priority index scored all 14 governorates on three pillars (metrics min-max normalized, equal weight within pillars):

| Pillar | Weight | Metrics |
|---|---|---|
| Need & damage | 50% | reconstruction cost per capita, total damage, PiN share |
| Recovery momentum | 35% | IDP returnee share since Dec 2024 (primary), NTL rebound ratio (corroborating) |
| Context | 15% | residual IDP share, returnees per $M damage |

Deliberate design choices: returnee flow is the primary recovery signal because it is **behavior-based and current**; nighttime lights (ending Aug 2022, gas-flaring contaminated in Al-Hasakeh) corroborate trends but never drive scores. Severity scores were dropped (near-zero discriminating power); total reconstruction cost was excluded from scoring to avoid double-counting scale against the per-capita measure.

**Robustness:** the ranking survived every stress test applied — six 10-point weight-transfer scenarios across pillar pairs (top-3 order invariant; 12/14 governorates within ±2 ranks) and a full re-normalization by percentile ranks (Spearman ρ = 0.969; all 14 within ±2 places). The ranking is not an artifact of modeling choices.

## 3. Findings

**Base-case ranking (composite, 0–1):**

| Rank | Governorate | Composite | Quadrant | One-line read |
|---|---|---|---|---|
| 1 | Idleb | 0.599 | Stabilize-first | Highest momentum (22.3% returnees), mid-tier need — support the recovery already happening |
| 2 | Aleppo | 0.536 | Fund-first | Largest absolute need + genuine momentum — flagship allocation |
| 3 | Deir-ez-Zor | 0.496 | Fund-first | Strong rebound (NTL 5.84×) + high PiN — fund early |
| 4 | Ar-Raqqa | 0.415 | Fund-sustained | Worst PiN (96.8%), minimal returnee flow — sequenced, milestone-gated |
| 5 | Homs | 0.400 | Fund-first | Highest per-capita cost with real momentum — big-ticket, high-yield |
| 6 | Al-Hasakeh | 0.370 | Fund-first | Moderate across the board; NTL caveat applies |
| 7–12 | Hama, Rural Damascus, As-Sweida, Quneitra, Dar'a, Damascus | 0.243–0.366 | Mixed | Mid-tier; Rural Damascus carries the largest residual IDP load (2.24M) |
| 13–14 | Lattakia, Tartous | 0.045–0.110 | Low-priority | Minimal damage and need |

**The central tension:** pure-need logic funds Ar-Raqqa; momentum logic funds Idleb. The index resolves it by weighting behavior — capital follows demonstrated recovery where need is also high (Aleppo, Deir-ez-Zor, Homs), sustains momentum where need is moderate (Idleb, Hama), and sequences disbursement where need is extreme but recovery has not started (Ar-Raqqa, Rural Damascus, Quneitra).

## 4. Recommendation

Allocate early reconstruction capital in **three tranches**:

1. **Fund-first (Aleppo, Deir-ez-Zor, Homs, Al-Hasakeh):** invest now. Illustrative split proportional to composite scores: **Aleppo ~30%, Deir-ez-Zor ~28%, Homs ~22%, Al-Hasakeh ~21%**. These governorates combine high need with demonstrated absorption capacity.
2. **Stabilize-first (Idleb, Hama, Dar'a):** deploy quickly but differently — working-capital and stabilization instruments that reinforce the strongest returnee flows before they stall. Idleb is the priority: its momentum is the fastest in the country but fragile.
3. **Sequenced (Ar-Raqqa, Rural Damascus, Quneitra):** commit against milestones (returnee acceleration, access guarantees), releasing capital in tranches. Ar-Raqqa's combination of extreme need and near-zero momentum makes it the highest-risk allocation in the portfolio.

**Minimal allocation:** Tartous, Lattakia, Damascus, As-Sweida — maintenance-level funding only. Every dollar here is a dollar not compounding elsewhere.

*(A formal sequenced allocation memo with explicit assumptions is the Phase-6 deliverable.)*

## 5. Limitations

- **Monetary needs are physical-asset costs only** (World Bank assessment); service restoration, institutional capacity, and financing costs are out of scope.
- **Population baselines differ:** IOM field count (28.4M, Aug 2026) vs World Bank projection (25.6M, 2025). The index uses IOM as the operational denominator; the discrepancy is disclosed, not resolved.
- **NTL ends Aug 2022** — it evidences collapse depth and rebound, not the post-2024 recovery; Al-Hasakeh's readings are inflated by gas flaring.
- **Security, legal, sanctions, and political-risk factors are deliberately excluded** from scoring (apolitical scoping decision). The index ranks economic logic; a real allocator would overlay it with risk pricing.
- **Returnee data is a point-in-time snapshot** (Round 19); flows could reverse. Sensitivity analysis covers model choices, not future shocks.

*Full methodology, validation totals, and the audit trail: `docs/changelog.md`. Reproduction: `scripts/01–06`, data inventory in `data-sources.md`.*
