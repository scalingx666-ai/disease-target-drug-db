## v22 expansion: five disease areas, four rows each (2026-12-10)

`curated_v22.py` · `fetch_v22.py` · `build_v22_db.py` · `data/triples_v22.csv`

v22 is additive on v21: it copies the v21 SQLite database, keeps all 223 existing triples and all 34 anchors, and inserts 20 PubMed-verified intervention rows. No corpus rebuild was performed. The 20 papers are in `corpus/corpus_v22_additions.jsonl`; the DB is `disease_target_drug_v22.db`.

| Area | Rows | Interventions |
|---|---:|---|
| Neurology / sleep | 4 | ponesimod, pitolisant, solriamfetol, daridorexant |
| Psychiatry / neurodegeneration | 4 | zuranolone, pimavanserin, brexpiprazole, deutetrabenazine |
| Cardiovascular / metabolic | 4 | empagliflozin, icosapent ethyl, resmetirom, volanesorsen |
| Oncology | 4 | selpercatinib, lorlatinib, gilteritinib, pexidartinib |
| Infection / haematology / rare disease | 4 | cabotegravir, letermovir, marstacimab, lumasiran |

Schema notes:
- No new columns and no new `intervention_type`: all 20 rows are `pharmacologic`.
- No new `intervention_modality` or `target_entity_type` values. Reused modalities are `small_molecule` (17), `antibody` (1), `ASO` (1), and `siRNA` (1).
- `target_entity_type` is `protein` for 17 rows, `rna` for volanesorsen and lumasiran, and `pathway` for icosapent ethyl.
- All 20 rows have `drug=NULL`, `curation_status='curated_v22'`, and `computational_role='none'`.
- Nineteen rows have `validation_boundary='randomized'`; marstacimab is `prospective_clinical`.
- `discovery_mode='clinical_translation'` throughout: these are clinical trial reports, not computational target-discovery or molecule-design papers.

### Selection and verification notes

- Every PMID was located with a PubMed search and the abstract was checked against the PubMed record before the row was written.
- No fixed-dose combination is represented as one intervention.
- Ponesimod is **A**: the primary annualized relapse rate endpoint was met versus teriflunomide, but confirmed disability accumulation did not separate significantly.
- Pitolisant is **A-**: n=95, 8 weeks, and non-inferiority versus modafinil was not met.
- Pimavanserin is **A-**: 6 weeks, n=199, no active antipsychotic comparator.
- Brexpiprazole is **B+**: only one of two pivotal phase 3 trials met its primary endpoint; the flexible-dose 2 mg/day result was post hoc.
- Deutetrabenazine is **A-**: n=117, and the CGIC treatment-success endpoint was not significant.
- Volanesorsen is **A-**: n=66, triglyceride surrogate, thrombocytopenia; EU approval only.
- Pexidartinib is **A-**: n=120, stopped early for hepatotoxicity.
- Marstacimab is **A-**: open-label intra-patient observational comparison.
- Lumasiran is **A-**: n=39, urinary oxalate surrogate.
- Icosapent ethyl is **A** with a mineral-oil placebo caveat.
- Selpercatinib, lorlatinib, and gilteritinib are **A** despite open-label designs because each met a randomized primary efficacy endpoint.
- Cabotegravir is **A**: stopped early for efficacy at a preplanned interim analysis.
- Letermovir is **A**: the primary endpoint included imputation for missing data.
- Zuranolone is **A**: 45-day trial, placebo comparator.

