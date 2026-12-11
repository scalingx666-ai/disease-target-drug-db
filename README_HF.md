---
pretty_name: Disease–Target–Intervention Literature Corpus v22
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
  data_files: data/papers_v22.csv
- config_name: triples
  data_files: data/triples_v22.csv
- config_name: anchors
  data_files: data/benchmark_anchors_v22.csv
- config_name: candidates
  data_files: data/candidates_v22.csv
- config_name: queries
  data_files: data/queries_v22.csv
- config_name: methods
  data_files: data/methods_v22.csv
---
# Disease–Target–Intervention Literature Corpus v22

> **Snapshot: 2026-12-10** · **50,636 unique papers** · **243 curated triples** (63 drug + 180 intervention) · **34 benchmark anchors** · **1,338 auto-nominated candidates**
>
> v22 keeps the v21 paper pool and adds 20 **PubMed-verified phase-3 or pivotal phase 2/3 neurology/sleep, psychiatry/neurodegeneration, cardiovascular/metabolic, oncology, and infection/haematology/rare-disease** intervention rows. `drug` remains a legacy column for compatibility.

## The one-paragraph result

This dataset is a **literature-scale paper pool plus a manually curated evidence layer** for computational disease–target–intervention discovery: 243 paper-backed triples, plus 34 benchmark anchors for textbook, label, combination, and target-less claims.

The honest answer is still:

> **Only one triad reaches A+ end-to-end evidence: IPF → TNIK → rentosertib (ISM001-055), PMID 40461817, DOI 10.1038/s41591-025-03743-2.**

Everything else is earlier-stage, preclinical, Mendelian-randomization, network-pharmacology, in-silico, or clinical-translation evidence. v22 adds 20 phase-3 or pivotal phase 2/3 rows but **no second A+**. The **1,338 candidates are nominations, not validated triples**.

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
| v21 | 50,616 | 223 | 1,338 | 20 phase-3 or pivotal phase 2/3 inflammatory-skin, gastroenterology, cardiovascular/renal, haematology/rare-disease, vaccine rows |
| **v22** | **50,636** | **243** | **1,338** | **20 phase-3 or pivotal phase 2/3 neurology/sleep, psychiatry/neurodegeneration, cardiovascular/metabolic, oncology, infection/haematology/rare-disease rows** |

## v22 additions

