# v21.0.0 — Inflammatory skin, gastroenterology, cardiovascular/renal, haematology/rare-disease, and vaccine expansion

**Release date:** 2026-12-10  
**Tag:** `v21.0.0`  
**Base:** v20.0.0 (`092a473`)  
**Dataset:** `disease_target_drug_v21.db`

## Summary

v21 adds **20 PubMed-verified disease–target–intervention triples** across five disease areas: four inflammatory-skin therapies, four gastroenterology therapies, four cardiovascular/renal therapies, four haematology/rare-disease therapies, and four vaccines.

This is an **additive migration**. v21 keeps all 203 v20 triples and all 34 benchmark anchors, and adds 20 papers, 20 triples, and 20 `paper_triples` links. No corpus rebuild and no seen-index rebuild were performed.

| Metric | v20 | v21 | Change |
|---|---:|---:|---:|
| Papers | 50,596 | **50,616** | +20 |
| Curated triples | 203 | **223** | +20 |
| Benchmark anchors | 34 | **34** | 0 |
| Auto candidates | 1,338 | **1,338** | 0 |
| Queries | 78 | **78** | 0 |
| Methods | 5 | **5** | 0 |
| `paper_triples` | 206 | **226** | +20 |

`PRAGMA integrity_check` returns `ok`; `PRAGMA foreign_key_check` returns no rows. There are 223 distinct `triple_id` values, and all 20 v21 rows have a linked paper and exactly one distinct PMID.

## The 20 new rows

| Disease | Target | Intervention | Type / modality | Grade | PMID |
|---|---|---|---|---|---|
| Moderate-to-severe atopic dermatitis | IL-13 | lebrikizumab | pharmacologic / antibody | A | 36920778 |
| Prurigo nodularis | IL-31RA | nemolizumab | pharmacologic / antibody | A | 37888917 |
| Generalized pustular psoriasis flare | IL-36R | spesolimab | pharmacologic / antibody | A- | 34936739 |
| Severe alopecia areata | JAK3/TEC kinases | ritlecitinib | pharmacologic / small_molecule | A | 37062298 |
| Moderately to severely active ulcerative colitis | IL-23 p19 | mirikizumab | pharmacologic / antibody | A | 37379135 |
| Moderately to severely active ulcerative colitis | IL-23 p19 | guselkumab | pharmacologic / antibody | A | 39706209 |
| Moderately to severely active ulcerative colitis | S1P1/4/5 | etrasimod | pharmacologic / small_molecule | A- | 36871574 |
| Moderately to severely active ulcerative colitis | S1P1/5 | ozanimod | pharmacologic / small_molecule | A | 34587385 |
| Transthyretin amyloid cardiomyopathy | TTR | acoramidis | pharmacologic / small_molecule | A | 38197816 |
| Symptomatic obstructive hypertrophic cardiomyopathy | Cardiac myosin | aficamten | pharmacologic / small_molecule | A | 38739079 |
| Pulmonary arterial hypertension | Activin A/GDFs | sotatercept | pharmacologic / fusion_protein | A | 36877098 |
| IgA nephropathy with persistent proteinuria | ETA receptor | atrasentan | pharmacologic / small_molecule | A- | 39460694 |
| Pyruvate kinase deficiency, non-transfusion-dependent | Pyruvate kinase | mitapivat | pharmacologic / small_molecule | A | 35417638 |
| PNH with extravascular hemolysis on a C5 inhibitor | Complement factor D | danicopan | pharmacologic / small_molecule | A- | 38030318 |
| Achondroplasia in children | NPR-B | vosoritide | pharmacologic / peptide | A- | 32891212 |
| Chronic hypoparathyroidism | PTH1R | palopegteriparatide | pharmacologic / peptide | A- | 36271471 |
| RSV lower respiratory tract illness in infants, maternal immunization | RSV prefusion F | Abrysvo (RSVpreF) | vaccine / subunit_vaccine | A | 37018474 |
| Mpox and smallpox prevention | Orthopoxvirus | MVA-BN | vaccine / live_attenuated_vaccine | B+ | 36460535 |
| RSV lower respiratory tract disease in older adults | RSV prefusion F | mRNA-1345 | vaccine / mRNA_vaccine | A | 38091530 |
| Pneumococcal disease prevention in adults | Pneumococcal capsular polysaccharides | V116 | vaccine / conjugate_vaccine | B+ | 38964361 |

## Grade split

| Grade | v21 rows |
|---|---:|
| A | 12 |
| A- | 6 |
| B+ | 2 |

The additions do **not** create a second A+. The only A+ remains **IPF → TNIK → rentosertib (ISM001-055)**, PMID 40461817.

Grade decisions that matter:

