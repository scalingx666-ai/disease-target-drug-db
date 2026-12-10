---
pretty_name: Disease–Target–Intervention Literature Corpus v21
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
  data_files: data/papers_v21.csv
- config_name: triples
  data_files: data/triples_v21.csv
- config_name: anchors
  data_files: data/benchmark_anchors_v21.csv
- config_name: candidates
  data_files: data/candidates_v21.csv
- config_name: queries
  data_files: data/queries_v21.csv
- config_name: methods
  data_files: data/methods_v21.csv
---

# Disease–Target–Intervention Literature Corpus v21

> **Snapshot: 2026-12-10** · **50,616 unique papers** · **223 curated triples** (63 drug + 160 intervention) · **34 benchmark anchors** · **1,338 auto-nominated candidates**
>
> v21 keeps the v20 paper pool and adds 20 **PubMed-verified phase-3 or pivotal phase 2/3 inflammatory-skin, gastroenterology, cardiovascular/renal, haematology/rare-disease, and vaccine** intervention rows. `drug` remains a legacy column for compatibility.

## The one-paragraph result

This dataset is a **literature-scale paper pool plus a manually curated evidence layer** for computational disease–target–intervention discovery: 223 paper-backed triples, plus 34 benchmark anchors for textbook, label, combination, and target-less claims.

The honest answer is still:

> **Only one triad reaches A+ end-to-end evidence: IPF → TNIK → rentosertib (ISM001-055), PMID 40461817, DOI 10.1038/s41591-025-03743-2.**

Everything else is earlier-stage, preclinical, Mendelian-randomization, network-pharmacology, in-silico, or clinical-translation evidence. v21 adds 20 phase-3 or pivotal phase 2/3 rows but **no second A+**. The **1,338 candidates are nominations, not validated triples**.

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

## v21 additions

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

The v21 grade split is **A 12, A- 6, B+ 2**. MVA-BN and V116 are B+ because their pivotal phase 3 endpoints are immunogenicity and safety, not clinical disease protection. Spesolimab is A- because Effisayil 1 is a phase 2 trial. Abrysvo is A because the severe RSV lower respiratory tract illness endpoint was met, although the all-RSV endpoint did not meet its statistical criterion.

## Schema

| Table | Rows | Purpose |
|---|---:|---|
| `papers` | 50,616 | title, abstract, journal, year, PMID, DOI, arXiv ID, source, tier, type, lexicon hits |
| `triples` | 223 | paper-backed disease–target–intervention evidence; `drug` retained as legacy |
| `benchmark_anchors` | 34 | approved-drug, textbook/label, component-level combination, and negative anchors |
| `candidate_triples` | 1,338 | auto nominations with evidence sentence |
| `paper_triples` | 226 | curated triple ↔ paper links |
| `queries` | 78 | unique search queries, hit count, fetch log |
| `methods` | 5 | method papers |

`intervention` is the canonical third element. `drug` is a legacy compatibility column and is `NULL` for all v14–v21 intervention rows. `target_type` is the fine-grained label; `target_entity_type` is the coarse ontology. `validation_boundary` describes how far the evidence goes, not how strong the effect is.

## Usage

```python
import sqlite3
con = sqlite3.connect("disease_target_drug_v21.db")
con.row_factory = sqlite3.Row
rows = con.execute("""
    SELECT disease, target, intervention, intervention_modality, grade
    FROM triples
    WHERE curation_status = 'curated_v21'
    ORDER BY grade, disease
""").fetchall()
print(len(rows))
```

```sql
-- New v21 entity types and modalities
SELECT target_entity_type, intervention_modality, COUNT(*) AS n
FROM triples
WHERE curation_status = 'curated_v21'
GROUP BY target_entity_type, intervention_modality
ORDER BY n DESC;
```

## Files

- `disease_target_drug_v21.db` — SQLite database
- `data/papers_v21.csv` — 50,616 papers
- `data/triples_v21.csv` — 223 curated triples
- `data/benchmark_anchors_v21.csv` — 34 anchors
- `data/candidates_v21.csv` — 1,338 auto candidates
- `data/candidate_triples_v21.csv` — candidate-triple rows
- `data/queries_v21.csv` — 78 queries
- `data/methods_v21.csv` — 5 method papers
- `corpus/corpus_v21_additions.jsonl` — 20 new papers as JSONL
- `data/corpus_stats_v21.json` — counts and distributions
- `SHA256SUMS_v21.txt` — SHA-256 manifest

## Limitations

1. Title/abstract level, not full text.
2. Europe PMC is not exhaustive.
3. Candidates are noisy; do not treat co-occurrence as a finding.
4. 223 paper-backed triples are not 223 clinical validations; only one is A+.
5. Vaccine and replacement targets are immunogens or supplied entities, not inhibitory drug targets.
6. The v13 backfill for the 63 legacy rows is heuristic; original `grade` and evidence text remain authoritative.
7. Spesolimab, etrasimod, atrasentan, danicopan, vosoritide, and palopegteriparatide have material limitations recorded as A-; MVA-BN and V116 are B+ because their endpoints are immunogenicity, not clinical efficacy.

## Citation

```bibtex
@dataset{scalingx_dtd_v21_2026,
  author    = {scalingX},
  title     = {Disease–Target–Intervention Literature Corpus v21},
  year      = {2026},
  publisher = {GitHub and Hugging Face},
  url       = {https://github.com/scalingx666-ai/disease-target-drug-db},
  note      = {50,616 papers; 223 paper-backed triples (63 drug + 160 intervention); 34 benchmark anchors; 1,338 auto candidates}
}
```
