# v17.0.0 — Advanced molecular therapeutics expansion

**Release date:** 2026-12-10  
**Tag:** `v17.0.0`  
**Base:** v16.0.0 (`f575a9f`)  
**Dataset:** `disease_target_drug_v17.db`

## Summary

v17 adds **20 PubMed-verified disease–target–intervention triples** for advanced molecular therapeutics that were missing or thin in v16: anti-amyloid antibodies, T-cell-redirecting bispecifics, antibody–drug conjugates, an oncolytic virus, therapeutic cancer vaccines, enzyme replacement, and ASO/siRNA therapeutics.

This is an **additive migration**. v17 keeps all 123 v16 triples and all 34 benchmark anchors, and adds 20 papers, 20 triples, and 20 `paper_triples` links. No corpus rebuild and no seen-index rebuild were performed.

| Metric | v16 | v17 | Change |
|---|---:|---:|---:|
| Papers | 50,516 | **50,536** | +20 |
| Curated triples | 123 | **143** | +20 |
| Benchmark anchors | 34 | **34** | 0 |
| Auto candidates | 1,338 | **1,338** | 0 |
| Queries | 78 | **78** | 0 |
| Methods | 5 | **5** | 0 |
| `paper_triples` | 126 | **146** | +20 |

`PRAGMA integrity_check` returns `ok`; `PRAGMA foreign_key_check` returns no rows. There are 143 distinct `triple_id` values, and all 20 v17 rows have a linked paper and exactly one distinct PMID.

## The 20 new rows

| # | Disease | Target | Intervention | Type / modality | Grade | PMID |
|---|---|---|---|---|---|---|
| 124 | Early Alzheimer's disease | Amyloid beta protofibrils | lecanemab | pharmacologic / antibody | A- | 36449413 |
| 125 | Early symptomatic Alzheimer's disease | Amyloid beta plaques | donanemab | pharmacologic / antibody | A- | 37459141 |
| 126 | Relapsed/refractory multiple myeloma | BCMA | teclistamab | pharmacologic / bispecific_T_cell_engager | A- | 35661166 |
| 127 | Relapsed/refractory multiple myeloma | GPRC5D | talquetamab | pharmacologic / bispecific_T_cell_engager | A- | 36507686 |
| 128 | Relapsed/refractory DLBCL | CD20 | glofitamab | pharmacologic / bispecific_T_cell_engager | A- | 36507690 |
| 129 | Previously treated SCLC | DLL3 | tarlatamab | pharmacologic / bispecific_T_cell_engager | A- | 37861218 |
| 130 | HER2-positive early breast cancer with residual disease | HER2 | trastuzumab emtansine (T-DM1) | pharmacologic / antibody_drug_conjugate | A | 30516102 |
| 131 | Stage III/IV classic Hodgkin lymphoma | CD30 | brentuximab vedotin | pharmacologic / antibody_drug_conjugate | A | 29224502 |
| 132 | FR-alpha-positive platinum-resistant ovarian cancer | Folate receptor alpha | mirvetuximab soravtansine | pharmacologic / antibody_drug_conjugate | A | 38055253 |
| 133 | Unresectable stage IIIB–IV melanoma | Tumor cells / HSV-1 oncolysis | talimogene laherparepvec (T-VEC) | oncolytic_virus / oncolytic_virus | A- | 26014293 |
| 134 | Resected high-risk melanoma | Personalized neoantigens | mRNA-4157 (V940) + pembrolizumab | vaccine / neoantigen_mRNA_vaccine | B+ | 38246194 |
| 135 | Newly diagnosed glioblastoma | Autologous tumor lysate antigens | DCVax-L | vaccine / dendritic_cell_vaccine | B | 36394838 |
| 136 | Advanced Fabry disease | GLA | agalsidase beta | pharmacologic / enzyme_replacement | B+ | 17179052 |
| 137 | Mucopolysaccharidosis I | IDUA | laronidase | pharmacologic / enzyme_replacement | A- | 15126990 |
| 138 | Mucopolysaccharidosis VI | ARSB | galsulfase | pharmacologic / enzyme_replacement | B+ | 34533215 |
| 139 | Lysosomal acid lipase deficiency | LIPA | sebelipase alfa | pharmacologic / enzyme_replacement | A- | 26352813 |
| 140 | Perinatal/infantile hypophosphatasia | TNSALP / ALPL | asfotase alfa | pharmacologic / enzyme_replacement | B+ | 26529632 |
| 141 | hATTR with polyneuropathy | TTR mRNA | eplontersen | rna_therapeutic / ASO | B+ | 37768671 |
| 142 | Familial chylomicronemia syndrome | APOC3 mRNA | olezarsen | rna_therapeutic / ASO | A- | 38587247 |
| 143 | Hypertension | AGT mRNA | zilebesiran | rna_therapeutic / siRNA | B+ | 37467498 |

