# Change Log — Process Phase (Phase 3)

All cleaning/transformation decisions documented as they happen. Reverse chronological.

---

## 2026-11-21 — Extracted governorate damage & reconstruction tables from WB PDF

**Action:** Parsed Tables 1 and 2 of the World Bank *Physical Damage and Reconstruction Assessment 2011–2024* into a tidy CSV.

**Output:** `data_raw/01b_WB_governorate_damage_reconstruction.csv`
- 14 rows (one per governorate) × 9 columns: `governorate`, damage (residential / non-residential / infrastructure / total, US$ mn) and reconstruction cost (same four, US$ mn).
- Supporting extract: `data_raw/01c_WB_damage_assessment_extracted_text.txt` (pdftotext -layout output of the full PDF).

**Validation performed:**
- Sum of the 14 damage totals = US$108,198M vs. report's stated total US$108,197M (Δ = rounding) ✅
- Sum of the 14 reconstruction totals = US$215,558M vs. report's stated US$215,557M (Δ = rounding) ✅
- Every damage row had a matching reconstruction row; no governorates dropped.

**Data quality notes:**
1. Governorate naming uses WB conventions (`Idleb`, `Dar'a`, `Ar-Raqqa`, `As-Sweida`, `Damascus city`), which will NOT match other datasets verbatim — IOM/HDX use `Idlib`, `Daraa`, `Ar-Raqqa`, `As-Suwayda`, `Rural Damascus`/`Rif Dimashq`. A mapping table is REQUIRED in Phase 3 before joins. Known equivalences so far:
   - `Damascus city` ↔ `Damascus`
   - `Rif Dimashq` ↔ `Rural Damascus`
   - `Idleb` ↔ `Idlib`
   - `Dar'a` ↔ `Daraa`
   - `As-Sweida` ↔ `As-Suwayda`/`As-Sweida`
   - `Deir-ez-Zor` ↔ `Deir-ez-Zor`/`Deir Ez Zor` (verify against actual datasets)
2. Damascus is split into city vs. Rural (Rif Dimashq) — 14 rows cover all of Syria, no aggregation needed.
3. Table values rounded to US$ million in the PDF; report notes full precision exists but was truncated in display. We work at million precision; fine for ranking purposes.
4. Reconstruction figures cover physical assets only — NOT service restoration or sectoral functioning costs (explicit report caveat; state it in the brief).

**Decision:** proceed at US$ million precision; defer decimal-precision retrieval.

**Source:** World Bank (2025). *The Syrian Conflict: Physical Damage and Reconstruction Assessment Report.* Tables 1–2, pp. 8–9. Washington, D.C.: World Bank Group.
