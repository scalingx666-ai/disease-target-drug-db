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
