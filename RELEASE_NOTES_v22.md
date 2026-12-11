# v22.0.0 — Neurology/sleep, psychiatry/neurodegeneration, cardiovascular/metabolic, oncology, and infection/haematology/rare-disease expansion

**Release date:** 2026-12-10  
**Tag:** `v22.0.0`  
**Base:** v21.0.0 (`6eb88274ab1e05c319aa2c89c974277cd1c2a25b`)  
**Dataset:** `disease_target_drug_v22.db`

## Summary

v22 adds **20 PubMed-verified disease–target–intervention triples** across five disease areas: four neurology/sleep therapies, four psychiatry/neurodegeneration therapies, four cardiovascular/metabolic therapies, four oncology therapies, and four infection/haematology/rare-disease interventions.

This is an **additive migration**. v22 keeps all 223 v21 triples and all 34 benchmark anchors, and adds 20 papers, 20 triples, and 20 `paper_triples` links. No corpus rebuild and no seen-index rebuild were performed.

| Metric | v21 | v22 | Change |
|---|---:|---:|---:|
| Papers | 50,616 | **50,636** | +20 |
| Curated triples | 223 | **243** | +20 |
| Benchmark anchors | 34 | **34** | 0 |
| Auto candidates | 1,338 | **1,338** | 0 |
| Queries | 78 | **78** | 0 |
| Methods | 5 | **5** | 0 |
| `paper_triples` | 226 | **246** | +20 |

`PRAGMA integrity_check` returns `ok`; `PRAGMA foreign_key_check` returns no rows. There are 243 distinct `triple_id` values, and all 20 v22 rows have a linked paper and exactly one distinct PMID.

## The 20 new rows

| Disease | Target | Intervention | Type / modality | Grade | PMID |
|---|---|---|---|---|---|
| Relapsing multiple sclerosis | S1P1 | ponesimod | pharmacologic / small_molecule | A | 33779698 |
| Narcolepsy with or without cataplexy | H3 receptor | pitolisant | pharmacologic / small_molecule | A- | 24107292 |
| Narcolepsy | DAT/NET | solriamfetol | pharmacologic / small_molecule | A | 30694576 |
| Insomnia disorder | OX1R/OX2R | daridorexant | pharmacologic / small_molecule | A | 35065036 |
| Postpartum depression | GABA-A receptors | zuranolone | pharmacologic / small_molecule | A | 37491938 |
| Parkinson's disease psychosis | 5-HT2A | pimavanserin | pharmacologic / small_molecule | A- | 24183563 |
| Agitation in Alzheimer's dementia | 5-HT2A / D2 | brexpiprazole | pharmacologic / small_molecule | B+ | 31708380 |
| Tardive dyskinesia | VMAT2 | deutetrabenazine | pharmacologic / small_molecule | A- | 28446646 |
| Heart failure with reduced ejection fraction | SGLT2 | empagliflozin | pharmacologic / small_molecule | A | 32865377 |
| Hypertriglyceridemia with cardiovascular risk | Triglyceride-rich lipoprotein metabolism | icosapent ethyl | pharmacologic / small_molecule | A | 30415628 |
| Nonalcoholic steatohepatitis with liver fibrosis | THR-beta | resmetirom | pharmacologic / small_molecule | A | 38324483 |
| Familial chylomicronemia syndrome | APOC3 mRNA | volanesorsen | pharmacologic / ASO | A- | 31390500 |
| RET fusion-positive NSCLC | RET | selpercatinib | pharmacologic / small_molecule | A | 37870973 |
| ALK-positive NSCLC | ALK | lorlatinib | pharmacologic / small_molecule | A | 33207094 |
| Relapsed/refractory FLT3-mutated AML | FLT3 | gilteritinib | pharmacologic / small_molecule | A | 31665578 |
| Tenosynovial giant cell tumor | CSF1R | pexidartinib | pharmacologic / small_molecule | A- | 31229240 |
| HIV-1 prevention | HIV-1 integrase | cabotegravir | pharmacologic / small_molecule | A | 34379922 |
| CMV prophylaxis after allogeneic HCT | CMV terminase complex | letermovir | pharmacologic / small_molecule | A | 29211658 |
| Hemophilia A or B without inhibitors | TFPI | marstacimab | pharmacologic / antibody | A- | 40608864 |
| Primary hyperoxaluria type 1 | HAO1 mRNA | lumasiran | pharmacologic / siRNA | A- | 33789010 |

## Grade split

| Grade | v22 rows |
|---|---:|
| A | 12 |
| A- | 7 |
| B+ | 1 |

The additions do **not** create a second A+. The only A+ remains **IPF → TNIK → rentosertib (ISM001-055)**, PMID 40461817.

