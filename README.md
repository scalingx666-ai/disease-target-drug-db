# Disease–Target–Intervention Literature Corpus v21

> **Snapshot: 2026-12-10** · **50,616 unique papers** · **223 curated triples** (63 drug + 160 intervention) · **34 benchmark anchors** · **1,338 auto-nominated candidates**
>
> v21 keeps the v20 paper pool and adds 20 **PubMed-verified phase-3 or pivotal phase 2/3 inflammatory-skin, gastroenterology, cardiovascular/renal, haematology/rare-disease, and vaccine** intervention rows. `drug` remains a legacy column for compatibility. **Paper count is not triple count; approval is not computational discovery.**

[![Papers](https://img.shields.io/badge/papers-50%2C616-blue)](#what-is-inside)
[![Curated](https://img.shields.io/badge/curated%20triples-223-green)](#curated-triples-223-total)
[![Anchors](https://img.shields.io/badge/benchmark%20anchors-34-purple)](#benchmark-anchors-34)
[![Candidates](https://img.shields.io/badge/auto%20candidates-1%2C338-orange)](#auto-nominated-candidates)

## The one-paragraph result

This repository is a **literature-scale paper pool plus a manually curated evidence layer** for computational disease–target–intervention discovery: 223 paper-backed triples, plus 34 benchmark anchors for textbook, label, combination, and target-less claims. It answers a narrow question: *which papers actually connect a specific disease, a specific target, a specific intervention, and a computational or data-driven discovery method?*

The honest answer is still:

> **Only one triad reaches A+ end-to-end evidence: IPF → TNIK → rentosertib (ISM001-055), PMID 40461817, DOI 10.1038/s41591-025-03743-2.** Generative AI target discovery → generative chemistry → preclinical validation → randomized phase 2a.

Everything else is earlier-stage, preclinical, Mendelian-randomization, network-pharmacology, in-silico, or clinical-translation evidence. v21 adds 20 phase-3 or pivotal phase 2/3 rows but **no second A+**: they demonstrate the breadth of the intervention space, not 20 new AI-discovered targets. The **1,338 candidates are nominations, not validated triples**.

## Version history

| Version | Papers | Curated | Auto candidates | Note |
|---|---:|---:|---:|---|
| v13 | 50,456 | 63 | 1,338 | 6,305 recent papers + 12 clinical-translation triples |
| v14 | 50,476 | 83 | 1,338 | intervention schema; `drug` kept as legacy |
| v15 | 50,496 | 103 | 1,338 | bispecifics, ADCs, radioligands, AAV, ASO, neuromodulation |
| v16 | 50,516 | 123 | 1,338 | cell therapy, vaccines, enzyme replacement, devices, microbiome |
| v17 | 50,536 | 143 | 1,338 | anti-amyloid, bispecific, ADC, oncolytic virus, cancer vaccine, ASO/siRNA |
| v18 | 50,556 | 163 | 1,338 | phase-3 cardiometabolic, renal, respiratory, immunologic, hematologic, neurologic rows |
| v19 | 50,576 | 183 | 1,338 | 20 phase-3 ophthalmology, vaccine, antiviral, neuropsychiatry, cardiovascular/renal, lupus rows |
| v20 | 50,596 | 203 | 1,338 | 20 phase-3 respiratory/immunology, vaccine/antiviral, cardiovascular/renal/haematology, neuropsychiatry, gastroenterology/rare-disease rows |
| **v21** | **50,616** | **223** | **1,338** | **20 phase-3 or pivotal phase 2/3 inflammatory-skin, gastroenterology, cardiovascular/renal, haematology/rare-disease, vaccine rows** |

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

## What is inside

| Table | Rows | Purpose |
|---|---:|---|
| `papers` | 50,616 | title, abstract, journal, year, PMID, DOI, arXiv ID, source, tier, type, lexicon hits |
| `triples` | 223 | paper-backed disease–target–intervention evidence; `drug` retained as legacy |
| `benchmark_anchors` | 34 | approved-drug, textbook/label, component-level combination, and negative anchors |
| `candidate_triples` | 1,338 | auto nominations with evidence sentence |
| `paper_triples` | 226 | curated triple ↔ paper links |
| `queries` | 78 | unique search queries, hit count, fetch log |
| `methods` | 5 | method papers |

The `triples` table retains: `intervention`, `intervention_type`, `intervention_modality`, `intervention_tags`, `intervention_status`, `target_entity_type`, `target_cardinality`, `computational_role`, `validation_boundary`, `components_json`. `benchmark_anchors` keeps the same intervention fields where applicable.

`target_type` remains the fine-grained label (e.g. `Class B G protein-coupled receptor`, `Viral cap-dependent endonuclease`). `target_entity_type` is the coarse ontology to use for grouping. `validation_boundary` is a ladder from `in_silico_only` to `regulatory_approval`; it describes how far the evidence goes, not how strong the effect is. `triples.target_cardinality` uses `0/1/2/multi`; `benchmark_anchors.target_cardinality` keeps the v11 vocabulary (`single`, `primary_plus_minor`, `multiple`, `contested`, `none`).

## Benchmark anchors (34)

`benchmark_anchors` is a separate table. It does not pretend that every claim is a single-target chain. v21 keeps the same 34 anchors and the intervention columns added in v14.

| Anchor type | Count | Examples |
|---|---:|---|
| Approved-drug positive | 8 | CML → BCR-ABL1 → imatinib; HER2+ breast → ERBB2 → trastuzumab; ATTR-CM → TTR → tafamidis |
| Textbook / label single-target | 19 | Allergic rhinitis → HRH1 → chlorphenamine; GERD → H+/K+-ATPase → omeprazole; hypertension → CACNA1C → amlodipine |
| Label combination (component-level) | 2 | 咳特灵 → HRH1 → chlorphenamine; 复方甲氧那明 → four components assessed separately |
| Negative / no single target | 5 | 咳特灵 herbal component; noscapine; guaifenesin; Lianhua Qingwen; Liuwei Dihuang |

The 复方甲氧那明 case is one combination row plus four component rows: `cough-multi-asmeton`, `cough-adrb2-methoxyphenamine`, `cough-adorapde-aminophylline`, `cough-hrh1-chlorphenamine-asmeton`, and the negative `cough-none-noscapine`.

The 咳特灵 case is split into `allergic-cough-hrh1-chlorphenamine` (chemical component; H1 is the primary target; `benchmark_ready=partial`) and `cough-none-ficus-microcarpa-extract` (herbal component; no established single target; `benchmark_ready=no`). The full table is `data/benchmark_anchors_v21.csv`.

## Curated triples (223 total)

Grades are evidence grades, not drug efficacy grades.

- **A+**: end-to-end computational discovery → design → clinical validation.
- **A / A-**: strong causal or clinical support, with at least one link still inferred.
- **B+ / B / B-**: preclinical, MR, network, or early clinical evidence.
- **C**: in-silico only.

The 223 rows are in `data/triples_v21.csv`. The 20 v21 rows are listed above; the earlier 203 rows are documented in the v20 README and in the versioned sections of this repository. The v13 rows keep their original `grade`; their `intervention`/`computational_role`/`validation_boundary` values are a best-effort compatibility backfill, not a re-curation.

## Auto-nominated candidates

The 1,338 candidates are unchanged from v13–v20. They are sentence-level nominations where disease, target, and drug co-occur with a computational method term. They are **not** validated triples and should not be counted as new evidence.

The high tier still contains target/drug and cell-line mismatches. Use `candidate_triples.confidence` and read the evidence sentence before promoting anything into `triples`.

## Database schema

Quick start:

```bash
gunzip -c data/disease_target_drug_v21.db.gz > /tmp/disease_target_drug_v21.db
sqlite3 /tmp/disease_target_drug_v21.db
```

```sql
-- v21 rows
SELECT triple_id, disease, target, intervention, intervention_modality, grade
FROM triples
WHERE curation_status = 'curated_v21'
ORDER BY triple_id;

-- New v21 modalities and entity types
SELECT target_entity_type, intervention_modality, COUNT(*) AS n
FROM triples
WHERE curation_status = 'curated_v21'
GROUP BY target_entity_type, intervention_modality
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
con = sqlite3.connect("disease_target_drug_v21.db")
con.row_factory = sqlite3.Row
rows = con.execute("""
    SELECT disease, target, intervention, grade, validation_boundary
    FROM triples
    WHERE curation_status = 'curated_v21'
    ORDER BY grade, disease
""").fetchall()
print(len(rows), rows[0]["disease"])
```

## Method

1. **Fetch** Europe PMC with `format=json&resultType=core&pageSize=500&cursorMark=...` and arXiv with the export API.
2. **Exact dedupe** on DOI, PMID, arXiv ID, and normalized title.
3. **Near-duplicate filter**: title (weighted ×2) + abstract → unigram + bigram → 65,536-dimensional hashed TF-IDF → L2 normalize → cosine ≥ 0.90.
4. **Classify** with expanded disease / target / drug lexicons and method keyword families.
5. **Nominate** sentence-level triples when disease + target + drug co-occur with a computational method.
6. **Curate** 223 paper-backed triples (63 drug + 160 intervention), plus 34 anchors that keep approval, textbook, label, combination, and negative evidence separate from paper-backed triples.
7. **Reuse** the v10 classification for the older records; only the v13 additions were reclassified with the v13 lexicons.

## Limitations

1. **Title/abstract level, not full text.** No tables, figures, supplements, or full-text extraction.
2. **Europe PMC is not exhaustive.** The original broad query sampled about 29.1% of its result set.
3. **Candidates are noisy.** The high tier contains obvious target/drug and cell-line mismatches.
4. **Vector dedupe is lexical, not semantic.** It misses paraphrase, cross-language, and very short abstracts.
5. **223 paper-backed triples ≠ 223 clinical validations.** Only one A+; the 34 anchors are deliberately separate.
6. **The v13 entries are clinical-translation, not computational discovery.** They improve benchmark coverage for approved targets but do not add a new AI-discovered target.
7. **The 160 intervention entries are a seed, not a census.** They cover major intervention classes but not every modality, and procedure/behavioral targets are deliberately coarse.
8. **The v13 backfill is heuristic.** For the 63 legacy rows, `computational_role` and `validation_boundary` were derived from `discovery_mode` and `clinical_stage`; they were not re-read from each paper. The original `grade`, `method_summary`, and `caveat` remain authoritative.
9. **`guideline` is an intervention-status label, not a paper type.** For procedures it means the intervention is guideline-endorsed; the cited paper may be a retrospective series or a Cochrane review.
10. **No ClinicalTrials.gov / FDA / EMA / HTA cross-check yet.** Stage labels come from paper text; reimbursement and real-world adoption are out of scope.
11. **Vaccine and replacement targets are not interchangeable with inhibitory drug targets.** RSV F, HPV L1, pneumococcal capsular polysaccharide, dengue virus, chikungunya virus, CSP, and enzyme-replacement targets are immunogens or supplied entities, not kinases or receptors. Condition on `intervention_modality` before merging counts.
12. **The v21 evidence was checked against PubMed, but the Europe PMC record is the structured source.** If Europe PMC changes an abstract, the `method_summary` may diverge from the current PubMed text; the PMID remains the verification anchor.

## Reproduce

```bash
python3 fetch_v21.py
python3 build_v21_db.py
```

`fetch_v21.py` pulls the 20 PubMed-verified primary papers into `raw/curated_v21_papers.jsonl`; `build_v21_db.py` copies the v20 DB, inserts the 20 v21 papers/triples, and exports the v21 CSVs. The v21 additions are in `corpus/corpus_v21_additions.jsonl`. The earlier base corpus is `corpus/corpus_v13.jsonl.gz`; v14–v20 additions are `corpus/corpus_v14_additions.jsonl` through `corpus/corpus_v20_additions.jsonl`. The seen-index was not rebuilt.

## License and attribution

- **Compilation, annotations, and derived tables**: CC BY 4.0.
- **Paper metadata and abstracts**: remain subject to the original publisher / Europe PMC / arXiv terms. This repository redistributes them for research and text-mining use with attribution. Rights holders may request removal.
- If you use this corpus, cite the repository and the primary papers for any triples you rely on.

## Citation

```bibtex
@dataset{scalingx_dtd_v21_2026,
  title  = {Disease–Target–Intervention Literature Corpus v21},
  author = {scalingX},
  year   = {2026},
  note   = {50,616 papers; 223 paper-backed triples (63 drug + 160 intervention); 34 benchmark anchors; 1,338 auto candidates},
  url    = {https://github.com/scalingx666-ai/disease-target-drug-db}
}
```

## What this is not

- Not a drug-repurposing oracle.
- Not a validated knowledge graph.
- Not a substitute for reading the primary paper.
- Not a complete census of the field.

If you need one sentence: **50,616 papers are searchable, 223 paper-backed triples (63 drug + 160 intervention) plus 34 cardinality-aware anchors are curated, 1,338 candidates are waiting for review, and exactly one story is A+ end-to-end.**
