# v19.0.0 — Ophthalmology, vaccines, antivirals, neuropsychiatry, and cardiovascular/renal expansion

**Release date:** 2026-12-10  
**Tag:** `v19.0.0`  
**Base:** v18.0.0 (`01f80c4`)  
**Dataset:** `disease_target_drug_v19.db`

## Summary

v19 adds **20 PubMed-verified disease–target–intervention triples** in disease areas not covered by v18: four retinal therapies, four prophylactic vaccines, four antivirals, four neuropsychiatric drugs, and four cardiovascular/renal/autoimmune therapies.

This is an **additive migration**. v19 keeps all 163 v18 triples and all 34 benchmark anchors, and adds 20 papers, 20 triples, and 20 `paper_triples` links. No corpus rebuild and no seen-index rebuild were performed.

| Metric | v18 | v19 | Change |
|---|---:|---:|---:|
| Papers | 50,556 | **50,576** | +20 |
| Curated triples | 163 | **183** | +20 |
| Benchmark anchors | 34 | **34** | 0 |
| Auto candidates | 1,338 | **1,338** | 0 |
| Queries | 78 | **78** | 0 |
| Methods | 5 | **5** | 0 |
| `paper_triples` | 166 | **186** | +20 |

`PRAGMA integrity_check` returns `ok`; `PRAGMA foreign_key_check` returns no rows. There are 183 distinct `triple_id` values, and all 20 v19 rows have a linked paper and exactly one distinct PMID.

## The 20 new rows

| # | Disease | Target | Intervention | Type / modality | Grade | PMID |
|---|---|---|---|---|---|---|
| 184 | Neovascular age-related macular degeneration | VEGF-A | aflibercept | pharmacologic / fusion_protein | A | 23084240 |
| 185 | Neovascular age-related macular degeneration | VEGF-A + Ang-2 | faricimab | pharmacologic / bispecific_antibody | A | 35085502 |
| 186 | Geographic atrophy secondary to AMD | C5 | avacincaptad pegol | pharmacologic / aptamer | A- | 32882310 |
| 187 | Diabetic macular edema | VEGF-A | ranibizumab | pharmacologic / antibody_fragment | A | 22330964 |
| 188 | RSV lower respiratory tract disease, adults ≥60 | RSV prefusion F protein | RSVPreF3 OA | vaccine / subunit_vaccine | A | 36791160 |
| 189 | HPV-related cervical/vulvar/vaginal disease | HPV L1 capsid protein, 9 types | 9-valent HPV vaccine | vaccine / VLP_vaccine | A | 25693011 |
| 190 | Pneumococcal disease | Capsular polysaccharide, 20 serotypes | PCV20 | vaccine / conjugate_vaccine | B+ | 34940806 |
| 191 | Symptomatic dengue | Dengue virus serotypes 1-4 | TAK-003 | vaccine / live_attenuated_vaccine | A | 31693803 |
| 192 | COVID-19, high-risk nonhospitalized adults | SARS-CoV-2 Mpro | nirmatrelvir | pharmacologic / small_molecule | A | 35172054 |
| 193 | Hospitalized COVID-19 with LRTI | SARS-CoV-2 RdRp | remdesivir | pharmacologic / small_molecule | A- | 32445440 |
| 194 | Multidrug-resistant HIV-1 | HIV-1 gp120 | fostemsavir | pharmacologic / small_molecule | A- | 32212519 |
| 195 | Multidrug-resistant HIV-1 | HIV-1 capsid p24 | lenacapavir | pharmacologic / small_molecule | A- | 35544387 |
| 196 | Episodic migraine prevention | CGRP receptor | erenumab | pharmacologic / antibody | A | 29171821 |
| 197 | Acute migraine | CGRP receptor | rimegepant | pharmacologic / small_molecule | A | 31311674 |
| 198 | Treatment-resistant depression | NMDA receptor | esketamine | pharmacologic / small_molecule | A- | 31109201 |
| 199 | Tardive dyskinesia | VMAT2 | valbenazine | pharmacologic / small_molecule | A- | 28320223 |
| 200 | Heart failure with reduced ejection fraction | Soluble guanylate cyclase | vericiguat | pharmacologic / small_molecule | A | 32222134 |
| 201 | Heart failure with reduced ejection fraction | Cardiac myosin | omecamtiv mecarbil | pharmacologic / small_molecule | A- | 33185990 |
| 202 | IgA nephropathy | ETA + AT1 receptors | sparsentan | pharmacologic / small_molecule | A- | 37931634 |
| 203 | Systemic lupus erythematosus | IFNAR1 | anifrolumab | pharmacologic / antibody | A- | 31851795 |

## Grade split

| Grade | v19 rows |
|---|---:|
| A | 10 |
| A- | 9 |
| B+ | 1 |

The additions do **not** create a second A+. The only A+ remains **IPF → TNIK → rentosertib (ISM001-055)**, PMID 40461817.

Grade decisions that matter:

