## v19 expansion: ophthalmology, vaccines, antivirals, neuropsychiatry, and cardiovascular/renal (2026-12-10)

`curated_v19.py` · `fetch_v19.py` · `build_v19_db.py` · `data/triples_v19.csv`

v19 is additive on v18: it copies the v18 SQLite database, keeps all 163 existing triples and all 34 anchors, and inserts 20 PubMed-verified intervention rows. No corpus rebuild was performed. The 20 papers are in `corpus/corpus_v19_additions.jsonl`; the DB is `disease_target_drug_v19.db`.

The batch deliberately targets disease areas that v18 did not cover:

| Area | Rows | Interventions |
|---|---:|---|
| Ophthalmology | 4 | aflibercept, faricimab, avacincaptad pegol, ranibizumab |
| Prophylactic vaccines | 4 | RSVPreF3 OA, 9-valent HPV vaccine, PCV20, TAK-003 |
| Antivirals | 4 | nirmatrelvir, remdesivir, fostemsavir, lenacapavir |
| Neuropsychiatry | 4 | erenumab, rimegepant, esketamine, valbenazine |
| Cardiovascular / renal / autoimmune | 4 | vericiguat, omecamtiv mecarbil, sparsentan, anifrolumab |

Schema notes:

- No new columns and no new `intervention_type`; 16 rows are `pharmacologic` and 4 are `vaccine`.
- New `intervention_modality` values: `fusion_protein` (aflibercept), `aptamer` (avacincaptad pegol), `conjugate_vaccine` (PCV20), and `live_attenuated_vaccine` (TAK-003). Reused values include `bispecific_antibody`, `antibody_fragment`, `subunit_vaccine`, and `VLP_vaccine`.
- New `target_entity_type` values: `carbohydrate` for the pneumococcal capsular polysaccharide and `organism` for the dengue virus. The other 18 rows are `protein`.
- `target_cardinality='multi'` for faricimab (VEGF-A/Ang-2), 9vHPV (9 L1 types), PCV20 (20 serotypes), TAK-003 (4 dengue serotypes), and esketamine (NMDA receptor subunits). Sparsentan uses `2` (ETA and AT1).
- All 20 rows have `drug=NULL`, `curation_status='curated_v19'`, `computational_role='none'`, and `validation_boundary='randomized'`.

Two selection decisions:

- **Avacopan was removed.** The ADVOCATE primary paper (PMID 33596356) was retracted by *NEJM* on 2026-06-29 (retraction notice PMID 42377355).
- **Combination products were removed.** `cabotegravir + rilpivirine` and `sacubitril/valsartan` are fixed-dose combinations with two active targets; they were replaced with the single agents **fostemsavir** and **omecamtiv mecarbil**.

