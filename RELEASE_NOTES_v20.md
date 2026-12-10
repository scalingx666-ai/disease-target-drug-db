# v20.0.0 — Respiratory/immunology, vaccines/antivirals, cardiovascular/renal/haematology, neuropsychiatry, and gastroenterology/rare-disease expansion

**Release date:** 2026-12-10  
**Tag:** `v20.0.0`  
**Base:** v19.0.0 (`973110b`)  
**Dataset:** `disease_target_drug_v20.db`

## Summary

v20 adds **20 PubMed-verified disease–target–intervention triples** across five disease areas not covered by v19: four respiratory/immunology therapies, four vaccines/antivirals, four cardiovascular/renal/haematology therapies, four neuropsychiatric drugs, and four gastroenterology/rare-disease therapies.

This is an **additive migration**. v20 keeps all 183 v19 triples and all 34 benchmark anchors, and adds 20 papers, 20 triples, and 20 `paper_triples` links. No corpus rebuild and no seen-index rebuild were performed.

| Metric | v19 | v20 | Change |
|---|---:|---:|---:|
| Papers | 50,576 | **50,596** | +20 |
| Curated triples | 183 | **203** | +20 |
| Benchmark anchors | 34 | **34** | 0 |
| Auto candidates | 1,338 | **1,338** | 0 |
| Queries | 78 | **78** | 0 |
| Methods | 5 | **5** | 0 |
| `paper_triples` | 186 | **206** | +20 |

`PRAGMA integrity_check` returns `ok`; `PRAGMA foreign_key_check` returns no rows. There are 203 distinct `triple_id` values, and all 20 v20 rows have a linked paper and exactly one distinct PMID.

## The 20 new rows

| Disease | Target | Intervention | Type / modality | Grade | PMID |
|---|---|---|---|---|---|
| Severe eosinophilic asthma | IL-5 | mepolizumab | pharmacologic / antibody | A | 25199059 |
| Severe eosinophilic asthma | IL-5Rα | benralizumab | pharmacologic / antibody | A | 27609406 |
| Chronic spontaneous urticaria refractory to H1 antihistamines | IgE | omalizumab | pharmacologic / antibody | A- | 25046337 |
| Active lupus nephritis | Calcineurin | voclosporin | pharmacologic / small_molecule | A | 33971155 |
| RSV lower respiratory tract infection in late-preterm/term infants | RSV F protein | nirsevimab | pharmacologic / antibody | A- | 35235726 |
| Clinical malaria in African children | P. falciparum CSP NANP repeat | R21/Matrix-M | vaccine / subunit_vaccine | A | 38310910 |
| Chikungunya virus disease | Chikungunya virus | VLA1553 | vaccine / live_attenuated_vaccine | B+ | 37321235 |
| Acute uncomplicated influenza | Influenza PA endonuclease | baloxavir marboxil | pharmacologic / small_molecule | A- | 30184455 |
| Autosomal dominant polycystic kidney disease | Vasopressin V2 receptor | tolvaptan | pharmacologic / small_molecule | A- | 23121377 |
| Transfusion-dependent beta-thalassemia | TGF-beta superfamily ligands | luspatercept | pharmacologic / fusion_protein | A- | 32212518 |
| Acquired thrombotic thrombocytopenic purpura | VWF A1 domain | caplacizumab | pharmacologic / antibody_fragment | A- | 30625070 |
| Anemia of CKD, non-dialysis | HIF prolyl hydroxylase | roxadustat | pharmacologic / small_molecule | A- | 31340089 |
| Chronic migraine | CGRP | fremanezumab | pharmacologic / antibody | A | 29171818 |
| Episodic migraine | CGRP receptor | atogepant | pharmacologic / small_molecule | A | 34407343 |
| Schizophrenia, acute exacerbation | 5-HT2A and D2 receptors | lumateperone | pharmacologic / small_molecule | A- | 31913424 |
| Bipolar I depression | D3/D2 receptors | cariprazine | pharmacologic / small_molecule | A- | 31628698 |
| Crohn's disease | IL-12/23 p40 | ustekinumab | pharmacologic / antibody | A | 27959607 |
| Ulcerative colitis | Alpha4beta7 integrin | vedolizumab | pharmacologic / antibody | A | 23964932 |
| POMC/LEPR deficiency obesity | MC4R | setmelanotide | pharmacologic / peptide | B+ | 33137293 |
| X-linked hypophosphataemia in children | FGF23 | burosumab | pharmacologic / antibody | A- | 31104833 |

## Grade split

| Grade | v20 rows |
|---|---:|
| A | 8 |
| A- | 10 |
| B+ | 2 |

The additions do **not** create a second A+. The only A+ remains **IPF → TNIK → rentosertib (ISM001-055)**, PMID 40461817.

Grade decisions that matter:

