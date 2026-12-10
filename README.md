# Disease–Target–Intervention Literature Corpus v20

> **Snapshot: 2026-12-10** · **50,596 unique papers** · **203 curated triples** (63 drug + 140 intervention) · **34 benchmark anchors** · **1,338 auto-nominated candidates**
>
> v20 keeps the v19 paper pool and adds 20 **PubMed-verified phase-3 respiratory/immunology, vaccine/antiviral, cardiovascular/renal/haematology, neuropsychiatry, and gastroenterology/rare-disease** intervention rows. `drug` remains a legacy column for compatibility. **Paper count is not triple count; approval is not computational discovery.**

[![Papers](https://img.shields.io/badge/papers-50%2C596-blue)](#what-is-inside)
[![Curated](https://img.shields.io/badge/curated%20triples-203-green)](#curated-triples-203-total)
[![Anchors](https://img.shields.io/badge/benchmark%20anchors-34-purple)](#benchmark-anchors-34)
[![Candidates](https://img.shields.io/badge/auto%20candidates-1%2C338-orange)](#auto-nominated-candidates)

## The one-paragraph result

This repository is a **literature-scale paper pool plus a manually curated evidence layer** for computational disease–target–intervention discovery: 203 paper-backed triples, plus 34 benchmark anchors for textbook, label, combination, and target-less claims. It answers a narrow question: *which papers actually connect a specific disease, a specific target, a specific intervention, and a computational or data-driven discovery method?*

The honest answer is still:

> **Only one triad reaches A+ end-to-end evidence: IPF → TNIK → rentosertib (ISM001-055), PMID 40461817, DOI 10.1038/s41591-025-03743-2.** Generative AI target discovery → generative chemistry → preclinical validation → randomized phase 2a.

Everything else is earlier-stage, preclinical, Mendelian-randomization, network-pharmacology, in-silico, or clinical-translation evidence. v20 adds 20 phase-3 rows but **no second A+**: they demonstrate the breadth of the intervention space, not 20 new AI-discovered targets. The **1,338 candidates are nominations, not validated triples**.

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
| **v20** | **50,596** | **203** | **1,338** | **20 phase-3 respiratory/immunology, vaccine/antiviral, cardiovascular/renal/haematology, neuropsychiatry, gastroenterology/rare-disease rows** |

## v20 expansion: five disease areas, four rows each (2026-12-10)

`curated_v20.py` · `fetch_v20.py` · `build_v20_db.py` · `data/triples_v20.csv`

v20 is additive on v19: it copies the v19 SQLite database, keeps all 183 existing triples and all 34 anchors, and inserts 20 PubMed-verified intervention rows. No corpus rebuild was performed. The 20 papers are in `corpus/corpus_v20_additions.jsonl`; the DB is `disease_target_drug_v20.db`.

| Area | Rows | Interventions |
|---|---:|---|
| Respiratory / immunology | 4 | mepolizumab, benralizumab, omalizumab, voclosporin |
| Vaccines / antivirals | 4 | nirsevimab, R21/Matrix-M, VLA1553, baloxavir marboxil |
| Cardiovascular / renal / haematology | 4 | tolvaptan, luspatercept, caplacizumab, roxadustat |
| Neuropsychiatry | 4 | fremanezumab, atogepant, lumateperone, cariprazine |
| Gastroenterology / rare disease | 4 | ustekinumab, vedolizumab, setmelanotide, burosumab |

Schema notes:

- No new columns and no new `intervention_type`: 18 rows are `pharmacologic` and 2 are `vaccine`.
- No new `intervention_modality` or `target_entity_type` values. Reused modalities include `antibody`, `small_molecule`, `fusion_protein`, `antibody_fragment`, `subunit_vaccine`, `live_attenuated_vaccine`, and `peptide`. `target_entity_type` is `protein` for 19 rows and `organism` for VLA1553.
- `target_cardinality='multi'` for luspatercept (TGF-beta superfamily ligands), lumateperone (5-HT2A/D2 with glutamate modulation), and cariprazine (D3/D2). All other v20 rows use `1`.
- All 20 rows have `drug=NULL`, `curation_status='curated_v20'`, `computational_role='none'`, and `validation_boundary='randomized'`.
- `discovery_mode='clinical_translation'` throughout: these are clinical trial reports, not computational target-discovery or molecule-design papers.

### Selection and verification notes

- Every PMID was located with a PubMed search and the abstract was checked against the PubMed/Europe PMC record before the row was written. Several remembered PMIDs were wrong and were replaced: notably fremanezumab is **29171818** (HALO chronic migraine), not the pooled-safety records that dominate a keyword search.
- No fixed-dose combination is represented as one intervention. All 20 entries are single agents or single molecular entities.
- VLA1553 and setmelanotide are graded **B+**, not A/A-: the VLA1553 pivotal endpoint is seroprotection rather than clinical disease, and setmelanotide's primary evidence is a small single-arm open-label trial with an 8-week placebo-withdrawal sequence.
- The 20 rows deliberately avoid repeating the v19 intervention set; none of these interventions or PMIDs appears in v19.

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

**Counts after v20:** papers 50,596 · triples 203 · benchmark anchors 34 · candidates 1,338 · queries 78 · methods 5 · paper_triples 206.

The v20 grade split is **A 8, A- 10, B+ 2**. The additions do **not** create a second A+:

- **A** rows have a randomized phase 3 primary clinical endpoint with a clear positive result: mepolizumab (MENSA), benralizumab (CALIMA), voclosporin (AURORA 1), R21/Matrix-M (phase 3), fremanezumab (HALO CM), atogepant (ADVANCE), ustekinumab (UNITI/IM-UNITI), and vedolizumab (GEMINI 1).
- **A-** rows are positive but have a material limitation: omalizumab (only 300 mg effective), nirsevimab (hospitalization secondary endpoint NS), baloxavir (symptom-alleviation endpoint and resistance emergence), tolvaptan (hepatic AEs, 23% discontinuation), luspatercept (12-week transfusion-burden window), caplacizumab (small absolute difference in the primary platelet endpoint), roxadustat (n=154, 8 weeks, China only, no CV outcomes), lumateperone (effect size -0.3, only 42 mg positive), cariprazine (only 1.5 mg positive, MADRS -2.5), and burosumab (open-label, n=61).
- **B+** rows are VLA1553 (seroprotection endpoint, no field efficacy) and setmelanotide (single-arm open-label, n=10/11).

Three semantic cautions specific to v20:

- **Vaccine targets are immunogens, not the same kind of target as a receptor.** R21 maps to the parasite CSP protein; VLA1553 maps to the whole chikungunya virus. Do not merge them into a protein-target count without conditioning on `intervention_modality`.
- **Passive immunization is not active vaccination.** Nirsevimab is a monoclonal antibody given to infants, not a vaccine; `intervention_type='pharmacologic'` and `intervention_modality='antibody'` are deliberate.
- **Single-agent entry does not imply monotherapy in the trial.** Voclosporin was added to mycophenolate mofetil and low-dose steroids, and ustekinumab/vedolizumab were tested against placebo on standard background care. The `method_summary` and `caveat` record the background.

## What is inside

| Table | Rows | Purpose |
|---|---:|---|
| `papers` | 50,596 | title, abstract, journal, year, PMID, DOI, arXiv ID, source, tier, type, lexicon hits |
| `triples` | 203 | paper-backed disease–target–intervention evidence; `drug` retained as legacy |
| `benchmark_anchors` | 34 | approved-drug, textbook/label, component-level combination, and negative anchors |
| `candidate_triples` | 1,338 | auto nominations with evidence sentence |
| `paper_triples` | 206 | curated triple ↔ paper links |
| `queries` | 78 | unique search queries, hit count, fetch log |
| `methods` | 5 | method papers |

The `triples` table retains: `intervention`, `intervention_type`, `intervention_modality`, `intervention_tags`, `intervention_status`, `target_entity_type`, `target_cardinality`, `computational_role`, `validation_boundary`, `components_json`. `benchmark_anchors` keeps the same intervention fields where applicable.

`target_type` remains the fine-grained label (e.g. `Class B G protein-coupled receptor`, `Viral cap-dependent endonuclease`). `target_entity_type` is the coarse ontology to use for grouping. `validation_boundary` is a ladder from `in_silico_only` to `regulatory_approval`; it describes how far the evidence goes, not how strong the effect is. `triples.target_cardinality` uses `0/1/2/multi`; `benchmark_anchors.target_cardinality` keeps the v11 vocabulary (`single`, `primary_plus_minor`, `multiple`, `contested`, `none`).

## Benchmark anchors (34)

`benchmark_anchors` is a separate table. It does not pretend that every claim is a single-target chain. v20 keeps the same 34 anchors and the intervention columns added in v14.

| Anchor type | Count | Examples |
|---|---:|---|
| Approved-drug positive | 8 | CML → BCR-ABL1 → imatinib; HER2+ breast → ERBB2 → trastuzumab; ATTR-CM → TTR → tafamidis |
| Textbook / label single-target | 19 | Allergic rhinitis → HRH1 → chlorphenamine; GERD → H+/K+-ATPase → omeprazole; hypertension → CACNA1C → amlodipine |
| Label combination (component-level) | 2 | 咳特灵 → HRH1 → chlorphenamine; 复方甲氧那明 → four components assessed separately |
| Negative / no single target | 5 | 咳特灵 herbal component; noscapine; guaifenesin; Lianhua Qingwen; Liuwei Dihuang |

The 复方甲氧那明 case is one combination row plus four component rows: `cough-multi-asmeton`, `cough-adrb2-methoxyphenamine`, `cough-adorapde-aminophylline`, `cough-hrh1-chlorphenamine-asmeton`, and the negative `cough-none-noscapine`.

The 咳特灵 case is split into `allergic-cough-hrh1-chlorphenamine` (chemical component; H1 is the primary target; `benchmark_ready=partial`) and `cough-none-ficus-microcarpa-extract` (herbal component; no established single target; `benchmark_ready=no`). The full table is `data/benchmark_anchors_v20.csv`.

## Curated triples (203 total)

Grades are evidence grades, not drug efficacy grades.

- **A+**: end-to-end computational discovery → design → clinical validation.
- **A / A-**: strong causal or clinical support, with at least one link still inferred.
- **B+ / B / B-**: preclinical, MR, network, or early clinical evidence.
- **C**: in-silico only.

The 203 rows are in `data/triples_v20.csv`. The 20 v20 rows are listed above; the earlier 183 rows are documented in the v19 README and in the versioned sections of this repository. The v13 rows keep their original `grade`; their `intervention`/`computational_role`/`validation_boundary` values are a best-effort compatibility backfill, not a re-curation.

## Auto-nominated candidates

The 1,338 candidates are unchanged from v13–v19. They are sentence-level nominations where disease, target, and drug co-occur with a computational method term. They are **not** validated triples and should not be counted as new evidence.

The high tier still contains target/drug and cell-line mismatches. Use `candidate_triples.confidence` and read the evidence sentence before promoting anything into `triples`.

## Database schema

Quick start:

```bash
gunzip -c data/disease_target_drug_v20.db.gz > /tmp/disease_target_drug_v20.db
sqlite3 /tmp/disease_target_drug_v20.db
```

```sql
-- v20 rows
SELECT triple_id, disease, target, intervention, intervention_modality, grade
FROM triples
WHERE curation_status = 'curated_v20'
ORDER BY triple_id;

-- New v20 modalities and entity types
SELECT target_entity_type, intervention_modality, COUNT(*) AS n
FROM triples
WHERE curation_status = 'curated_v20'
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
con = sqlite3.connect("disease_target_drug_v20.db")
con.row_factory = sqlite3.Row
rows = con.execute("""
    SELECT disease, target, intervention, grade, validation_boundary
    FROM triples
    WHERE curation_status = 'curated_v20'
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
6. **Curate** 203 paper-backed triples (63 drug + 140 intervention), plus 34 anchors that keep approval, textbook, label, combination, and negative evidence separate from paper-backed triples.
7. **Reuse** the v10 classification for the older records; only the v13 additions were reclassified with the v13 lexicons.

## Limitations

1. **Title/abstract level, not full text.** No tables, figures, supplements, or full-text extraction.
2. **Europe PMC is not exhaustive.** The original broad query sampled about 29.1% of its result set.
3. **Candidates are noisy.** The high tier contains obvious target/drug and cell-line mismatches.
4. **Vector dedupe is lexical, not semantic.** It misses paraphrase, cross-language, and very short abstracts.
5. **203 paper-backed triples ≠ 203 clinical validations.** Only one A+; the 34 anchors are deliberately separate.
6. **The v13 entries are clinical-translation, not computational discovery.** They improve benchmark coverage for approved targets but do not add a new AI-discovered target.
7. **The 140 intervention entries are a seed, not a census.** They cover major intervention classes but not every modality, and procedure/behavioral targets are deliberately coarse.
8. **The v13 backfill is heuristic.** For the 63 legacy rows, `computational_role` and `validation_boundary` were derived from `discovery_mode` and `clinical_stage`; they were not re-read from each paper. The original `grade`, `method_summary`, and `caveat` remain authoritative.
9. **`guideline` is an intervention-status label, not a paper type.** For procedures it means the intervention is guideline-endorsed; the cited paper may be a retrospective series or a Cochrane review.
10. **No ClinicalTrials.gov / FDA / EMA / HTA cross-check yet.** Stage labels come from paper text; reimbursement and real-world adoption are out of scope.
11. **Vaccine and replacement targets are not interchangeable with inhibitory drug targets.** RSV F, HPV L1, pneumococcal capsular polysaccharide, dengue virus, chikungunya virus, CSP, and enzyme-replacement targets are immunogens or supplied entities, not kinases or receptors. Condition on `intervention_modality` before merging counts.
12. **The v20 evidence was checked against PubMed, but the Europe PMC record is the structured source.** If Europe PMC changes an abstract, the `method_summary` may diverge from the current PubMed text; the PMID remains the verification anchor.

## Reproduce

```bash
python3 fetch_v20.py
python3 build_v20_db.py
```

`fetch_v20.py` pulls the 20 PubMed-verified primary papers into `raw/curated_v20_papers.jsonl`; `build_v20_db.py` copies the v19 DB, inserts the 20 v20 papers/triples, and exports the v20 CSVs. The v20 additions are in `corpus/corpus_v20_additions.jsonl`. The earlier base corpus is `corpus/corpus_v13.jsonl.gz`; v14–v19 additions are `corpus/corpus_v14_additions.jsonl` through `corpus/corpus_v19_additions.jsonl`. The seen-index was not rebuilt.

## License and attribution

- **Compilation, annotations, and derived tables**: CC BY 4.0.
- **Paper metadata and abstracts**: remain subject to the original publisher / Europe PMC / arXiv terms. This repository redistributes them for research and text-mining use with attribution. Rights holders may request removal.
- If you use this corpus, cite the repository and the primary papers for any triples you rely on.

## Citation

```bibtex
@dataset{scalingx_dtd_v20_2026,
  title  = {Disease–Target–Intervention Literature Corpus v20},
  author = {scalingX},
  year   = {2026},
  note   = {50,596 papers; 203 paper-backed triples (63 drug + 140 intervention); 34 benchmark anchors; 1,338 auto candidates},
  url    = {https://github.com/scalingx666-ai/disease-target-drug-db}
}
```

## What this is not

- Not a drug-repurposing oracle.
- Not a validated knowledge graph.
- Not a substitute for reading the primary paper.
- Not a complete census of the field.

If you need one sentence: **50,596 papers are searchable, 203 paper-backed triples (63 drug + 140 intervention) plus 34 cardinality-aware anchors are curated, 1,338 candidates are waiting for review, and exactly one story is A+ end-to-end.**