| Disease | Target (entity) | Intervention (type / modality) | Grade | PMID |
|---|---|---|---|---|
| Relapsing multiple sclerosis | S1P1 (protein) | ponesimod (pharmacologic / small_molecule) | A | [33779698](https://pubmed.ncbi.nlm.nih.gov/33779698/) |
| Narcolepsy with or without cataplexy | H3 receptor (protein) | pitolisant (pharmacologic / small_molecule) | A- | [24107292](https://pubmed.ncbi.nlm.nih.gov/24107292/) |
| Narcolepsy | DAT/NET (protein) | solriamfetol (pharmacologic / small_molecule) | A | [30694576](https://pubmed.ncbi.nlm.nih.gov/30694576/) |
| Insomnia disorder | OX1R/OX2R (protein) | daridorexant (pharmacologic / small_molecule) | A | [35065036](https://pubmed.ncbi.nlm.nih.gov/35065036/) |
| Postpartum depression | GABA-A receptors (protein) | zuranolone (pharmacologic / small_molecule) | A | [37491938](https://pubmed.ncbi.nlm.nih.gov/37491938/) |
| Parkinson's disease psychosis | 5-HT2A (protein) | pimavanserin (pharmacologic / small_molecule) | A- | [24183563](https://pubmed.ncbi.nlm.nih.gov/24183563/) |
| Agitation in Alzheimer's dementia | 5-HT2A / D2 (protein) | brexpiprazole (pharmacologic / small_molecule) | B+ | [31708380](https://pubmed.ncbi.nlm.nih.gov/31708380/) |
| Tardive dyskinesia | VMAT2 (protein) | deutetrabenazine (pharmacologic / small_molecule) | A- | [28446646](https://pubmed.ncbi.nlm.nih.gov/28446646/) |
| Heart failure with reduced ejection fraction | SGLT2 (protein) | empagliflozin (pharmacologic / small_molecule) | A | [32865377](https://pubmed.ncbi.nlm.nih.gov/32865377/) |
| Hypertriglyceridemia with cardiovascular risk | Triglyceride-rich lipoprotein metabolism (pathway) | icosapent ethyl (pharmacologic / small_molecule) | A | [30415628](https://pubmed.ncbi.nlm.nih.gov/30415628/) |
| Nonalcoholic steatohepatitis with liver fibrosis | THR-beta (protein) | resmetirom (pharmacologic / small_molecule) | A | [38324483](https://pubmed.ncbi.nlm.nih.gov/38324483/) |
| Familial chylomicronemia syndrome | APOC3 mRNA (rna) | volanesorsen (pharmacologic / ASO) | A- | [31390500](https://pubmed.ncbi.nlm.nih.gov/31390500/) |
| RET fusion-positive NSCLC | RET (protein) | selpercatinib (pharmacologic / small_molecule) | A | [37870973](https://pubmed.ncbi.nlm.nih.gov/37870973/) |
| ALK-positive NSCLC | ALK (protein) | lorlatinib (pharmacologic / small_molecule) | A | [33207094](https://pubmed.ncbi.nlm.nih.gov/33207094/) |
| Relapsed/refractory FLT3-mutated AML | FLT3 (protein) | gilteritinib (pharmacologic / small_molecule) | A | [31665578](https://pubmed.ncbi.nlm.nih.gov/31665578/) |
| Tenosynovial giant cell tumor | CSF1R (protein) | pexidartinib (pharmacologic / small_molecule) | A- | [31229240](https://pubmed.ncbi.nlm.nih.gov/31229240/) |
| HIV-1 prevention | HIV-1 integrase (protein) | cabotegravir (pharmacologic / small_molecule) | A | [34379922](https://pubmed.ncbi.nlm.nih.gov/34379922/) |
| CMV prophylaxis after allogeneic HCT | CMV terminase complex (protein) | letermovir (pharmacologic / small_molecule) | A | [29211658](https://pubmed.ncbi.nlm.nih.gov/29211658/) |
| Hemophilia A or B without inhibitors | TFPI (protein) | marstacimab (pharmacologic / antibody) | A- | [40608864](https://pubmed.ncbi.nlm.nih.gov/40608864/) |
| Primary hyperoxaluria type 1 | HAO1 mRNA (rna) | lumasiran (pharmacologic / siRNA) | A- | [33789010](https://pubmed.ncbi.nlm.nih.gov/33789010/) |

**Counts after v22:** papers 50,636 · triples 243 · benchmark anchors 34 · candidates 1,338 · queries 78 · methods 5 · paper_triples 246.

The v22 grade split is **A 12, A- 7, B+ 1**. Pitolisant, pimavanserin, deutetrabenazine, volanesorsen, pexidartinib, marstacimab, and lumasiran are A- because of small samples, short duration, surrogate endpoints, an open-label intra-patient comparison, or a toxicity-limited programme. Brexpiprazole is B+ because only one of two pivotal phase 3 trials met its primary endpoint.

## Schema

| Table | Rows | Purpose |
|---|---:|---|
| `papers` | 50,636 | title, abstract, journal, year, PMID, DOI, arXiv ID, source, tier, type, lexicon hits |
| `triples` | 243 | paper-backed disease–target–intervention evidence; `drug` retained as legacy |
| `benchmark_anchors` | 34 | approved-drug, textbook/label, component-level combination, and negative anchors |
| `candidate_triples` | 1,338 | auto nominations with evidence sentence |
| `paper_triples` | 246 | curated triple ↔ paper links |
| `queries` | 78 | unique search queries, hit count, fetch log |
| `methods` | 5 | method papers |

`intervention` is the canonical third element. `drug` is a legacy compatibility column and is `NULL` for all v14–v22 intervention rows. `target_type` is the fine-grained label; `target_entity_type` is the coarse ontology. `validation_boundary` describes how far the evidence goes, not how strong the effect is.

## Usage

```python
import sqlite3
con = sqlite3.connect("disease_target_drug_v22.db")
con.row_factory = sqlite3.Row
rows = con.execute("""
    SELECT disease, target, intervention, intervention_modality, grade
    FROM triples
    WHERE curation_status = 'curated_v22'
    ORDER BY grade, disease
""").fetchall()
print(len(rows))
```

```sql
-- New v22 entity types and modalities
SELECT target_entity_type, intervention_modality, COUNT(*) AS n
FROM triples
WHERE curation_status = 'curated_v22'
GROUP BY target_entity_type, intervention_modality
ORDER BY n DESC;
```

## Files

- `disease_target_drug_v22.db` — SQLite database
- `data/papers_v22.csv` — 50,636 papers
- `data/triples_v22.csv` — 243 curated triples
- `data/benchmark_anchors_v22.csv` — 34 anchors
- `data/candidates_v22.csv` — 1,338 auto candidates
- `data/candidate_triples_v22.csv` — candidate-triple rows
- `data/queries_v22.csv` — 78 queries
- `data/methods_v22.csv` — 5 method papers
- `corpus/corpus_v22_additions.jsonl` — 20 new papers as JSONL
- `data/corpus_stats_v22.json` — counts and distributions
- `SHA256SUMS_v22.txt` — SHA-256 manifest

## Limitations

1. Title/abstract level, not full text.
2. Europe PMC is not exhaustive.
3. Candidates are noisy; do not treat co-occurrence as a finding.
4. 243 paper-backed triples are not 243 clinical validations; only one is A+.
5. Vaccine and replacement targets are immunogens or supplied entities, not inhibitory drug targets.
6. The v13 backfill for the 63 legacy rows is heuristic; original `grade` and evidence text remain authoritative.
7. Pitolisant, pimavanserin, deutetrabenazine, volanesorsen, pexidartinib, marstacimab, and lumasiran have material limitations recorded as A-; brexpiprazole is B+ because one of two pivotal trials missed its primary endpoint.
8. Marstacimab used an open-label intra-patient observational comparison, not a concurrent randomized control.

## Citation

```bibtex
@dataset{scalingx_dtd_v22_2026,
  author    = {scalingX},
  title     = {Disease–Target–Intervention Literature Corpus v22},
  year      = {2026},
  publisher = {GitHub and Hugging Face},
  url       = {https://github.com/scalingx666-ai/disease-target-drug-db},
  note      = {50,636 papers; 243 paper-backed triples (63 drug + 180 intervention); 34 benchmark anchors; 1,338 auto candidates}
}
```
