# v20 — Respiratory/immunology, vaccines/antivirals, cardiovascular/renal/haematology, neuropsychiatry, and gastroenterology/rare disease

**Snapshot:** 2026-12-10 · **50,596 papers** · **203 curated triples** (63 drug + 140 intervention) · **34 anchors** · **1,338 candidates**

v20 is an additive migration from v19. It keeps all 183 v19 triples and all 34 anchors, and adds 20 PubMed-verified phase-3 intervention rows across five disease areas.

| Area | Rows | Interventions |
|---|---:|---|
| Respiratory / immunology | 4 | mepolizumab, benralizumab, omalizumab, voclosporin |
| Vaccines / antivirals | 4 | nirsevimab, R21/Matrix-M, VLA1553, baloxavir marboxil |
| Cardiovascular / renal / haematology | 4 | tolvaptan, luspatercept, caplacizumab, roxadustat |
| Neuropsychiatry | 4 | fremanezumab, atogepant, lumateperone, cariprazine |
| Gastroenterology / rare disease | 4 | ustekinumab, vedolizumab, setmelanotide, burosumab |

| Disease | Target (entity) | Intervention (type / modality) | Grade | PMID |
|---|---|---|---|---|
| Severe eosinophilic asthma | IL-5 (protein) | mepolizumab (pharmacologic / antibody) | A | [25199059](https://pubmed.ncbi.nlm.nih.gov/25199059/) |
| Severe eosinophilic asthma | IL-5Rα (protein) | benralizumab (pharmacologic / antibody) | A | [27609406](https://pubmed.ncbi.nlm.nih.gov/27609406/) |
| Chronic spontaneous urticaria refractory to H1 antihistamines | IgE (protein) | omalizumab (pharmacologic / antibody) | A- | [25046337](https://pubmed.ncbi.nlm.nih.gov/25046337/) |
| Active lupus nephritis | Calcineurin (protein) | voclosporin (pharmacologic / small_molecule) | A | [33971155](https://pubmed.ncbi.nlm.nih.gov/33971155/) |
| RSV lower respiratory tract infection in late-preterm/term infants | RSV F protein (protein) | nirsevimab (pharmacologic / antibody) | A- | [35235726](https://pubmed.ncbi.nlm.nih.gov/35235726/) |
| Clinical malaria in African children | P. falciparum CSP NANP repeat (protein) | R21/Matrix-M (vaccine / subunit_vaccine) | A | [38310910](https://pubmed.ncbi.nlm.nih.gov/38310910/) |
| Chikungunya virus disease | Chikungunya virus (organism) | VLA1553 (vaccine / live_attenuated_vaccine) | B+ | [37321235](https://pubmed.ncbi.nlm.nih.gov/37321235/) |
| Acute uncomplicated influenza | Influenza PA endonuclease (protein) | baloxavir marboxil (pharmacologic / small_molecule) | A- | [30184455](https://pubmed.ncbi.nlm.nih.gov/30184455/) |
| Autosomal dominant polycystic kidney disease | Vasopressin V2 receptor (protein) | tolvaptan (pharmacologic / small_molecule) | A- | [23121377](https://pubmed.ncbi.nlm.nih.gov/23121377/) |
| Transfusion-dependent beta-thalassemia | TGF-beta superfamily ligands (protein, multi) | luspatercept (pharmacologic / fusion_protein) | A- | [32212518](https://pubmed.ncbi.nlm.nih.gov/32212518/) |
| Acquired thrombotic thrombocytopenic purpura | VWF A1 domain (protein) | caplacizumab (pharmacologic / antibody_fragment) | A- | [30625070](https://pubmed.ncbi.nlm.nih.gov/30625070/) |
| Anemia of CKD, non-dialysis | HIF prolyl hydroxylase (protein) | roxadustat (pharmacologic / small_molecule) | A- | [31340089](https://pubmed.ncbi.nlm.nih.gov/31340089/) |
| Chronic migraine | CGRP (protein) | fremanezumab (pharmacologic / antibody) | A | [29171818](https://pubmed.ncbi.nlm.nih.gov/29171818/) |
| Episodic migraine | CGRP receptor (protein) | atogepant (pharmacologic / small_molecule) | A | [34407343](https://pubmed.ncbi.nlm.nih.gov/34407343/) |
| Schizophrenia, acute exacerbation | 5-HT2A and D2 receptors (protein, multi) | lumateperone (pharmacologic / small_molecule) | A- | [31913424](https://pubmed.ncbi.nlm.nih.gov/31913424/) |
| Bipolar I depression | D3/D2 receptors (protein, multi) | cariprazine (pharmacologic / small_molecule) | A- | [31628698](https://pubmed.ncbi.nlm.nih.gov/31628698/) |
| Crohn's disease | IL-12/23 p40 (protein) | ustekinumab (pharmacologic / antibody) | A | [27959607](https://pubmed.ncbi.nlm.nih.gov/27959607/) |
| Ulcerative colitis | Alpha4beta7 integrin (protein) | vedolizumab (pharmacologic / antibody) | A | [23964932](https://pubmed.ncbi.nlm.nih.gov/23964932/) |
| POMC/LEPR deficiency obesity | MC4R (protein) | setmelanotide (pharmacologic / peptide) | B+ | [33137293](https://pubmed.ncbi.nlm.nih.gov/33137293/) |
| X-linked hypophosphataemia in children | FGF23 (protein) | burosumab (pharmacologic / antibody) | A- | [31104833](https://pubmed.ncbi.nlm.nih.gov/31104833/) |

**Grade split:** A 8 · A- 10 · B+ 2. No second A+; the only A+ remains IPF → TNIK → rentosertib (PMID 40461817).

**Schema:** no new columns, no new `intervention_type`, no new modality or entity-type vocabulary. All 20 rows are `drug=NULL`, `curation_status='curated_v20'`, `computational_role='none'`, `validation_boundary='randomized'`, `discovery_mode='clinical_translation'`. VLA1553 uses `target_entity_type='organism'`; the other 19 use `protein`.

**Selection notes:** fremanezumab's primary paper is PMID 29171818 (HALO chronic migraine), not the pooled-safety analyses. Nirsevimab is passive immunization and is recorded as `pharmacologic / antibody`, not a vaccine. VLA1553 and setmelanotide are B+ because their pivotal evidence is seroprotection or a small single-arm design.
