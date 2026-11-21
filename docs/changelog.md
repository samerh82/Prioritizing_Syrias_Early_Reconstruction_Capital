# Change Log — Process Phase (Phase 3)

All cleaning/transformation decisions documented as they happen. Reverse chronological.

---

## 2026-11-21 — File 03 (Refugee Sites): assessed, classified context-only

**Action:** Inspected `03_DoS_Syria_RefugeeSites.csv` (41 rows).

**Findings:**
- 41 camp/site point locations: 25 Türkiye, 10 Iraq, 6 Jordan. Zero sites inside Syria.
- Columns are purely geographic (country, admin division, name, lat/long, ISO codes). No population counts, no dates beyond source vintage (January 2016).
- Cannot join to the P-code system — camps are in neighboring countries, not Syrian governorates.

**Decision: context-only, excluded from the core analytical dataset.**
- Rationale: (1) 2016 vintage — a decade stale; (2) no quantitative metrics to feed the composite index; (3) wrong unit of analysis for a governorate ranking.
- Possible dashboard use: regional inset map showing where refugees are hosted (visual argument for return-driven recovery). Not used in any computation.
- Upgrade path if needed: replace with current UNHCR country-level refugee population figures (monthly-updated, citable). Deferred until dashboard design.

## 2026-11-21 — Unpacked admin boundaries; established P-code reference table

**Action:** Unzipped `02_OCHA_Syria_AdminBoundaries.geojson.zip` to `data_raw/admin_bounds/`. Inspected `syr_admin1.geojson` (14 governorate polygons).

**Output:** no new data file — this establishes the canonical reference for all joins.
- 14 features, one per governorate.
- Properties per feature: `adm1_pcode` (SY01–SY14), `adm1_name` (English), `adm1_name1` (Arabic), `area_sqkm`, `center_lat`, `center_lon`, `valid_on`/`valid_to`.
- Bonus layers in the zip: admin0/2/3 boundaries, capitals, admin lines, neighborhoods, populated places — available if needed, not part of the core dataset.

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
- OCHA boundaries use `Rural Damascus`, `Damascus`, `Idleb`, `Dar'a`, `As-Sweida`, `Al-Hasakeh` — largely matching the WB PDF's naming. Only `Damascus city`→`Damascus` and `Rif Dimashq`→`Rural Damascus` need aliasing for the WB join.
- IOM DTM uses `admin1Pcode` + `admin1Name_en` (e.g. `Idlib`, `Daraa` variants) — the P-code column is the reliable join key.

**Decision:** P-code (`adm1_pcode`, SY01–SY14) is the canonical join key for all Phase 3 joins; every dataset will be mapped to it via a master alias table.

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
1. Governorate naming uses WB conventions (`Idleb`, `Dar'a`, `Ar-Raqqa`, `As-Sweida`, `Damascus city`), which will NOT match other datasets verbatim — IOM/HDX use `Idlib`, `Daraa`, `Ar-Raqqa`, `As-Suwayda`, `Rural Damascus`/`Rif Dimashq`. A mapping table is REQUIRED in Phase 3 before joins.
2. Damascus is split into city vs. Rural (Rif Dimashq) — 14 rows cover all of Syria, no aggregation needed.
3. Table values rounded to US$ million in the PDF; report notes full precision exists but was truncated in display. We work at million precision; fine for ranking purposes.
4. Reconstruction figures cover physical assets only — NOT service restoration or sectoral functioning costs (explicit report caveat; state it in the brief).

**Decision:** proceed at US$ million precision; defer decimal-precision retrieval.

**Source:** World Bank (2025). *The Syrian Conflict: Physical Damage and Reconstruction Assessment Report.* Tables 1–2, pp. 8–9. Washington, D.C.: World Bank Group.
