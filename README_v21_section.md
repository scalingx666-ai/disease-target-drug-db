## v21 expansion: five disease areas, four rows each (2026-12-10)

`curated_v21.py` · `fetch_v21.py` · `build_v21_db.py` · `data/triples_v21.csv`

v21 is additive on v20: it copies the v20 SQLite database, keeps all 203 existing triples and all 34 anchors, and inserts 20 PubMed-verified intervention rows. No corpus rebuild was performed. The 20 papers are in `corpus/corpus_v21_additions.jsonl`; the DB is `disease_target_drug_v21.db`.

| Area | Rows | Interventions |
|---|---:|---|
| Inflammatory skin disease | 4 | lebrikizumab, nemolizumab, spesolimab, ritlecitinib |
| Gastroenterology | 4 | mirikizumab, guselkumab, etrasimod, ozanimod |
| Cardiovascular / renal | 4 | acoramidis, aficamten, sotatercept, atrasentan |
| Haematology / rare disease | 4 | mitapivat, danicopan, vosoritide, palopegteriparatide |
| Vaccines | 4 | Abrysvo (RSVpreF), MVA-BN, mRNA-1345, V116 |

Schema notes:

- No new columns and no new `intervention_type`: 16 rows are `pharmacologic` and 4 are `vaccine`.
- No new `intervention_modality` or `target_entity_type` values. Reused modalities include `antibody`, `small_molecule`, `peptide`, `fusion_protein`, `subunit_vaccine`, `live_attenuated_vaccine`, `mRNA_vaccine`, and `conjugate_vaccine`.
- `target_entity_type` is `protein` for 17 rows, `organism` for MVA-BN, and `carbohydrate` for V116.
- All 20 rows have `drug=NULL`, `curation_status='curated_v21'`, `computational_role='none'`, and `validation_boundary='randomized'`.
- `discovery_mode='clinical_translation'` throughout: these are clinical trial reports, not computational target-discovery or molecule-design papers.

### Selection and verification notes

- Every PMID was located with a PubMed search and the abstract was checked against the PubMed record before the row was written. No remembered PMID was accepted without a matching title and abstract.
- No fixed-dose combination is represented as one intervention. All 20 entries are single agents or single molecular entities.
- Spesolimab is graded **A-** because Effisayil 1 is a 53-patient phase 2 trial, not a phase 3 trial; it is included because it is the pivotal randomized evidence for an approved GPP flare therapy.
- Etrasimod, atrasentan, danicopan, vosoritide, and palopegteriparatide are **A-** because the pivotal result is a modest or surrogate endpoint, an interim analysis, or a small randomized sample.
- MVA-BN and V116 are **B+**: their phase 3 primary endpoints are immunogenicity and safety, not protection against clinical disease.
- Abrysvo is **A** because the severe RSV lower respiratory tract illness endpoint was met, but the all-RSV lower respiratory tract illness endpoint did not meet its statistical success criterion; this is recorded in the caveat.
- The 20 rows avoid repeating the v20 intervention set; none of these interventions or PMIDs appears in v20. `Abrysvo (RSVpreF)` is distinct from the v19 `RSVPreF3 OA` product despite sharing the RSV prefusion F target.

