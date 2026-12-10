# v18.0.0 — Phase-3 cardiometabolic, immunologic, hematologic, and neurologic expansion

**Release date:** 2026-12-10  
**Tag:** `v18.0.0`  
**Base:** v17.0.0 (`d03a88f`)  
**Dataset:** `disease_target_drug_v18.db`

## Summary

v18 adds **20 PubMed-verified disease–target–intervention triples** for major phase-3 therapies that were missing from v17: a GLP-1 receptor agonist, an SGLT2 inhibitor, a nonsteroidal mineralocorticoid receptor antagonist, an ACLY inhibitor, an ANGPTL3 antibody, a cardiac myosin inhibitor, a TSLP antibody, IL-17A/F and IL-23 p19 antibodies, a JAK1 inhibitor, four complement inhibitors, two FcRn blockers, three anti-CD20 antibodies, and a C1s antibody.

This is an **additive migration**. v18 keeps all 143 v17 triples and all 34 benchmark anchors, and adds 20 papers, 20 triples, and 20 `paper_triples` links. No corpus rebuild and no seen-index rebuild were performed.

| Metric | v17 | v18 | Change |
|---|---:|---:|---:|
| Papers | 50,536 | **50,556** | +20 |
| Curated triples | 143 | **163** | +20 |
| Benchmark anchors | 34 | **34** | 0 |
| Auto candidates | 1,338 | **1,338** | 0 |
| Queries | 78 | **78** | 0 |
| Methods | 5 | **5** | 0 |
| `paper_triples` | 146 | **166** | +20 |

`PRAGMA integrity_check` returns `ok`; `PRAGMA foreign_key_check` returns no rows. There are 163 distinct `triple_id` values, and all 20 v18 rows have a linked paper and exactly one distinct PMID.

## The 20 new rows

| # | Disease | Target | Intervention | Type / modality | Grade | PMID |
|---|---|---|---|---|---|---|
| 144 | Obesity or overweight with a weight-related comorbidity | GLP-1 receptor (GLP1R) | semaglutide | pharmacologic / peptide | A | 33567185 |
| 145 | Heart failure with reduced ejection fraction | SGLT2 | dapagliflozin | pharmacologic / small_molecule | A | 31535829 |
| 146 | Chronic kidney disease with type 2 diabetes | Mineralocorticoid receptor (NR3C2) | finerenone | pharmacologic / small_molecule | A | 33264825 |
| 147 | Atherosclerotic cardiovascular disease or high risk, statin-intolerant | ATP citrate lyase (ACLY) | bempedoic acid | pharmacologic / small_molecule | A | 36876740 |
| 148 | Homozygous familial hypercholesterolemia | ANGPTL3 | evinacumab | pharmacologic / antibody | A- | 32813947 |
| 149 | Symptomatic obstructive hypertrophic cardiomyopathy | Cardiac myosin (MYH7/MYH6) | mavacamten | pharmacologic / small_molecule | A- | 32871100 |
| 150 | Severe uncontrolled asthma | TSLP | tezepelumab | pharmacologic / antibody | A | 33979488 |
| 151 | Moderate-to-severe plaque psoriasis | IL-17A/IL-17F | bimekizumab | pharmacologic / antibody | A- | 33891379 |
| 152 | Moderate-to-severe atopic dermatitis | JAK1 | upadacitinib | pharmacologic / small_molecule | A | 34023008 |
| 153 | Moderately to severely active Crohn's disease | IL-23 p19 (IL23A) | risankizumab | pharmacologic / antibody | A | 35644154 |
| 154 | PNH with anemia despite anti-C5 therapy | Complement factor B (CFB) | iptacopan | pharmacologic / small_molecule | A- | 38477987 |
| 155 | PNH with residual anemia on eculizumab | Complement C3 | pegcetacoplan | pharmacologic / peptide | A- | 33730455 |
| 156 | PNH, C5-inhibitor-experienced | Complement C5 | ravulizumab | pharmacologic / antibody | A- | 30510079 |
| 157 | Generalized myasthenia gravis, AChR-positive | FcRn | efgartigimod | pharmacologic / antibody_fragment | A- | 34146511 |
| 158 | Generalized myasthenia gravis, AChR- or MuSK-positive | FcRn | rozanolixizumab | pharmacologic / antibody | A- | 37059507 |
| 159 | Generalized myasthenia gravis, AChR-positive | Complement C5 | zilucoplan | pharmacologic / peptide | A- | 37059508 |
| 160 | Relapsing multiple sclerosis | CD20 (MS4A1) | ocrelizumab | pharmacologic / antibody | A | 28002679 |
| 161 | Relapsing multiple sclerosis | CD20 (MS4A1) | ofatumumab | pharmacologic / antibody | A | 32757523 |
| 162 | Relapsing multiple sclerosis | CD20 (MS4A1) | ublituximab | pharmacologic / antibody | A | 36001711 |
| 163 | Cold agglutinin disease | Complement C1s | sutimlimab | pharmacologic / antibody | A- | 35687757 |

