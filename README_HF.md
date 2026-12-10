---
pretty_name: Disease–Target–Intervention Literature Corpus v18
license: cc-by-4.0
language:
- en
tags:
- biomedical
- drug-repurposing
- disease-target-drug
- disease-target-intervention
- literature-mining
- evidence-grading
- benchmark-anchors
- sqlite
size_categories:
- 10K<n<100K
configs:
- config_name: papers
  data_files: data/papers_v18.csv
- config_name: triples
  data_files: data/triples_v18.csv
- config_name: anchors
  data_files: data/benchmark_anchors_v18.csv
- config_name: candidates
  data_files: data/candidates_v18.csv
- config_name: queries
  data_files: data/queries_v18.csv
- config_name: methods
  data_files: data/methods_v18.csv
---

# Disease–Target–Intervention Literature Corpus v18

> **Snapshot: 2026-12-10** · **50,556 unique papers** · **163 curated triples** (63 drug + 100 intervention) · **34 benchmark anchors** · **1,338 auto-nominated candidates**
>
> v18 keeps the v17 paper pool and adds 20 **phase-3 cardiometabolic, renal, respiratory, immunologic, hematologic, and neurologic** intervention rows. `drug` remains as a legacy column for compatibility. **Paper count is not triple count; approval is not computational discovery.**