| # | Disease | Target (entity) | Intervention (type / modality) | Grade | PMID |
|---|---|---|---|---|---|
| 184 | Neovascular age-related macular degeneration | VEGF-A (protein) | aflibercept (pharmacologic / fusion_protein) | A | [23084240](https://pubmed.ncbi.nlm.nih.gov/23084240/) |
| 185 | Neovascular age-related macular degeneration | VEGF-A + Ang-2 (protein, 2) | faricimab (pharmacologic / bispecific_antibody) | A | [35085502](https://pubmed.ncbi.nlm.nih.gov/35085502/) |
| 186 | Geographic atrophy secondary to AMD | C5 (protein) | avacincaptad pegol (pharmacologic / aptamer) | A- | [32882310](https://pubmed.ncbi.nlm.nih.gov/32882310/) |
| 187 | Diabetic macular edema | VEGF-A (protein) | ranibizumab (pharmacologic / antibody_fragment) | A | [22330964](https://pubmed.ncbi.nlm.nih.gov/22330964/) |
| 188 | RSV lower respiratory tract disease, adults ≥60 | RSV prefusion F protein (protein) | RSVPreF3 OA (vaccine / subunit_vaccine) | A | [36791160](https://pubmed.ncbi.nlm.nih.gov/36791160/) |
| 189 | HPV-related cervical/vulvar/vaginal disease | HPV L1 capsid protein, 9 types (protein, multi) | 9-valent HPV vaccine (vaccine / VLP_vaccine) | A | [25693011](https://pubmed.ncbi.nlm.nih.gov/25693011/) |
| 190 | Pneumococcal disease | Capsular polysaccharide, 20 serotypes (carbohydrate, multi) | PCV20 (vaccine / conjugate_vaccine) | B+ | [34940806](https://pubmed.ncbi.nlm.nih.gov/34940806/) |
| 191 | Symptomatic dengue | Dengue virus serotypes 1-4 (organism, multi) | TAK-003 (vaccine / live_attenuated_vaccine) | A | [31693803](https://pubmed.ncbi.nlm.nih.gov/31693803/) |
| 192 | COVID-19, high-risk nonhospitalized adults | SARS-CoV-2 Mpro (protein) | nirmatrelvir (pharmacologic / small_molecule) | A | [35172054](https://pubmed.ncbi.nlm.nih.gov/35172054/) |
| 193 | Hospitalized COVID-19 with LRTI | SARS-CoV-2 RdRp (protein) | remdesivir (pharmacologic / small_molecule) | A- | [32445440](https://pubmed.ncbi.nlm.nih.gov/32445440/) |
| 194 | Multidrug-resistant HIV-1 | HIV-1 gp120 (protein) | fostemsavir (pharmacologic / small_molecule) | A- | [32212519](https://pubmed.ncbi.nlm.nih.gov/32212519/) |
| 195 | Multidrug-resistant HIV-1 | HIV-1 capsid p24 (protein) | lenacapavir (pharmacologic / small_molecule) | A- | [35544387](https://pubmed.ncbi.nlm.nih.gov/35544387/) |
| 196 | Episodic migraine prevention | CGRP receptor (protein) | erenumab (pharmacologic / antibody) | A | [29171821](https://pubmed.ncbi.nlm.nih.gov/29171821/) |
| 197 | Acute migraine | CGRP receptor (protein) | rimegepant (pharmacologic / small_molecule) | A | [31311674](https://pubmed.ncbi.nlm.nih.gov/31311674/) |
| 198 | Treatment-resistant depression | NMDA receptor (protein, multi) | esketamine (pharmacologic / small_molecule) | A- | [31109201](https://pubmed.ncbi.nlm.nih.gov/31109201/) |
| 199 | Tardive dyskinesia | VMAT2 (protein) | valbenazine (pharmacologic / small_molecule) | A- | [28320223](https://pubmed.ncbi.nlm.nih.gov/28320223/) |
| 200 | Heart failure with reduced ejection fraction | Soluble guanylate cyclase (protein) | vericiguat (pharmacologic / small_molecule) | A | [32222134](https://pubmed.ncbi.nlm.nih.gov/32222134/) |
| 201 | Heart failure with reduced ejection fraction | Cardiac myosin (protein) | omecamtiv mecarbil (pharmacologic / small_molecule) | A- | [33185990](https://pubmed.ncbi.nlm.nih.gov/33185990/) |
| 202 | IgA nephropathy | ETA + AT1 receptors (protein, 2) | sparsentan (pharmacologic / small_molecule) | A- | [37931634](https://pubmed.ncbi.nlm.nih.gov/37931634/) |
| 203 | Systemic lupus erythematosus | IFNAR1 (protein) | anifrolumab (pharmacologic / antibody) | A- | [31851795](https://pubmed.ncbi.nlm.nih.gov/31851795/) |

**Counts after v19:** papers 50,576 · triples 183 · benchmark anchors 34 · candidates 1,338 · queries 78 · methods 5 · paper_triples 186. The 20 new rows have `curation_status='curated_v19'`; `drug` is `NULL` for all of them.

The v19 grade split is **A 10, A- 9, B+ 1**. The additions do **not** create a second A+:

- **A** rows are randomized phase 3 trials with a clinical endpoint and a positive primary result: aflibercept, faricimab, ranibizumab, RSVPreF3 OA, 9vHPV, TAK-003, nirmatrelvir, erenumab, rimegepant, and vericiguat.
- **A-** rows are randomized phase 3 trials that are smaller, use a surrogate or composite endpoint, or have a neutral key secondary: avacincaptad (phase 2/3, GA growth rate), remdesivir (time to recovery; mortality NS), fostemsavir (8-day randomized phase), lenacapavir (n=72; day-15 viral load), esketamine (n=227; MADRS), valbenazine (n=225; AIMS), omecamtiv (primary composite positive, CV death neutral), sparsentan (proteinuria primary; kidney composite NS), and anifrolumab (BICLA composite).
- **B+** is PCV20: the pivotal trial used immunogenicity and safety, not clinical pneumococcal disease, and serotype 8 missed noninferiority.

Five semantic cautions:

- **Vaccine targets are immunogens, not the same kind of target as a receptor.** RSVPreF3 and 9vHPV map to protein antigens, while PCV20 maps to a carbohydrate capsule and TAK-003 to the whole organism.
- **Aflibercept is a fusion protein, not an antibody.** It is a VEGF receptor-Fc decoy.
- **Avacincaptad is an aptamer, not an siRNA or ASO.** It is a PEGylated RNA aptamer that binds C5.
- **Ritonavir is a booster, not a second target.** The nirmatrelvir row records only Mpro as the target.
- **Sparsentan is one molecule with two targets.** `target_cardinality='2'` is not a combination product.