## Grade split

| Grade | v18 rows |
|---|---:|
| A | 10 |
| A- | 10 |

The additions do **not** create a second A+. The only A+ remains **IPF → TNIK → rentosertib (ISM001-055)**, PMID 40461817.

Grade decisions that matter:

- **A** — semaglutide (STEP 1), dapagliflozin (DAPA-HF), finerenone (FIDELIO-DKD), bempedoic acid (CLEAR Outcomes), tezepelumab (NAVIGATOR), upadacitinib (Measure Up 1/2), risankizumab (ADVANCE/MOTIVATE), ocrelizumab (OPERA I/II), ofatumumab (ASCLEPIOS I/II), and ublituximab (ULTIMATE I/II) are randomized phase 3 trials with at least 500 participants and a positive primary result.
- **A-** — evinacumab (ELIPSE HoFH, 65 patients; LDL-C), mavacamten (EXPLORER-HCM, 251; exercise composite), bimekizumab (BE SURE, 478; PASI 90), iptacopan (APPLY-PNH, open-label, 97), pegcetacoplan (PEGASUS, open-label, 80), ravulizumab (302 study, open-label noninferiority, 195), efgartigimod (ADAPT, 167), rozanolixizumab (MycarinG, 200), zilucoplan (RAISE, 174), and sutimlimab (CADENZA, 42) are randomized phase 3 trials that are smaller, open-label, noninferiority-only, or use a surrogate endpoint.

## Schema and compatibility

- Schema is unchanged from v17. `intervention` remains the canonical third element; `drug` remains a legacy compatibility column and is `NULL` for all 20 v18 rows.
- No new `intervention_type`; all 20 rows are `pharmacologic`.
- New `intervention_modality`: `antibody_fragment` (efgartigimod). Reused modalities: `antibody` 10, `small_molecule` 6, `peptide` 3.
- No new `target_entity_type`; all 20 rows use `protein`.
- All 20 rows have `curation_status='curated_v18'`, `computational_role='none'`, and `validation_boundary='randomized'`.
- `target_cardinality='multi'` for mavacamten (cardiac myosin MYH7/MYH6) and bimekizumab (IL-17A/IL-17F).

## Files

Release assets:

- `disease_target_drug_v18.db` — SQLite database
- `disease_target_drug_v18.db.gz` — gzipped SQLite for GitHub
- `papers_v18.csv` — 50,556 papers (raw CSV)
- `papers_v18.csv.gz` — 50,556 papers, gzipped
- `triples_v18.csv` — 163 curated triples
- `benchmark_anchors_v18.csv` — 34 anchors
- `candidates_v18.csv` — 1,338 auto candidates
- `queries_v18.csv` — 78 query rows
- `methods_v18.csv` — 5 method papers
- `corpus_v18_additions.jsonl` — 20 new papers as JSONL
- `corpus_stats_v18.json` — counts and distributions
- `SHA256SUMS_v18.txt` — SHA-256 manifest

Repository files:

- `README.md` — v18 README
- `README_HF.md` — v18 Hugging Face dataset card
- `CITATION.cff` — v18 citation metadata
- `RELEASE_NOTES_v18.md` — this file
- `README_v18_section.md` — standalone v18 README section

## Verification

All 20 PMIDs were checked against PubMed and Europe PMC metadata; the returned titles, journals, and abstracts match the curated rows.

```bash
sqlite3 disease_target_drug_v18.db "PRAGMA integrity_check;"
# ok

sqlite3 disease_target_drug_v18.db "PRAGMA foreign_key_check;"
# no rows

sqlite3 disease_target_drug_v18.db "
SELECT count(*) FROM papers;              -- 50556
SELECT count(*) FROM triples;             -- 163
SELECT count(*) FROM benchmark_anchors;   -- 34
SELECT count(*) FROM candidate_triples;   -- 1338
SELECT count(*) FROM queries;             -- 78
SELECT count(*) FROM methods;             -- 5
SELECT count(*) FROM paper_triples;       -- 166
"
```

## Upgrade from v17

v18 is a strict superset of v17. Existing v17 triple IDs and anchor IDs are preserved. Code that reads the v17 schema continues to work; new code should read `intervention` and `intervention_type` rather than `drug`.

## Citation

```bibtex
@dataset{scalingx_dtd_v18_2026,
  author    = {scalingX},
  title     = {Disease–Target–Intervention Literature Corpus v18},
  year      = {2026},
  publisher = {GitHub and Hugging Face},
  url       = {https://github.com/scalingx666-ai/disease-target-drug-db},
  note      = {50,556 papers; 163 paper-backed triples (63 drug + 100 intervention); 34 benchmark anchors; 1,338 auto candidates}
}
```