- **A** — aflibercept (VIEW 1/2), faricimab (TENAYA/LUCERNE), ranibizumab (RISE/RIDE), RSVPreF3 OA (AReSVi-006), 9vHPV, TAK-003 (TIDES), nirmatrelvir (EPIC-HR), erenumab (STRIVE), rimegepant, and vericiguat (VICTORIA) are randomized phase 3 trials with a clinical endpoint and a positive primary result.
- **A-** — avacincaptad (GATHER1, phase 2/3, GA growth rate), remdesivir (ACTT-1, time to recovery; mortality NS), fostemsavir (BRIGHTE, 8-day randomized phase), lenacapavir (CAPELLA, n=72, day-15 viral load), esketamine (TRANSFORM-2, n=227, MADRS), valbenazine (KINECT 3, n=225, AIMS), omecamtiv (GALACTIC-HF, primary composite positive but CV death neutral), sparsentan (PROTECT, proteinuria primary; kidney composite NS), and anifrolumab (TULIP-2, BICLA composite).
- **B+** — PCV20: the pivotal trial used immunogenicity and safety, not clinical pneumococcal disease, and serotype 8 missed noninferiority.

## Two selection decisions

- **Avacopan was removed.** The ADVOCATE primary paper (PMID 33596356) was retracted by *NEJM* on 2026-06-29 (retraction notice PMID 42377355). It cannot be used.
- **Combination products were removed.** `cabotegravir + rilpivirine` and `sacubitril/valsartan` are fixed-dose combinations with two active targets. Per the project rule that combinations must be split into components, they were replaced with the single agents **fostemsavir** and **omecamtiv mecarbil**. v19 contains no combination product entered as one intervention.

## Schema and compatibility

- Schema is unchanged from v18. `intervention` remains the canonical third element; `drug` remains a legacy compatibility column and is `NULL` for all 20 v19 rows.
- No new `intervention_type`; 16 rows are `pharmacologic` and 4 are `vaccine`.
- New `intervention_modality`: `fusion_protein` (aflibercept), `aptamer` (avacincaptad pegol), `conjugate_vaccine` (PCV20), `live_attenuated_vaccine` (TAK-003). Reused: `bispecific_antibody`, `antibody_fragment`, `subunit_vaccine`, `VLP_vaccine`, `antibody`, `small_molecule`.
- New `target_entity_type`: `carbohydrate` (PCV20 capsular polysaccharide), `organism` (dengue virus). The other 18 rows use `protein`.
- All 20 rows have `curation_status='curated_v19'`, `computational_role='none'`, and `validation_boundary='randomized'`.
- `target_cardinality='multi'` for faricimab (VEGF-A/Ang-2), 9vHPV (9 L1 types), PCV20 (20 serotypes), TAK-003 (4 dengue serotypes), and esketamine (NMDA receptor subunits). Sparsentan uses `2` (ETA and AT1).

## Files

Release assets:

- `disease_target_drug_v19.db` — SQLite database
- `disease_target_drug_v19.db.gz` — gzipped SQLite for GitHub
- `papers_v19.csv` — 50,576 papers (raw CSV)
- `papers_v19.csv.gz` — 50,576 papers, gzipped
- `triples_v19.csv` — 183 curated triples
- `benchmark_anchors_v19.csv` — 34 anchors
- `candidates_v19.csv` — 1,338 auto candidates
- `candidate_triples_v19.csv` — 1,338 candidate-triple rows
- `queries_v19.csv` — 78 query rows
- `methods_v19.csv` — 5 method papers
- `corpus_v19_additions.jsonl` — 20 new papers as JSONL
- `corpus_stats_v19.json` — counts and distributions
- `SHA256SUMS_v19.txt` — SHA-256 manifest

Repository files:

- `README.md` — v19 README
- `README_HF.md` — v19 Hugging Face dataset card
- `CITATION.cff` — v19 citation metadata
- `RELEASE_NOTES_v19.md` — this file
- `README_v19_section.md` — standalone v19 README section

## Verification

All 20 PMIDs were checked against PubMed and Europe PMC metadata; the returned titles, journals, and abstracts match the curated rows.

```bash
sqlite3 disease_target_drug_v19.db "PRAGMA integrity_check;"
# ok

sqlite3 disease_target_drug_v19.db "PRAGMA foreign_key_check;"
# no rows

sqlite3 disease_target_drug_v19.db "
SELECT count(*) FROM papers;              -- 50576
SELECT count(*) FROM triples;             -- 183
SELECT count(*) FROM benchmark_anchors;   -- 34
SELECT count(*) FROM candidate_triples;   -- 1338
SELECT count(*) FROM queries;             -- 78
SELECT count(*) FROM methods;             -- 5
SELECT count(*) FROM paper_triples;       -- 186
"
```

## Upgrade from v18

v19 is a strict superset of v18. Existing v18 triple IDs and anchor IDs are preserved. Code that reads the v18 schema continues to work; new code should read `intervention` and `intervention_type` rather than `drug`.

## Citation

```bibtex
@dataset{scalingx_dtd_v19_2026,
  author    = {scalingX},
  title     = {Disease–Target–Intervention Literature Corpus v19},
  year      = {2026},
  publisher = {GitHub and Hugging Face},
  url       = {https://github.com/scalingx666-ai/disease-target-drug-db},
  note      = {50,576 papers; 183 paper-backed triples (63 drug + 120 intervention); 34 benchmark anchors; 1,338 auto candidates}
}
```
