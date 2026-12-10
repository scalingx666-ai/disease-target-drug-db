# v16.0.0 — cell therapy, vaccines, enzymes, devices, and transplant

**Release date:** 2026-12-10  
**Base:** v15.0.0 (`50,496` papers / `103` triples / `34` anchors)  
**This release:** `50,516` papers / `123` triples / `34` anchors / `1,338` candidates / `78` queries / `5` methods / `126` paper–triple links.

v16 is an additive migration on v15. It does not rebuild the corpus, does not change the anchor table, and does not add a new A+ case. It adds 20 PubMed-verified intervention rows that fill a second set of modality gaps.

## What is new

| Modality family | Rows | Interventions |
|---|---:|---|
| Cell therapy (CAR-T, TIL, TCR-T, allogeneic HSCT, stem-cell islets) | 5 | ciltacabtagene autoleucel, lifileucel, afamitresgene autoleucel, allogeneic HCT, zimislecel |
| Prophylactic vaccines | 4 | bivalent HPV16/18 vaccine, mRNA-1273, BNT162b2, recombinant zoster vaccine |
| Therapeutic autologous cell vaccine | 1 | sipuleucel-T |
| Enzyme replacement | 4 | imiglucerase, alglucosidase alfa, idursulfase, elosulfase alfa |
| Alpha-emitting radioligand | 1 | radium-223 dichloride |
| Microbiome therapy | 1 | fecal microbiota transplantation |
| Transcatheter valve, implantable devices, positive airway pressure | 4 | TAVR, LVAD, cochlear implantation, CPAP |

## Schema changes

No new columns. Existing v14 intervention columns are reused.

- New `intervention_type` values: `vaccine`, `microbiome_therapy`.
- New `intervention_modality` values: `TIL`, `TCR_T`, `VLP_vaccine`, `mRNA_vaccine`, `subunit_vaccine`, `autologous_cell_vaccine`, `enzyme_replacement`, `fecal_microbiota_transplant`, `transcatheter_valve_replacement`, `implantable_device`, `positive_airway_pressure`, `allogeneic_HSCT`, `stem_cell_derived_islet`.
- New `target_entity_type` value: `microbiome`.
- All 20 new rows have `drug=NULL`, `curation_status='curated_v16'`, and `computational_role='none'`.

## Evidence notes

- **A (9 rows):** randomized phase 3 trials or randomized trials with a hard clinical endpoint: HPV, mRNA-1273, BNT162b2, RZV, sipuleucel-T, radium-223, FMT, TAVR, LVAD.
- **A- (5 rows):** ciltacabtagene, lifileucel, and afamitresgene are single-arm registrational studies; imiglucerase and idursulfase rest on Cochrane reviews of small RCTs with surrogate endpoints.
- **B+ (6 rows):** alglucosidase meta-analysis (very low certainty), elosulfase (randomized but not powered for tertiary endpoints), cochlear implantation (observational evidence), CPAP (neutral cardiovascular result), allogeneic HCT (no overall survival benefit), zimislecel (small phase 1/2 with two deaths).

All 20 PMIDs were verified with PubMed before the Europe PMC metadata fetch:

`34175021`, `36600653`, `38554725`, `17602732`, `33378609`, `33301246`, `25916341`, `20818862`, `25812601`, `38425665`, `26845288`, `25284089`, `23863050`, `37096495`, `22443478`, `11794191`, `27232073`, `28697252`, `36757706`, `40544428`.

## Files

- `data/disease_target_drug_v16.db.gz` (compressed; raw DB is ~160 MiB)
- `data/papers_v16.csv.gz` (compressed; raw CSV is ~107 MiB)
- `data/triples_v16.csv` (123 rows)
- `data/benchmark_anchors_v16.csv` (34 rows)
- `data/candidates_v16.csv` (1,338 rows)
- `data/candidate_triples_v16.csv` (1,338 rows)
- `data/queries_v16.csv` (78 rows)
- `data/methods_v16.csv` (5 rows)
- `data/corpus_stats_v16.json`
- `corpus/corpus_v16_additions.jsonl` (20 records)
- `raw/curated_v16_papers.jsonl` (20 Europe PMC records)
- `SHA256SUMS_v16.txt`
- `scripts/curated_v16.py`, `scripts/fetch_v16.py`, `scripts/build_v16_db.py`

## Integrity

- `PRAGMA integrity_check` → `ok`
- `PRAGMA foreign_key_check` → no rows
- `triples`: 123 rows, 123 distinct `triple_id`
- `papers`: 50,516 records; 20 v16 records match the 20 triples
- `paper_triples`: 126 rows; 20 v16 primary links
- `benchmark_anchors`: 34 rows, unchanged from v15
