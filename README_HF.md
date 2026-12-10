---
pretty_name: Disease–Target–Intervention Literature Corpus v19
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
  data_files: data/papers_v19.csv
- config_name: triples
  data_files: data/triples_v19.csv
- config_name: anchors
  data_files: data/benchmark_anchors_v19.csv
- config_name: candidates
  data_files: data/candidates_v19.csv
- config_name: queries
  data_files: data/queries_v19.csv
- config_name: methods
  data_files: data/methods_v19.csv
---

# Disease–Target–Intervention Literature Corpus v19

> **Snapshot: 2026-12-10** · **50,576 unique papers** · **183 curated triples** (63 drug + 120 intervention) · **34 benchmark anchors** · **1,338 auto-nominated candidates**
>
> v19 keeps the v18 paper pool and adds 20 **PubMed-verified phase-3 ophthalmology, vaccine, antiviral, neuropsychiatry, cardiovascular/renal, and lupus** intervention rows. `drug` remains as a legacy column for compatibility.

## The one-paragraph result

This dataset is a **literature-scale paper pool plus a manually curated evidence layer** for computational disease–target–intervention discovery: 183 paper-backed triples, plus 34 benchmark anchors for textbook, label, combination, and target-less claims.

The honest answer is still:

> **Only one triad reaches A+ end-to-end evidence: IPF → TNIK → rentosertib (ISM001-055), PMID 40461817, DOI 10.1038/s41591-025-03743-2.**

Everything else is earlier-stage, preclinical, Mendelian-randomization, network-pharmacology, in-silico, or clinical-translation evidence. v19 adds 20 phase-3 rows but **no second A+**. The **1,338 candidates are nominations, not validated triples**.

## Version history

| Version | Papers | Curated | Auto candidates | Note |
|---|---:|---:|---:|---|
| v13 | 50,456 | 63 | 1,338 | 6,305 recent papers + 12 clinical-translation triples |
| v14 | 50,476 | 83 | 1,338 | intervention schema; `drug` kept as legacy |
| v15 | 50,496 | 103 | 1,338 | bispecifics, ADCs, radioligands, AAV, ASO, neuromodulation |
| v16 | 50,516 | 123 | 1,338 | cell therapy, vaccines, enzyme replacement, devices, microbiome |
| v17 | 50,536 | 143 | 1,338 | anti-amyloid, bispecific, ADC, oncolytic virus, cancer vaccine, ASO/siRNA |
| v18 | 50,556 | 163 | 1,338 | phase-3 cardiometabolic, renal, respiratory, immunologic, hematologic, neurologic rows |
| **v19** | **50,576** | **183** | **1,338** | **20 phase-3 ophthalmology, vaccine, antiviral, neuropsychiatry, cardiovascular/renal, lupus rows** |

## v19 additions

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

**Counts after v19:** papers 50,576 · triples 183 · benchmark anchors 34 · candidates 1,338 · queries 78 · methods 5 · paper_triples 186.

## Schema

| Table | Rows | Purpose |
|---|---:|---|
| `papers` | 50,576 | title, abstract, journal, year, PMID, DOI, arXiv ID, source, tier, type, lexicon hits |
| `triples` | 183 | paper-backed disease–target–intervention evidence; `drug` retained as legacy |
| `benchmark_anchors` | 34 | approved-drug, textbook/label, component-level combination, and negative anchors |
| `candidate_triples` | 1,338 | auto nominations with evidence sentence |
| `paper_triples` | 186 | curated triple ↔ paper links |
| `queries` | 78 | unique search queries, hit count, fetch log |
| `methods` | 5 | method papers |

`intervention` is the canonical third element. `drug` is a legacy compatibility column and is `NULL` for all v14–v19 intervention rows. `target_type` is the fine-grained label; `target_entity_type` is the coarse ontology. `validation_boundary` describes how far the evidence goes, not how strong the effect is.

## Usage

```python
import sqlite3
con = sqlite3.connect("disease_target_drug_v19.db")
con.row_factory = sqlite3.Row
rows = con.execute("""
    SELECT disease, target, intervention, intervention_modality, grade
    FROM triples
    WHERE curation_status = 'curated_v19'
    ORDER BY grade, disease
""").fetchall()
print(len(rows))
```

```sql
-- New v19 entity types and modalities
SELECT target_entity_type, intervention_modality, COUNT(*) AS n
FROM triples
WHERE curation_status = 'curated_v19'
GROUP BY target_entity_type, intervention_modality
ORDER BY n DESC;
```

## Files

- `disease_target_drug_v19.db` — SQLite database
- `data/papers_v19.csv` — 50,576 papers
- `data/triples_v19.csv` — 183 curated triples
- `data/benchmark_anchors_v19.csv` — 34 anchors
- `data/candidates_v19.csv` — 1,338 auto candidates
- `data/candidate_triples_v19.csv` — candidate-triple rows
- `data/queries_v19.csv` — 78 queries
- `data/methods_v19.csv` — 5 method papers
- `corpus/corpus_v19_additions.jsonl` — 20 new papers as JSONL
- `data/corpus_stats_v19.json` — counts and distributions
- `SHA256SUMS_v19.txt` — SHA-256 manifest

## Limitations

1. Title/abstract level, not full text.
2. Europe PMC is not exhaustive.
3. Candidates are noisy; do not treat co-occurrence as a finding.
4. 183 paper-backed triples are not 183 clinical validations; only one is A+.
5. Vaccine and replacement targets are immunogens or supplied entities, not inhibitory drug targets.
6. The v13 backfill for the 63 legacy rows is heuristic; original `grade` and evidence text remain authoritative.

## Citation

```bibtex
@dataset{scalingx_dtd_v19_2026,
  author    = {scalingX},
  title     = {Disease–Target–Intervention Literature Corpus v19},
  year      = {2026},
  publisher = {GitHub and Hugging Face},
  url       = {https://github.com/scalingx666-ai/disease-target-drug-db},
  note      = {50,576 papers; 183 paper-backed triples (63 drug + 120 intervention); 34 benchmark anchors; 1,338 auto candidates}
}
```