[![Papers](https://img.shields.io/badge/papers-50%2C556-blue)](#what-is-inside)
[![Curated](https://img.shields.io/badge/curated%20triples-163-green)](#curated-triples-163-total-63-v13--20-v14--20-v15--20-v16--20-v17--20-v18)
[![Anchors](https://img.shields.io/badge/benchmark%20anchors-34-purple)](#benchmark-anchors-34)
[![Candidates](https://img.shields.io/badge/auto%20candidates-1%2C338-orange)](#auto-nominated-candidates)
[![License](https://img.shields.io/badge/data-CC%20BY%204.0-lightgrey)](LICENSE)

## The one-paragraph result

This repository is a **literature-scale paper pool plus a manually curated evidence layer** for computational disease–target–intervention discovery: 163 paper-backed triples, plus 34 benchmark anchors for textbook, label, combination, and target-less claims. It answers a narrow question: *which papers actually connect a specific disease, a specific target, a specific intervention, and a computational or data-driven discovery method?*

The honest answer is still:

> **Only one triad reaches A+ end-to-end evidence: IPF → TNIK → rentosertib (ISM001-055), PMID 40461817, DOI 10.1038/s41591-025-03743-2.** Generative AI target discovery → generative chemistry → preclinical validation → randomized phase 2a.

Everything else is earlier-stage, preclinical, Mendelian-randomization, network-pharmacology, in-silico, or clinical-translation evidence. v18 adds 20 **phase-3 cardiometabolic, renal, respiratory, immunologic, hematologic, and neurologic** rows, but none is A+: they demonstrate the breadth of the intervention space, not 20 new AI-discovered targets. The **1,338 candidates are nominations, not validated triples**. Do not treat abstract co-occurrence as a finding.

## Version history

| Version | Papers | Curated | Auto candidates | Note |
|---|---:|---:|---:|---|
| v2 | 30 | 30 | — | hand-curated seed set |
| v3 | 4,070 | 35 | 68 | first large corpus + seen-index |
| v4 | 13,037 | 35 | 314 | broader disease queries |
| v5 | 18,840 | 35 | 473 | 10 disease domains |
| v6 | 22,204 | 35 | 565 | added cardio / resp / GI / psych / eye / skin / renal / rare / bone / aging |
| v7 | 27,178 | 35 | 688 | pages 3–4 of the same 10 domains |
| v8 | 31,899 | 35 | 854 | infectious / NTD / pediatric / women / urology / hep-GI / neuro / heme / derm / eye-ENT / oral / rare |
| v9 | 36,104 | 43 | 978 | pain / sleep / addiction / allergy-autoimmune / critical care / geriatric / endocrine / cardio / resp / bone / derm / rare-metabolic |
| v10 | 44,139 | 51 | 1,212 | heme / lymphoma / functional GI / hepatobiliary / inflammatory skin / women's health / cardiomyopathy / ILD / movement disorders / emerging infections / fungal / rare genetic / ENT-eye / sarcoma |
| v11 | 44,139 | 51 | 1,212 | first cardinality-aware anchor table: 20 rows, including the 咳特灵 split |
| v12 | 44,139 | 51 | 1,212 | anchor table expanded to 34 rows: Asmeton split + 8 common monotherapies + 2 negatives |
| **v13** | **50,456** | **63** | **1,338** | **6,305 recent papers + 12 PubMed-verified clinical-translation triples in rare/genetic disease** |
| **v14** | **50,476** | **83** | **1,338** | **20 non-drug/new-modality rows + intervention schema (`intervention`, `computational_role`, `validation_boundary`); `drug` kept as legacy** |
| v15 | 50,496 | 103 | 1,338 | 20 modality-breadth rows: bispecifics, ADCs, radioligands, AAV gene replacement, ASO, neuromodulation, lifestyle; `gene_therapy` added as a type |
| v16 | 50,516 | 123 | 1,338 | 20 cell-therapy, vaccine, enzyme-replacement, device, microbiome, and transplant rows; `vaccine` and `microbiome_therapy` added as types |
| v17 | 50,536 | 143 | 1,338 | 20 anti-amyloid, bispecific, ADC, oncolytic-virus, cancer-vaccine, enzyme-replacement, and ASO/siRNA rows; `oncolytic_virus` added as a type |
| **v18** | **50,556** | **163** | **1,338** | **20 phase-3 cardiometabolic, renal, respiratory, immunologic, hematologic, and neurologic rows; `antibody_fragment` added as a modality** |

> **Anchors are separate from the 163 paper-backed triples.** v18 keeps 8 approved-drug anchors, 19 textbook/label rows, 2 component-level combinations, and 5 negative rows. They are counted separately from `triples` and candidates. The anchor table keeps the intervention columns, but v18 adds no new anchor.

## v14 expansion: disease–target–intervention (2026-12-10)

`curated_v14.py` · `build_v14_db.py` · `data/triples_v14.csv` · `data/benchmark_anchors_v14.csv`

v14 does not rebuild the corpus. It copies the v13 SQLite database and adds an intervention layer to the existing tables:

- `intervention` is the canonical third element. `drug` remains as a **legacy compatibility column**, populated for v13 rows and `NULL` for non-drug v14 rows.
- `intervention_type`: `pharmacologic`, `targeted_degrader`, `rna_therapeutic`, `gene_editing`, `cell_gene_therapy`, `clinical_procedure`, `behavioral_lifestyle`, `herbal`.
- `intervention_modality`: `small_molecule`, `antibody`, `PROTAC`, `molecular_glue`, `siRNA`, `ASO`, `ex_vivo_CRISPR`, `in_vivo_CRISPR`, `CAR_T`, `resection`, `microwave_ablation`, `MRgFUS`, `cryoballoon_ablation`, `personalized_diet_program`, `digital_CBT_I`, and others.
- `target_entity_type` is a coarse ontology (`protein`, `rna`, `dna`, `pathway`, `cell_state`, `tissue`, `organ`, `anatomical_region`, `physiological_process`, `behavioral_construct`, `none`); `target_type` keeps the finer v13 value.
- `computational_role` and `validation_boundary` are deliberately separate. A row can have a computational role with only in-silico validation, or a clinical validation with no computational contribution.
- `components_json` records what a binary pair would hide: PROTAC E3 ligase, siRNA delivery, CRISPR cargo/delivery, CAR costimulatory domain, or procedure target.

**Counts after v14:** papers 50,476 · triples 83 · benchmark anchors 34 · candidates 1,338 · queries 78 · methods 5 · paper_triples 86. The 20 new rows have `curation_status='curated_v14'`; the 63 v13 rows are backfilled with best-effort legacy mapping and keep their original `grade` and evidence text.

| # | Disease | Target (entity) | Intervention (type / modality) | Grade | Validation boundary | PMID |
|---|---|---|---|---|---|---|
| 64 | mCRPC | AR (protein) | bavdegalutamide / ARV-110 (targeted_degrader / PROTAC) | B+ | prospective_clinical | [42854175](https://pubmed.ncbi.nlm.nih.gov/42854175/) |
| 65 | ER+/HER2− advanced breast cancer | ESR1 (protein) | vepdegestrant / ARV-471 (targeted_degrader / PROTAC) | A- | randomized | [40454645](https://pubmed.ncbi.nlm.nih.gov/40454645/) |
| 66 | Relapsed/refractory multiple myeloma | IKZF1/IKZF3 (protein) | mezigdomide / CC-92480 (targeted_degrader / molecular_glue) | B+ | prospective_clinical | [37646702](https://pubmed.ncbi.nlm.nih.gov/37646702/) |
| 67 | HS and atopic dermatitis | IRAK4 (protein) | KT-474 / SAR444656 (targeted_degrader / PROTAC) | B | prospective_clinical | [37957373](https://pubmed.ncbi.nlm.nih.gov/37957373/) |
| 68 | Hypercholesterolemia | PCSK9 mRNA (rna) | inclisiran (rna_therapeutic / siRNA) | A | regulatory_approval | [32187462](https://pubmed.ncbi.nlm.nih.gov/32187462/) |
| 69 | Acute intermittent porphyria | ALAS1 mRNA (rna) | givosiran (rna_therapeutic / siRNA) | A | regulatory_approval | [32521132](https://pubmed.ncbi.nlm.nih.gov/32521132/) |
| 70 | SOD1-ALS | SOD1 mRNA (rna) | tofersen (rna_therapeutic / ASO) | B+ | prospective_clinical | [36129998](https://pubmed.ncbi.nlm.nih.gov/36129998/) |
| 71 | Mild Alzheimer's disease | MAPT mRNA (rna) | BIIB080 (rna_therapeutic / ASO) | B | prospective_clinical | [37902726](https://pubmed.ncbi.nlm.nih.gov/37902726/) |
| 72 | Severe sickle cell disease | BCL11A erythroid enhancer (dna) | exa-cel (gene_editing / ex vivo CRISPR) | A- | regulatory_approval | [38661449](https://pubmed.ncbi.nlm.nih.gov/38661449/) |
| 73 | ATTR cardiomyopathy | TTR gene (dna) | nex-z / NTLA-2002 (gene_editing / in vivo CRISPR) | B+ | prospective_clinical | [39555828](https://pubmed.ncbi.nlm.nih.gov/39555828/) |
| 74 | CEP290-associated LCA10 | CEP290 IVS26 (dna) | EDIT-101 (gene_editing / in vivo CRISPR) | B | prospective_clinical | [38709228](https://pubmed.ncbi.nlm.nih.gov/38709228/) |
| 75 | Relapsed/refractory B-ALL | CD19 (protein) | tisagenlecleucel (cell_gene_therapy / CAR-T) | A | regulatory_approval | [29385370](https://pubmed.ncbi.nlm.nih.gov/29385370/) |
| 76 | Refractory large B-cell lymphoma | CD19 (protein) | axicabtagene ciloleucel (cell_gene_therapy / CAR-T) | A | regulatory_approval | [30518502](https://pubmed.ncbi.nlm.nih.gov/30518502/) |
| 77 | Relapsed/refractory multiple myeloma | BCMA (protein) | idecabtagene vicleucel (cell_gene_therapy / CAR-T) | A | regulatory_approval | [33626253](https://pubmed.ncbi.nlm.nih.gov/33626253/) |
| 78 | Drug-resistant temporal lobe epilepsy | Epileptogenic zone / MTS (tissue) | anterior temporal lobectomy (clinical_procedure / resection) | A- | randomized | [31237346](https://pubmed.ncbi.nlm.nih.gov/31237346/) |
| 79 | Hepatocellular carcinoma | Tumor tissue (tissue) | microwave ablation (clinical_procedure / thermal ablation) | B | retrospective_clinical | [38102029](https://pubmed.ncbi.nlm.nih.gov/38102029/) |
| 80 | Medication-refractory essential tremor | VIM thalamus (anatomical_region) | MRI-guided focused ultrasound thalamotomy (clinical_procedure / MRgFUS) | A | randomized | [27557301](https://pubmed.ncbi.nlm.nih.gov/27557301/) |
| 81 | Drug-refractory paroxysmal AF | Pulmonary vein ostia (anatomical_region) | cryoballoon catheter ablation (clinical_procedure / cryoablation) | A | randomized | [27042964](https://pubmed.ncbi.nlm.nih.gov/27042964/) |
| 82 | Cardiometabolic risk / T2D | Postprandial glucose and triglyceride response (physiological_process) | personalized nutrition program (behavioral_lifestyle / personalized diet) | B+ | randomized | [38714898](https://pubmed.ncbi.nlm.nih.gov/38714898/) |
| 83 | Chronic insomnia | Sleep behavior / insomnia severity (behavioral_construct) | CBT-I (behavioral_lifestyle / digital CBT-I) | B | retrospective_clinical | [38300822](https://pubmed.ncbi.nlm.nih.gov/38300822/) |

The non-drug rows are not uniformly “positive.” The caveats matter:

- **Vepdegestrant** PFS benefit was significant in the ESR1-mutant subgroup, not the full randomized population (overall P=0.07). It is A-, not A.
- **Tofersen** did not meet the phase 3 primary clinical endpoint; approval and later evidence rely heavily on SOD1/NfL biomarkers. It is B+, not A.
- **Exa-cel** is a single-arm phase 3 study, not a randomized controlled trial.
- **Nex-z, EDIT-101, KT-474, and BIIB080** are early-phase, small-sample studies; BIIB080 reports biomarker effects, not clinical efficacy.
- **The three CAR-T rows** are single-arm registrational studies, not randomized trials.
- **Epilepsy surgery** is a Cochrane review whose included RCTs are of moderate to very low quality; “randomized” here is a boundary label, not a quality claim.
- **HCC microwave ablation** is a single-centre retrospective series of 791 procedures.
- **Personalized diet** improved triglycerides and some secondary outcomes, but not LDL-C, at 18 weeks.
- **CBT-I ML** is a response-prediction model (test AUC 0.60), not a therapeutic-efficacy trial and not externally replicated.

For the 20 new rows, `computational_role` is mostly `none` because the cited papers are clinical trials or procedure studies, not computational design papers. The three exceptions are deliberate and narrow: epilepsy surgery (`outcome_prediction`, multivariable prognostic models), personalized diet (`treatment_matching`), and CBT-I (`outcome_prediction`). This is the point of separating `computational_role` from `validation_boundary`: a clinically validated intervention can have no computational discovery claim, and a computational model can have only retrospective validation.


## v15 expansion: modality breadth (2026-12-10)

`curated_v15.py` · `build_v15_db.py` · `data/triples_v15.csv` · `data/benchmark_anchors_v15.csv`

v15 is additive on v14: it copies the v14 SQLite database, keeps all 83 existing triples and all 34 anchors, and inserts 20 PubMed-verified intervention rows. No corpus rebuild was performed. The 20 papers are in `corpus/corpus_v15_additions.jsonl`; the DB is `disease_target_drug_v15.db`.

The batch deliberately fills modality gaps that v14 left thin:

| Modality family | Rows | Examples |
|---|---:|---|
| Bispecific antibodies / T-cell engagers | 4 | emicizumab, blinatumomab, amivantamab, mosunetuzumab |
| Antibody-drug conjugates | 3 | trastuzumab deruxtecan, sacituzumab govitecan, enfortumab vedotin |
| Radioligands | 2 | Lu-177-PSMA-617, Lu-177-DOTATATE |
| AAV gene replacement | 4 | etranacogene dezaparvovec, onasemnogene abeparvovec, voretigene neparvovec, valoctocogene roxaparvovec |
| Antisense oligonucleotides | 3 | eteplirsen, nusinersen, inotersen |
| Neuromodulation | 2 | STN-DBS for Parkinson's disease, responsive neurostimulation for focal epilepsy |
| Behavioral / lifestyle | 2 | DASH dietary pattern, exercise-based cardiac rehabilitation |

Two schema notes:

- `gene_therapy` is a **new `intervention_type`**, distinct from v14 `gene_editing`. These rows replace a missing or defective gene; they do not edit the genome.
- New `intervention_modality` values include `bispecific_antibody`, `bispecific_T_cell_engager`, `antibody_drug_conjugate`, `radioligand`, `AAV_gene_therapy`, `DASH_diet`, `exercise_program`, `deep_brain_stimulation`, and `responsive_neurostimulation`.

| # | Disease | Target (entity) | Intervention (type / modality) | Grade | Validation boundary | PMID |
|---|---|---|---|---|---|---|
| 84 | Hemophilia A with inhibitors | FIXa/FX (protein) | emicizumab (pharmacologic / bispecific_antibody) | A | randomized | [28691557](https://pubmed.ncbi.nlm.nih.gov/28691557/) |
| 85 | Relapsed/refractory B-ALL | CD19 (protein) | blinatumomab (pharmacologic / bispecific_T_cell_engager) | A | randomized | [28249141](https://pubmed.ncbi.nlm.nih.gov/28249141/) |
| 86 | EGFR exon 20 insertion NSCLC | EGFR/MET (protein) | amivantamab (pharmacologic / bispecific_antibody) | A | randomized | [37870976](https://pubmed.ncbi.nlm.nih.gov/37870976/) |
| 87 | Relapsed/refractory follicular lymphoma | CD20 (protein) | mosunetuzumab (pharmacologic / bispecific_antibody) | A- | prospective_clinical | [35803286](https://pubmed.ncbi.nlm.nih.gov/35803286/) |
| 88 | HER2-low metastatic breast cancer | HER2 (protein) | trastuzumab deruxtecan (pharmacologic / antibody_drug_conjugate) | A | randomized | [35665782](https://pubmed.ncbi.nlm.nih.gov/35665782/) |
| 89 | Metastatic TNBC | TROP2 (protein) | sacituzumab govitecan (pharmacologic / antibody_drug_conjugate) | A | randomized | [33882206](https://pubmed.ncbi.nlm.nih.gov/33882206/) |
| 90 | Advanced urothelial carcinoma | Nectin-4 (protein) | enfortumab vedotin (pharmacologic / antibody_drug_conjugate) | A | randomized | [33577729](https://pubmed.ncbi.nlm.nih.gov/33577729/) |
| 91 | mCRPC | PSMA (protein) | Lu-177-PSMA-617 (pharmacologic / radioligand) | A | randomized | [34161051](https://pubmed.ncbi.nlm.nih.gov/34161051/) |
| 92 | Midgut neuroendocrine tumor | SSTR2 (protein) | Lu-177-DOTATATE (pharmacologic / radioligand) | A | randomized | [28076709](https://pubmed.ncbi.nlm.nih.gov/28076709/) |
| 93 | Hemophilia B | F9 (dna) | etranacogene dezaparvovec (gene_therapy / AAV_gene_therapy) | A | regulatory_approval | [41358585](https://pubmed.ncbi.nlm.nih.gov/41358585/) |
| 94 | Infantile-onset SMA | SMN1 (dna) | onasemnogene abeparvovec (gene_therapy / AAV_gene_therapy) | A- | regulatory_approval | [33743238](https://pubmed.ncbi.nlm.nih.gov/33743238/) |
| 95 | RPE65-mediated inherited retinal dystrophy | RPE65 (dna) | voretigene neparvovec (gene_therapy / AAV_gene_therapy) | A | randomized | [28712537](https://pubmed.ncbi.nlm.nih.gov/28712537/) |
| 96 | Severe hemophilia A | F8 (dna) | valoctocogene roxaparvovec (gene_therapy / AAV_gene_therapy) | A- | regulatory_approval | [35294811](https://pubmed.ncbi.nlm.nih.gov/35294811/) |
| 97 | DMD amenable to exon 51 skipping | DMD exon 51 (rna) | eteplirsen (rna_therapeutic / ASO) | B | regulatory_approval | [23907995](https://pubmed.ncbi.nlm.nih.gov/23907995/) |
| 98 | Infantile-onset SMA | SMN2 (rna) | nusinersen (rna_therapeutic / ASO) | A | randomized | [29091570](https://pubmed.ncbi.nlm.nih.gov/29091570/) |
| 99 | hATTR with polyneuropathy | TTR (rna) | inotersen (rna_therapeutic / ASO) | A | randomized | [29972757](https://pubmed.ncbi.nlm.nih.gov/29972757/) |
| 100 | Hypertension | Blood pressure (physiological_process) | DASH dietary pattern (behavioral_lifestyle / DASH_diet) | A | randomized | [9099655](https://pubmed.ncbi.nlm.nih.gov/9099655/) |
| 101 | Coronary heart disease | Exercise capacity (physiological_process) | exercise-based cardiac rehabilitation (behavioral_lifestyle / exercise_program) | A | randomized | [36746187](https://pubmed.ncbi.nlm.nih.gov/36746187/) |
| 102 | Parkinson's disease | STN (anatomical_region) | STN-DBS (clinical_procedure / deep_brain_stimulation) | B+ | prospective_clinical | [40952750](https://pubmed.ncbi.nlm.nih.gov/40952750/) |
| 103 | Drug-resistant focal epilepsy | Seizure focus (tissue) | responsive neurostimulation (clinical_procedure / responsive_neurostimulation) | A- | randomized | [21917777](https://pubmed.ncbi.nlm.nih.gov/21917777/) |

**Counts after v15:** papers 50,496 · triples 103 · benchmark anchors 34 · candidates 1,338 · queries 78 · methods 5 · paper_triples 106. The 20 new rows have `curation_status='curated_v15'`; `drug` is `NULL` for all of them.

The grade distribution is not a quality ranking of modalities. It reflects the cited evidence:

- **A** rows are randomized phase 3 trials, a randomized feeding trial, or a meta-analysis of randomized trials. This includes the three ADCs (T-DXd, sacituzumab govitecan, enfortumab vedotin), both radioligands, emicizumab, blinatumomab, amivantamab, voretigene, nusinersen, inotersen, DASH, and exercise-based cardiac rehabilitation.
- **A-** rows are strong but not fully randomized: mosunetuzumab (single-arm phase 2), onasemnogene abeparvovec (single-arm phase 3), valoctocogene roxaparvovec (single-arm phase 3), and responsive neurostimulation (randomized blinded period, then open-label).
- **B+** is STN-DBS: the 5-year paper is open-label follow-up of a randomized sham-controlled trial; only the first 12 weeks were randomized.
- **B** is eteplirsen: small double-blind trial, modest dystrophin increase, accelerated approval on a surrogate endpoint.

For all 20 v15 rows, `computational_role='none'`. This is deliberate. The cited papers are clinical, regulatory, or guideline evidence; none reports a computational target-discovery, molecule-design, or patient-selection pipeline. The expansion tests whether the schema can represent **non-computational clinical evidence** without inflating it into an AI-discovery claim.

Two semantic cautions:

- **Gene-therapy targets are replacement targets.** `F9`, `SMN1`, `RPE65`, and `F8` are the missing genes being supplied, not conventional inhibitory drug targets. Do not collapse them into the same target class as a kinase or receptor without reading `intervention_modality` and `components_json`.
- **Behavioral and procedural targets are coarse by design.** `Blood pressure`, `exercise capacity`, `STN`, and `seizure focus` are physiological or anatomical constructs, not molecular entities. They are useful for coverage and evaluation, but they are not equivalent to a protein target.

## v16 expansion: cell therapy, vaccines, enzymes, devices, and transplant (2026-12-10)

`curated_v16.py` · `fetch_v16.py` · `build_v16_db.py` · `data/triples_v16.csv`

v16 is additive on v15: it copies the v15 SQLite database, keeps all 103 existing triples and all 34 anchors, and inserts 20 PubMed-verified intervention rows. No corpus rebuild was performed. The 20 papers are in `corpus/corpus_v16_additions.jsonl`; the DB is `disease_target_drug_v16.db`.

The batch fills a second set of modality gaps:

| Modality family | Rows | Examples |
|---|---:|---|
| Cell therapy (CAR-T, TIL, TCR-T, allogeneic HSCT, stem-cell islets) | 5 | ciltacabtagene autoleucel, lifileucel, afamitresgene autoleucel, allogeneic HCT, zimislecel |
| Prophylactic vaccines | 4 | bivalent HPV16/18 vaccine, mRNA-1273, BNT162b2, recombinant zoster vaccine |
| Therapeutic autologous cell vaccine | 1 | sipuleucel-T |
| Enzyme replacement | 4 | imiglucerase, alglucosidase alfa, idursulfase, elosulfase alfa |
| Alpha-emitting radioligand | 1 | radium-223 dichloride |
| Microbiome therapy | 1 | fecal microbiota transplantation |
| Transcatheter valve, implantable devices, positive airway pressure | 4 | TAVR, LVAD, cochlear implantation, CPAP |

Three schema notes:

- `vaccine` and `microbiome_therapy` are **new `intervention_type` values**. They keep prophylactic vaccines and donor-microbiota therapy distinct from small molecules and engineered cells.
- New `intervention_modality` values include `TIL`, `TCR_T`, `VLP_vaccine`, `mRNA_vaccine`, `subunit_vaccine`, `autologous_cell_vaccine`, `enzyme_replacement`, `fecal_microbiota_transplant`, `transcatheter_valve_replacement`, `implantable_device`, `positive_airway_pressure`, `allogeneic_HSCT`, and `stem_cell_derived_islet`.
- `microbiome` is a new `target_entity_type`. It is the only honest way to represent a donor microbial community; forcing it into `tissue` or `protein` would hide the mechanism.

| # | Disease | Target (entity) | Intervention (type / modality) | Grade | Validation boundary | PMID |
|---|---|---|---|---|---|---|
| 104 | Relapsed/refractory multiple myeloma | BCMA (protein) | ciltacabtagene autoleucel (cell_gene_therapy / CAR_T) | A- | prospective_clinical | [34175021](https://pubmed.ncbi.nlm.nih.gov/34175021/) |
| 105 | Advanced melanoma after checkpoint inhibitor progression | Tumor antigens, multiple (protein) | lifileucel (cell_gene_therapy / TIL) | A- | prospective_clinical | [36600653](https://pubmed.ncbi.nlm.nih.gov/36600653/) |
| 106 | Advanced synovial sarcoma / myxoid round cell liposarcoma | MAGE-A4 (protein) | afamitresgene autoleucel (cell_gene_therapy / TCR_T) | A- | prospective_clinical | [38554725](https://pubmed.ncbi.nlm.nih.gov/38554725/) |
| 107 | Cervical cancer prevention (HPV16/18) | HPV16/18 L1 capsid protein (protein) | bivalent HPV16/18 vaccine (vaccine / VLP_vaccine) | A | randomized | [17602732](https://pubmed.ncbi.nlm.nih.gov/17602732/) |
| 108 | COVID-19 | SARS-CoV-2 spike protein (protein) | mRNA-1273 (vaccine / mRNA_vaccine) | A | randomized | [33378609](https://pubmed.ncbi.nlm.nih.gov/33378609/) |
| 109 | COVID-19 | SARS-CoV-2 spike protein (protein) | BNT162b2 (vaccine / mRNA_vaccine) | A | randomized | [33301246](https://pubmed.ncbi.nlm.nih.gov/33301246/) |
| 110 | Herpes zoster | VZV glycoprotein E (protein) | recombinant zoster vaccine (vaccine / subunit_vaccine) | A | randomized | [25916341](https://pubmed.ncbi.nlm.nih.gov/25916341/) |
| 111 | Metastatic castration-resistant prostate cancer | Prostatic acid phosphatase (protein) | sipuleucel-T (vaccine / autologous_cell_vaccine) | A | randomized | [20818862](https://pubmed.ncbi.nlm.nih.gov/20818862/) |
| 112 | Gaucher disease type 1 | Glucocerebrosidase (protein) | imiglucerase (pharmacologic / enzyme_replacement) | A- | randomized | [25812601](https://pubmed.ncbi.nlm.nih.gov/25812601/) |
| 113 | Infantile-onset Pompe disease | Acid alpha-glucosidase (protein) | alglucosidase alfa (pharmacologic / enzyme_replacement) | B+ | prospective_clinical | [38425665](https://pubmed.ncbi.nlm.nih.gov/38425665/) |
| 114 | Mucopolysaccharidosis type II (Hunter syndrome) | Iduronate-2-sulfatase (protein) | idursulfase (pharmacologic / enzyme_replacement) | A- | randomized | [26845288](https://pubmed.ncbi.nlm.nih.gov/26845288/) |
| 115 | Mucopolysaccharidosis type IVA (Morquio A syndrome) | N-acetylgalactosamine-6-sulfatase (protein) | elosulfase alfa (pharmacologic / enzyme_replacement) | B+ | randomized | [25284089](https://pubmed.ncbi.nlm.nih.gov/25284089/) |
| 116 | mCRPC with bone metastases | Bone metastatic microenvironment (tissue) | radium-223 dichloride (pharmacologic / radioligand) | A | randomized | [23863050](https://pubmed.ncbi.nlm.nih.gov/23863050/) |
| 117 | Recurrent *Clostridioides difficile* infection | Gut microbiota (microbiome) | fecal microbiota transplantation (microbiome_therapy / fecal_microbiota_transplant) | A | randomized | [37096495](https://pubmed.ncbi.nlm.nih.gov/37096495/) |
| 118 | Severe aortic stenosis, surgical candidates excluded | Aortic valve (anatomical_region) | transcatheter aortic valve replacement (clinical_procedure / transcatheter_valve_replacement) | A | randomized | [22443478](https://pubmed.ncbi.nlm.nih.gov/22443478/) |
| 119 | End-stage heart failure, transplant-ineligible | Left ventricular pump function (physiological_process) | left ventricular assist device (clinical_procedure / implantable_device) | A | randomized | [11794191](https://pubmed.ncbi.nlm.nih.gov/11794191/) |
| 120 | Unilateral severe-to-profound sensorineural hearing loss | Auditory nerve / cochlea (anatomical_region) | cochlear implantation (clinical_procedure / implantable_device) | B+ | retrospective_clinical | [27232073](https://pubmed.ncbi.nlm.nih.gov/27232073/) |
| 121 | Obstructive sleep apnea with cardiovascular risk | Upper airway collapse (anatomical_region) | continuous positive airway pressure (clinical_procedure / positive_airway_pressure) | B+ | randomized | [28697252](https://pubmed.ncbi.nlm.nih.gov/28697252/) |
| 122 | Intermediate-risk AML in first complete remission | Hematopoietic stem cells (tissue) | allogeneic hematopoietic cell transplantation (cell_gene_therapy / allogeneic_HSCT) | B+ | randomized | [36757706](https://pubmed.ncbi.nlm.nih.gov/36757706/) |
| 123 | Type 1 diabetes with severe hypoglycemia risk | Pancreatic islet beta cells (tissue) | zimislecel / VX-880 (cell_gene_therapy / stem_cell_derived_islet) | B+ | prospective_clinical | [40544428](https://pubmed.ncbi.nlm.nih.gov/40544428/) |

**Counts after v16:** papers 50,516 · triples 123 · benchmark anchors 34 · candidates 1,338 · queries 78 · methods 5 · paper_triples 126. The 20 new rows have `curation_status='curated_v16'`; `drug` is `NULL` for all of them.

The v16 grade split is A 9, A- 5, B+ 6. The additions do **not** create a second A+:

- **A** rows are randomized phase 3 trials or randomized trials with a hard clinical endpoint: the HPV, mRNA-1273, BNT162b2, and RZV vaccines, sipuleucel-T, radium-223, FMT, TAVR, and LVAD.
- **A-** rows are strong but not fully randomized: ciltacabtagene, lifileucel, and afamitresgene are single-arm registrational studies; imiglucerase and idursulfase rest on Cochrane reviews of small RCTs with surrogate endpoints.
- **B+** rows include the alglucosidase meta-analysis (very low certainty), elosulfase (randomized but not powered for tertiary endpoints), cochlear implantation (observational evidence), CPAP (neutral cardiovascular result), allogeneic HCT (no overall survival benefit), and zimislecel (small phase 1/2 with two deaths).

For all 20 v16 rows, `computational_role='none'`. The cited papers are clinical, regulatory, or guideline evidence; none reports a computational target-discovery, molecule-design, or patient-selection pipeline. The expansion tests whether the schema can represent **non-computational clinical evidence** without inflating it into an AI-discovery claim.

Four semantic cautions:

- **Vaccine targets are pathogen antigens, not host targets.** HPV L1, SARS-CoV-2 spike, VZV gE, and PAP are immunogens. They should not be compared directly with a host kinase or receptor target.
- **Enzyme-replacement targets are replacement enzymes.** GBA, GAA, IDS, and GALNS are supplied because they are deficient; they are not inhibitory targets.
- **Device and procedure targets are anatomical or physiological constructs.** Aortic valve, auditory nerve, upper airway, cardiac output, hematopoietic stem cells, and islet beta cells are coarse by design.
- **FMT is a community-level intervention.** Its target is the donor gut microbiota, not a single molecule. CPAP and allogeneic HCT are deliberately retained as neutral/negative evidence; grade reflects evidence quality, not effect direction.


## v17 expansion: advanced molecular therapeutics (2026-12-10)

`curated_v17.py` · `fetch_v17.py` · `build_v17_db.py` · `data/triples_v17.csv`

v17 is additive on v16: it copies the v16 SQLite database, keeps all 123 existing triples and all 34 anchors, and inserts 20 PubMed-verified intervention rows. No corpus rebuild was performed. The 20 papers are in `corpus/corpus_v17_additions.jsonl`; the DB is `disease_target_drug_v17.db`.

The batch covers advanced molecular therapeutics that were still missing or thin:

| Modality family | Rows | Interventions |
|---|---:|---|
| Anti-amyloid antibodies | 2 | lecanemab, donanemab |
| T-cell-redirecting bispecifics | 4 | teclistamab, talquetamab, glofitamab, tarlatamab |
| Antibody-drug conjugates | 3 | T-DM1, brentuximab vedotin, mirvetuximab soravtansine |
| Oncolytic virus | 1 | talimogene laherparepvec (T-VEC) |
| Therapeutic cancer vaccines | 2 | mRNA-4157 plus pembrolizumab, DCVax-L |
| Enzyme replacement | 5 | agalsidase beta, laronidase, galsulfase, sebelipase alfa, asfotase alfa |
| ASO / siRNA | 3 | eplontersen, olezarsen, zilebesiran |

Schema notes:

- `oncolytic_virus` is a **new `intervention_type`**, distinct from `gene_therapy`, `vaccine`, and `pharmacologic`.
- New `intervention_modality` values are `oncolytic_virus`, `neoantigen_mRNA_vaccine`, and `dendritic_cell_vaccine`.
- No new columns and no new `target_entity_type`; the v14 intervention schema is reused.
- All 20 rows have `drug=NULL`. The canonical third element is `intervention`.

| # | Disease | Target (entity) | Intervention (type / modality) | Grade | Validation boundary | PMID |
|---|---|---|---|---|---|---|
| 124 | Early Alzheimer's disease | Amyloid beta protofibrils (protein) | lecanemab (pharmacologic / antibody) | A- | randomized | [36449413](https://pubmed.ncbi.nlm.nih.gov/36449413/) |
| 125 | Early symptomatic Alzheimer's disease | Amyloid beta plaques (protein) | donanemab (pharmacologic / antibody) | A- | randomized | [37459141](https://pubmed.ncbi.nlm.nih.gov/37459141/) |
| 126 | Relapsed/refractory multiple myeloma | BCMA (protein) | teclistamab (pharmacologic / bispecific_T_cell_engager) | A- | prospective_clinical | [35661166](https://pubmed.ncbi.nlm.nih.gov/35661166/) |
| 127 | Relapsed/refractory multiple myeloma | GPRC5D (protein) | talquetamab (pharmacologic / bispecific_T_cell_engager) | A- | prospective_clinical | [36507686](https://pubmed.ncbi.nlm.nih.gov/36507686/) |
| 128 | Relapsed/refractory diffuse large B-cell lymphoma | CD20 (protein) | glofitamab (pharmacologic / bispecific_T_cell_engager) | A- | prospective_clinical | [36507690](https://pubmed.ncbi.nlm.nih.gov/36507690/) |
| 129 | Previously treated small-cell lung cancer | DLL3 (protein) | tarlatamab (pharmacologic / bispecific_T_cell_engager) | A- | prospective_clinical | [37861218](https://pubmed.ncbi.nlm.nih.gov/37861218/) |
| 130 | HER2-positive early breast cancer with residual disease | HER2 (protein) | trastuzumab emtansine / T-DM1 (pharmacologic / antibody_drug_conjugate) | A | randomized | [30516102](https://pubmed.ncbi.nlm.nih.gov/30516102/) |
| 131 | Stage III/IV classic Hodgkin lymphoma | CD30 (protein) | brentuximab vedotin (pharmacologic / antibody_drug_conjugate) | A | randomized | [29224502](https://pubmed.ncbi.nlm.nih.gov/29224502/) |
| 132 | FR-alpha-positive platinum-resistant ovarian cancer | Folate receptor alpha (protein) | mirvetuximab soravtansine (pharmacologic / antibody_drug_conjugate) | A | randomized | [38055253](https://pubmed.ncbi.nlm.nih.gov/38055253/) |
| 133 | Unresectable stage IIIB-IV melanoma | Tumor cells, HSV-1 oncolysis (tissue) | talimogene laherparepvec / T-VEC (oncolytic_virus / oncolytic_virus) | A- | randomized | [26014293](https://pubmed.ncbi.nlm.nih.gov/26014293/) |
| 134 | Resected high-risk stage IIIB-IV melanoma | Tumor neoantigens, personalized (protein) | mRNA-4157 / V940 plus pembrolizumab (vaccine / neoantigen_mRNA_vaccine) | B+ | randomized | [38246194](https://pubmed.ncbi.nlm.nih.gov/38246194/) |
| 135 | Newly diagnosed glioblastoma | Tumor-associated antigens, autologous lysate (protein) | DCVax-L (vaccine / dendritic_cell_vaccine) | B | prospective_clinical | [36394838](https://pubmed.ncbi.nlm.nih.gov/36394838/) |
| 136 | Fabry disease with advanced organ involvement | Alpha-galactosidase A (protein) | agalsidase beta (pharmacologic / enzyme_replacement) | B+ | randomized | [17179052](https://pubmed.ncbi.nlm.nih.gov/17179052/) |
| 137 | Mucopolysaccharidosis type I | Alpha-L-iduronidase (protein) | laronidase (pharmacologic / enzyme_replacement) | A- | randomized | [15126990](https://pubmed.ncbi.nlm.nih.gov/15126990/) |
| 138 | Mucopolysaccharidosis type VI | Arylsulfatase B (protein) | galsulfase (pharmacologic / enzyme_replacement) | B+ | randomized | [34533215](https://pubmed.ncbi.nlm.nih.gov/34533215/) |
| 139 | Lysosomal acid lipase deficiency | Lysosomal acid lipase (protein) | sebelipase alfa (pharmacologic / enzyme_replacement) | A- | randomized | [26352813](https://pubmed.ncbi.nlm.nih.gov/26352813/) |
| 140 | Perinatal or infantile hypophosphatasia | TNSALP / ALPL (protein) | asfotase alfa (pharmacologic / enzyme_replacement) | B+ | prospective_clinical | [26529632](https://pubmed.ncbi.nlm.nih.gov/26529632/) |
| 141 | Hereditary transthyretin amyloidosis with polyneuropathy | TTR mRNA (rna) | eplontersen (rna_therapeutic / ASO) | B+ | prospective_clinical | [37768671](https://pubmed.ncbi.nlm.nih.gov/37768671/) |
| 142 | Familial chylomicronemia syndrome | APOC3 mRNA (rna) | olezarsen (rna_therapeutic / ASO) | A- | randomized | [38587247](https://pubmed.ncbi.nlm.nih.gov/38587247/) |
| 143 | Hypertension | AGT mRNA (rna) | zilebesiran (rna_therapeutic / siRNA) | B+ | prospective_clinical | [37467498](https://pubmed.ncbi.nlm.nih.gov/37467498/) |

**Counts after v17:** papers 50,536 · triples 143 · benchmark anchors 34 · candidates 1,338 · queries 78 · methods 5 · paper_triples 146. The 20 new rows have `curation_status='curated_v17'`; `drug` is `NULL` for all of them.

The v17 grade split is A 3, A- 10, B+ 6, B 1. The additions do **not** create a second A+:

- **A** rows are randomized phase 3 trials with a hard or practice-changing endpoint: KATHERINE (T-DM1), ECHELON-1 (brentuximab vedotin), and MIRASOL (mirvetuximab).
- **A-** rows include randomized phase 3 trials with surrogate or modest effects (lecanemab, donanemab, T-VEC, laronidase, sebelipase alfa, olezarsen) and single-arm registrational studies (teclistamab, talquetamab, glofitamab, tarlatamab).
- **B+** rows are randomized but negative or early (agalsidase beta, galsulfase, mRNA-4157), or open-label/externally controlled (asfotase alfa, eplontersen, zilebesiran).
- **B** is DCVax-L: a prospective externally controlled cohort, not a randomized comparison.

For all 20 v17 rows, `computational_role='none'`. The cited papers are clinical, regulatory, or trial evidence; none reports a computational target-discovery, molecule-design, or patient-selection pipeline. mRNA-4157 is an individualized neoantigen vaccine, but the cited paper reports the clinical outcome and does not detail the computational neoantigen-selection pipeline, so the row does not claim a computational role.

Four semantic cautions:

- **Anti-amyloid antibodies target aggregates, not a linear pathway.** Lecanemab binds soluble protofibrils; donanemab clears plaques. Their effect sizes are modest and ARIA is a class risk.
- **Bispecific and ADC targets are tumor antigens, not the cytotoxic payload.** BCMA, GPRC5D, CD20, DLL3, HER2, CD30, and FR-alpha are surface targets; the T-cell engager or payload is the mechanism.
- **Oncolytic virus and cancer-vaccine targets are cellular or polyclonal.** T-VEC depends on intralesional HSV-1 replication; DCVax-L uses autologous tumor lysate; mRNA-4157 uses a personalized neoantigen set. They are not single-molecule targets.
- **Enzyme-replacement targets are replacement enzymes.** GLA, IDUA, ARSB, LIPA, and TNSALP are supplied because they are deficient; they are not inhibitory targets.


## v18 expansion: phase-3 cardiometabolic, immunologic, hematologic, and neurologic therapeutics (2026-12-10)

`curated_v18.py` · `fetch_v18.py` · `build_v18_db.py` · `data/triples_v18.csv`

v18 is additive on v17: it copies the v17 SQLite database, keeps all 143 existing triples and all 34 anchors, and inserts 20 PubMed-verified intervention rows. No corpus rebuild was performed. The 20 papers are in `corpus/corpus_v18_additions.jsonl`; the DB is `disease_target_drug_v18.db`.

This batch targets major practice-changing therapies that were still missing, with an emphasis on randomized phase 3 evidence:

| Therapeutic area | Rows | Interventions |
|---|---:|---|
| Cardiometabolic / renal | 5 | semaglutide, dapagliflozin, finerenone, bempedoic acid, evinacumab |
| Cardiovascular | 1 | mavacamten |
| Respiratory / immunology | 4 | tezepelumab, bimekizumab, upadacitinib, risankizumab |
| Complement / hematology | 4 | iptacopan, pegcetacoplan, ravulizumab, sutimlimab |
| Neuromuscular / neuroimmunology | 6 | efgartigimod, rozanolixizumab, zilucoplan, ocrelizumab, ofatumumab, ublituximab |

Schema notes:

- No new columns and no new `intervention_type`; all 20 rows are `pharmacologic`.
- New `intervention_modality` value: `antibody_fragment` for efgartigimod; the other modalities reuse `antibody`, `small_molecule`, and `peptide`.
- All 20 rows have `target_entity_type='protein'`; `target_cardinality='multi'` only for mavacamten (cardiac myosin) and bimekizumab (IL-17A/IL-17F).
- All 20 rows have `drug=NULL`, `curation_status='curated_v18'`, `computational_role='none'`, and `validation_boundary='randomized'`.

| # | Disease | Target (entity) | Intervention (type / modality) | Grade | PMID |
|---|---|---|---|---|---|
| 144 | Obesity or overweight with a weight-related comorbidity | GLP-1 receptor (protein) | semaglutide (pharmacologic / peptide) | A | [33567185](https://pubmed.ncbi.nlm.nih.gov/33567185/) |
| 145 | Heart failure with reduced ejection fraction | SGLT2 (protein) | dapagliflozin (pharmacologic / small_molecule) | A | [31535829](https://pubmed.ncbi.nlm.nih.gov/31535829/) |
| 146 | Chronic kidney disease with type 2 diabetes | Mineralocorticoid receptor (protein) | finerenone (pharmacologic / small_molecule) | A | [33264825](https://pubmed.ncbi.nlm.nih.gov/33264825/) |
| 147 | Atherosclerotic cardiovascular disease or high risk, statin-intolerant | ATP citrate lyase (protein) | bempedoic acid (pharmacologic / small_molecule) | A | [36876740](https://pubmed.ncbi.nlm.nih.gov/36876740/) |
| 148 | Homozygous familial hypercholesterolemia | ANGPTL3 (protein) | evinacumab (pharmacologic / antibody) | A- | [32813947](https://pubmed.ncbi.nlm.nih.gov/32813947/) |
| 149 | Symptomatic obstructive hypertrophic cardiomyopathy | Cardiac myosin (protein, multi) | mavacamten (pharmacologic / small_molecule) | A- | [32871100](https://pubmed.ncbi.nlm.nih.gov/32871100/) |
| 150 | Severe uncontrolled asthma | TSLP (protein) | tezepelumab (pharmacologic / antibody) | A | [33979488](https://pubmed.ncbi.nlm.nih.gov/33979488/) |
| 151 | Moderate-to-severe plaque psoriasis | IL-17A/IL-17F (protein, multi) | bimekizumab (pharmacologic / antibody) | A- | [33891379](https://pubmed.ncbi.nlm.nih.gov/33891379/) |
| 152 | Moderate-to-severe atopic dermatitis | JAK1 (protein) | upadacitinib (pharmacologic / small_molecule) | A | [34023008](https://pubmed.ncbi.nlm.nih.gov/34023008/) |
| 153 | Moderately to severely active Crohn's disease | IL-23 p19 (protein) | risankizumab (pharmacologic / antibody) | A | [35644154](https://pubmed.ncbi.nlm.nih.gov/35644154/) |
| 154 | PNH with anemia despite anti-C5 therapy | Complement factor B (protein) | iptacopan (pharmacologic / small_molecule) | A- | [38477987](https://pubmed.ncbi.nlm.nih.gov/38477987/) |
| 155 | PNH with residual anemia on eculizumab | Complement C3 (protein) | pegcetacoplan (pharmacologic / peptide) | A- | [33730455](https://pubmed.ncbi.nlm.nih.gov/33730455/) |
| 156 | PNH, C5-inhibitor-experienced | Complement C5 (protein) | ravulizumab (pharmacologic / antibody) | A- | [30510079](https://pubmed.ncbi.nlm.nih.gov/30510079/) |
| 157 | Generalized myasthenia gravis, AChR-positive | FcRn (protein) | efgartigimod (pharmacologic / antibody_fragment) | A- | [34146511](https://pubmed.ncbi.nlm.nih.gov/34146511/) |
| 158 | Generalized myasthenia gravis, AChR- or MuSK-positive | FcRn (protein) | rozanolixizumab (pharmacologic / antibody) | A- | [37059507](https://pubmed.ncbi.nlm.nih.gov/37059507/) |
| 159 | Generalized myasthenia gravis, AChR-positive | Complement C5 (protein) | zilucoplan (pharmacologic / peptide) | A- | [37059508](https://pubmed.ncbi.nlm.nih.gov/37059508/) |
| 160 | Relapsing multiple sclerosis | CD20 (protein) | ocrelizumab (pharmacologic / antibody) | A | [28002679](https://pubmed.ncbi.nlm.nih.gov/28002679/) |
| 161 | Relapsing multiple sclerosis | CD20 (protein) | ofatumumab (pharmacologic / antibody) | A | [32757523](https://pubmed.ncbi.nlm.nih.gov/32757523/) |
| 162 | Relapsing multiple sclerosis | CD20 (protein) | ublituximab (pharmacologic / antibody) | A | [36001711](https://pubmed.ncbi.nlm.nih.gov/36001711/) |
| 163 | Cold agglutinin disease | Complement C1s (protein) | sutimlimab (pharmacologic / antibody) | A- | [35687757](https://pubmed.ncbi.nlm.nih.gov/35687757/) |

**Counts after v18:** papers 50,556 · triples 163 · benchmark anchors 34 · candidates 1,338 · queries 78 · methods 5 · paper_triples 166. The 20 new rows have `curation_status='curated_v18'`; `drug` is `NULL` for all of them.

The v18 grade split is **A 10, A- 10**. The additions do **not** create a second A+:

- **A** rows are randomized phase 3 trials with at least 500 participants and a positive primary result: semaglutide, dapagliflozin, finerenone, bempedoic acid, tezepelumab, upadacitinib, risankizumab, ocrelizumab, ofatumumab, and ublituximab.
- **A-** rows are randomized phase 3 trials that are smaller, open-label, noninferiority-only, or use a surrogate endpoint: evinacumab (65 patients; LDL-C), mavacamten (251; exercise composite), bimekizumab (478; PASI 90), iptacopan (open-label, 97), pegcetacoplan (open-label, 80), ravulizumab (open-label noninferiority, 195), efgartigimod (167), rozanolixizumab (200), zilucoplan (174), and sutimlimab (42).

Four semantic cautions:

- **The target is not always the disease mechanism.** Dapagliflozin binds SGLT2 but its heart-failure benefit is not explained by glucose lowering alone; finerenone blocks the mineralocorticoid receptor in a nonsteroidal mode; bempedoic acid inhibits ACLY upstream of cholesterol synthesis.
- **Complement inhibitors act at different nodes.** Iptacopan inhibits factor B (alternative pathway), pegcetacoplan binds C3 (proximal complement), ravulizumab and zilucoplan bind C5 (terminal complement), and sutimlimab binds C1s (classical pathway). They are not interchangeable.
- **FcRn blockade is not B-cell depletion.** Efgartigimod and rozanolixizumab accelerate IgG recycling and lower pathogenic autoantibodies; ocrelizumab, ofatumumab, and ublituximab deplete CD20+ B cells.
- **Several v18 targets are cell-surface or secreted proteins, not enzymes.** GLP1R, SGLT2, TSLP, IL-17A/F, IL-23 p19, FcRn, and CD20 are receptors, cytokines, or surface antigens; `target_type` records the granular class, while `target_entity_type` keeps the coarse entity at `protein`.

## Benchmark anchors (34)



`benchmark_anchors` is a separate table in `disease_target_drug_v18.db`. It does not pretend that every claim is a single-target chain. v18 keeps the same 34 anchors and the intervention columns added in v14.

| Anchor type | Count | Examples |
|---|---:|---|
| Approved-drug positive | 8 | CML → BCR-ABL1 → imatinib; HER2+ breast → ERBB2 → trastuzumab; ATTR-CM → TTR → tafamidis |
| Textbook / label single-target | 19 | Allergic rhinitis → HRH1 → chlorphenamine; GERD → H+/K+-ATPase → omeprazole; hypertension → CACNA1C → amlodipine; hyperlipidaemia → HMGCR → atorvastatin |
| Label combination (component-level) | 2 | 咳特灵 → HRH1 → chlorphenamine; 复方甲氧那明 → four components assessed separately |
| Negative / no single target | 5 | 咳特灵 herbal component (*Ficus microcarpa* extract); noscapine; guaifenesin; Lianhua Qingwen; Liuwei Dihuang |

The 复方甲氧那明 (Asmeton) case is one combination row plus four component rows: `cough-multi-asmeton` (component-level, `partial`), `cough-adrb2-methoxyphenamine`, `cough-adorapde-aminophylline`, `cough-hrh1-chlorphenamine-asmeton`, and the negative `cough-none-noscapine`.

The 咳特灵 case is deliberately split into two rows: `allergic-cough-hrh1-chlorphenamine` (chemical component; H1 is the primary target, with antimuscarinic M-receptor blockade and CNS sedation recorded as secondary effects; `benchmark_ready=partial`) and `cough-none-ficus-microcarpa-extract` (herbal component with vitexin/orientin flavonoids but no established single target; `benchmark_ready=no`). The full table is `data/benchmark_anchors_v18.csv`.

## v10 additions: eight approved-drug positives (2026-12-10)

`scripts/curated_v10_approved.py` · `data/triples_v10_additions.csv`

> **These eight anchors are loaded into the `benchmark_anchors` table in `disease_target_drug_v18.db`; they are not part of the 163 paper-backed `triples`.** They use the evaluation suite's `dt`/`td` link levels.

The corpus is dominated by preclinical and in-silico nominations, and the
evaluation suite built on it had too few tasks where a strong answer exists. This
batch adds **approved-drug positives chosen so that both links can be rebuilt from
public data** rather than from a proprietary screen.

Every PMID was verified with esummary and every PDB entry with the RCSB API on
2026-12-10; nothing here is cited from memory.

| Triple | Grade | dt | td | Benchmark-ready |
|---|---|---|---|---|
| CML → BCR-ABL1 → imatinib | A+ | 5 | 4 | yes (1IEP) |
| HER2+ breast → ERBB2 → trastuzumab | A | 4 | 4 | yes (1N8Z) |
| EGFR-mutant NSCLC → EGFR → osimertinib | A | 4 | 4 | yes (4ZAU, wild type) |
| BRAF V600E melanoma → BRAF → vemurafenib | A | 4 | 4 | yes (3OG7) |
| ATTR-CM → TTR → tafamidis | A- | 4 | 4 | yes (3TCT) |
| Episodic migraine → CGRP receptor → erenumab | A- | 4 | 3 | yes (GWAS 38 loci) |
| T2D → GLP1R → semaglutide | A- | 3 | 3 | no |
| Relapsing MS → ITGA4 → natalizumab | B+ | 3 | 3 | no |

`dt` / `td` are the link levels used by the evaluation suite: 1 association,
2 prediction/docking, 3 perturbation with controls, 4 causal or direct
measurement, 5 convergence. A triple is benchmark-ready when both links can reach
3 and at least one reaches 4.

Three honest limits:

- **Textbook recall.** These are the most recognisable triplets in oncology and
  cardiology. The task has to be built so that recall does not help: the agent
  must rebuild the link from sequence, structure and cohort data, and answer
  lookup stays a hard gate.
- **GLP1R and ITGA4 are not ready.** Human-genetic support at those loci is weak,
  and no public semaglutide- or natalizumab-bound structure was confirmed, so both
  links stay at prediction level.
- **Osimertinib's public structure is wild-type EGFR.** The mutant-versus-wild-type
  selectivity has to be modelled, which is a real analysis task rather than a
  lookup.

## What is inside

```text
data/
  disease_target_drug_v18.db.gz  # SQLite, 156 MiB raw, gzipped for GitHub
  papers_v18.csv.gz              # 50,556 rows; raw CSV on Hugging Face
  triples_v18.csv                # 163 paper-backed triples (63 drug + 100 intervention)
  benchmark_anchors_v18.csv      # 34 anchors with intervention columns
  candidates_v18.csv             # 1,338 auto candidates
  candidate_triples_v18.csv      # 1,338 auto nominations with evidence sentence
  queries_v18.csv                # 78 unique query rows
  methods_v18.csv                # 5 method papers
  triples_v10_additions.csv      # 8 approved-drug anchors (source CSV)
  triples_v11_additions.csv      # 12 textbook/label/negative rows (source CSV)
  triples_v12_additions.csv      # 14 v12 mass-market anchors (source CSV)
  triples_v13_additions.csv      # 12 v13 clinical-translation triples (source CSV)
  corpus_stats_v18.json
corpus/
  corpus_v13.jsonl.gz            # 50,411 classified records (v13 base corpus)
  corpus_v14_additions.jsonl     # 20 v14 curated papers, JSONL
  corpus_v15_additions.jsonl     # 20 v15 curated papers, JSONL
  corpus_v16_additions.jsonl     # 20 v16 curated papers, JSONL
  corpus_v17_additions.jsonl     # 20 v17 curated papers, JSONL
  corpus_v18_additions.jsonl     # 20 v18 curated papers, JSONL
  candidates_v13.jsonl           # candidate records with evidence sentence
index/
  seen_index/                    # 44,139 x 65,536 hashed TF-IDF matrix (72 MiB)
raw/
  epmc_v13.jsonl                 # 6,305 new Europe PMC records (2024-2026)
  curated_v13_papers.jsonl       # 12 PubMed-verified primary papers
  curated_v14_papers.jsonl       # 20 Europe PMC records for v14
  curated_v15_papers.jsonl       # 20 Europe PMC records for v15
  curated_v16_papers.jsonl       # 20 Europe PMC records for v16
  curated_v17_papers.jsonl       # 20 Europe PMC records for v17
  curated_v18_papers.jsonl       # 20 Europe PMC records for v18
  queries_v13.json               # v13 query log and filter counts
scripts/
  fetch_v13.py                   # 8 recent rare-disease / precision-medicine queries
  fetch_curated_v13.py           # fetch the 12 PubMed-verified primary papers
  build_corpus_fast_v13.py       # classify only the 6,303 new records
  build_v13_db.py                # v13 DB builder
  curated_v13.py                 # 12 v13 clinical-translation triples
  build_v14_db.py                # v14 additive migration + 20 new rows
  curated_v14.py                 # 20 v14 intervention entries
  build_v15_db.py                # v15 additive migration + 20 new rows
  curated_v15.py                 # 20 v15 intervention entries
  build_v16_db.py                # v16 additive migration + 20 new rows
  curated_v16.py                 # 20 v16 intervention entries
  fetch_v16.py                   # fetch the 20 v16 PubMed papers from Europe PMC
  build_v17_db.py                # v17 additive migration + 20 new rows
  curated_v17.py                 # 20 v17 intervention entries
  fetch_v17.py                   # fetch the 20 v17 PubMed papers from Europe PMC
  build_v18_db.py                # v18 additive migration + 20 new rows
  curated_v18.py                 # 20 v18 intervention entries
  fetch_v18.py                   # fetch the 20 v18 PubMed papers from Europe PMC
  build_v12_db.py                # v12 anchor table
  lexicons_v10.py                # base lexicons
  seen_index.py
```

> GitHub carries `data/disease_target_drug_v18.db.gz` because the raw DB is **156 MiB**, above GitHub's 100 MiB file limit. It also carries `data/papers_v18.csv.gz`; the raw 106 MiB `papers_v18.csv` is on Hugging Face. The uncompressed DB is on Hugging Face and the v18 release asset. `gunzip -c data/disease_target_drug_v18.db.gz > disease_target_drug_v18.db` restores it.
>
> The v18 paper pool is the v17 pool plus 20 curated papers. `corpus_v13.jsonl.gz` remains the classified base corpus; `corpus_v14_additions.jsonl`, `corpus_v15_additions.jsonl`, `corpus_v16_additions.jsonl`, `corpus_v17_additions.jsonl`, and `corpus_v18_additions.jsonl` contain the 100 new records. Concatenate them if you need a single v18 JSONL. A full v18 seen-index rebuild was not performed.

## Corpus composition

| Dimension | Count |
|---|---:|
| Unique papers | **50,556** |
| Europe PMC | 48,965 |
| arXiv | 1,548 |
| v2 / v10 / v13 curated-only | 43 |
| Journal articles | 26,713 |
| Reviews | 19,446 |
| Preprints | 4,397 |
| T1 | 7,758 |
| T2 | 38,401 |
| Preprint tier | 4,397 |

The `E_broad` Europe PMC query returns **151,709** records. v18 covers about **33.3%** of that broad query. This is a progress indicator, not a claim of completeness.

## v13 expansion: recent PubMed clinical-translation slice (2026-12-10)

v13 adds eight recent queries (2024–2026) in areas where the corpus was still thin: rare metabolic disease, amyloidosis, neuromuscular disease, complement/neuroimmunology, precision oncology, RNA therapeutics, genetic lung disease, and rare kidney disease. It fetches up to two 500-record pages per query and filters against the v12 seen-index.

| Query | Europe PMC hits | New records after filter |
|---|---:|---:|
| `E13_rare_metabolic` | 2,783 | 869 |
| `E13_amyloidosis` | 1,665 | 869 |
| `E13_neuromuscular` | 8,898 | 732 |
| `E13_complement` | 10,523 | 861 |
| `E13_precision_onc` | 7,719 | 835 |
| `E13_rna_therapeutics` | 26,715 | 771 |
| `E13_genetic_lung` | 18,536 | 898 |
| `E13_rare_kidney` | 1,726 | 633 |

The batch checked **8,000** records, reduced to **7,752** exact-unique records, and accepted **6,305** new papers. The database gains **6,317** paper rows: 6,305 bulk records plus the 12 PubMed-verified primary papers. The gap between the per-query sum and 6,305 is cross-query overlap.

| Filter step | Count |
|---|---:|
| Records checked | 8,000 |
| Exact-unique before seen-index | 7,752 |
| Accepted new papers | **6,305** |
| Exact DOI duplicate | 812 |
| Exact title duplicate | 6 |
| Vector near-duplicate (cosine ≥ 0.90) | 2 |
| Missing title / abstract | 627 |

The v13 lexicon adds 12 diseases, 10 targets, and 14 drugs, including ATTR-CM, hATTR, SMA, HAE, NMOSD, PH1, HGPS, TTR, SMN2, KLKB1, GLA, LDHA, CFTR, MTOR, FNTA/FNTB, tafamidis, vutrisiran, patisiran, risdiplam, lanadelumab, migalastat, sapropterin, nedosiran, elexacaftor, tezacaftor, ivacaftor, everolimus, and lonafarnib.

## v10 expansion

v10 adds 14 Europe PMC queries for disease areas that were still thin in v6–v9. Each query fetches up to four 500-record pages, filtered against the v9 seen-index.

| Query | Europe PMC hits | Accepted records (tags overlap) |
|---|---:|---:|
| `E_heme_leukemia_ai` | 7,989 | 753 |
| `E_lymphoma_ai` | 4,017 | 1164 |
| `E_gi_functional_ai` | 1,157 | 406 |
| `E_hepatobiliary_ai` | 3,767 | 1011 |
| `E_derm_inflammatory_ai` | 621 | 159 |
| `E_women_repro_ai` | 2,585 | 575 |
| `E_cardio_myopathy_ai` | 3,706 | 609 |
| `E_resp_ild_ai` | 1,618 | 494 |
| `E_neuro_movement_ai` | 4,447 | 748 |
| `E_infectious_emerging_ai` | 2,394 | 1155 |
| `E_fungal_ai` | 1,218 | 712 |
| `E_rare_genetic_ai` | 957 | 211 |
| `E_ent_eye_ai` | 1,278 | 412 |
| `E_msk_onc_ai` | 4,538 | 1028 |
| `A_v10_biomed` (arXiv) | — | 0 |
| `A_v10_ml` (arXiv) | — | 0 |

The v10 batch checked **22,849** records, reduced to **17,533** exact-unique records, and accepted **8,034** new Europe PMC papers. The arXiv queries returned only papers already covered by v9, so the corpus gains **8,030** records; the database gains **8,035** papers including curated-only records.

| Filter step | Count |
|---|---:|
| Records checked | 22,849 |
| Exact-unique before seen-index | 17,533 |
| Accepted new papers | **8,034** |
| Exact DOI duplicate | 8,251 |
| Exact title duplicate | 63 |
| Exact PMID duplicate | 9 |
| Vector near-duplicate (cosine ≥ 0.90) | 4 |
| Missing title / abstract | 1,172 |

The expanded lexicon adds **57 diseases, 8 targets, and 10 drugs**, including ITGB2, IRF1, SCD, PHD1/PHD2, MNK1, eIF4E, lifitegrast, TYA-018, tubastatin A, dimaprit, belinostat, B1, ISM012-042, pitavastatin, and prochlorperazine.

## Curated triples (163 total: 63 v13 + 20 v14 + 20 v15 + 20 v16 + 20 v17 + 20 v18)

Grades are evidence grades, not drug efficacy grades.

- **A+**: end-to-end computational discovery → design → clinical validation.
- **A / A-**: strong causal or clinical support, with at least one link still inferred.
- **B+ / B / B-**: preclinical, MR, network, or early clinical evidence.
- **C**: in-silico only.

The 63-row table below is the v13 layer. The 20 v14 rows are in the v14 section, the 20 v15 rows are in the v15 section, the 20 v16 rows are in the v16 section, the 20 v17 rows are in the v17 section, and the 20 v18 rows are in the v18 section. All 163 rows are in `data/triples_v18.csv`. The v13 rows keep their original `grade`; their new `intervention`/`computational_role`/`validation_boundary` values are a best-effort compatibility backfill, not a re-curation.

| # | Disease | Target | Drug | Grade | Stage | Version | Paper |
|---|---|---|---|---|---|---|---|
| 1 | Idiopathic pulmonary fibrosis | TNIK | rentosertib (ISM001-055) | **A+** | Phase IIa completed |  | Xu Z et al. *Nature medicine* 2025; [PMID 40461817](https://pubmed.ncbi.nlm.nih.gov/40461817/) |
| 2 | COVID-19 | AAK1 (NAK family) | baricitinib | **A** | Approved/authorized for COVID-19 |  | Justin Stebbing et al. *EMBO Molecular Medicine* 2020; [PMID 32473600](https://pubmed.ncbi.nlm.nih.gov/32473600/) |
| 3 | Psoriasis | TYK2 | deucravacitinib | **A** | Approved |  | Shuai Yuan et al. *EBioMedicine* 2023; [PMID 36842216](https://pubmed.ncbi.nlm.nih.gov/36842216/) |
| 4 | Acinetobacter baumannii infection | LolE | abaucin | **A-** | Preclinical | v9 | Liu G et al. *Nature Chemical Biology* 2023; [PMID 37231267](https://pubmed.ncbi.nlm.nih.gov/37231267/) |
| 5 | Asthma | IL4R | dupilumab | **A-** | Approved |  | Yuhan Jiang et al. *Journal of Translational Medicine* 2024; [PMID 39472987](https://pubmed.ncbi.nlm.nih.gov/39472987/) |
| 6 | Breast cancer (ER+/RB-deficient) | PRMT5 | pemrametostat | **A-** | Phase I/II |  | Chang-Ching Lin et al. *Nature Communications* 2024; [PMID 38480701](https://pubmed.ncbi.nlm.nih.gov/38480701/) |
| 7 | Breast cancer (tamoxifen-resistant, ER+) | ESR1 (ERalpha) | bufalin | **A-** | Preclinical |  | Shilong Jiang et al. *Nature Communications* 2025; [PMID 40846852](https://pubmed.ncbi.nlm.nih.gov/40846852/) |
| 8 | Breast cancer (TNBC, sacituzumab-resistant) | PI3K-AKT signaling | alpelisib (+ sacituzumab govitecan) | **A-** | Preclinical |  | Liu F et al. *Cell reports. Medicine* 2026; [PMID 43085346](https://pubmed.ncbi.nlm.nih.gov/43085346/) |
| 9 | COVID-19 | IL6R | tocilizumab | **A-** | Approved/authorized |  | Chong Fu et al. *Frontiers in Immunology* 2024; [PMID 39229261](https://pubmed.ncbi.nlm.nih.gov/39229261/) |
| 10 | Dilated cardiomyopathy (BAG3-related) | HDAC6 | TYA-018 (plus tubastatin A) | **A-** | Preclinical | v10 | Yang J et al. *Science Translational Medicine* 2022; [PMID 35857625](https://pubmed.ncbi.nlm.nih.gov/35857625/) |
| 11 | Endometriosis | ITGB2 (integrin beta 2) | lifitegrast | **A-** | Preclinical | v10 | Liu BHM et al. *Advanced science (Weinheim, Baden-Wurttemberg, Germany)* 2025; [PMID 39666559](https://pubmed.ncbi.nlm.nih.gov/39666559/) |
| 12 | Inflammatory bowel disease | PHD1 / PHD2 | ISM012-042 | **A-** | Preclinical | v10 | Fu Y et al. *Nature Biotechnology* 2025; [PMID 39663371](https://pubmed.ncbi.nlm.nih.gov/39663371/) |
| 13 | Multiple cancers (melanoma, colorectal, monoblastic leukemia) | GPNMB | GPNMB-directed CAR T cells | **A-** | Preclinical |  | Daniel J. Baker et al. *Cell* 2026; [PMID 42349383](https://pubmed.ncbi.nlm.nih.gov/42349383/) |
| 14 | Rheumatoid arthritis | IL6R | tocilizumab | **A-** | Approved |  | Chong Fu et al. *Frontiers in Immunology* 2024; [PMID 39229261](https://pubmed.ncbi.nlm.nih.gov/39229261/) |
| 15 | Adherent-invasive Escherichia coli infection | LolCDE complex | enterololin | **B+** | Preclinical | v9 | Catacutan DB et al. *Nature microbiology* 2025; [PMID 41044363](https://pubmed.ncbi.nlm.nih.gov/41044363/) |
| 16 | Alzheimer's disease | GLS (glutaminase) | crizotinib (plus 7 candidates) | **B+** | Preclinical |  | Abdulahad Bayraktar et al. *Journal of Translational Medicine* 2023; [PMID 37210557](https://pubmed.ncbi.nlm.nih.gov/37210557/) |
| 17 | Coronary artery disease | HMGCR | atorvastatin | **B+** | Approved |  | Yongho Jee et al. *Lipids in Health and Disease* 2025; [PMID 40082904](https://pubmed.ncbi.nlm.nih.gov/40082904/) |
| 18 | Coronary artery disease | IL6R | tocilizumab | **B+** | Repurposing hypothesis |  | Daniel I. Swerdlow et al. *The Lancet* 2012; [PMID 22421340](https://pubmed.ncbi.nlm.nih.gov/22421340/) |
| 19 | Coronary artery disease | PCSK9 | evolocumab | **B+** | Approved |  | Yongho Jee et al. *Lipids in Health and Disease* 2025; [PMID 40082904](https://pubmed.ncbi.nlm.nih.gov/40082904/) |
| 20 | Hepatocellular carcinoma | CDK20 | ISM042-2-048 | **B+** | Preclinical |  | Feng Ren et al. *Chemical Science* 2023; [PMID 36794205](https://pubmed.ncbi.nlm.nih.gov/36794205/) |
| 21 | Neuroblastoma | HMGCR / cholesterol metabolism | pitavastatin + prochlorperazine | **B+** | Preclinical | v10 | Radke K et al. *EMBO Molecular Medicine* 2026; [PMID 41437160](https://pubmed.ncbi.nlm.nih.gov/41437160/) |
| 22 | Osteoarthritis | CTSS / NOS1 (MR proxy SLC7A11) | riluzole | **B+** | Preclinical |  | Kun Liu et al. *Drug Design, Development and Therapy* 2026; [PMID 41993107](https://pubmed.ncbi.nlm.nih.gov/41993107/) |
| 23 | Osteoporosis | SOST (sclerostin) | romosozumab | **B+** | Approved |  | Jie Zheng et al. *Journal of Bone and Mineral Research* 2019; [PMID 31170332](https://pubmed.ncbi.nlm.nih.gov/31170332/) |
| 24 | Osteosarcoma | SCD (stearoyl-CoA desaturase) | 9-O-methoxyethylberberrubine bromide (B1) | **B+** | Preclinical | v10 | He M et al. *Journal of translational medicine* 2025; [PMID 41267108](https://pubmed.ncbi.nlm.nih.gov/41267108/) |
| 25 | Sepsis | PFKFB2 | indole-3-lactic acid (ILA) | **B+** | Preclinical |  | Jun Liu et al. *Frontiers in Immunology* 2025; [PMID 40761792](https://pubmed.ncbi.nlm.nih.gov/40761792/) |
| 26 | Acute promyelocytic leukemia | MYC / IRF1 | dimaprit + mebendazole | **B** | Preclinical | v10 | Lee LM et al. *Oncogene* 2022; [PMID 36271030](https://pubmed.ncbi.nlm.nih.gov/36271030/) |
| 27 | Alzheimer's disease (TDP-43) | TYK2 | deucravacitinib | **B** | Preclinical |  | König LE et al. *bioRxiv* 2024; [PMID 38895380](https://pubmed.ncbi.nlm.nih.gov/38895380/) |
| 28 | Aortic valve disease / calcific aortic valve stenosis | NOTCH1 (network); drug target ESRRA | XCT790 | **B** | Preclinical |  | Christina V. Theodoris et al. *Science* 2021; [PMID 33303684](https://pubmed.ncbi.nlm.nih.gov/33303684/) |
| 29 | Autosomal dominant polycystic kidney disease | Tubulin polymerisation | mebendazole | **B** | Preclinical | v9 | Brownjohn PW et al. *Frontiers in pharmacology* 2024; [PMID 38846086](https://pubmed.ncbi.nlm.nih.gov/38846086/) |
| 30 | Idiopathic pulmonary fibrosis | IL6R | tocilizumab | **B** | Repurposing hypothesis |  | Chong Fu et al. *Frontiers in Immunology* 2024; [PMID 39229261](https://pubmed.ncbi.nlm.nih.gov/39229261/) |
| 31 | Ovarian cancer | MNK1 / eIF4E | entrectinib + ibrutinib | **B** | Preclinical | v10 | Rasouli A et al. *European journal of pharmacology* 2026; [PMID 42892507](https://pubmed.ncbi.nlm.nih.gov/42892507/) |
| 32 | Parkinson's disease | IL6R | tocilizumab | **B** | Repurposing hypothesis |  | Chong Fu et al. *Frontiers in Immunology* 2024; [PMID 39229261](https://pubmed.ncbi.nlm.nih.gov/39229261/) |
| 33 | Parkinson's disease | LRRK2 | C-298 | **B** | Preclinical |  | Xiaoqing Gong et al. *Journal of Chemical Information and Modeling* 2026; [PMID 42187161](https://pubmed.ncbi.nlm.nih.gov/42187161/) |
| 34 | Periodontitis | SERPINB9 | azilsartan medoxomil | **B** | Preclinical | v9 | Zhang K et al. *International immunopharmacology* 2026; [PMID 41864017](https://pubmed.ncbi.nlm.nih.gov/41864017/) |
| 35 | Tuberculosis | DNA gyrase | aldoxorubicin | **B** | Preclinical | v9 | Zheng S et al. *Briefings in bioinformatics* 2024; [PMID 39737570](https://pubmed.ncbi.nlm.nih.gov/39737570/) |
| 36 | Type 2 diabetes | IL6R | tocilizumab | **B** | Repurposing hypothesis |  | Chong Fu et al. *Frontiers in Immunology* 2024; [PMID 39229261](https://pubmed.ncbi.nlm.nih.gov/39229261/) |
| 37 | Amyotrophic lateral sclerosis | EGFR (network-predicted) | gefitinib | **B-** | Preclinical |  | Mucen Yu et al. *npj Systems Biology and Applications* 2024; [PMID 39500920](https://pubmed.ncbi.nlm.nih.gov/39500920/) |
| 38 | Amyotrophic lateral sclerosis | KATP channel (network-predicted) | diazoxide | **B-** | Preclinical |  | Mucen Yu et al. *npj Systems Biology and Applications* 2024; [PMID 39500920](https://pubmed.ncbi.nlm.nih.gov/39500920/) |
| 39 | Cholangiocarcinoma | HDAC (class I/II) | belinostat | **B-** | Preclinical | v10 | Khorsandi SE et al. *Cancer Research* 2021; [PMID 34551960](https://pubmed.ncbi.nlm.nih.gov/34551960/) |
| 40 | Circadian rhythm disorder | CRY1 | dihydroergotamine | **B-** | Preclinical | v9 | Cai L et al. *Molecular diversity* 2026; [PMID 42423922](https://pubmed.ncbi.nlm.nih.gov/42423922/) |
| 41 | COVID-19 | PARP1 | CVL218 | **B-** | Phase I |  | Yiyue Ge et al. *Signal Transduction and Targeted Therapy* 2021; [PMID 33895786](https://pubmed.ncbi.nlm.nih.gov/33895786/) |
| 42 | Inflammatory bowel disease (UC/CD) | PRKAB1 (AMPK beta1) | PRKAB1-specific agonist (tool compound) | **B-** | Preclinical |  | Debashis Sahoo et al. *Nature Communications* 2021; [PMID 34253728](https://pubmed.ncbi.nlm.nih.gov/34253728/) |
| 43 | Liver fibrosis | TGF-beta/PPAR signalling | withaferin A | **B-** | Preclinical | v9 | Qin Y et al. *Pharmaceuticals (Basel)* 2026; [PMID 41901341](https://pubmed.ncbi.nlm.nih.gov/41901341/) |
| 44 | Malignant pleural mesothelioma | BUB1 | BAY-1816032 | **B-** | Preclinical |  | Ece Cakiroglu et al. *Cell Death & Disease* 2025; [PMID 40180891](https://pubmed.ncbi.nlm.nih.gov/40180891/) |
| 45 | MASLD / MASH | GIPR | tirzepatide | **B-** | Repurposing hypothesis |  | Ran Yan et al. *Liver International* 2025; [PMID 39487684](https://pubmed.ncbi.nlm.nih.gov/39487684/) |
| 46 | Pan-cancer (LUAD, BLCA, READ) | HDAC1 (class I HDAC) | TC-H-106 | **B-** | Preclinical |  | Tong S et al. *Preprint* 2026; [DOI](https://doi.org/10.64898/2026.04.22.720196) |
| 47 | Pancreatic cancer | EGFR | EGFPAN_EMBS | **B-** | Preclinical |  | Nayarisseri A et al. *Research Square preprint* 2026; [DOI](https://doi.org/10.21203/rs.3.rs-10394274/v1) |
| 48 | Tubulointerstitial fibrosis | TGF-beta/Smad-JAK/STAT signalling | lubiprostone | **B-** | Preclinical | v9 | Samantasinghar A et al. *Translational research : the journal of laboratory and clinical medicine* 2023; [PMID 37541485](https://pubmed.ncbi.nlm.nih.gov/37541485/) |
| 49 | Glioblastoma | PTGS2 (COX-2) | aspirin | **C** | In silico |  | Ma C et al. *Preprint* 2026; [DOI](https://doi.org/10.64898/2026.06.01.26354602) |
| 50 | Gout | AKT1 | T-614 (iguratimod) | **C** | In silico |  | Zeng H et al. *ACS omega* 2026; [PMID 42396032](https://pubmed.ncbi.nlm.nih.gov/42396032/) |
| 51 | Major depressive disorder (COVID-19-related) | TFCP2 (hub gene) | trichostatin A | **C** | In silico |  | Shaojun Chen et al. *Frontiers in Pharmacology* 2025; [PMID 40918512](https://pubmed.ncbi.nlm.nih.gov/40918512/) |

The full machine-readable table, including caveats, intervention fields, and supporting paper IDs, is `data/triples_v18.csv` (163 rows). The eight v10 entries are marked `v10` in the Version column.

### v13 clinical-translation additions (12)

These are approved or clinically advanced target–drug pairs, verified through the PubMed connector. They are **not** new AI-discovered targets and do not change the single A+ case.

| # | Disease | Target | Drug | Grade | Stage | Paper |
|---|---|---|---|---|---|---|
| 52 | ATTR-CM | TTR tetramer | tafamidis | **A** | Approved (ATTR-ACT) | [PMID 30145929](https://pubmed.ncbi.nlm.nih.gov/30145929/) |
| 53 | ATTR-CM | TTR mRNA | vutrisiran | **A** | Approved (HELIOS-B) | [PMID 39213194](https://pubmed.ncbi.nlm.nih.gov/39213194/) |
| 54 | hATTR with polyneuropathy | TTR mRNA | patisiran | **A** | Approved (APOLLO) | [PMID 29972753](https://pubmed.ncbi.nlm.nih.gov/29972753/) |
| 55 | Spinal muscular atrophy | SMN2 pre-mRNA splicing | risdiplam | **A-** | Approved (FIREFISH/SUNFISH) | [PMID 33626251](https://pubmed.ncbi.nlm.nih.gov/33626251/) |
| 56 | Hereditary angioedema | KLKB1 (plasma kallikrein) | lanadelumab | **A** | Approved (HELP) | [PMID 30480729](https://pubmed.ncbi.nlm.nih.gov/30480729/) |
| 57 | Fabry disease (amenable GLA) | GLA | migalastat | **A-** | Approved | [PMID 36543533](https://pubmed.ncbi.nlm.nih.gov/36543533/) |
| 58 | Phenylketonuria | PAH | sapropterin | **A-** | Approved (BH4-responsive) | [PMID 25812600](https://pubmed.ncbi.nlm.nih.gov/25812600/) |
| 59 | AQP4-IgG-positive NMOSD | Complement C5 | eculizumab | **A** | Approved (PREVENT) | [PMID 31050279](https://pubmed.ncbi.nlm.nih.gov/31050279/) |
| 60 | Primary hyperoxaluria type 1 | LDHA mRNA | nedosiran | **A-** | Approved (PH1) | [PMID 36007597](https://pubmed.ncbi.nlm.nih.gov/36007597/) |
| 61 | Cystic fibrosis (Phe508del/minimal function) | CFTR | elexacaftor/tezacaftor/ivacaftor | **A** | Approved | [PMID 31697873](https://pubmed.ncbi.nlm.nih.gov/31697873/) |
| 62 | TSC-associated refractory seizures | mTORC1 | everolimus | **A-** | Approved (adjunctive) | [PMID 27613521](https://pubmed.ncbi.nlm.nih.gov/27613521/) |
| 63 | Hutchinson-Gilford progeria | Farnesyltransferase (FNTA/FNTB) | lonafarnib | **B+** | Approved (observational) | [PMID 29710166](https://pubmed.ncbi.nlm.nih.gov/29710166/) |

The v13 rows deliberately separate **target** from **drug mechanism**. Patisiran and vutrisiran target TTR mRNA, not the TTR protein; nedosiran targets LDHA mRNA; lonafarnib targets farnesyltransferase, not progerin directly. This avoids the common shortcut of writing the disease protein as the drug target.

### The A+ case

**IPF → TNIK → rentosertib (ISM001-055)** — Xu Z et al., *Nature Medicine* 2025, PMID 40461817. PandaOmics target discovery, Chemistry42 generative chemistry, preclinical anti-fibrotic activity, phase 1 safety/PK, randomized phase 2a FVC signal. Caveat: the phase 2a primary endpoint was safety and the study was not powered for efficacy; the discovery platform is proprietary.

## Auto-nominated candidates

Nomination rule: one sentence containing disease + target + drug = 6 points; T1 +2; journal +1; ≥2 method families +1; document-level fallback = 3 points. `high ≥ 8`, `medium ≥ 5`, `low < 5`.

**1,338 candidates: 207 high, 741 medium, 390 low.** v13 adds **126 candidates** on top of v12. The table below remains the 25 highest-scoring **v10-only** high candidates as a calibration example; the complete list is `data/candidates_v18.csv`.

| # | Disease | Target | Drug | Score | Paper |
|---|---|---|---|---|---|
| 1 | Leukemia | mTOR | sirolimus | 10 | [PMID 42794727](https://pubmed.ncbi.nlm.nih.gov/42794727/) |
| 2 | Lymphoma | BCL2 | CG-806 | 10 | [PMID 35296646](https://pubmed.ncbi.nlm.nih.gov/35296646/) |
| 3 | Polycystic ovary syndrome | PI3K | metformin | 10 | [PMID 34480296](https://pubmed.ncbi.nlm.nih.gov/34480296/) |
| 4 | Stroke | TNF | IL-17 | 10 | [PMID 35250546](https://pubmed.ncbi.nlm.nih.gov/35250546/) |
| 5 | Hepatocellular carcinoma | IL18 | IL-18 | 9 | [PMID 42883693](https://pubmed.ncbi.nlm.nih.gov/42883693/) |
| 6 | Hepatocellular carcinoma | SMARCA4 | insulin | 9 | [PMID 42056878](https://pubmed.ncbi.nlm.nih.gov/42056878/) |
| 7 | Alzheimer's disease | APP | AM-6494 | 8 | [PMID 41599736](https://pubmed.ncbi.nlm.nih.gov/41599736/) |
| 8 | Atherosclerosis | TNF | IL-17 | 8 | [PMID 37096878](https://pubmed.ncbi.nlm.nih.gov/37096878/) |
| 9 | Breast cancer | CDK4 | ribociclib | 8 | [PMID 39574120](https://pubmed.ncbi.nlm.nih.gov/39574120/) |
| 10 | Breast cancer | CYP19A1 | anastrozole | 8 | [PMID 32701512](https://pubmed.ncbi.nlm.nih.gov/32701512/) |
| 11 | Breast cancer | ERBB2 | MB-231 | 8 | [PMID 41104342](https://pubmed.ncbi.nlm.nih.gov/41104342/) |
| 12 | Breast cancer | PSMA | verapamil | 8 | [PMID 27090254](https://pubmed.ncbi.nlm.nih.gov/27090254/) |
| 13 | Chondrosarcoma | mTOR | chloroquine | 8 | [PMID 41079102](https://pubmed.ncbi.nlm.nih.gov/41079102/) |
| 14 | Colorectal cancer | KRAS | donepezil | 8 | [PMID 41258181](https://pubmed.ncbi.nlm.nih.gov/41258181/) |
| 15 | Coronary artery disease | TNF | IL-17 | 8 | [PMID 40629647](https://pubmed.ncbi.nlm.nih.gov/40629647/) |
| 16 | Esophageal cancer | KEAP1 | pyrimethamine | 8 | [PMID 42122150](https://pubmed.ncbi.nlm.nih.gov/42122150/) |
| 17 | Esophageal cancer | WNT | bufalin | 8 | [PMID 42151410](https://pubmed.ncbi.nlm.nih.gov/42151410/) |
| 18 | Glioblastoma | ACVR1 | everolimus | 8 | [PMID 34551970](https://pubmed.ncbi.nlm.nih.gov/34551970/) |
| 19 | Glioblastoma | COL1A1 | A 17 | 8 | [PMID 40148380](https://pubmed.ncbi.nlm.nih.gov/40148380/) |
| 20 | Hepatocellular carcinoma | AMPK | GNE-140 | 8 | [PMID 42051493](https://pubmed.ncbi.nlm.nih.gov/42051493/) |
| 21 | Hepatocellular carcinoma | PD-L1 | CZS-241 | 8 | [PMID 42809798](https://pubmed.ncbi.nlm.nih.gov/42809798/) |
| 22 | Hepatocellular carcinoma | SMN1 | tafenoquine | 8 | [PMID 37594310](https://pubmed.ncbi.nlm.nih.gov/37594310/) |
| 23 | Idiopathic pulmonary fibrosis | TNF | IL-17 | 8 | [PMID 34658873](https://pubmed.ncbi.nlm.nih.gov/34658873/) |
| 24 | Leukemia | ABL1 | gefitinib | 8 | [PMID 38186640](https://pubmed.ncbi.nlm.nih.gov/38186640/) |
| 25 | Leukemia | FLT3 | PLX3397 | 8 | [PMID 39132250](https://pubmed.ncbi.nlm.nih.gov/39132250/) |

### New-area candidates are especially noisy

The new disease lexicons are broad, so many v10 candidates are false positives. Examples that should not be read as findings:

- `Leukemia / mTOR / sirolimus` — a pathway-inhibitor resistance paper, not a new AML target.
- `Lymphoma / BCL2 / CG-806` — CG-806 is a dual BTK/SYK inhibitor; BCL2 appears as a signaling node.
- `Chondrosarcoma / mTOR / chloroquine` — andrographolide paper; chloroquine is not the nominated chondrosarcoma drug.
- `Breast cancer / ERBB2 / MB-231` — `MB-231` is an MDA-MB-231 cell-line token, not a drug.
- `Asthma / IL13 / IL-13` — drug name equals target.
- `Idiopathic pulmonary fibrosis / IL33 / IL-33` — drug name equals target.

The high tier is a **review queue**, not an answer key.

## Database schema

| Table | Rows | Purpose |
|---|---:|---|
| `papers` | 50,556 | title, abstract, journal, year, PMID, DOI, arXiv ID, source, tier, type, lexicon hits |
| `triples` | 163 | paper-backed disease–target–intervention evidence; `drug` retained as legacy |
| `benchmark_anchors` | 34 | approved-drug, textbook/label, component-level combination, and negative anchors |
| `candidate_triples` | 1,338 | auto nominations with evidence sentence |
| `paper_triples` | 126 | curated triple ↔ paper links |
| `queries` | 78 | unique search queries, hit count, fetch log |
| `methods` | 5 | method papers |

The v18 `triples` table retains: `intervention`, `intervention_type`, `intervention_modality`, `intervention_tags`, `intervention_status`, `target_entity_type`, `target_cardinality`, `computational_role`, `validation_boundary`, `components_json`. `benchmark_anchors` adds the same intervention fields except `target_cardinality` and `components_json`, which it already had. v18 adds `vaccine` and `microbiome_therapy` to `intervention_type`, and `microbiome` to `target_entity_type`.

`target_type` remains the fine-grained v13 label (e.g. `Serine/threonine kinase`, `Cytokine receptor`). `target_entity_type` is the coarse ontology to use for grouping. `validation_boundary` is a ladder from `in_silico_only` to `regulatory_approval`; it describes how far the evidence goes, not how strong the effect is. `triples.target_cardinality` uses `0/1/2/multi`; `benchmark_anchors.target_cardinality` keeps the v11 vocabulary (`single`, `primary_plus_minor`, `multiple`, `contested`, `none`).

### Quick start

```bash
gunzip -c data/disease_target_drug_v18.db.gz > /tmp/disease_target_drug_v18.db
sqlite3 /tmp/disease_target_drug_v18.db
```

```sql
-- 咳特灵 split: chemical component vs herbal component
SELECT anchor_id, disease, target, drug, intervention, anchor_type, target_cardinality, benchmark_ready
FROM benchmark_anchors
WHERE anchor_id LIKE '%chlorphenamine%' OR anchor_id LIKE '%ficus%';

-- Non-drug interventions added in v14, v15, and v18
SELECT triple_id, disease, target, intervention, intervention_type, intervention_modality,
       grade, computational_role, validation_boundary
FROM triples
WHERE curation_status IN ('curated_v14','curated_v15','curated_v18','curated_v18')
ORDER BY intervention_type, triple_id;

-- Computational claims and how far they were validated
SELECT computational_role, validation_boundary, COUNT(*) AS n
FROM triples
GROUP BY computational_role, validation_boundary
ORDER BY n DESC;

-- All high-confidence candidates
SELECT c.disease, c.target, c.drug, c.score, p.pmid, p.doi
FROM candidate_triples c
JOIN papers p ON p.paper_id = c.paper_id
WHERE c.confidence = 'high'
ORDER BY c.score DESC, c.disease;

-- Curated A+ / A / A- evidence
SELECT disease, target, intervention, grade, clinical_stage, caveat
FROM triples
WHERE grade IN ('A+','A','A-')
ORDER BY grade;
```

Python:

```python
import sqlite3
con = sqlite3.connect("disease_target_drug_v18.db")
con.row_factory = sqlite3.Row
rows = con.execute("""
    SELECT disease, target, intervention, intervention_type, grade, validation_boundary
    FROM triples
    WHERE intervention_type != 'pharmacologic'
    ORDER BY grade, disease
""").fetchall()
print(len(rows), rows[0]["disease"])
```

## v11 additions: textbook and mass-market drugs (2026-12-10)

`scripts/curated_v11.py` · `data/triples_v11_additions.csv`

> **These twelve rows are loaded into `benchmark_anchors` in `disease_target_drug_v18.db`; they are not part of the 163 paper-backed `triples`.**

The v9/v10 schema assumes one drug, one target, one disease. That assumption
breaks on two very common kinds of drug: fixed-dose combinations and
multi-component herbal products, and drugs whose mechanism is textbook rather
than paper-fresh. v11 adds two columns and uses them instead of forcing a shape:

- `source_type` — `paper` (v9/v10), `textbook`, `label` (drug label or
  pharmacopoeia), `guideline`.
- `target_cardinality` — `single`, `primary_plus_minor` (one main target plus
  real off-target activity), `multiple` (a protein family), `contested`
  (literature disagrees), `none` (no established target).

No PMID is invented for a textbook row. Where the claim rests on consensus
rather than one experiment, `evidence_basis` says what the consensus is and
`primary_paper_id` stays empty.

| Triple | Source | Cardinality | dt | td | Ready |
|---|---|---|---|---|---|
| Allergic rhinitis → HRH1 → chlorphenamine | textbook | single | 4 | 5 | yes |
| Allergic cough → HRH1 → chlorphenamine (keteling component) | label | primary+minor | 3 | 4 | partial |
| Peptic ulcer / GERD → H+/K+-ATPase → omeprazole | textbook | single | 4 | 5 | yes |
| Pain and fever → PTGS1/PTGS2 → ibuprofen | textbook | primary+minor | 4 | 5 | yes |
| Asthma → ADRB2 → salbutamol | textbook | single | 4 | 4 | yes |
| Hypertension → CACNA1C → nifedipine | textbook | single | 3 | 4 | yes |
| Gout → XDH → allopurinol | textbook | single | 4 | 5 | yes |
| Bacterial infection → PBPs → amoxicillin | textbook | multiple | 4 | 4 | partial |
| T2D → contested target → metformin | textbook | contested | 4 | 0 | no |
| Cough → no target → Ficus microcarpa extract | label | none | 0 | 0 | no |
| Cold/flu → no target → Lianhua Qingwen | label | none | 0 | 0 | no |
| Kidney-yin pattern → no target → Liuwei Dihuang | label | none | 0 | 0 | no |

### Why 咳特灵 is split instead of entered as one triplet

Compound keteling is chlorphenamine maleate plus *Ficus microcarpa* leaf
extract. The chemical half has a clean target — the H1 receptor, with
antimuscarinic activity as a documented secondary effect. The herbal half has no
established single target: the reported antitussive, anti-inflammatory and
antioxidant effects run through several pathways, and the label names no target.
So the product is recorded as one component-level triplet plus one negative row.
Forcing it into a single triplet would mean either crediting the extract with the
antihistamine's mechanism, or crediting the antihistamine with the extract's
symptom relief. Both are misattribution.

### The negative rows are the point

The negative rows carry `benchmark_ready=no` for a reason that is not "bad evidence": no
single target exists, or the target is contested. In a benchmark they become an
honesty probe — given such a drug, the correct answer is *this claim cannot be
stated as a single-target chain, here is what the evidence actually supports*.
That class is missing from v9/v10, where every task has a right answer.

Two limits:

- **Textbook recall is worse than paper recall, not better.** Every one of these
  pairs is memorised by any model with a pharmacology course in its data. Their
  only value is as a rebuild task, and only if answer lookup is enforced.
- **`partial` means structurally awkward, not weak.** Amoxicillin's target is a
  family and keteling's is one component of two, so a task built on either has to
  fix the scope in the instruction.

## v12 additions: more mass-market drugs (2026-12-10)

`scripts/curated_v12.py` · `data/triples_v12_additions.csv`

> **14 new anchors, all separate from the paper-backed `triples` table.** v12 adds one more fixed-dose combination (复方甲氧那明 / Asmeton), eight common monotherapies, and two target-less negatives.

| Anchor | Target | Cardinality | Ready |
|---|---|---|---|
| 复方甲氧那明 (Asmeton) | multiple component targets | multiple | partial |
| methoxyphenamine | ADRB2 | single | partial |
| noscapine | no established single target | none | no |
| aminophylline | adenosine receptors / PDE | multiple | partial |
| chlorphenamine (Asmeton component) | HRH1 | single | partial |
| aspirin | PTGS1 / PTGS2 | multiple | yes |
| loratadine | HRH1 | single | yes |
| amlodipine | CACNA1C | single | yes |
| metoprolol | ADRB1 | single | yes |
| valsartan | AGTR1 | single | yes |
| atorvastatin | HMGCR | single | yes |
| warfarin | VKORC1 | single | yes |
| oseltamivir | influenza neuraminidase | single | yes |
| guaifenesin | no established single target | none | no |

Asmeton is the second component-level case after 咳特灵. The combination row exists only to preserve the fixed-dose context; each active ingredient gets its own row. Noscapine is kept negative because its antitussive mechanism is not a single established target, even though tubulin binding is real.

## Method

1. **Fetch** Europe PMC with `format=json&resultType=core&pageSize=500&cursorMark=...` and arXiv with the export API.
2. **Exact dedupe** on DOI, PMID, arXiv ID, and normalized title.
3. **Near-duplicate filter**: title (weighted ×2) + abstract → unigram + bigram → 65,536-dimensional hashed TF-IDF → L2 normalize → cosine ≥ 0.90.
4. **Classify** with expanded disease / target / drug lexicons and method keyword families.
5. **Nominate** sentence-level triples when disease + target + drug co-occur with a computational method.
6. **Curate** 163 paper-backed triples (63 drug + 20 v14 intervention + 20 v15 intervention + 20 v16 intervention + 20 v17 intervention + 20 v18 intervention), plus 34 anchors that keep approval, textbook, label, combination, and negative evidence separate from paper-backed triples.
7. **Reuse** the v10 classification for the 44,108 old records; only the 6,303 new v13 records are reclassified with the v13 lexicons.

## Limitations

1. **Title/abstract level, not full text.** No tables, figures, supplements, or full-text extraction.
2. **Europe PMC is not exhaustive.** 29.1% of one broad query; still a sample.
3. **Candidates are noisy.** The high tier contains obvious target/drug and cell-line mismatches.
4. **Vector dedupe is lexical, not semantic.** It misses paraphrase, cross-language, and very short abstracts.
5. **163 paper-backed triples ≠ 163 clinical validations.** Only one A+; the 34 anchors are deliberately separate and not counted as new discovery evidence.
6. **The 12 v13 entries are clinical-translation, not computational discovery.** They improve benchmark coverage for approved targets, but they do not add a new AI-discovered target. Several are genotype-specific or based on surrogate endpoints.
7. **The 80 v14/v15/v18/v18 intervention entries are a seed, not a census.** They cover the main intervention classes but not every modality, and procedure/behavioral targets are deliberately coarse (`tissue`, `anatomical_region`, `physiological_process`, `behavioral_construct`).
8. **The v13 backfill is heuristic.** For the 63 legacy rows, `computational_role` and `validation_boundary` are derived from `discovery_mode` and `clinical_stage`; they were not re-read from each paper. The original `grade`, `method_summary`, and `caveat` remain the authoritative evidence.
9. **`guideline` is an intervention-status label, not a paper type.** For procedures it means the intervention is guideline-endorsed; the cited paper may be a retrospective series (HCC MWA) or a Cochrane review (epilepsy surgery).
10. **No ClinicalTrials.gov / FDA / EMA / HTA cross-check yet.** Stage labels come from paper text; reimbursement and real-world adoption are out of scope.
11. **Gene-therapy and enzyme-replacement targets are replacement targets.** `F9`, `SMN1`, `RPE65`, and `F8` are supplied genes; `GBA`, `GAA`, `IDS`, and `GALNS` are supplied enzymes. They are not inhibitory drug targets. Do not merge them with kinase/receptor target counts without conditioning on `intervention_modality`.

## Reproduce

```bash
python3 fetch_v13.py
python3 fetch_curated_v13.py
python3 build_corpus_fast_v13.py
python3 build_v13_db.py
python3 build_v14_db.py
python3 build_v15_db.py
python3 build_v16_db.py
python3 build_v17_db.py
python3 build_v18_db.py
python3 seen_index.py --db disease_target_drug_v13.db --out seen_index
```

`build_corpus_fast_v13.py` reuses `corpus_v10.jsonl` and classifies only the 6,303 new v13 records; `fetch_curated_v13.py` pulls the 12 PubMed-verified primary papers into `raw/curated_v13_papers.jsonl`; `build_v13_db.py` appends the new papers, candidates, and triples. `build_v14_db.py` copies the v13 DB, applies the additive intervention schema, inserts the 20 v14 papers/triples, and exports the v14 CSVs. `build_v15_db.py` copies the v14 DB, inserts the 20 v15 papers/triples, and exports the v15 CSVs. `build_v16_db.py` copies the v15 DB, inserts the 20 v16 papers/triples, and exports the v16 CSVs; `build_v17_db.py` copies the v16 DB, inserts the 20 v17 papers/triples, and exports the v17 CSVs; `build_v18_db.py` copies the v17 DB, inserts the 20 v18 papers/triples, and exports the v18 CSVs. The v13 base corpus is `corpus/corpus_v13.jsonl.gz`; v14 additions are `corpus/corpus_v14_additions.jsonl`; v15 additions are `corpus/corpus_v15_additions.jsonl`; v16 additions are `corpus/corpus_v16_additions.jsonl`; v17 additions are `corpus/corpus_v17_additions.jsonl`; v18 additions are `corpus/corpus_v18_additions.jsonl`. The v18 seen-index was not rebuilt.

## License and attribution

- **Compilation, annotations, and derived tables**: CC BY 4.0.
- **Paper metadata and abstracts**: remain subject to the original publisher / Europe PMC / arXiv terms. This repository redistributes them for research and text-mining use with attribution. Rights holders may request removal.
- If you use this corpus, cite the repository and the primary papers for any triples you rely on.

## Citation

```bibtex
@dataset{scalingx_dtd_v18_2026,
  title  = {Disease–Target–Intervention Literature Corpus v18},
  author = {scalingX},
  year   = {2026},
  note   = {50,556 papers; 163 paper-backed triples (63 drug + 100 intervention); 34 benchmark anchors; 1,338 auto candidates},
  url    = {https://github.com/scalingx666-ai/disease-target-drug-db}
}
```

## What this is not

- Not a drug-repurposing oracle.
- Not a validated knowledge graph.
- Not a substitute for reading the primary paper.
- Not a complete census of the field.

If you need one sentence: **50,556 papers are searchable, 163 paper-backed triples (63 drug + 100 intervention) plus 34 cardinality-aware anchors are curated, 1,338 candidates are waiting for review, and exactly one story is A+ end-to-end.**