- **A** — mepolizumab (MENSA), benralizumab (CALIMA), voclosporin (AURORA 1), R21/Matrix-M (phase 3), fremanezumab (HALO CM), atogepant (ADVANCE), ustekinumab (UNITI/IM-UNITI), and vedolizumab (GEMINI 1) are randomized phase 3 trials with a positive primary clinical endpoint.
- **A-** — omalizumab (only 300 mg effective), nirsevimab (hospitalization secondary endpoint NS), baloxavir (symptom-alleviation endpoint; resistance emergence), tolvaptan (hepatic AEs; 23% discontinuation), luspatercept (12-week transfusion-burden window), caplacizumab (small absolute difference in the primary platelet endpoint), roxadustat (n=154, 8 weeks, China only, no CV outcomes), lumateperone (effect size -0.3; only 42 mg positive), cariprazine (only 1.5 mg positive; MADRS -2.5), and burosumab (open-label, n=61).
- **B+** — VLA1553 (seroprotection endpoint, no field efficacy) and setmelanotide (small single-arm open-label trial; 8-week placebo withdrawal).

## Verification and selection notes

- Every PMID was first located with a PubMed search and the abstract checked against the PubMed/Europe PMC record. Several remembered PMIDs were wrong and were replaced; fremanezumab is **29171818**, not the pooled-safety or post-hoc records returned by a generic keyword search.
- No fixed-dose combination is represented as one intervention. All 20 entries are single agents or single molecular entities.
- Nirsevimab is passive immunization, not a vaccine; it is recorded as `pharmacologic / antibody`.
- Voclosporin was added to mycophenolate mofetil and low-dose steroids; ustekinumab and vedolizumab were tested on standard background care. The background is recorded in `method_summary` and `caveat`.

## Schema and compatibility

- Schema is unchanged from v19. `intervention` remains the canonical third element; `drug` remains a legacy compatibility column and is `NULL` for all 20 v20 rows.
- No new `intervention_type`: 18 rows are `pharmacologic` and 2 are `vaccine`.
- No new `intervention_modality` or `target_entity_type` values. Reused modalities: `antibody` (8), `small_molecule` (7), `antibody_fragment` (1), `fusion_protein` (1), `subunit_vaccine` (1), `live_attenuated_vaccine` (1), and `peptide` (1).
- `target_entity_type` is `protein` for 19 rows and `organism` for VLA1553.
- `target_cardinality='multi'` for luspatercept (TGF-beta ligands), lumateperone (5-HT2A/D2), and cariprazine (D3/D2).
- All 20 rows have `curation_status='curated_v20'`, `computational_role='none'`, and `validation_boundary='randomized'`.

## Files

Release assets:

- `disease_target_drug_v20.db` — SQLite database
- `disease_target_drug_v20.db.gz` — gzipped SQLite for GitHub
- `papers_v20.csv` — 50,596 papers (raw CSV)
- `papers_v20.csv.gz` — 50,596 papers, gzipped
- `triples_v20.csv` — 203 curated triples
- `benchmark_anchors_v20.csv` — 34 anchors
- `candidates_v20.csv` — 1,338 auto candidates
- `candidate_triples_v20.csv` — 1,338 candidate-triple rows
- `queries_v20.csv` — 78 query rows
- `methods_v20.csv` — 5 method papers
- `corpus_v20_additions.jsonl` — 20 new papers as JSONL
- `corpus_stats_v20.json` — counts and distributions
- `SHA256SUMS_v20.txt` — SHA-256 manifest

Repository files:

- `README.md` — v20 README
- `README_HF.md` — v20 Hugging Face dataset card
- `CITATION.cff` — v20 citation metadata
- `RELEASE_NOTES_v20.md` — this file
- `README_v20_section.md` — standalone v20 README section

## Verification

All 20 PMIDs were checked against PubMed and Europe PMC metadata; the returned titles, journals, and abstracts match the curated rows.

```bash
sqlite3 disease_target_drug_v20.db "PRAGMA integrity_check;"
# ok

sqlite3 disease_target_drug_v20.db "PRAGMA foreign_key_check;"
# no rows

sqlite3 disease_target_drug_v20.db "
SELECT count(*) FROM papers;              -- 50596
SELECT count(*) FROM triples;             -- 203
SELECT count(*) FROM benchmark_anchors;   -- 34
SELECT count(*) FROM candidate_triples;   -- 1338
SELECT count(*) FROM queries;             -- 78
SELECT count(*) FROM methods;             -- 5
SELECT count(*) FROM paper_triples;       -- 206
"
```

## Upgrade from v19

v20 is a strict superset of v19. Existing v19 triple IDs and anchor IDs are preserved. Code that reads the v19 schema continues to work; new code should read `intervention` and `intervention_type` rather than `drug`.

## Citation

```bibtex
@dataset{scalingx_dtd_v20_2026,
  author    = {scalingX},
  title     = {Disease–Target–Intervention Literature Corpus v20},
  year      = {2026},
  publisher = {GitHub and Hugging Face},
  url       = {https://github.com/scalingx666-ai/disease-target-drug-db},
  note      = {50,596 papers; 203 paper-backed triples (63 drug + 140 intervention); 34 benchmark anchors; 1,338 auto candidates}
}
```
