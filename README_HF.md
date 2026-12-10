---
pretty_name: Disease–Target–Intervention Literature Corpus v20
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
  data_files: data/papers_v20.csv
- config_name: triples
  data_files: data/triples_v20.csv
- config_name: anchors
  data_files: data/benchmark_anchors_v20.csv
- config_name: candidates
  data_files: data/candidates_v20.csv
- config_name: queries
  data_files: data/queries_v20.csv
- config_name: methods
  data_files: data/methods_v20.csv
---

# Disease–Target–Intervention Literature Corpus v20

> **Snapshot: 2026-12-10** · **50,596 unique papers** · **203 curated triples** (63 drug + 140 intervention) · **34 benchmark anchors** · **1,338 auto-nominated candidates**
>
> v20 keeps the v19 paper pool and adds 20 **PubMed-verified phase-3 respiratory/immunology, vaccine/antiviral, cardiovascular/renal/haematology, neuropsychiatry, and gastroenterology/rare-disease** intervention rows. `drug` remains a legacy column for compatibility.

## The one-paragraph result

This dataset is a **literature-scale paper pool plus a manually curated evidence layer** for computational disease–target–intervention discovery: 203 paper-backed triples, plus 34 benchmark anchors for textbook, label, combination, and target-less claims.

The honest answer is still:

> **Only one triad reaches A+ end-to-end evidence: IPF → TNIK → rentosertib (ISM001-055), PMID 40461817, DOI 10.1038/s41591-025-03743-2.**

Everything else is earlier-stage, preclinical, Mendelian-randomization, network-pharmacology, in-silico, or clinical-translation evidence. v20 adds 20 phase-3 rows but **no second A+**. The **1,338 candidates are nominations, not validated triples**.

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

## v20 additions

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

The v20 grade split is **A 8, A- 10, B+ 2**. VLA1553 and setmelanotide are B+ because their pivotal evidence is seroprotection or a small single-arm open-label design; the rest are randomized phase 3 trials with clinical endpoints.

## Schema

| Table | Rows | Purpose |
|---|---:|---|
| `papers` | 50,596 | title, abstract, journal, year, PMID, DOI, arXiv ID, source, tier, type, lexicon hits |
| `triples` | 203 | paper-backed disease–target–intervention evidence; `drug` retained as legacy |
| `benchmark_anchors` | 34 | approved-drug, textbook/label, component-level combination, and negative anchors |
| `candidate_triples` | 1,338 | auto nominations with evidence sentence |
| `paper_triples` | 206 | curated triple ↔ paper links |
| `queries` | 78 | unique search queries, hit count, fetch log |
| `methods` | 5 | method papers |

`intervention` is the canonical third element. `drug` is a legacy compatibility column and is `NULL` for all v14–v20 intervention rows. `target_type` is the fine-grained label; `target_entity_type` is the coarse ontology. `validation_boundary` describes how far the evidence goes, not how strong the effect is.

## Usage

```python
import sqlite3
con = sqlite3.connect("disease_target_drug_v20.db")
con.row_factory = sqlite3.Row
rows = con.execute("""
    SELECT disease, target, intervention, intervention_modality, grade
    FROM triples
    WHERE curation_status = 'curated_v20'
    ORDER BY grade, disease
""").fetchall()
print(len(rows))
```

```sql
-- New v20 entity types and modalities
SELECT target_entity_type, intervention_modality, COUNT(*) AS n
FROM triples
WHERE curation_status = 'curated_v20'
GROUP BY target_entity_type, intervention_modality
ORDER BY n DESC;
```

## Files

- `disease_target_drug_v20.db` — SQLite database
- `data/papers_v20.csv` — 50,596 papers
- `data/triples_v20.csv` — 203 curated triples
- `data/benchmark_anchors_v20.csv` — 34 anchors
- `data/candidates_v20.csv` — 1,338 auto candidates
- `data/candidate_triples_v20.csv` — candidate-triple rows
- `data/queries_v20.csv` — 78 queries
- `data/methods_v20.csv` — 5 method papers
- `corpus/corpus_v20_additions.jsonl` — 20 new papers as JSONL
- `data/corpus_stats_v20.json` — counts and distributions
- `SHA256SUMS_v20.txt` — SHA-256 manifest

## Limitations

1. Title/abstract level, not full text.
2. Europe PMC is not exhaustive.
3. Candidates are noisy; do not treat co-occurrence as a finding.
4. 203 paper-backed triples are not 203 clinical validations; only one is A+.
5. Vaccine and replacement targets are immunogens or supplied entities, not inhibitory drug targets.
6. The v13 backfill for the 63 legacy rows is heuristic; original `grade` and evidence text remain authoritative.
7. VLA1553 and setmelanotide have pivotal endpoints short of randomized clinical efficacy; their B+ grades are deliberate.

## Citation

```bibtex
@dataset{scalingx_dtd_v20_2026,
  author    = {scalingX},
  title     = {Disease–Target–Intervention Literature Corpus v20},
  year      = {2026},
  publisher = {GitHub and Hugging Face},
  url       = {https://github.com/scalingx666-ai/disease-target-drug-db},
  note      = {50,596 papers; 203 paper-backed triples (63 drug + 140 intervention); 34 benchmark anchors; 1,338 auto candidates}
}
```