| Disease | Target (entity) | Intervention (type / modality) | Grade | PMID |
|---|---|---|---|---|
| Moderate-to-severe atopic dermatitis | IL-13 (protein) | lebrikizumab (pharmacologic / antibody) | A | [36920778](https://pubmed.ncbi.nlm.nih.gov/36920778/) |
| Prurigo nodularis | IL-31RA (protein) | nemolizumab (pharmacologic / antibody) | A | [37888917](https://pubmed.ncbi.nlm.nih.gov/37888917/) |
| Generalized pustular psoriasis flare | IL-36R (protein) | spesolimab (pharmacologic / antibody) | A- | [34936739](https://pubmed.ncbi.nlm.nih.gov/34936739/) |
| Severe alopecia areata | JAK3/TEC kinases (protein) | ritlecitinib (pharmacologic / small_molecule) | A | [37062298](https://pubmed.ncbi.nlm.nih.gov/37062298/) |
| Moderately to severely active ulcerative colitis | IL-23 p19 (protein) | mirikizumab (pharmacologic / antibody) | A | [37379135](https://pubmed.ncbi.nlm.nih.gov/37379135/) |
| Moderately to severely active ulcerative colitis | IL-23 p19 (protein) | guselkumab (pharmacologic / antibody) | A | [39706209](https://pubmed.ncbi.nlm.nih.gov/39706209/) |
| Moderately to severely active ulcerative colitis | S1P1/4/5 (protein) | etrasimod (pharmacologic / small_molecule) | A- | [36871574](https://pubmed.ncbi.nlm.nih.gov/36871574/) |
| Moderately to severely active ulcerative colitis | S1P1/5 (protein) | ozanimod (pharmacologic / small_molecule) | A | [34587385](https://pubmed.ncbi.nlm.nih.gov/34587385/) |
| Transthyretin amyloid cardiomyopathy | TTR (protein) | acoramidis (pharmacologic / small_molecule) | A | [38197816](https://pubmed.ncbi.nlm.nih.gov/38197816/) |
| Symptomatic obstructive hypertrophic cardiomyopathy | Cardiac myosin (protein) | aficamten (pharmacologic / small_molecule) | A | [38739079](https://pubmed.ncbi.nlm.nih.gov/38739079/) |
| Pulmonary arterial hypertension | Activin A/GDFs (protein) | sotatercept (pharmacologic / fusion_protein) | A | [36877098](https://pubmed.ncbi.nlm.nih.gov/36877098/) |
| IgA nephropathy with persistent proteinuria | ETA receptor (protein) | atrasentan (pharmacologic / small_molecule) | A- | [39460694](https://pubmed.ncbi.nlm.nih.gov/39460694/) |
| Pyruvate kinase deficiency, non-transfusion-dependent | Pyruvate kinase (protein) | mitapivat (pharmacologic / small_molecule) | A | [35417638](https://pubmed.ncbi.nlm.nih.gov/35417638/) |
| PNH with extravascular hemolysis on a C5 inhibitor | Complement factor D (protein) | danicopan (pharmacologic / small_molecule) | A- | [38030318](https://pubmed.ncbi.nlm.nih.gov/38030318/) |
| Achondroplasia in children | NPR-B (protein) | vosoritide (pharmacologic / peptide) | A- | [32891212](https://pubmed.ncbi.nlm.nih.gov/32891212/) |
| Chronic hypoparathyroidism | PTH1R (protein) | palopegteriparatide (pharmacologic / peptide) | A- | [36271471](https://pubmed.ncbi.nlm.nih.gov/36271471/) |
| RSV lower respiratory tract illness in infants, maternal immunization | RSV prefusion F (protein) | Abrysvo (RSVpreF) (vaccine / subunit_vaccine) | A | [37018474](https://pubmed.ncbi.nlm.nih.gov/37018474/) |
| Mpox and smallpox prevention | Orthopoxvirus (organism) | MVA-BN (vaccine / live_attenuated_vaccine) | B+ | [36460535](https://pubmed.ncbi.nlm.nih.gov/36460535/) |
| RSV lower respiratory tract disease in older adults | RSV prefusion F (protein) | mRNA-1345 (vaccine / mRNA_vaccine) | A | [38091530](https://pubmed.ncbi.nlm.nih.gov/38091530/) |
| Pneumococcal disease prevention in adults | Pneumococcal capsular polysaccharides (carbohydrate) | V116 (vaccine / conjugate_vaccine) | B+ | [38964361](https://pubmed.ncbi.nlm.nih.gov/38964361/) |

**Counts after v21:** papers 50,616 · triples 223 · benchmark anchors 34 · candidates 1,338 · queries 78 · methods 5 · paper_triples 226.

The v21 grade split is **A 12, A- 6, B+ 2**. The additions do **not** create a second A+:

- **A** rows have a randomized phase 3 (or pivotal phase 2/3) primary clinical endpoint with a clear positive result: lebrikizumab (ADvocate1/2), nemolizumab (OLYMPIA 2), ritlecitinib (ALLEGRO), mirikizumab (LUCENT-1/2), guselkumab (QUASAR), ozanimod (True North), acoramidis (ATTRibute-CM), aficamten (SEQUOIA-HCM), sotatercept (STELLAR), mitapivat (ACTIVATE), Abrysvo (MATISSE), and mRNA-1345 (ConquerRSV).
- **A-** rows are positive but have a material limitation: spesolimab (phase 2, n=53), etrasimod (UC 12 difference 10 percentage points), atrasentan (prespecified interim; proteinuria surrogate), danicopan (12-week interim; add-on to a C5 inhibitor), vosoritide (52-week growth-velocity surrogate), and palopegteriparatide (n=84; composite endpoint).
- **B+** rows are MVA-BN (lot-consistency immunogenicity, no field efficacy) and V116 (immunogenicity non-inferiority/superiority, no clinical disease endpoint).

Three semantic cautions specific to v21:

- **Vaccine targets are immunogens, not the same kind of target as a receptor.** Abrysvo and mRNA-1345 map to the RSV prefusion F protein, MVA-BN maps to the whole Orthopoxvirus, and V116 maps to capsular polysaccharides. Do not merge them into a protein-target count without conditioning on `intervention_modality`.
- **Passive immunization is not active vaccination.** No v21 row is passive immunization; nirsevimab remains the v20 example.
- **Single-agent entry does not imply monotherapy in the trial.** Danicopan was added to ravulizumab or eculizumab, and palopegteriparatide was co-administered with conventional calcium/vitamin D during titration. The `method_summary` and `caveat` record the background.
