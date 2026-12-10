# v15.0.0 — modality-breadth intervention expansion

**Release date:** 2026-12-10  
**Base:** v14.0.0 (`50,476` papers / `83` triples / `34` anchors)  
**This release:** `50,496` papers / `103` triples / `34` anchors / `1,338` candidates / `78` queries / `5` methods / `106` paper–triple links.

v15 is an additive migration on v14. It does not rebuild the corpus, does not change the anchor table, and does not add a new A+ case. It adds 20 PubMed-verified intervention rows that fill modality gaps left by v14.

## What is new

| Modality family | Rows | Interventions |
|---|---:|---|
| Bispecific antibodies / T-cell engagers | 4 | emicizumab, blinatumomab, amivantamab, mosunetuzumab |
| Antibody-drug conjugates | 3 | trastuzumab deruxtecan, sacituzumab govitecan, enfortumab vedotin |
| Radioligands | 2 | Lu-177-PSMA-617, Lu-177-DOTATATE |
| AAV gene replacement | 4 | etranacogene dezaparvovec, onasemnogene abeparvovec, voretigene neparvovec, valoctocogene roxaparvovec |
| Antisense oligonucleotides | 3 | eteplirsen, nusinersen, inotersen |
| Neuromodulation | 2 | STN-DBS for Parkinson's disease, responsive neurostimulation for focal epilepsy |
| Behavioral / lifestyle | 2 | DASH dietary pattern, exercise-based cardiac rehabilitation |

## Schema changes

No new columns. Existing v14 intervention columns are reused.

- New `intervention_type` value: `gene_therapy` (gene replacement, distinct from `gene_editing`).
- New `intervention_modality` values: `bispecific_antibody`, `bispecific_T_cell_engager`, `antibody_drug_conjugate`, `radioligand`, `AAV_gene_therapy`, `DASH_diet`, `exercise_program`, `deep_brain_stimulation`, `responsive_neurostimulation`.
- All 20 new rows have `drug=NULL`, `curation_status='curated_v15'`, and `computational_role='none'`.
- `target_entity_type` spans `protein`, `dna`, `rna`, `physiological_process`, `anatomical_region`, and `tissue`; gene-therapy targets are replacement targets, not inhibitory drug targets.

## Evidence notes

- **A (14 rows):** randomized phase 3 trials or a randomized feeding trial with guideline-forming effect.
- **A- (4 rows):** mosunetuzumab (single-arm phase 2), onasemnogene abeparvovec (single-arm phase 3), valoctocogene roxaparvovec (single-arm phase 3), responsive neurostimulation (randomized blinded period followed by open-label extension).
- **B+ (1 row):** STN-DBS; the 5-year paper is open-label follow-up of a randomized sham-controlled trial.
- **B (1 row):** eteplirsen; small double-blind trial, modest dystrophin increase, accelerated approval on a surrogate endpoint.

All 20 PMIDs were verified with PubMed. Four previously guessed PMIDs resolved to unrelated papers and were replaced:

| Candidate | Wrong PMID | What the wrong PMID actually was | Verified PMID |
|---|---|---|---|
| emicizumab | 28693388 | Hedgehog signaling review | 28691557 |
| blinatumomab | 25317872 | Postherpetic neuralgia review | 28249141 |
| amivantamab | 34232979 | RelB NF-κB in DLBCL | 37870976 |
| mosunetuzumab | 35961083 | Silicone glue electrochemical sensor | 35803286 |

## Files

- `data/disease_target_drug_v15.db.gz` (41 MiB compressed; 156 MiB raw)
- `data/papers_v15.csv.gz` (34 MiB compressed; 106 MiB raw)
- `data/triples_v15.csv` (103 rows)
- `data/benchmark_anchors_v15.csv` (34 rows)
- `data/candidates_v15.csv` (1,338 rows)
- `data/candidate_triples_v15.csv` (1,338 rows)
- `data/queries_v15.csv` (78 rows)
- `data/methods_v15.csv` (5 rows)
- `data/corpus_stats_v15.json`
- `corpus/corpus_v15_additions.jsonl` (20 records)
- `raw/curated_v15_papers.jsonl` (20 Europe PMC records)
- `SHA256SUMS_v15.txt`
- `scripts/curated_v15.py`, `scripts/build_v15_db.py`

## Integrity

- `PRAGMA integrity_check` → `ok`
- `PRAGMA foreign_key_check` → no rows
- `triples`: 103 rows, 103 distinct `triple_id`
- `papers`: 50,496 records; 20 v15 records match the 20 triples
- `paper_triples`: 106 rows; 20 v15 primary links
- `benchmark_anchors`: 34 rows, unchanged from v14