## Grade split

| Grade | v17 rows |
|---|---:|
| A | 3 |
| A- | 10 |
| B+ | 6 |
| B | 1 |

The additions do **not** create a second A+. The only A+ remains **IPF → TNIK → rentosertib (ISM001-055)**, PMID 40461817.

Grade decisions that matter:

- **A** — KATHERINE (T-DM1), ECHELON-1 (brentuximab vedotin), and MIRASOL (mirvetuximab) are randomized phase 3 trials with hard or practice-changing endpoints.
- **A-** — lecanemab, donanemab, T-VEC, laronidase, sebelipase alfa, and olezarsen are randomized trials with surrogate, modest, or narrowly positive effects; teclistamab, talquetamab, glofitamab, and tarlatamab are single-arm registrational studies.
- **B+** — agalsidase beta missed its primary composite endpoint in the ITT analysis (`P=0.06`); galsulfase rests on a Cochrane review of one small RCT with very low certainty; mRNA-4157 missed the bilateral 0.05 primary RFS comparison (`P=0.053`); asfotase alfa and eplontersen are open-label/externally controlled; zilebesiran is an early-phase proof-of-concept.
- **B** — DCVax-L is a prospective externally controlled cohort, not a randomized comparison.

## Schema and compatibility

- Schema is unchanged from v16. `intervention` remains the canonical third element; `drug` remains a legacy compatibility column and is `NULL` for all 20 v17 rows.
- New `intervention_type`: `oncolytic_virus`.
- New `intervention_modality` values: `oncolytic_virus`, `neoantigen_mRNA_vaccine`, `dendritic_cell_vaccine`.
- No new `target_entity_type`.
- All 20 v17 rows have `curation_status='curated_v17'` and `computational_role='none'`.
- `target_entity_type` values used: `protein` for antibodies, bispecifics, ADCs, enzyme replacement, and cancer vaccines; `rna` for ASO/siRNA; `tissue` for T-VEC.
- `target_cardinality='multi'` for T-VEC (tumor cells / HSV-1 oncolysis) and mRNA-4157 (personalized neoantigen set).

## Files

Release assets:

- `disease_target_drug_v17.db` — SQLite database
- `disease_target_drug_v17.db.gz` — gzipped SQLite for GitHub
- `papers_v17.csv.gz` — 50,536 papers
- `triples_v17.csv` — 143 curated triples
- `benchmark_anchors_v17.csv` — 34 anchors
- `candidates_v17.csv` — 1,338 auto candidates
- `queries_v17.csv` — 78 query rows
- `methods_v17.csv` — 5 method papers
- `corpus_v17_additions.jsonl` — 20 new papers as JSONL
- `corpus_stats_v17.json` — counts and distributions
- `SHA256SUMS_v17.txt` — SHA-256 manifest

Repository files:

- `README.md` — v17 README
- `README_HF.md` — v17 Hugging Face dataset card
- `CITATION.cff` — v17 citation metadata
- `RELEASE_NOTES_v17.md` — this file
- `README_v17_section.md` — standalone v17 README section

## Verification

All 20 PMIDs were re-fetched from NCBI PubMed with `pubmed_fetch_articles`; the returned titles, journals, and abstracts match the curated rows.

```bash
sqlite3 disease_target_drug_v17.db "PRAGMA integrity_check;"
# ok

sqlite3 disease_target_drug_v17.db "PRAGMA foreign_key_check;"
# no rows

sqlite3 disease_target_drug_v17.db "
SELECT count(*) FROM papers;              -- 50536
SELECT count(*) FROM triples;             -- 143
SELECT count(*) FROM benchmark_anchors;   -- 34
SELECT count(*) FROM candidate_triples;   -- 1338
SELECT count(*) FROM queries;             -- 78
SELECT count(*) FROM methods;             -- 5
SELECT count(*) FROM paper_triples;       -- 146
"
```

## Upgrade from v16

v17 is a strict superset of v16. Existing v16 triple IDs and anchor IDs are preserved. Code that reads the v16 schema continues to work; new code should read `intervention` and `intervention_type` rather than `drug`.

## Citation

```bibtex
@dataset{scalingx_dtd_v17_2026,
  author    = {scalingX},
  title     = {Disease–Target–Intervention Literature Corpus v17},
  year      = {2026},
  publisher = {GitHub and Hugging Face},
  url       = {https://github.com/scalingx666-ai/disease-target-drug-db},
  note      = {50,536 papers; 143 paper-backed triples (63 drug + 80 intervention); 34 benchmark anchors; 1,338 auto candidates}
}
```