| Disease | Target (entity) | Intervention (type / modality) | Grade | PMID |
|---|---|---|---|---|
| Relapsing multiple sclerosis | S1P1 (protein) | ponesimod (pharmacologic / small_molecule) | A | [33779698](https://pubmed.ncbi.nlm.nih.gov/33779698/) |
| Narcolepsy with or without cataplexy | H3 receptor (protein) | pitolisant (pharmacologic / small_molecule) | A- | [24107292](https://pubmed.ncbi.nlm.nih.gov/24107292/) |
| Narcolepsy | DAT/NET (protein) | solriamfetol (pharmacologic / small_molecule) | A | [30694576](https://pubmed.ncbi.nlm.nih.gov/30694576/) |
| Insomnia disorder | OX1R/OX2R (protein) | daridorexant (pharmacologic / small_molecule) | A | [35065036](https://pubmed.ncbi.nlm.nih.gov/35065036/) |
| Postpartum depression | GABA-A receptors (protein) | zuranolone (pharmacologic / small_molecule) | A | [37491938](https://pubmed.ncbi.nlm.nih.gov/37491938/) |
| Parkinson's disease psychosis | 5-HT2A (protein) | pimavanserin (pharmacologic / small_molecule) | A- | [24183563](https://pubmed.ncbi.nlm.nih.gov/24183563/) |
| Agitation in Alzheimer's dementia | 5-HT2A / D2 (protein) | brexpiprazole (pharmacologic / small_molecule) | B+ | [31708380](https://pubmed.ncbi.nlm.nih.gov/31708380/) |
| Tardive dyskinesia | VMAT2 (protein) | deutetrabenazine (pharmacologic / small_molecule) | A- | [28446646](https://pubmed.ncbi.nlm.nih.gov/28446646/) |
| Heart failure with reduced ejection fraction | SGLT2 (protein) | empagliflozin (pharmacologic / small_molecule) | A | [32865377](https://pubmed.ncbi.nlm.nih.gov/32865377/) |
| Hypertriglyceridemia with cardiovascular risk | Triglyceride-rich lipoprotein metabolism (pathway) | icosapent ethyl (pharmacologic / small_molecule) | A | [30415628](https://pubmed.ncbi.nlm.nih.gov/30415628/) |
| Nonalcoholic steatohepatitis with liver fibrosis | THR-beta (protein) | resmetirom (pharmacologic / small_molecule) | A | [38324483](https://pubmed.ncbi.nlm.nih.gov/38324483/) |
| Familial chylomicronemia syndrome | APOC3 mRNA (rna) | volanesorsen (pharmacologic / ASO) | A- | [31390500](https://pubmed.ncbi.nlm.nih.gov/31390500/) |
| RET fusion-positive NSCLC | RET (protein) | selpercatinib (pharmacologic / small_molecule) | A | [37870973](https://pubmed.ncbi.nlm.nih.gov/37870973/) |
| ALK-positive NSCLC | ALK (protein) | lorlatinib (pharmacologic / small_molecule) | A | [33207094](https://pubmed.ncbi.nlm.nih.gov/33207094/) |
| Relapsed/refractory FLT3-mutated AML | FLT3 (protein) | gilteritinib (pharmacologic / small_molecule) | A | [31665578](https://pubmed.ncbi.nlm.nih.gov/31665578/) |
| Tenosynovial giant cell tumor | CSF1R (protein) | pexidartinib (pharmacologic / small_molecule) | A- | [31229240](https://pubmed.ncbi.nlm.nih.gov/31229240/) |
| HIV-1 prevention | HIV-1 integrase (protein) | cabotegravir (pharmacologic / small_molecule) | A | [34379922](https://pubmed.ncbi.nlm.nih.gov/34379922/) |
| CMV prophylaxis after allogeneic HCT | CMV terminase complex (protein) | letermovir (pharmacologic / small_molecule) | A | [29211658](https://pubmed.ncbi.nlm.nih.gov/29211658/) |
| Hemophilia A or B without inhibitors | TFPI (protein) | marstacimab (pharmacologic / antibody) | A- | [40608864](https://pubmed.ncbi.nlm.nih.gov/40608864/) |
| Primary hyperoxaluria type 1 | HAO1 mRNA (rna) | lumasiran (pharmacologic / siRNA) | A- | [33789010](https://pubmed.ncbi.nlm.nih.gov/33789010/) |

**Counts after v22:** papers 50,636 · triples 243 · benchmark anchors 34 · candidates 1,338 · queries 78 · methods 5 · paper_triples 246.

The v22 grade split is **A 12, A- 7, B+ 1**. The additions do **not** create a second A+; the only A+ remains **IPF → TNIK → rentosertib (ISM001-055)**, PMID 40461817.