- **A** — lebrikizumab (ADvocate1/2), nemolizumab (OLYMPIA 2), ritlecitinib (ALLEGRO), mirikizumab (LUCENT-1/2), guselkumab (QUASAR), ozanimod (True North), acoramidis (ATTRibute-CM), aficamten (SEQUOIA-HCM), sotatercept (STELLAR), mitapivat (ACTIVATE), Abrysvo (MATISSE), and mRNA-1345 (ConquerRSV) are randomized phase 3 or pivotal phase 2/3 trials with a positive primary clinical endpoint.
- **A-** — spesolimab (phase 2, n=53), etrasimod (UC 12 difference 10 percentage points), atrasentan (prespecified interim; proteinuria surrogate), danicopan (12-week interim; add-on to a C5 inhibitor), vosoritide (52-week growth-velocity surrogate), and palopegteriparatide (n=84; composite endpoint).
- **B+** — MVA-BN (lot-consistency immunogenicity; no field efficacy) and V116 (immunogenicity non-inferiority/superiority; no clinical disease endpoint).

## Verification and selection notes

- Every PMID was first located with a PubMed search and the abstract was checked against the PubMed record. No remembered PMID was accepted without a matching title and abstract.
- No fixed-dose combination is represented as one intervention. All 20 entries are single agents or single molecular entities.
- Danicopan was an add-on to ravulizumab or eculizumab; palopegteriparatide was co-administered with conventional calcium/vitamin D during titration. The background is recorded in `method_summary` and `caveat`.
- Abrysvo is distinct from the v19 `RSVPreF3 OA` product despite sharing the RSV prefusion F target.
- V116's superiority criterion was met for 10 of 11 unique serotypes; 15C was the exception.

## Schema and compatibility

- Schema is unchanged from v20. `intervention` remains the canonical third element; `drug` remains a legacy compatibility column and is `NULL` for all 20 v21 rows.
- No new `intervention_type`: 16 rows are `pharmacologic` and 4 are `vaccine`.
- No new `intervention_modality` or `target_entity_type` values. Reused modalities: `antibody` (5), `small_molecule` (8), `peptide` (2), `fusion_protein` (1), `subunit_vaccine` (1), `live_attenuated_vaccine` (1), `mRNA_vaccine` (1), and `conjugate_vaccine` (1).
- `target_entity_type` is `protein` for 17 rows, `organism` for MVA-BN, and `carbohydrate` for V116.
- All 20 rows have `curation_status='curated_v21'`, `computational_role='none'`, and `validation_boundary='randomized'`.

## Files

Release assets:

- `disease_target_drug_v21.db` — SQLite database
- `disease_target_drug_v21.db.gz` — gzipped SQLite for GitHub
- `papers_v21.csv` — 50,616 papers (raw CSV)
- `papers_v21.csv.gz` — 50,616 papers, gzipped
- `triples_v21.csv` — 223 curated triples
- `benchmark_anchors_v21.csv` — 34 anchors
- `candidates_v21.csv` — 1,338 auto candidates
- `candidate_triples_v21.csv` — 1,338 candidate-triple rows
- `queries_v21.csv` — 78 query rows
- `methods_v21.csv` — 5 method papers
- `corpus_v21_additions.jsonl` — 20 new papers as JSONL
- `corpus_stats_v21.json` — counts and distributions
- `SHA256SUMS_v21.txt` — SHA-256 manifest

Repository files:

- `README.md` — v21 README
- `README_HF.md` — v21 Hugging Face dataset card
- `CITATION.cff` — v21 citation metadata
- `RELEASE_NOTES_v21.md` — this file
- `README_v21_section.md` — standalone v21 README section

## Verification

All 20 PMIDs were checked against PubMed and Europe PMC metadata; the returned titles, journals, and abstracts match the curated rows.

```bash
sqlite3 disease_target_drug_v21.db "PRAGMA integrity_check;"
# ok

sqlite3 disease_target_drug_v21.db "PRAGMA foreign_key_check;"
# no rows

sqlite3 disease_target_drug_v21.db "
SELECT count(*) FROM papers;              -- 50616
SELECT count(*) FROM triples;             -- 223
SELECT count(*) FROM benchmark_anchors;   -- 34
SELECT count(*) FROM candidate_triples;   -- 1338
SELECT count(*) FROM queries;             -- 78
SELECT count(*) FROM methods;             -- 5
SELECT count(*) FROM paper_triples;       -- 226
"
```

## Upgrade from v20

v21 is a strict superset of v20. Existing v20 triple IDs and anchor IDs are preserved. Code that reads the v20 schema continues to work; new code should read `intervention` and `intervention_type` rather than `drug`.

## Citation

```bibtex
@dataset{scalingx_dtd_v21_2026,
  author    = {scalingX},
  title     = {Disease–Target–Intervention Literature Corpus v21},
  year      = {2026},
  publisher = {GitHub and Hugging Face},
  url       = {https://github.com/scalingx666-ai/disease-target-drug-db},
  note      = {50,616 papers; 223 paper-backed triples (63 drug + 160 intervention); 34 benchmark anchors; 1,338 auto candidates}
}
```
