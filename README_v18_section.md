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
