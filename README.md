# Disease–Target–Intervention Literature Corpus v22

> **Snapshot: 2026-12-10** · **50,636 unique papers** · **243 curated triples** (63 drug + 180 intervention) · **34 benchmark anchors** · **1,338 auto-nominated candidates**
>
> v22 keeps the v21 paper pool and adds 20 **PubMed-verified phase-3 or pivotal phase 2/3 neurology/sleep, psychiatry/neurodegeneration, cardiovascular/metabolic, oncology, and infection/haematology/rare-disease** intervention rows. `drug` remains a legacy column for compatibility. **Paper count is not triple count; approval is not computational discovery.**

[![Papers](https://img.shields.io/badge/papers-50%2C636-blue)](#what-is-inside)
[![Curated](https://img.shields.io/badge/curated%20triples-243-green)](#curated-triples-243-total)
[![Anchors](https://img.shields.io/badge/benchmark%20anchors-34-purple)](#benchmark-anchors-34)
[![Candidates](https://img.shields.io/badge/auto%20candidates-1%2C338-orange)](#auto-nominated-candidates)

## The one-paragraph result

This repository is a **literature-scale paper pool plus a manually curated evidence layer** for computational disease–target–intervention discovery: 243 paper-backed triples, plus 34 benchmark anchors for textbook, label, combination, and target-less claims. It answers a narrow question: *which papers actually connect a specific disease, a specific target, a specific intervention, and a computational or data-driven discovery method?*

The honest answer is still:

> **Only one triad reaches A+ end-to-end evidence: IPF → TNIK → rentosertib (ISM001-055), PMID 40461817, DOI 10.1038/s41591-025-03743-2.** Generative AI target discovery → generative chemistry → preclinical validation → randomized phase 2a.

Everything else is earlier-stage, preclinical, Mendelian-randomization, network-pharmacology, in-silico, or clinical-translation evidence. v22 adds 20 phase-3 or pivotal phase 2/3 rows but **no second A+**: they demonstrate the breadth of the intervention space, not 20 new AI-discovered targets. The **1,338 candidates are nominations, not validated triples**.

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

## v22 expansion: five disease areas, four rows each (2026-12-10)

`curated_v22.py` · `fetch_v22.py` · `build_v22_db.py` · `data/triples_v22.csv`

v22 is additive on v21: it copies the v21 SQLite database, keeps all 223 existing triples and all 34 anchors, and inserts 20 PubMed-verified intervention rows. No corpus rebuild was performed. The 20 papers are in `corpus/corpus_v22_additions.jsonl`; the DB is `disease_target_drug_v22.db`.

| Area | Rows | Interventions |
|---|---:|---|
| Neurology / sleep | 4 | ponesimod, pitolisant, solriamfetol, daridorexant |
| Psychiatry / neurodegeneration | 4 | zuranolone, pimavanserin, brexpiprazole, deutetrabenazine |
| Cardiovascular / metabolic | 4 | empagliflozin, icosapent ethyl, resmetirom, volanesorsen |
| Oncology | 4 | selpercatinib, lorlatinib, gilteritinib, pexidartinib |
| Infection / haematology / rare disease | 4 | cabotegravir, letermovir, marstacimab, lumasiran |

Schema notes:
- No new columns and no new `intervention_type`: all 20 rows are `pharmacologic`.
- No new `intervention_modality` or `target_entity_type` values. Reused modalities are `small_molecule` (17), `antibody` (1), `ASO` (1), and `siRNA` (1).
- `target_entity_type` is `protein` for 17 rows, `rna` for volanesorsen and lumasiran, and `pathway` for icosapent ethyl.
- All 20 rows have `drug=NULL`, `curation_status='curated_v22'`, and `computational_role='none'`.
- Nineteen rows have `validation_boundary='randomized'`; marstacimab is `prospective_clinical` because BASIS used an open-label, intra-patient observational comparison rather than a concurrent randomized control.
- `discovery_mode='clinical_translation'` throughout: these are clinical trial reports, not computational target-discovery or molecule-design papers.

### Selection and verification notes

- Every PMID was located with a PubMed search and the abstract was checked against the PubMed record before the row was written. No remembered PMID was accepted without a matching title and abstract.
- No fixed-dose combination is represented as one intervention. All 20 entries are single agents or single molecular entities.
- Ponesimod is **A**: OPTIMUM met its primary annualized relapse rate endpoint versus teriflunomide, but the confirmed disability accumulation endpoint did not separate significantly.
- Pitolisant is **A-**: HARMONY I was small (n=95), short (8 weeks), and did not meet its prespecified non-inferiority margin versus modafinil, although it beat placebo on the Epworth Sleepiness Scale.
- Pimavanserin is **A-**: the phase 3 trial was 6 weeks and 199 patients, with a modest SAPS-PD difference and no active antipsychotic comparator.
- Brexpiprazole is **B+**: only one of the two pivotal phase 3 trials met its primary endpoint; the positive flexible-dose result in Study 2 was a post hoc analysis at 2 mg/day.
- Deutetrabenazine is **A-**: ARM-TD was small (n=117), and the CGIC treatment-success endpoint was not statistically significant despite a positive AIMS primary endpoint.
- Volanesorsen is **A-**: APPROACH was small (n=66), the primary endpoint was a triglyceride surrogate, and thrombocytopenia required enhanced monitoring. It is approved in the EU but not the US.
- Pexidartinib is **A-**: ENLIVEN was small (n=120) and enrollment stopped early because of mixed or cholestatic hepatotoxicity.
- Marstacimab is **A-**: BASIS was open-label with an intra-patient historical observational comparison, not a concurrent randomized control.
- Lumasiran is **A-**: ILLUMINATE-A was small (n=39), and the primary endpoint was urinary oxalate excretion, a surrogate for kidney failure and systemic oxalosis.
- Icosapent ethyl is **A** but the mineral-oil placebo and the atrial fibrillation / bleeding signals are recorded in the caveat.
- Selpercatinib, lorlatinib, and gilteritinib are **A** despite open-label designs because each met a randomized primary efficacy endpoint against an active control.
- Cabotegravir is **A**: HPTN 083 was stopped early for efficacy at a preplanned interim analysis, with INSTI resistance in some infections diagnosed after CAB-LA exposure.
- Letermovir is **A**: the primary endpoint included imputation for missing data and discontinuations, which is recorded in the caveat.
- Zuranolone is **A**: the trial was 45 days and used placebo rather than an active comparator.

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

The v22 grade split is **A 12, A- 7, B+ 1**. The additions do **not** create a second A+:
- **A** rows have a randomized phase 3 (or pivotal phase 2/3) primary clinical endpoint with a clear positive result: ponesimod, solriamfetol, daridorexant, zuranolone, empagliflozin, icosapent ethyl, resmetirom, selpercatinib, lorlatinib, gilteritinib, cabotegravir, and letermovir.
- **A-** rows are positive but have a material limitation: pitolisant (n=95, 8 weeks, non-inferiority vs modafinil not met), pimavanserin (6 weeks, n=199), deutetrabenazine (n=117, CGIC not significant), volanesorsen (n=66, triglyceride surrogate, thrombocytopenia), pexidartinib (n=120, stopped early, hepatotoxicity), marstacimab (open-label intra-patient comparison), and lumasiran (n=39, urinary oxalate surrogate).
- **B+** is brexpiprazole: one of two phase 3 trials positive; the flexible-dose result was a post hoc 2 mg/day analysis.

Three semantic cautions specific to v22:
- **Target heterogeneity is real.** Icosapent ethyl maps to a lipid-metabolic pathway rather than a single protein; volanesorsen and lumasiran map to mRNAs; brexpiprazole, daridorexant, and solriamfetol have two or more targets. Do not merge them into a single-protein count without conditioning on `target_entity_type` and `target_cardinality`.
- **Open-label oncology and antiviral trials can still be A.** Selpercatinib, lorlatinib, gilteritinib, cabotegravir, and letermovir used randomized or noninferiority designs with a clear primary endpoint; the open-label or interim limitations are in `caveat`, not hidden by the grade.
- **Single-agent entry does not imply monotherapy in the trial.** Icosapent ethyl was added to statin therapy; empagliflozin was added to recommended heart-failure therapy; letermovir was used for prophylaxis after transplantation.

## What is inside

| Table | Rows | Purpose |
|---|---:|---|
| `papers` | 50,636 | title, abstract, journal, year, PMID, DOI, arXiv ID, source, tier, type, lexicon hits |
| `triples` | 243 | paper-backed disease–target–intervention evidence; `drug` retained as legacy |
| `benchmark_anchors` | 34 | approved-drug, textbook/label, component-level combination, and negative anchors |
| `candidate_triples` | 1,338 | auto nominations with evidence sentence |
| `paper_triples` | 246 | curated triple ↔ paper links |
| `queries` | 78 | unique search queries, hit count, fetch log |
| `methods` | 5 | method papers |

The `triples` table retains: `intervention`, `intervention_type`, `intervention_modality`, `intervention_tags`, `intervention_status`, `target_entity_type`, `target_cardinality`, `computational_role`, `validation_boundary`, `components_json`. `benchmark_anchors` keeps the same intervention fields where applicable.

`target_type` remains the fine-grained label. `target_entity_type` is the coarse ontology to use for grouping. `validation_boundary` is a ladder from `in_silico_only` to `regulatory_approval`; it describes how far the evidence goes, not how strong the effect is. `triples.target_cardinality` uses `0/1/2/multi`; `benchmark_anchors.target_cardinality` keeps the v11 vocabulary (`single`, `primary_plus_minor`, `multiple`, `contested`, `none`).

## Benchmark anchors (34)

`benchmark_anchors` is a separate table. It does not pretend that every claim is a single-target chain. v22 keeps the same 34 anchors and the intervention columns added in v14.

| Anchor type | Count | Examples |
|---|---:|---|
| Approved-drug positive | 8 | CML → BCR-ABL1 → imatinib; HER2+ breast → ERBB2 → trastuzumab; ATTR-CM → TTR → tafamidis |
| Textbook / label single-target | 19 | Allergic rhinitis → HRH1 → chlorphenamine; GERD → H+/K+-ATPase → omeprazole; hypertension → CACNA1C → amlodipine |
| Label combination (component-level) | 2 | 咳特灵 → HRH1 → chlorphenamine; 复方甲氧那明 → four components assessed separately |
| Negative / no single target | 5 | 咳特灵 herbal component; noscapine; guaifenesin; Lianhua Qingwen; Liuwei Dihuang |

The 复方甲氧那明 case is one combination row plus four component rows: `cough-multi-asmeton`, `cough-adrb2-methoxyphenamine`, `cough-adorapde-aminophylline`, `cough-hrh1-chlorphenamine-asmeton`, and the negative `cough-none-noscapine`.

The 咳特灵 case is split into `allergic-cough-hrh1-chlorphenamine` (chemical component; H1 is the primary target; `benchmark_ready=partial`) and `cough-none-ficus-microcarpa-extract` (herbal component; no established single target; `benchmark_ready=no`). The full table is `data/benchmark_anchors_v22.csv`.

## Curated triples (243 total)

Grades are evidence grades, not drug efficacy grades.

- **A+**: end-to-end computational discovery → design → clinical validation.
- **A / A-**: strong causal or clinical support, with at least one link still inferred.
- **B+ / B / B-**: preclinical, MR, network, or early clinical evidence.
- **C**: in-silico only.

The 243 rows are in `data/triples_v22.csv`. The 20 v22 rows are listed above; the earlier 223 rows are documented in the v21 README and in the versioned sections of this repository. The v13 rows keep their original `grade`; their `intervention`/`computational_role`/`validation_boundary` values are a best-effort compatibility backfill, not a re-curation.

## Auto-nominated candidates

The 1,338 candidates are unchanged from v13–v21. They are sentence-level nominations where disease, target, and drug co-occur with a computational method term. They are **not** validated triples and should not be counted as new evidence.

The high tier still contains target/drug and cell-line mismatches. Use `candidate_triples.confidence` and read the evidence sentence before promoting anything into `triples`.

## Database schema

Quick start:

```bash
gunzip -c data/disease_target_drug_v22.db.gz > /tmp/disease_target_drug_v22.db
sqlite3 /tmp/disease_target_drug_v22.db
```

```sql
-- v22 rows
SELECT triple_id, disease, target, intervention, intervention_modality, grade
FROM triples
WHERE curation_status = 'curated_v22'
ORDER BY triple_id;

-- New v22 entity types and modalities
SELECT target_entity_type, intervention_modality, COUNT(*) AS n
FROM triples
WHERE curation_status = 'curated_v22'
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
con = sqlite3.connect("disease_target_drug_v22.db")
con.row_factory = sqlite3.Row
rows = con.execute("""
    SELECT disease, target, intervention, grade, validation_boundary
    FROM triples
    WHERE curation_status = 'curated_v22'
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
6. **Curate** 243 paper-backed triples (63 drug + 180 intervention), plus 34 anchors that keep approval, textbook, label, combination, and negative evidence separate from paper-backed triples.
7. **Reuse** the v10 classification for the older records; only the v13 additions were reclassified with the v13 lexicons.

## Limitations

1. **Title/abstract level, not full text.** No tables, figures, supplements, or full-text extraction.
2. **Europe PMC is not exhaustive.** The original broad query sampled about 29.1% of its result set.
3. **Candidates are noisy.** The high tier contains obvious target/drug and cell-line mismatches.
4. **Vector dedupe is lexical, not semantic.** It misses paraphrase, cross-language, and very short abstracts.
5. **243 paper-backed triples ≠ 243 clinical validations.** Only one A+; the 34 anchors are deliberately separate.
6. **The v13 entries are clinical-translation, not computational discovery.** They improve benchmark coverage for approved targets but do not add a new AI-discovered target.
7. **The 180 intervention entries are a seed, not a census.** They cover major intervention classes but not every modality, and procedure/behavioral targets are deliberately coarse.
8. **The v13 backfill is heuristic.** For the 63 legacy rows, `computational_role` and `validation_boundary` were derived from `discovery_mode` and `clinical_stage`; they were not re-read from each paper. The original `grade`, `method_summary`, and `caveat` remain authoritative.
9. **`guideline` is an intervention-status label, not a paper type.** For procedures it means the intervention is guideline-endorsed; the cited paper may be a retrospective series or a Cochrane review.
10. **No ClinicalTrials.gov / FDA / EMA / HTA cross-check yet.** Stage labels come from paper text; reimbursement and real-world adoption are out of scope.
11. **Vaccine and replacement targets are not interchangeable with inhibitory drug targets.** RSV F, HPV L1, pneumococcal capsular polysaccharide, dengue virus, chikungunya virus, CSP, and enzyme-replacement targets are immunogens or supplied entities, not kinases or receptors. Condition on `intervention_modality` before merging counts.
12. **The v22 evidence was checked against PubMed, but the Europe PMC record is the structured source.** If Europe PMC changes an abstract, the `method_summary` may diverge from the current PubMed text; the PMID remains the verification anchor.
13. **Open-label and interim evidence is retained, not hidden.** Marstacimab used an intra-patient observational comparison; selpercatinib, lorlatinib, and gilteritinib were open-label; cabotegravir stopped early for efficacy. These limitations are in `caveat` and are reflected in the grade where material.

## Reproduce

```bash
python3 fetch_v22.py
python3 build_v22_db.py
```

`fetch_v22.py` pulls the 20 PubMed-verified primary papers into `raw/curated_v22_papers.jsonl`; `build_v22_db.py` copies the v21 DB, inserts the 20 v22 papers/triples, and exports the v22 CSVs. The v22 additions are in `corpus/corpus_v22_additions.jsonl`. The earlier base corpus is `corpus/corpus_v13.jsonl.gz`; v14–v21 additions are `corpus/corpus_v14_additions.jsonl` through `corpus/corpus_v21_additions.jsonl`. The seen-index was not rebuilt.

## License and attribution

- **Compilation, annotations, and derived tables**: CC BY 4.0.
- **Paper metadata and abstracts**: remain subject to the original publisher / Europe PMC / arXiv terms. This repository redistributes them for research and text-mining use with attribution. Rights holders may request removal.
- If you use this corpus, cite the repository and the primary papers for any triples you rely on.

## Citation

```bibtex
@dataset{scalingx_dtd_v22_2026,
  title  = {Disease–Target–Intervention Literature Corpus v22},
  author = {scalingX},
  year   = {2026},
  note   = {50,636 papers; 243 paper-backed triples (63 drug + 180 intervention); 34 benchmark anchors; 1,338 auto candidates},
  url    = {https://github.com/scalingx666-ai/disease-target-drug-db}
}
```

## What this is not

- Not a drug-repurposing oracle.
- Not a validated knowledge graph.
- Not a substitute for reading the primary paper.
- Not a complete census of the field.

If you need one sentence: **50,636 papers are searchable, 243 paper-backed triples (63 drug + 180 intervention) plus 34 cardinality-aware anchors are curated, 1,338 candidates are waiting for review, and exactly one story is A+ end-to-end.**
