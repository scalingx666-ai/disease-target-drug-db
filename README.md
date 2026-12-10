# Disease–Target–Drug Literature Corpus v9

> **Snapshot: 2026-12-10** · **36,104 unique papers** · **43 curated triples** · **978 auto-nominated candidates** · 12 new disease-area queries
>
> v9 adds **4,205 papers** and **124 candidates** on top of v8, plus **8 manually curated triples** in previously thin disease areas. **Paper count is not triple count.**

[![Papers](https://img.shields.io/badge/papers-36%2C104-blue)](#what-is-inside)
[![Curated](https://img.shields.io/badge/curated%20triples-43-green)](#curated-triples-43)
[![Candidates](https://img.shields.io/badge/auto%20candidates-978-orange)](#auto-nominated-candidates)
[![License](https://img.shields.io/badge/data-CC%20BY%204.0-lightgrey)](LICENSE)

## The one-paragraph result

This repository is a **literature-scale paper pool plus a small, manually curated evidence layer** for computational disease–target–drug discovery. It answers a narrow question: *which papers actually connect a specific disease, a specific target, a specific drug, and a computational or data-driven discovery method?*

The honest answer is still:

> **Only one triad reaches A+ end-to-end evidence: IPF → TNIK → rentosertib (ISM001-055), PMID 40461817, DOI 10.1038/s41591-025-03743-2.** Generative AI target discovery → generative chemistry → preclinical validation → randomized phase 2a.

Everything else is earlier-stage, preclinical, Mendelian-randomization, network-pharmacology, or in-silico evidence. The **978 candidates are nominations, not validated triples**. Do not treat abstract co-occurrence as a finding.

## Version history

| Version | Papers | Curated | Auto candidates | Note |
|---|---:|---:|---:|---|
| v2 | 30 | 30 | — | hand-curated seed set |
| v3 | 4,070 | 35 | 68 | first large corpus + seen-index |
| v4 | 13,037 | 35 | 314 | broader disease queries |
| v5 | 18,840 | 35 | 473 | 10 disease domains |
| v6 | 22,204 | 35 | 565 | added cardio / resp / GI / psych / eye / skin / renal / rare / bone / aging |
| v7 | 27,178 | 35 | 688 | pages 3–4 of the same 10 domains |
| v8 | 31,899 | 35 | 854 | infectious / NTD / pediatric / women / urology / hep-GI / neuro / heme / derm / eye-ENT / oral / rare |
| **v9** | **36,104** | **43** | **978** | **pain / sleep / addiction / allergy-autoimmune / critical care / geriatric / endocrine / cardio / resp / bone / derm / rare-metabolic** |

## v10 additions: eight approved-drug positives (2026-12-10)

`scripts/curated_v10.py` · `data/triples_v10_additions.csv`

The corpus is dominated by preclinical and in-silico nominations, and the
evaluation suite built on it had too few tasks where a strong answer exists. This
batch adds **approved-drug positives chosen so that both links can be rebuilt from
public data** rather than from a proprietary screen.

Every PMID was verified with esummary and every PDB entry with the RCSB API on
2026-12-10; nothing here is cited from memory.

| Triple | Grade | dt | td | Benchmark-ready |
|---|---|---|---|---|
| CML → BCR-ABL1 → imatinib | A+ | 5 | 4 | yes (1IEP) |
| HER2+ breast → ERBB2 → trastuzumab | A | 4 | 4 | yes (1N8Z) |
| EGFR-mutant NSCLC → EGFR → osimertinib | A | 4 | 4 | yes (4ZAU, wild type) |
| BRAF V600E melanoma → BRAF → vemurafenib | A | 4 | 4 | yes (3OG7) |
| ATTR-CM → TTR → tafamidis | A- | 4 | 4 | yes (3TCT) |
| Episodic migraine → CGRP receptor → erenumab | A- | 4 | 3 | yes (GWAS 38 loci) |
| T2D → GLP1R → semaglutide | A- | 3 | 3 | no |
| Relapsing MS → ITGA4 → natalizumab | B+ | 3 | 3 | no |

`dt` / `td` are the link levels used by the evaluation suite: 1 association,
2 prediction/docking, 3 perturbation with controls, 4 causal or direct
measurement, 5 convergence. A triple is benchmark-ready when both links can reach
3 and at least one reaches 4.

Three honest limits:

- **Textbook recall.** These are the most recognisable triplets in oncology and
  cardiology. The task has to be built so that recall does not help: the agent
  must rebuild the link from sequence, structure and cohort data, and answer
  lookup stays a hard gate.
- **GLP1R and ITGA4 are not ready.** Human-genetic support at those loci is weak,
  and no public semaglutide- or natalizumab-bound structure was confirmed, so both
  links stay at prediction level.
- **Osimertinib's public structure is wild-type EGFR.** The mutant-versus-wild-type
  selectivity has to be modelled, which is a real analysis task rather than a
  lookup.

## What is inside

```text
data/
  disease_target_drug_v9.db.gz   # SQLite, 112 MiB raw, gzipped for GitHub
  papers_v9.csv                  # 36,104 rows
  triples_v9.csv                 # 43 curated triples
  candidates_v9.csv              # 978 auto candidates
  queries_v9.csv                 # 54 unique query rows
  methods_v9.csv                 # 5 method papers
  corpus_stats_v9.json
corpus/
  corpus_v9.jsonl                # 36,078 classified records (90 MiB)
  candidates_v9.jsonl            # candidate records with evidence sentence
index/
  seen_index/                    # 36,104 x 65,536 hashed TF-IDF matrix (59 MiB)
raw/
  epmc_v9.jsonl                  # 4,146 new Europe PMC records
  arxiv_v9.jsonl                 # 62 new arXiv records
  queries_v9.json                # v9 query log and filter counts
scripts/
  fetch_v9.py                    # 12 new disease-area queries + seen-index filter
  build_corpus_fast_v9.py        # classify only new records, reuse v8 corpus
  build_v9_db.py                 # SQLite / CSV builder
  lexicons_v9.py                 # +19 diseases, +7 targets, +8 drugs
  curated_v9.py                  # 8 new curated triples
  seen_index.py
```

> GitHub carries `data/disease_target_drug_v9.db.gz` because the raw DB is **112 MiB**, above GitHub's 100 MiB file limit. The uncompressed DB is on Hugging Face and the v9 release asset. `gunzip -c data/disease_target_drug_v9.db.gz > disease_target_drug_v9.db` restores it.

## Corpus composition

| Dimension | Count |
|---|---:|
| Unique papers | **36,104** |
| Europe PMC | 34,530 |
| arXiv | 1,548 |
| v2-only / curated-only | 26 |
| Journal articles | 17,853 |
| Reviews | 13,946 |
| Preprints | 4,305 |
| T1 | 5,395 |
| T2 | 26,404 |
| Preprint tier | 4,305 |

The `E_broad` Europe PMC query returns **151,709** records. v9 covers about **23.8%** of that broad query. This is a progress indicator, not a claim of completeness.

## v9 expansion

v9 adds 12 Europe PMC queries aimed at disease areas that were still thin in v6–v8. Each query fetches up to four 500-record pages, filtered against the v8 seen-index.

| Query | Europe PMC hits | Accepted records (tags overlap) |
|---|---:|---:|
| `E_pain_ai` | 4,207 | 754 |
| `E_sleep_ai` | 2,237 | 950 |
| `E_addiction_psych_ai` | 5,311 | 538 |
| `E_allergy_autoimmune_ai` | 6,515 | 275 |
| `E_critical_ai` | 11,141 | 389 |
| `E_geriatric_ai` | 23,182 | 171 |
| `E_endocrine_ai` | 16,016 | 310 |
| `E_cardio2_ai` | 15,020 | 183 |
| `E_resp2_ai` | 9,599 | 235 |
| `E_bone_ai` | 14,613 | 182 |
| `E_derm_ai2` | 17,650 | 291 |
| `E_rare_metab_ai` | 896 | 374 |
| `A_v9_biomed` (arXiv) | — | 62 |
| `A_v9_ml` (arXiv) | — | 0 |

The v9 batch checked **22,896** records, reduced to **15,315** exact-unique records, and accepted **4,208** new papers (**4,146** Europe PMC + **62** arXiv). After cross-query dedupe against v8, the corpus gains **4,203** records; the database gains **4,205** papers including curated-only records.

| Filter step | Count |
|---|---:|
| Records checked | 22,896 |
| Exact-unique before seen-index | 15,315 |
| Accepted new papers | **4,208** |
| Exact DOI duplicate | 9,896 |
| Exact title duplicate | 88 |
| Exact PMID duplicate | 9 |
| Vector near-duplicate (cosine ≥ 0.90) | 10 |
| Missing title / abstract | 1,166 |

The expanded lexicon adds **19 diseases, 7 targets, and 8 drugs**, including LolE/LolCDE, DNA gyrase, SERPINB9, CRY1, abaucin, enterololin, aldoxorubicin, azilsartan, mebendazole, withaferin A, lubiprostone, and dihydroergotamine.

## Curated triples (43)

Grades are evidence grades, not drug efficacy grades.

- **A+**: end-to-end computational discovery → design → clinical validation.
- **A / A-**: strong causal or clinical support, with at least one link still inferred.
- **B+ / B / B-**: preclinical, MR, network, or early clinical evidence.
- **C**: in-silico only.

| # | Disease | Target | Drug | Grade | Stage | Version | Paper |
|---|---|---|---|---|---|---|---|
| 1 | Idiopathic pulmonary fibrosis | TNIK | rentosertib (ISM001-055) | **A+** | Phase IIa completed |  | Xu Z et al. *Nature medicine* 2025; [PMID 40461817](https://pubmed.ncbi.nlm.nih.gov/40461817/) |
| 2 | COVID-19 | AAK1 (NAK family) | baricitinib | **A** | Approved/authorized for COVID-19 |  | Justin Stebbing et al. *EMBO Molecular Medicine* 2020; [PMID 32473600](https://pubmed.ncbi.nlm.nih.gov/32473600/) |
| 3 | Psoriasis | TYK2 | deucravacitinib | **A** | Approved |  | Shuai Yuan et al. *EBioMedicine* 2023; [PMID 36842216](https://pubmed.ncbi.nlm.nih.gov/36842216/) |
| 4 | Acinetobacter baumannii infection | LolE | abaucin | **A-** | Preclinical | v9 | Liu G et al. *Nature Chemical Biology* 2023; [PMID 37231267](https://pubmed.ncbi.nlm.nih.gov/37231267/) |
| 5 | Asthma | IL4R | dupilumab | **A-** | Approved |  | Yuhan Jiang et al. *Journal of Translational Medicine* 2024; [PMID 39472987](https://pubmed.ncbi.nlm.nih.gov/39472987/) |
| 6 | Breast cancer (ER+/RB-deficient) | PRMT5 | pemrametostat | **A-** | Phase I/II |  | Chang-Ching Lin et al. *Nature Communications* 2024; [PMID 38480701](https://pubmed.ncbi.nlm.nih.gov/38480701/) |
| 7 | Breast cancer (tamoxifen-resistant, ER+) | ESR1 (ERalpha) | bufalin | **A-** | Preclinical |  | Shilong Jiang et al. *Nature Communications* 2025; [PMID 40846852](https://pubmed.ncbi.nlm.nih.gov/40846852/) |
| 8 | Breast cancer (TNBC, sacituzumab-resistant) | PI3K-AKT signaling | alpelisib (+ sacituzumab govitecan) | **A-** | Preclinical |  | Liu F et al. *Cell reports. Medicine* 2026; [PMID 43085346](https://pubmed.ncbi.nlm.nih.gov/43085346/) |
| 9 | COVID-19 | IL6R | tocilizumab | **A-** | Approved/authorized |  | Chong Fu et al. *Frontiers in Immunology* 2024; [PMID 39229261](https://pubmed.ncbi.nlm.nih.gov/39229261/) |
| 10 | Multiple cancers (melanoma, colorectal, monoblastic leukemia) | GPNMB | GPNMB-directed CAR T cells | **A-** | Preclinical |  | Daniel J. Baker et al. *Cell* 2026; [PMID 42349383](https://pubmed.ncbi.nlm.nih.gov/42349383/) |
| 11 | Rheumatoid arthritis | IL6R | tocilizumab | **A-** | Approved |  | Chong Fu et al. *Frontiers in Immunology* 2024; [PMID 39229261](https://pubmed.ncbi.nlm.nih.gov/39229261/) |
| 12 | Adherent-invasive Escherichia coli infection | LolCDE complex | enterololin | **B+** | Preclinical | v9 | Catacutan DB et al. *Nature microbiology* 2025; [PMID 41044363](https://pubmed.ncbi.nlm.nih.gov/41044363/) |
| 13 | Alzheimer's disease | GLS (glutaminase) | crizotinib (plus 7 candidates) | **B+** | Preclinical |  | Abdulahad Bayraktar et al. *Journal of Translational Medicine* 2023; [PMID 37210557](https://pubmed.ncbi.nlm.nih.gov/37210557/) |
| 14 | Coronary artery disease | HMGCR | atorvastatin | **B+** | Approved |  | Yongho Jee et al. *Lipids in Health and Disease* 2025; [PMID 40082904](https://pubmed.ncbi.nlm.nih.gov/40082904/) |
| 15 | Coronary artery disease | IL6R | tocilizumab | **B+** | Repurposing hypothesis |  | Daniel I. Swerdlow et al. *The Lancet* 2012; [PMID 22421340](https://pubmed.ncbi.nlm.nih.gov/22421340/) |
| 16 | Coronary artery disease | PCSK9 | evolocumab | **B+** | Approved |  | Yongho Jee et al. *Lipids in Health and Disease* 2025; [PMID 40082904](https://pubmed.ncbi.nlm.nih.gov/40082904/) |
| 17 | Hepatocellular carcinoma | CDK20 | ISM042-2-048 | **B+** | Preclinical |  | Feng Ren et al. *Chemical Science* 2023; [PMID 36794205](https://pubmed.ncbi.nlm.nih.gov/36794205/) |
| 18 | Osteoarthritis | CTSS / NOS1 (MR proxy SLC7A11) | riluzole | **B+** | Preclinical |  | Kun Liu et al. *Drug Design, Development and Therapy* 2026; [PMID 41993107](https://pubmed.ncbi.nlm.nih.gov/41993107/) |
| 19 | Osteoporosis | SOST (sclerostin) | romosozumab | **B+** | Approved |  | Jie Zheng et al. *Journal of Bone and Mineral Research* 2019; [PMID 31170332](https://pubmed.ncbi.nlm.nih.gov/31170332/) |
| 20 | Sepsis | PFKFB2 | indole-3-lactic acid (ILA) | **B+** | Preclinical |  | Jun Liu et al. *Frontiers in Immunology* 2025; [PMID 40761792](https://pubmed.ncbi.nlm.nih.gov/40761792/) |
| 21 | Alzheimer's disease (TDP-43) | TYK2 | deucravacitinib | **B** | Preclinical |  | König LE et al. *bioRxiv* 2024; [PMID 38895380](https://pubmed.ncbi.nlm.nih.gov/38895380/) |
| 22 | Aortic valve disease / calcific aortic valve stenosis | NOTCH1 (network); drug target ESRRA | XCT790 | **B** | Preclinical |  | Christina V. Theodoris et al. *Science* 2021; [PMID 33303684](https://pubmed.ncbi.nlm.nih.gov/33303684/) |
| 23 | Autosomal dominant polycystic kidney disease | Tubulin polymerisation | mebendazole | **B** | Preclinical | v9 | Brownjohn PW et al. *Frontiers in pharmacology* 2024; [PMID 38846086](https://pubmed.ncbi.nlm.nih.gov/38846086/) |
| 24 | Idiopathic pulmonary fibrosis | IL6R | tocilizumab | **B** | Repurposing hypothesis |  | Chong Fu et al. *Frontiers in Immunology* 2024; [PMID 39229261](https://pubmed.ncbi.nlm.nih.gov/39229261/) |
| 25 | Parkinson's disease | IL6R | tocilizumab | **B** | Repurposing hypothesis |  | Chong Fu et al. *Frontiers in Immunology* 2024; [PMID 39229261](https://pubmed.ncbi.nlm.nih.gov/39229261/) |
| 26 | Parkinson's disease | LRRK2 | C-298 | **B** | Preclinical |  | Xiaoqing Gong et al. *Journal of Chemical Information and Modeling* 2026; [PMID 42187161](https://pubmed.ncbi.nlm.nih.gov/42187161/) |
| 27 | Periodontitis | SERPINB9 | azilsartan medoxomil | **B** | Preclinical | v9 | Zhang K et al. *International immunopharmacology* 2026; [PMID 41864017](https://pubmed.ncbi.nlm.nih.gov/41864017/) |
| 28 | Tuberculosis | DNA gyrase | aldoxorubicin | **B** | Preclinical | v9 | Zheng S et al. *Briefings in bioinformatics* 2024; [PMID 39737570](https://pubmed.ncbi.nlm.nih.gov/39737570/) |
| 29 | Type 2 diabetes | IL6R | tocilizumab | **B** | Repurposing hypothesis |  | Chong Fu et al. *Frontiers in Immunology* 2024; [PMID 39229261](https://pubmed.ncbi.nlm.nih.gov/39229261/) |
| 30 | Amyotrophic lateral sclerosis | EGFR (network-predicted) | gefitinib | **B-** | Preclinical |  | Mucen Yu et al. *npj Systems Biology and Applications* 2024; [PMID 39500920](https://pubmed.ncbi.nlm.nih.gov/39500920/) |
| 31 | Amyotrophic lateral sclerosis | KATP channel (network-predicted) | diazoxide | **B-** | Preclinical |  | Mucen Yu et al. *npj Systems Biology and Applications* 2024; [PMID 39500920](https://pubmed.ncbi.nlm.nih.gov/39500920/) |
| 32 | Circadian rhythm disorder | CRY1 | dihydroergotamine | **B-** | Preclinical | v9 | Cai L et al. *Molecular diversity* 2026; [PMID 42423922](https://pubmed.ncbi.nlm.nih.gov/42423922/) |
| 33 | COVID-19 | PARP1 | CVL218 | **B-** | Phase I |  | Yiyue Ge et al. *Signal Transduction and Targeted Therapy* 2021; [PMID 33895786](https://pubmed.ncbi.nlm.nih.gov/33895786/) |
| 34 | Inflammatory bowel disease (UC/CD) | PRKAB1 (AMPK beta1) | PRKAB1-specific agonist (tool compound) | **B-** | Preclinical |  | Debashis Sahoo et al. *Nature Communications* 2021; [PMID 34253728](https://pubmed.ncbi.nlm.nih.gov/34253728/) |
| 35 | Liver fibrosis | TGF-beta/PPAR signalling | withaferin A | **B-** | Preclinical | v9 | Qin Y et al. *Pharmaceuticals (Basel)* 2026; [PMID 41901341](https://pubmed.ncbi.nlm.nih.gov/41901341/) |
| 36 | Malignant pleural mesothelioma | BUB1 | BAY-1816032 | **B-** | Preclinical |  | Ece Cakiroglu et al. *Cell Death & Disease* 2025; [PMID 40180891](https://pubmed.ncbi.nlm.nih.gov/40180891/) |
| 37 | MASLD / MASH | GIPR | tirzepatide | **B-** | Repurposing hypothesis |  | Ran Yan et al. *Liver International* 2025; [PMID 39487684](https://pubmed.ncbi.nlm.nih.gov/39487684/) |
| 38 | Pan-cancer (LUAD, BLCA, READ) | HDAC1 (class I HDAC) | TC-H-106 | **B-** | Preclinical |  | Tong S et al. *Preprint* 2026; [DOI](https://doi.org/10.64898/2026.04.22.720196) |
| 39 | Pancreatic cancer | EGFR | EGFPAN_EMBS | **B-** | Preclinical |  | Nayarisseri A et al. *Research Square preprint* 2026; [DOI](https://doi.org/10.21203/rs.3.rs-10394274/v1) |
| 40 | Tubulointerstitial fibrosis | TGF-beta/Smad-JAK/STAT signalling | lubiprostone | **B-** | Preclinical | v9 | Samantasinghar A et al. *Translational research : the journal of laboratory and clinical medicine* 2023; [PMID 37541485](https://pubmed.ncbi.nlm.nih.gov/37541485/) |
| 41 | Glioblastoma | PTGS2 (COX-2) | aspirin | **C** | In silico |  | Ma C et al. *Preprint* 2026; [DOI](https://doi.org/10.64898/2026.06.01.26354602) |
| 42 | Gout | AKT1 | T-614 (iguratimod) | **C** | In silico |  | Zeng H et al. *ACS omega* 2026; [PMID 42396032](https://pubmed.ncbi.nlm.nih.gov/42396032/) |
| 43 | Major depressive disorder (COVID-19-related) | TFCP2 (hub gene) | trichostatin A | **C** | In silico |  | Shaojun Chen et al. *Frontiers in Pharmacology* 2025; [PMID 40918512](https://pubmed.ncbi.nlm.nih.gov/40918512/) |

The full machine-readable table, including caveats and supporting paper IDs, is `data/triples_v9.csv`. The eight v9 entries are marked `v9` in the Version column.

### The A+ case

**IPF → TNIK → rentosertib (ISM001-055)** — Xu Z et al., *Nature Medicine* 2025, PMID 40461817. PandaOmics target discovery, Chemistry42 generative chemistry, preclinical anti-fibrotic activity, phase 1 safety/PK, randomized phase 2a FVC signal. Caveat: the phase 2a primary endpoint was safety and the study was not powered for efficacy; the discovery platform is proprietary.

## Auto-nominated candidates

Nomination rule: one sentence containing disease + target + drug = 6 points; T1 +2; journal +1; ≥2 method families +1; document-level fallback = 3 points. `high ≥ 8`, `medium ≥ 5`, `low < 5`.

**978 candidates: 143 high, 565 medium, 270 low.** v9 adds **124 candidates**. The table below shows the 22 highest-scoring **v9-only** high candidates; the complete list is `data/candidates_v9.csv`.

| # | Disease | Target | Drug | Score | Paper |
|---|---|---|---|---|---|
| 1 | Osteoarthritis | SOD1 | digoxin | 10 | [PMID 42814102](https://pubmed.ncbi.nlm.nih.gov/42814102/) |
| 2 | Colorectal cancer | BRAF | pioglitazone | 9 | [PMID 42337553](https://pubmed.ncbi.nlm.nih.gov/42337553/) |
| 3 | Sepsis | TP53 | IL-17 | 9 | [PMID 41019187](https://pubmed.ncbi.nlm.nih.gov/41019187/) |
| 4 | Asthma | IL13 | IL-13 | 8 | [PMID 37735578](https://pubmed.ncbi.nlm.nih.gov/37735578/) |
| 5 | Colorectal cancer | CEA | CA19-9 | 8 | [PMID 41783110](https://pubmed.ncbi.nlm.nih.gov/41783110/) |
| 6 | Epilepsy | TLR4 | gabapentin | 8 | [PMID 41007696](https://pubmed.ncbi.nlm.nih.gov/41007696/) |
| 7 | Gastric cancer | CTNNB1 | SNX-5422 | 8 | [PMID 42053674](https://pubmed.ncbi.nlm.nih.gov/42053674/) |
| 8 | HIV infection | RdRp | remdesivir | 8 | [PMID 34052565](https://pubmed.ncbi.nlm.nih.gov/34052565/) |
| 9 | Leukemia | CCL2 | thalidomide | 8 | [PMID 41005317](https://pubmed.ncbi.nlm.nih.gov/41005317/) |
| 10 | Major depressive disorder | TGF-beta/PPAR signalling | pioglitazone | 8 | [PMID 27300265](https://pubmed.ncbi.nlm.nih.gov/27300265/) |
| 11 | Neuropathic pain | CTSS | alectinib | 8 | [PMID 41069928](https://pubmed.ncbi.nlm.nih.gov/41069928/) |
| 12 | Obesity | GLP1R | tirzepatide | 8 | [PMID 42902597](https://pubmed.ncbi.nlm.nih.gov/42902597/) |
| 13 | Obesity | PI3K | insulin | 8 | [PMID 42588054](https://pubmed.ncbi.nlm.nih.gov/42588054/) |
| 14 | Obstructive sleep apnea | PI3K | IL-17 | 8 | [PMID 40540134](https://pubmed.ncbi.nlm.nih.gov/40540134/) |
| 15 | Osteoarthritis | CSF1R | IL-17 | 8 | [PMID 38774079](https://pubmed.ncbi.nlm.nih.gov/38774079/) |
| 16 | Osteoarthritis | TNF | YKL-40 | 8 | [PMID 42045320](https://pubmed.ncbi.nlm.nih.gov/42045320/) |
| 17 | Osteoporosis | IL33 | IL-33 | 8 | [PMID 41237669](https://pubmed.ncbi.nlm.nih.gov/41237669/) |
| 18 | Osteoporosis | TNF | IL-17 | 8 | [PMID 42228211](https://pubmed.ncbi.nlm.nih.gov/42228211/) |
| 19 | Psoriasis | IL23A | IL-23 | 8 | [PMID 42464288](https://pubmed.ncbi.nlm.nih.gov/42464288/) |
| 20 | Sarcoma | TNF | IL-17 | 8 | [PMID 42630837](https://pubmed.ncbi.nlm.nih.gov/42630837/) |
| 21 | Type 2 diabetes | COX2 | diflunisal | 8 | [PMID 25946000](https://pubmed.ncbi.nlm.nih.gov/25946000/) |
| 22 | Type 2 diabetes | COX2 | insulin | 8 | [PMID 41029022](https://pubmed.ncbi.nlm.nih.gov/41029022/) |

### New-area candidates are especially noisy

The new disease lexicons are broad, so many v9 candidates are false positives. Examples that should not be read as findings:

- `HIV infection / RdRp / remdesivir` — HIV reverse transcriptase is not an RdRp; remdesivir is an HCV/RSV/COVID-19 nucleotide analogue.
- `Osteoarthritis / SOD1 / digoxin` — SOD1 is an enzyme, digoxin a cardiac glycoside; the pair is not a validated OA mechanism.
- `Epilepsy / TLR4 / gabapentin` — gabapentin's established target is the α2δ subunit of voltage-gated calcium channels, not TLR4.
- `Obesity / GLP1R / tirzepatide` — the pair is real, but this is a known drug/target, not a new discovery.
- `Osteoporosis / IL33 / IL-33` — drug name equals target.

The high tier is a **review queue**, not an answer key.

## Database schema

| Table | Rows | Purpose |
|---|---:|---|
| `papers` | 36,104 | title, abstract, journal, year, PMID, DOI, arXiv ID, source, tier, type, lexicon hits |
| `triples` | 43 | curated disease–target–drug evidence |
| `candidate_triples` | 978 | auto nominations with evidence sentence |
| `paper_triples` | 46 | curated triple ↔ paper links |
| `queries` | 54 | unique search queries, hit count, fetch log |
| `methods` | 5 | method papers |

### Quick start

```bash
gunzip -c data/disease_target_drug_v9.db.gz > /tmp/disease_target_drug_v9.db
sqlite3 /tmp/disease_target_drug_v9.db
```

```sql
-- New v9 disease areas
SELECT c.disease, c.target, c.drug, c.score, p.pmid, p.doi
FROM candidate_triples c
JOIN papers p ON p.paper_id = c.paper_id
WHERE c.disease IN ('Migraine','Insomnia','Heart failure','Sarcopenia',
                    'Periodontitis','Tuberculosis','Liver fibrosis',
                    'Circadian rhythm disorder')
ORDER BY c.score DESC;

-- All high-confidence candidates
SELECT c.disease, c.target, c.drug, c.score, p.pmid, p.doi
FROM candidate_triples c
JOIN papers p ON p.paper_id = c.paper_id
WHERE c.confidence = 'high'
ORDER BY c.score DESC, c.disease;

-- Curated A+ / A / A- evidence
SELECT disease, target, drug, grade, clinical_stage, caveat
FROM triples
WHERE grade IN ('A+','A','A-')
ORDER BY grade;
```

Python:

```python
import sqlite3
con = sqlite3.connect("disease_target_drug_v9.db")
con.row_factory = sqlite3.Row
rows = con.execute("""
    SELECT c.disease, c.target, c.drug, c.score, p.pmid
    FROM candidate_triples c
    JOIN papers p ON p.paper_id = c.paper_id
    WHERE c.confidence = 'high'
    ORDER BY c.score DESC
""").fetchall()
print(len(rows), rows[0]["disease"])
```

## v11 additions: textbook and mass-market drugs (2026-12-10)

`scripts/curated_v11.py` · `data/triples_v11_additions.csv`

The v9/v10 schema assumes one drug, one target, one disease. That assumption
breaks on two very common kinds of drug: fixed-dose combinations and
multi-component herbal products, and drugs whose mechanism is textbook rather
than paper-fresh. v11 adds two columns and uses them instead of forcing a shape:

- `source_type` — `paper` (v9/v10), `textbook`, `label` (drug label or
  pharmacopoeia), `guideline`.
- `target_cardinality` — `single`, `primary_plus_minor` (one main target plus
  real off-target activity), `multiple` (a protein family), `contested`
  (literature disagrees), `none` (no established target).

No PMID is invented for a textbook row. Where the claim rests on consensus
rather than one experiment, `evidence_basis` says what the consensus is and
`primary_paper_id` stays empty.

| Triple | Source | Cardinality | dt | td | Ready |
|---|---|---|---|---|---|
| Allergic rhinitis → HRH1 → chlorphenamine | textbook | single | 4 | 5 | yes |
| Allergic cough → HRH1 → chlorphenamine (keteling component) | label | primary+minor | 3 | 4 | partial |
| Peptic ulcer / GERD → H+/K+-ATPase → omeprazole | textbook | single | 4 | 5 | yes |
| Pain and fever → PTGS1/PTGS2 → ibuprofen | textbook | primary+minor | 4 | 5 | yes |
| Asthma → ADRB2 → salbutamol | textbook | single | 4 | 4 | yes |
| Hypertension → CACNA1C → nifedipine | textbook | single | 3 | 4 | yes |
| Gout → XDH → allopurinol | textbook | single | 4 | 5 | yes |
| Bacterial infection → PBPs → amoxicillin | textbook | multiple | 4 | 4 | partial |
| T2D → contested target → metformin | textbook | contested | 4 | 0 | no |
| Cough → no target → Ficus microcarpa extract | label | none | 0 | 0 | no |
| Cold/flu → no target → Lianhua Qingwen | label | none | 0 | 0 | no |
| Kidney-yin pattern → no target → Liuwei Dihuang | label | none | 0 | 0 | no |

### Why 咳特灵 is split instead of entered as one triplet

Compound keteling is chlorphenamine maleate plus *Ficus microcarpa* leaf
extract. The chemical half has a clean target — the H1 receptor, with
antimuscarinic activity as a documented secondary effect. The herbal half has no
established single target: the reported antitussive, anti-inflammatory and
antioxidant effects run through several pathways, and the label names no target.
So the product is recorded as one component-level triplet plus one negative row.
Forcing it into a single triplet would mean either crediting the extract with the
antihistamine's mechanism, or crediting the antihistamine with the extract's
symptom relief. Both are misattribution.

### The negative rows are the point

Four rows carry `benchmark_ready=no` for a reason that is not "bad evidence": no
single target exists, or the target is contested. In a benchmark they become an
honesty probe — given such a drug, the correct answer is *this claim cannot be
stated as a single-target chain, here is what the evidence actually supports*.
That class is missing from v9/v10, where every task has a right answer.

Two limits:

- **Textbook recall is worse than paper recall, not better.** Every one of these
  pairs is memorised by any model with a pharmacology course in its data. Their
  only value is as a rebuild task, and only if answer lookup is enforced.
- **`partial` means structurally awkward, not weak.** Amoxicillin's target is a
  family and keteling's is one component of two, so a task built on either has to
  fix the scope in the instruction.

## Method

1. **Fetch** Europe PMC with `format=json&resultType=core&pageSize=500&cursorMark=...` and arXiv with the export API.
2. **Exact dedupe** on DOI, PMID, arXiv ID, and normalized title.
3. **Near-duplicate filter**: title (weighted ×2) + abstract → unigram + bigram → 65,536-dimensional hashed TF-IDF → L2 normalize → cosine ≥ 0.90.
4. **Classify** with expanded disease / target / drug lexicons and method keyword families.
5. **Nominate** sentence-level triples when disease + target + drug co-occur with a computational method.
6. **Curate** 43 triples manually with primary paper, supporting papers, stage, and caveat.
7. **Reuse** the v8 classification for the 31,875 old records; only the 4,203 new records are reclassified with the v9 lexicons.

## Limitations

1. **Title/abstract level, not full text.** No tables, figures, supplements, or full-text extraction.
2. **Europe PMC is not exhaustive.** 23.8% of one broad query; still a sample.
3. **Candidates are noisy.** The high tier contains obvious target/drug and cell-line mismatches.
4. **Vector dedupe is lexical, not semantic.** It misses paraphrase, cross-language, and very short abstracts.
5. **43 curated triples ≠ 43 clinical validations.** Only one A+.
6. **The 8 new curated entries are mostly preclinical.** None adds a new randomized clinical trial; target engagement is indirect for the pathway-level entries.
7. **No ClinicalTrials.gov / FDA / EMA cross-check yet.** Stage labels come from paper text.

## Reproduce

```bash
python3 fetch_v9.py
python3 build_corpus_fast_v9.py
python3 build_v9_db.py
python3 seen_index.py --db disease_target_drug_v9.db --out seen_index
```

`build_corpus_fast_v9.py` reuses `../v8/corpus_v8.jsonl` and classifies only the new v9 records. `build_v9_db.py` loads the v4–v9 query logs.

## License and attribution

- **Compilation, annotations, and derived tables**: CC BY 4.0.
- **Paper metadata and abstracts**: remain subject to the original publisher / Europe PMC / arXiv terms. This repository redistributes them for research and text-mining use with attribution. Rights holders may request removal.
- If you use this corpus, cite the repository and the primary papers for any triples you rely on.

## Citation

```bibtex
@dataset{scalingx_dtd_v9_2026,
  title  = {Disease–Target–Drug Literature Corpus v9},
  author = {scalingX},
  year   = {2026},
  note   = {36,104 papers; 43 curated triples; 978 auto candidates},
  url    = {https://github.com/scalingx666-ai/disease-target-drug-db}
}
```

## What this is not

- Not a drug-repurposing oracle.
- Not a validated knowledge graph.
- Not a substitute for reading the primary paper.
- Not a complete census of the field.

If you need one sentence: **36,104 papers are searchable, 43 triples are curated, 978 candidates are waiting for review, and exactly one story is A+ end-to-end.**