Grade decisions that matter:
- **A** — ponesimod (OPTIMUM), solriamfetol (TONES 2), daridorexant (two phase 3 trials), zuranolone (SKYLARK), empagliflozin (EMPEROR-Reduced), icosapent ethyl (REDUCE-IT), resmetirom (MAESTRO-NASH), selpercatinib (LIBRETTO-431), lorlatinib (CROWN), gilteritinib (ADMIRAL), cabotegravir (HPTN 083), and letermovir are randomized phase 3 or pivotal phase 2/3 trials with a positive primary clinical endpoint.
- **A-** — pitolisant (n=95, 8 weeks, non-inferiority vs modafinil not met), pimavanserin (6 weeks, n=199), deutetrabenazine (n=117, CGIC not significant), volanesorsen (n=66, triglyceride surrogate, thrombocytopenia), pexidartinib (n=120, stopped early, hepatotoxicity), marstacimab (open-label intra-patient comparison), and lumasiran (n=39, urinary oxalate surrogate).
- **B+** — brexpiprazole: only one of two pivotal phase 3 trials met its primary endpoint; the flexible-dose result in Study 2 was a post hoc 2 mg/day analysis.

## Verification and selection notes

- Every PMID was first located with a PubMed search and the abstract was checked against the PubMed record. No remembered PMID was accepted without a matching title and abstract.
- No fixed-dose combination is represented as one intervention. All 20 entries are single agents or single molecular entities.
- Ponesimod met its annualized relapse rate endpoint versus teriflunomide, but the confirmed disability accumulation endpoint did not separate significantly.
- Pitolisant was superior to placebo on the Epworth Sleepiness Scale but did not demonstrate non-inferiority to modafinil.
- Brexpiprazole: Study 1 met the primary endpoint at 2 mg/day; Study 2 missed the primary endpoint, and the 2 mg/day benefit was post hoc.
- Volanesorsen is approved in the EU but not the US; the trial's primary endpoint was a triglyceride surrogate.
- Marstacimab used a 6-month observational phase followed by 12 months of treatment, not a concurrent randomized control.
- Lumasiran's primary endpoint was 24-hour urinary oxalate excretion, a surrogate for clinical outcomes.
- Icosapent ethyl used a mineral-oil placebo; atrial fibrillation or flutter and serious bleeding were more frequent.
- Cabotegravir was stopped early for efficacy; INSTI resistance occurred in some infections diagnosed after CAB-LA exposure.
- Letermovir's primary endpoint included imputation for missing data and discontinuations.

## Schema and compatibility

- Schema is unchanged from v21. `intervention` remains the canonical third element; `drug` remains a legacy compatibility column and is `NULL` for all 20 v22 rows.
- No new `intervention_type`: all 20 rows are `pharmacologic`.
- No new `intervention_modality` or `target_entity_type` values. Reused modalities: `small_molecule` (17), `antibody` (1), `ASO` (1), and `siRNA` (1).
- `target_entity_type` is `protein` for 17 rows, `rna` for volanesorsen and lumasiran, and `pathway` for icosapent ethyl.
- All 20 rows have `curation_status='curated_v22'` and `computational_role='none'`.
- Nineteen rows have `validation_boundary='randomized'`; marstacimab is `prospective_clinical`.

## Files

Release assets:
- `disease_target_drug_v22.db` — SQLite database
- `disease_target_drug_v22.db.gz` — gzipped SQLite for GitHub
- `papers_v22.csv` — 50,636 papers (raw CSV)
- `papers_v22.csv.gz` — 50,636 papers, gzipped
- `triples_v22.csv` — 243 curated triples
- `benchmark_anchors_v22.csv` — 34 anchors
- `candidates_v22.csv` — 1,338 auto candidates
- `candidate_triples_v22.csv` — 1,338 candidate-triple rows
- `queries_v22.csv` — 78 query rows
- `methods_v22.csv` — 5 method papers
- `corpus_v22_additions.jsonl` — 20 new papers as JSONL
- `corpus_stats_v22.json` — counts and distributions
- `SHA256SUMS_v22.txt` — SHA-256 manifest

Repository files:
- `README.md` — v22 README
- `README_HF.md` — v22 Hugging Face dataset card
- `CITATION.cff` — v22 citation metadata
- `RELEASE_NOTES_v22.md` — this file
- `README_v22_section.md` — standalone v22 README section

## Verification

All 20 PMIDs were checked against PubMed and Europe PMC metadata; the returned titles, journals, and abstracts match the curated rows.

```bash
sqlite3 disease_target_drug_v22.db "PRAGMA integrity_check;"
# ok
sqlite3 disease_target_drug_v22.db "PRAGMA foreign_key_check;"
# no rows
sqlite3 disease_target_drug_v22.db "
SELECT count(*) FROM papers;              -- 50636
SELECT count(*) FROM triples;             -- 243
SELECT count(*) FROM benchmark_anchors;   -- 34
SELECT count(*) FROM candidate_triples;   -- 1338
SELECT count(*) FROM queries;             -- 78
SELECT count(*) FROM methods;             -- 5
SELECT count(*) FROM paper_triples;       -- 246
"
```

## Upgrade from v21

v22 is a strict superset of v21. Existing v21 triple IDs and anchor IDs are preserved. Code that reads the v21 schema continues to work; new code should read `intervention` and `intervention_type` rather than `drug`.

## Citation

```bibtex
@dataset{scalingx_dtd_v22_2026,
  author    = {scalingX},
  title     = {Disease–Target–Intervention Literature Corpus v22},
  year      = {2026},
  publisher = {GitHub and Hugging Face},
  url       = {https://github.com/scalingx666-ai/disease-target-drug-db},
  note      = {50,636 papers; 243 paper-backed triples (63 drug + 180 intervention); 34 benchmark anchors; 1,338 auto candidates}
}
```
