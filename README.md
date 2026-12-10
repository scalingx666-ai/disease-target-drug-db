# Disease–Target–Intervention Literature Corpus v19

> **Snapshot: 2026-12-10** · **50,576 unique papers** · **183 curated triples** (63 drug + 120 intervention) · **34 benchmark anchors** · **1,338 auto-nominated candidates**
>
> v19 keeps the v18 paper pool and adds 20 **PubMed-verified phase-3 ophthalmology, vaccine, antiviral, neuropsychiatry, cardiovascular/renal, and lupus** intervention rows. `drug` remains as a legacy column for compatibility. **Paper count is not triple count; approval is not computational discovery.**

[![Papers](https://img.shields.io/badge/papers-50%2C576-blue)](#what-is-inside)
[![Curated](https://img.shields.io/badge/curated%20triples-183-green)](#curated-triples-183-total)
[![Anchors](https://img.shields.io/badge/benchmark%20anchors-34-purple)](#benchmark-anchors-34)
[![Candidates](https://img.shields.io/badge/auto%20candidates-1%2C338-orange)](#auto-nominated-candidates)

## The one-paragraph result

This repository is a **literature-scale paper pool plus a manually curated evidence layer** for computational disease–target–intervention discovery: 183 paper-backed triples, plus 34 benchmark anchors for textbook, label, combination, and target-less claims. It answers a narrow question: *which papers actually connect a specific disease, a specific target, a specific intervention, and a computational or data-driven discovery method?*

The honest answer is still:

> **Only one triad reaches A+ end-to-end evidence: IPF → TNIK → rentosertib (ISM001-055), PMID 40461817, DOI 10.1038/s41591-025-03743-2.** Generative AI target discovery → generative chemistry → preclinical validation → randomized phase 2a.

Everything else is earlier-stage, preclinical, Mendelian-randomization, network-pharmacology, in-silico, or clinical-translation evidence. v19 adds 20 phase-3 rows but **no second A+**: they demonstrate the breadth of the intervention space, not 20 new AI-discovered targets. The **1,338 candidates are nominations, not validated triples**.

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

Detailed v14–v18 expansion sections are preserved in the `v18.0.0` tag's README.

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
- `target_cardinality='multi'` for faricimab (VEGF-A/Ang-2), 9vHPV (9 L1 types), PCV20 (20 serotypes), TAK-003 (4 dengue serotypes), and esketamine (NMDA receptor subunits). Sparsentan and faricimab are single molecules with two distinct targets, not fixed-dose combinations; nirmatrelvir is a single antiviral with ritonavir as a pharmacokinetic booster.
- All 20 rows have `drug=NULL`, `curation_status='curated_v19'`, `computational_role='none'`, and `validation_boundary='randomized'`.

### Two selection decisions that changed the draft

- **Avacopan was removed.** The ADVOCATE primary paper (PMID 33596356) was retracted by *NEJM* on 2026-06-29 (retraction notice PMID 42377355). It cannot be used as v19 evidence.
- **Combination products were removed.** `cabotegravir + rilpivirine` and `sacubitril/valsartan` are fixed-dose combinations with two active targets. Per the project rule that combinations must be split into components, they were replaced with the single agents **fostemsavir** and **omecamtiv mecarbil**. v19 therefore contains no combination product entered as one intervention.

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

- **A** rows are randomized phase 3 trials with a clinical endpoint and a clear positive primary result: aflibercept, faricimab, ranibizumab, RSVPreF3 OA, 9vHPV, TAK-003, nirmatrelvir, erenumab, rimegepant, and vericiguat.
- **A-** rows are randomized phase 3 trials that are smaller, use a surrogate or composite endpoint, or have a neutral key secondary: avacincaptad (phase 2/3, GA growth rate), remdesivir (time to recovery; mortality NS), fostemsavir (8-day randomized phase), lenacapavir (n=72; day-15 viral load), esketamine (n=227; MADRS), valbenazine (n=225; AIMS), omecamtiv (primary composite positive, CV death neutral), sparsentan (proteinuria primary; kidney composite NS), and anifrolumab (BICLA composite).
- **B+** is PCV20: the pivotal trial used immunogenicity and safety, not clinical pneumococcal disease, and serotype 8 missed noninferiority.

Five semantic cautions:

- **Vaccine targets are immunogens, not the same kind of target as a receptor.** RSVPreF3 and 9vHPV map to protein antigens, while PCV20 maps to a carbohydrate capsule and TAK-003 to the whole organism. Do not merge them into a protein-target count without conditioning on `intervention_modality`.
- **Aflibercept is a fusion protein, not an antibody.** It is a VEGF receptor-Fc decoy; `intervention_modality='fusion_protein'` keeps that distinction. Faricimab is a true bispecific antibody.
- **Avacincaptad is an aptamer, not an siRNA or ASO.** It is a PEGylated RNA aptamer that binds C5; `intervention_modality='aptamer'` is deliberate.
- **Ritonavir is a booster, not a second target.** The nirmatrelvir row records only Mpro as the target and notes ritonavir in `components_json` and `caveat`.
- **Sparsentan is one molecule with two targets.** `target_cardinality='2'` is not a combination product; both ETA and AT1 are engaged by the same molecule.

## What is inside

| Table | Rows | Purpose |
|---|---:|---|
| `papers` | 50,576 | title, abstract, journal, year, PMID, DOI, arXiv ID, source, tier, type, lexicon hits |
| `triples` | 183 | paper-backed disease–target–intervention evidence; `drug` retained as legacy |
| `benchmark_anchors` | 34 | approved-drug, textbook/label, component-level combination, and negative anchors |
| `candidate_triples` | 1,338 | auto nominations with evidence sentence |
| `paper_triples` | 186 | curated triple ↔ paper links |
| `queries` | 78 | unique search queries, hit count, fetch log |
| `methods` | 5 | method papers |

The `triples` table retains: `intervention`, `intervention_type`, `intervention_modality`, `intervention_tags`, `intervention_status`, `target_entity_type`, `target_cardinality`, `computational_role`, `validation_boundary`, `components_json`. `benchmark_anchors` keeps the same intervention fields where applicable.

`target_type` remains the fine-grained label (e.g. `Class B G protein-coupled receptor`, `Viral cysteine protease`). `target_entity_type` is the coarse ontology to use for grouping. `validation_boundary` is a ladder from `in_silico_only` to `regulatory_approval`; it describes how far the evidence goes, not how strong the effect is. `triples.target_cardinality` uses `0/1/2/multi`; `benchmark_anchors.target_cardinality` keeps the v11 vocabulary (`single`, `primary_plus_minor`, `multiple`, `contested`, `none`).

## Benchmark anchors (34)

`benchmark_anchors` is a separate table. It does not pretend that every claim is a single-target chain. v19 keeps the same 34 anchors and the intervention columns added in v14.

| Anchor type | Count | Examples |
|---|---:|---|
| Approved-drug positive | 8 | CML → BCR-ABL1 → imatinib; HER2+ breast → ERBB2 → trastuzumab; ATTR-CM → TTR → tafamidis |
| Textbook / label single-target | 19 | Allergic rhinitis → HRH1 → chlorphenamine; GERD → H+/K+-ATPase → omeprazole; hypertension → CACNA1C → amlodipine |
| Label combination (component-level) | 2 | 咳特灵 → HRH1 → chlorphenamine; 复方甲氧那明 → four components assessed separately |
| Negative / no single target | 5 | 咳特灵 herbal component; noscapine; guaifenesin; Lianhua Qingwen; Liuwei Dihuang |

The 复方甲氧那明 case is one combination row plus four component rows: `cough-multi-asmeton`, `cough-adrb2-methoxyphenamine`, `cough-adorapde-aminophylline`, `cough-hrh1-chlorphenamine-asmeton`, and the negative `cough-none-noscapine`.

The 咳特灵 case is split into `allergic-cough-hrh1-chlorphenamine` (chemical component; H1 is the primary target; `benchmark_ready=partial`) and `cough-none-ficus-microcarpa-extract` (herbal component; no established single target; `benchmark_ready=no`). The full table is `data/benchmark_anchors_v19.csv`.

## Curated triples (183 total)

Grades are evidence grades, not drug efficacy grades.

- **A+**: end-to-end computational discovery → design → clinical validation.
- **A / A-**: strong causal or clinical support, with at least one link still inferred.
- **B+ / B / B-**: preclinical, MR, network, or early clinical evidence.
- **C**: in-silico only.

The 183 rows are in `data/triples_v19.csv`. The 20 v19 rows are listed above; the earlier 163 rows are documented in the README at the `v18.0.0` tag. The v13 rows keep their original `grade`; their `intervention`/`computational_role`/`validation_boundary` values are a best-effort compatibility backfill, not a re-curation.

## Auto-nominated candidates

The 1,338 candidates are unchanged from v13–v18. They are sentence-level nominations where disease, target, and drug co-occur with a computational method term. They are **not** validated triples and should not be counted as new evidence.

The high tier still contains target/drug and cell-line mismatches. Use `candidate_triples.confidence` and read the evidence sentence before promoting anything into `triples`.

## Database schema

Quick start:

```bash
gunzip -c data/disease_target_drug_v19.db.gz > /tmp/disease_target_drug_v19.db
sqlite3 /tmp/disease_target_drug_v19.db
```

```sql
-- v19 rows
SELECT triple_id, disease, target, intervention, intervention_modality, grade
FROM triples
WHERE curation_status = 'curated_v19'
ORDER BY triple_id;

-- New entity types and modalities
SELECT target_entity_type, intervention_modality, COUNT(*) AS n
FROM triples
WHERE curation_status = 'curated_v19'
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
con = sqlite3.connect("disease_target_drug_v19.db")
con.row_factory = sqlite3.Row
rows = con.execute("""
    SELECT disease, target, intervention, grade, validation_boundary
    FROM triples
    WHERE curation_status = 'curated_v19'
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
6. **Curate** 183 paper-backed triples (63 drug + 120 intervention), plus 34 anchors that keep approval, textbook, label, combination, and negative evidence separate from paper-backed triples.
7. **Reuse** the v10 classification for the older records; only the v13 additions were reclassified with the v13 lexicons.

## Limitations

1. **Title/abstract level, not full text.** No tables, figures, supplements, or full-text extraction.
2. **Europe PMC is not exhaustive.** The original broad query sampled about 29.1% of its result set.
3. **Candidates are noisy.** The high tier contains obvious target/drug and cell-line mismatches.
4. **Vector dedupe is lexical, not semantic.** It misses paraphrase, cross-language, and very short abstracts.
5. **183 paper-backed triples ≠ 183 clinical validations.** Only one A+; the 34 anchors are deliberately separate.
6. **The v13 entries are clinical-translation, not computational discovery.** They improve benchmark coverage for approved targets but do not add a new AI-discovered target.
7. **The 120 intervention entries are a seed, not a census.** They cover major intervention classes but not every modality, and procedure/behavioral targets are deliberately coarse.
8. **The v13 backfill is heuristic.** For the 63 legacy rows, `computational_role` and `validation_boundary` were derived from `discovery_mode` and `clinical_stage`; they were not re-read from each paper. The original `grade`, `method_summary`, and `caveat` remain authoritative.
9. **`guideline` is an intervention-status label, not a paper type.** For procedures it means the intervention is guideline-endorsed; the cited paper may be a retrospective series or a Cochrane review.
10. **No ClinicalTrials.gov / FDA / EMA / HTA cross-check yet.** Stage labels come from paper text; reimbursement and real-world adoption are out of scope.
11. **Vaccine and replacement targets are not interchangeable with inhibitory drug targets.** RSV F, HPV L1, pneumococcal capsular polysaccharide, dengue virus, and enzyme-replacement targets are immunogens or supplied entities, not kinases or receptors. Condition on `intervention_modality` before merging counts.
12. **The v19 evidence was checked against PubMed, but the Europe PMC record is the structured source.** If Europe PMC changes an abstract, the `method_summary` may diverge from the current PubMed text; the PMID remains the verification anchor.

## Reproduce

```bash
python3 fetch_v19.py
python3 build_v19_db.py
```

`fetch_v19.py` pulls the 20 PubMed-verified primary papers into `raw/curated_v19_papers.jsonl`; `build_v19_db.py` copies the v18 DB, inserts the 20 v19 papers/triples, and exports the v19 CSVs. The v19 additions are in `corpus/corpus_v19_additions.jsonl`. The earlier base corpus is `corpus/corpus_v13.jsonl.gz`; v14–v18 additions are `corpus/corpus_v14_additions.jsonl` through `corpus/corpus_v18_additions.jsonl`. The seen-index was not rebuilt.

## License and attribution

- **Compilation, annotations, and derived tables**: CC BY 4.0.
- **Paper metadata and abstracts**: remain subject to the original publisher / Europe PMC / arXiv terms. This repository redistributes them for research and text-mining use with attribution. Rights holders may request removal.
- If you use this corpus, cite the repository and the primary papers for any triples you rely on.

## Citation

```bibtex
@dataset{scalingx_dtd_v19_2026,
  title  = {Disease–Target–Intervention Literature Corpus v19},
  author = {scalingX},
  year   = {2026},
  note   = {50,576 papers; 183 paper-backed triples (63 drug + 120 intervention); 34 benchmark anchors; 1,338 auto candidates},
  url    = {https://github.com/scalingx666-ai/disease-target-drug-db}
}
```

## What this is not

- Not a drug-repurposing oracle.
- Not a validated knowledge graph.
- Not a substitute for reading the primary paper.
- Not a complete census of the field.

If you need one sentence: **50,576 papers are searchable, 183 paper-backed triples (63 drug + 120 intervention) plus 34 cardinality-aware anchors are curated, 1,338 candidates are waiting for review, and exactly one story is A+ end-to-end.**
