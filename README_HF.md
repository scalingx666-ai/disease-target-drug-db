---
pretty_name: Disease–Target–Drug Literature Corpus v8
license: cc-by-4.0
language:
- en
tags:
- biomedical
- drug-repurposing
- disease-target-drug
- literature-mining
- evidence-grading
- sqlite
size_categories:
- 10K<n<100K
configs:
- config_name: papers
  data_files: data/papers_v8.csv
- config_name: triples
  data_files: data/triples_v8.csv
- config_name: candidates
  data_files: data/candidates_v8.csv
- config_name: queries
  data_files: data/queries_v8.csv
- config_name: methods
  data_files: data/methods_v8.csv
---

# Disease–Target–Drug Literature Corpus v8

> **Snapshot: 2026-12-10** · **31,899 unique papers** · **35 curated triples** · **854 auto-nominated candidates** · 12 new disease-area queries
>
> v8 adds **4,721 papers** (4,719 Europe PMC + 2 arXiv) and **166 candidates** on top of v7. **Paper count is not triple count.**

[![Papers](https://img.shields.io/badge/papers-31%2C899-blue)](#what-is-inside)
[![Curated](https://img.shields.io/badge/curated%20triples-35-green)](#curated-triples-35)
[![Candidates](https://img.shields.io/badge/auto%20candidates-854-orange)](#auto-nominated-candidates)
[![License](https://img.shields.io/badge/data-CC%20BY%204.0-lightgrey)](LICENSE)

## The one-paragraph result

This repository is a **literature-scale paper pool plus a small, manually curated evidence layer** for computational disease–target–drug discovery. It answers a narrow question: *which papers actually connect a specific disease, a specific target, a specific drug, and a computational or data-driven discovery method?*

The honest answer is still:

> **Only one triad reaches A+ end-to-end evidence: IPF → TNIK → rentosertib (ISM001-055), PMID 40461817, DOI 10.1038/s41591-025-03743-2.** Generative AI target discovery → generative chemistry → preclinical validation → randomized phase 2a.

Everything else is earlier-stage, preclinical, Mendelian-randomization, network-pharmacology, or in-silico evidence. The **854 candidates are nominations, not validated triples**. Do not treat abstract co-occurrence as a finding.

## Version history

| Version | Papers | Curated | Auto candidates | Note |
|---|---:|---:|---:|---|
| v2 | 30 | 30 | — | hand-curated seed set |
| v3 | 4,070 | 35 | 68 | first large corpus + seen-index |
| v4 | 13,037 | 35 | 314 | broader disease queries |
| v5 | 18,840 | 35 | 473 | 10 disease domains |
| v6 | 22,204 | 35 | 565 | added cardio / resp / GI / psych / eye / skin / renal / rare / bone / aging |
| v7 | 27,178 | 35 | 688 | pages 3–4 of the same 10 domains |
| **v8** | **31,899** | **35** | **854** | **infectious / NTD / pediatric / women / urology / hep-GI / neuro / heme / derm / eye-ENT / oral / rare** |

## What is inside

```text
data/
  disease_target_drug_v8.db      # SQLite, 99 MiB
  papers_v8.csv                  # 31,899 rows
  triples_v8.csv                 # 35 curated triples
  candidates_v8.csv              # 854 auto candidates
  queries_v8.csv                 # 71 search queries
  methods_v8.csv                 # 5 method papers
  corpus_stats_v8.json
corpus/
  corpus_v8.jsonl                # 31,875 classified records
  candidates_v8.jsonl            # candidate records with evidence sentence
index/
  seen_index/                    # 31,899 x 65,536 hashed TF-IDF matrix
raw/
  epmc_v8.jsonl                  # 4,719 new Europe PMC records
  arxiv_v8.jsonl                 # 2 new arXiv records
  queries_v8.json                # v8 query log and filter counts
scripts/
  fetch_v8.py                    # 12 new disease-area queries + seen-index filter
  build_corpus_fast.py           # classify only new records, reuse v7 corpus
  build_v7_db.py                 # SQLite / CSV builder
  lexicons_v8.py                 # 61 new diseases, 106 new targets, 158 new drugs
  seen_index.py
```

## Corpus composition

| Dimension | Count |
|---|---:|
| Unique papers | **31,899** |
| Europe PMC | 30,387 |
| arXiv | 1,488 |
| v2-only records | 24 |
| Journal articles | 15,474 |
| Reviews | 12,242 |
| Preprints | 4,183 |
| T1 | 4,581 |
| T2 | 23,135 |
| Preprint tier | 4,183 |

The `E_broad` Europe PMC query alone returns **151,709** records. v8 covers about **21.0%** of that broad query. This is a progress indicator, not a claim of completeness.

## v8 expansion

v8 adds 12 queries aimed at disease areas that were thin or absent in v5–v7:

| Query | Europe PMC hits | New papers |
|---|---:|---:|
| `E_infectious_ai` — influenza, RSV, dengue, Zika, Ebola, AMR, aspergillosis, candidiasis | 11,904 | 337 |
| `E_ntd_ai` — leishmaniasis, Chagas, schistosomiasis, filariasis, onchocerciasis, HAT, Buruli, trachoma | 2,326 | 683 |
| `E_peds_ai` — pediatric cancer, neuroblastoma, medulloblastoma, congenital heart, neonatal sepsis | 6,785 | 448 |
| `E_women_ai` — endometriosis, PCOS, preeclampsia, fibroids, menopause, POI | 3,718 | 480 |
| `E_urology_ai` — BPH, interstitial cystitis, kidney stones, IgA nephropathy, ADPKD, FSGS | 1,864 | 442 |
| `E_hep_gi2_ai` — PBC, PSC, autoimmune hepatitis, pancreatitis, celiac, EoE | 2,049 | 422 |
| `E_neuro2_ai` — Huntington, FTD, LBD, vascular dementia, TBI, SCI, MG, GBS | 6,048 | 343 |
| `E_heme_ai` — sickle cell, thalassemia, hemophilia, VTE, aplastic anemia, MDS, MPN | 3,284 | 458 |
| `E_derm2_ai` — vitiligo, alopecia areata, HS, chronic wound, keloid, urticaria | 1,535 | 353 |
| `E_eye_ent_ai` — uveitis, retinitis pigmentosa, dry eye, hearing loss, tinnitus, CRS | 2,638 | 267 |
| `E_oral_ai` — periodontitis, oral cancer, OSCC, TMJ disorder | 3,593 | 576 |
| `E_rare2_ai` — sarcoidosis, amyloidosis, Behcet, IgG4-RD, mastocytosis, vasculitis, aortic aneurysm, lymphedema | 4,776 | 291 |

The expanded lexicons add **61 diseases, 106 targets, and 158 drugs**, including antiviral, antimycobacterial, antimalarial, NTD, pediatric, hematology, and rare-disease terms.

## v8 fetch and deduplication

| Step | Count |
|---|---:|
| Records checked | 12,000 |
| Exact-unique before seen-index | 10,185 |
| Accepted new papers | **4,721** |
| Europe PMC accepted | 4,719 |
| arXiv accepted | 2 |
| Missing title / abstract | 558 |
| Exact DOI duplicate | 4,858 |
| Exact title duplicate | 43 |
| Exact PMID duplicate | 2 |
| Vector near-duplicate (cosine ≥ 0.90) | 5 |
| Cross-query / within-page exact duplicate | ~1,815 |

The exact DOI/PMID/title keys still do almost all the work. The vector layer only removes five near-duplicates.

## Curated triples (35)

Grades are evidence grades, not drug efficacy grades.

- **A+**: end-to-end computational discovery → design → clinical validation.
- **A / A-**: strong causal or clinical support, with at least one link still inferred.
- **B+ / B / B-**: preclinical, MR, network, or early clinical evidence.
- **C**: in-silico only.

| # | Disease | Target | Drug | Grade | Stage | Paper |
|---|---|---|---|---|---|---|
| 1 | Idiopathic pulmonary fibrosis | TNIK | rentosertib (ISM001-055) | **A+** | Phase IIa completed | Xu Z et al., *Nature medicine* 2025; [PMID 40461817](https://pubmed.ncbi.nlm.nih.gov/40461817/) |
| 2 | COVID-19 | AAK1 (NAK family) | baricitinib | **A** | Approved/authorized for COVID-19 | Justin Stebbing et al., *EMBO Molecular Medicine* 2020; [PMID 32473600](https://pubmed.ncbi.nlm.nih.gov/32473600/) |
| 3 | Psoriasis | TYK2 | deucravacitinib | **A** | Approved | Shuai Yuan et al., *EBioMedicine* 2023; [PMID 36842216](https://pubmed.ncbi.nlm.nih.gov/36842216/) |
| 4 | Asthma | IL4R | dupilumab | **A-** | Approved | Yuhan Jiang et al., *Journal of Translational Medicine* 2024; [PMID 39472987](https://pubmed.ncbi.nlm.nih.gov/39472987/) |
| 5 | Breast cancer (ER+/RB-deficient) | PRMT5 | pemrametostat | **A-** | Phase I/II | Chang-Ching Lin et al., *Nature Communications* 2024; [PMID 38480701](https://pubmed.ncbi.nlm.nih.gov/38480701/) |
| 6 | Breast cancer (TNBC, sacituzumab-resistant) | PI3K-AKT signaling | alpelisib (+ sacituzumab govitecan) | **A-** | Preclinical | Liu F et al., *Cell reports. Medicine* 2026; [PMID 43085346](https://pubmed.ncbi.nlm.nih.gov/43085346/) |
| 7 | Breast cancer (tamoxifen-resistant, ER+) | ESR1 (ERalpha) | bufalin | **A-** | Preclinical | Shilong Jiang et al., *Nature Communications* 2025; [PMID 40846852](https://pubmed.ncbi.nlm.nih.gov/40846852/) |
| 8 | COVID-19 | IL6R | tocilizumab | **A-** | Approved/authorized | Chong Fu et al., *Frontiers in Immunology* 2024; [PMID 39229261](https://pubmed.ncbi.nlm.nih.gov/39229261/) |
| 9 | Multiple cancers (melanoma, colorectal, monoblastic leukemia) | GPNMB | GPNMB-directed CAR T cells | **A-** | Preclinical | Daniel J. Baker et al., *Cell* 2026; [PMID 42349383](https://pubmed.ncbi.nlm.nih.gov/42349383/) |
| 10 | Rheumatoid arthritis | IL6R | tocilizumab | **A-** | Approved | Chong Fu et al., *Frontiers in Immunology* 2024; [PMID 39229261](https://pubmed.ncbi.nlm.nih.gov/39229261/) |
| 11 | Alzheimer's disease | GLS (glutaminase) | crizotinib (plus 7 candidates) | **B+** | Preclinical | Abdulahad Bayraktar et al., *Journal of Translational Medicine* 2023; [PMID 37210557](https://pubmed.ncbi.nlm.nih.gov/37210557/) |
| 12 | Coronary artery disease | PCSK9 | evolocumab | **B+** | Approved | Yongho Jee et al., *Lipids in Health and Disease* 2025; [PMID 40082904](https://pubmed.ncbi.nlm.nih.gov/40082904/) |
| 13 | Coronary artery disease | HMGCR | atorvastatin | **B+** | Approved | Yongho Jee et al., *Lipids in Health and Disease* 2025; [PMID 40082904](https://pubmed.ncbi.nlm.nih.gov/40082904/) |
| 14 | Coronary artery disease | IL6R | tocilizumab | **B+** | Repurposing hypothesis | Daniel I. Swerdlow et al., *The Lancet* 2012; [PMID 22421340](https://pubmed.ncbi.nlm.nih.gov/22421340/) |
| 15 | Hepatocellular carcinoma | CDK20 | ISM042-2-048 | **B+** | Preclinical | Feng Ren et al., *Chemical Science* 2023; [PMID 36794205](https://pubmed.ncbi.nlm.nih.gov/36794205/) |
| 16 | Osteoarthritis | CTSS / NOS1 (MR proxy SLC7A11) | riluzole | **B+** | Preclinical | Kun Liu et al., *Drug Design, Development and Therapy* 2026; [PMID 41993107](https://pubmed.ncbi.nlm.nih.gov/41993107/) |
| 17 | Osteoporosis | SOST (sclerostin) | romosozumab | **B+** | Approved | Jie Zheng et al., *Journal of Bone and Mineral Research* 2019; [PMID 31170332](https://pubmed.ncbi.nlm.nih.gov/31170332/) |
| 18 | Sepsis | PFKFB2 | indole-3-lactic acid (ILA) | **B+** | Preclinical | Jun Liu et al., *Frontiers in Immunology* 2025; [PMID 40761792](https://pubmed.ncbi.nlm.nih.gov/40761792/) |
| 19 | Alzheimer's disease (TDP-43) | TYK2 | deucravacitinib | **B** | Preclinical | König LE et al., *bioRxiv* 2024; [PMID 38895380](https://pubmed.ncbi.nlm.nih.gov/38895380/) |
| 20 | Aortic valve disease / calcific aortic valve stenosis | NOTCH1 (network); drug target ESRRA | XCT790 | **B** | Preclinical | Christina V. Theodoris et al., *Science* 2021; [PMID 33303684](https://pubmed.ncbi.nlm.nih.gov/33303684/) |
| 21 | Idiopathic pulmonary fibrosis | IL6R | tocilizumab | **B** | Repurposing hypothesis | Chong Fu et al., *Frontiers in Immunology* 2024; [PMID 39229261](https://pubmed.ncbi.nlm.nih.gov/39229261/) |
| 22 | Parkinson's disease | LRRK2 | C-298 | **B** | Preclinical | Xiaoqing Gong et al., *Journal of Chemical Information and Modeling* 2026; [PMID 42187161](https://pubmed.ncbi.nlm.nih.gov/42187161/) |
| 23 | Parkinson's disease | IL6R | tocilizumab | **B** | Repurposing hypothesis | Chong Fu et al., *Frontiers in Immunology* 2024; [PMID 39229261](https://pubmed.ncbi.nlm.nih.gov/39229261/) |
| 24 | Type 2 diabetes | IL6R | tocilizumab | **B** | Repurposing hypothesis | Chong Fu et al., *Frontiers in Immunology* 2024; [PMID 39229261](https://pubmed.ncbi.nlm.nih.gov/39229261/) |
| 25 | Amyotrophic lateral sclerosis | KATP channel (network-predicted) | diazoxide | **B-** | Preclinical | Mucen Yu et al., *npj Systems Biology and Applications* 2024; [PMID 39500920](https://pubmed.ncbi.nlm.nih.gov/39500920/) |
| 26 | Amyotrophic lateral sclerosis | EGFR (network-predicted) | gefitinib | **B-** | Preclinical | Mucen Yu et al., *npj Systems Biology and Applications* 2024; [PMID 39500920](https://pubmed.ncbi.nlm.nih.gov/39500920/) |
| 27 | COVID-19 | PARP1 | CVL218 | **B-** | Phase I | Yiyue Ge et al., *Signal Transduction and Targeted Therapy* 2021; [PMID 33895786](https://pubmed.ncbi.nlm.nih.gov/33895786/) |
| 28 | Inflammatory bowel disease (UC/CD) | PRKAB1 (AMPK beta1) | PRKAB1-specific agonist (tool compound) | **B-** | Preclinical | Debashis Sahoo et al., *Nature Communications* 2021; [PMID 34253728](https://pubmed.ncbi.nlm.nih.gov/34253728/) |
| 29 | MASLD / MASH | GIPR | tirzepatide | **B-** | Repurposing hypothesis | Ran Yan et al., *Liver International* 2025; [PMID 39487684](https://pubmed.ncbi.nlm.nih.gov/39487684/) |
| 30 | Malignant pleural mesothelioma | BUB1 | BAY-1816032 | **B-** | Preclinical | Ece Cakiroglu et al., *Cell Death & Disease* 2025; [PMID 40180891](https://pubmed.ncbi.nlm.nih.gov/40180891/) |
| 31 | Pan-cancer (LUAD, BLCA, READ) | HDAC1 (class I HDAC) | TC-H-106 | **B-** | Preclinical | Tong S et al., *Preprint* 2026; [DOI](https://doi.org/10.64898/2026.04.22.720196) |
| 32 | Pancreatic cancer | EGFR | EGFPAN_EMBS | **B-** | Preclinical | Nayarisseri A et al., *Research Square preprint* 2026; [DOI](https://doi.org/10.21203/rs.3.rs-10394274/v1) |
| 33 | Glioblastoma | PTGS2 (COX-2) | aspirin | **C** | In silico | Ma C et al., *Preprint* 2026; [DOI](https://doi.org/10.64898/2026.06.01.26354602) |
| 34 | Gout | AKT1 | T-614 (iguratimod) | **C** | In silico | Zeng H et al., *ACS omega* 2026; [PMID 42396032](https://pubmed.ncbi.nlm.nih.gov/42396032/) |
| 35 | Major depressive disorder (COVID-19-related) | TFCP2 (hub gene) | trichostatin A | **C** | In silico | Shaojun Chen et al., *Frontiers in Pharmacology* 2025; [PMID 40918512](https://pubmed.ncbi.nlm.nih.gov/40918512/) |

The full machine-readable table, including caveats and supporting paper IDs, is `data/triples_v8.csv`.

### The A+ case

**IPF → TNIK → rentosertib (ISM001-055)** — Xu Z et al., *Nature Medicine* 2025, PMID 40461817. PandaOmics target discovery, Chemistry42 generative chemistry, preclinical anti-fibrotic activity, phase 1 safety/PK, randomized phase 2a FVC signal. Caveat: the phase 2a primary endpoint was safety and the study was not powered for efficacy; the discovery platform is proprietary.

## Auto-nominated candidates

Nomination rule: one sentence containing disease + target + drug = 6 points; T1 +2; journal +1; ≥2 method families +1; document-level fallback = 3 points. `high ≥ 8`, `medium ≥ 5`, `low < 5`.

**854 candidates: 127 high, 495 medium, 232 low.** v8 adds **166 candidates**, of which **42** fall in the newly added disease categories. The 40 highest-scoring high candidates are shown below; the complete list is `data/candidates_v8.csv`.

| # | Disease | Target | Drug | Score | Paper |
|---|---|---|---|---|---|
| 1 | Age-related macular degeneration | TP53 | ARPE-19 | 10 | [PMID 41960189](https://pubmed.ncbi.nlm.nih.gov/41960189/) |
| 2 | Alzheimer's disease | MAPT | sildenafil | 10 | [PMID 35572351](https://pubmed.ncbi.nlm.nih.gov/35572351/) |
| 3 | Asthma | NOS2 | beclomethasone | 10 | [PMID 40443529](https://pubmed.ncbi.nlm.nih.gov/40443529/) |
| 4 | Breast cancer | PI3K | sacituzumab | 10 | [PMID 43085346](https://pubmed.ncbi.nlm.nih.gov/43085346/) |
| 5 | Colorectal cancer | KCNQ2 | ataluren | 10 | [PMID 42074061](https://pubmed.ncbi.nlm.nih.gov/42074061/) |
| 6 | Idiopathic pulmonary fibrosis | IL33 | IL-33 | 10 | [PMID 41862476](https://pubmed.ncbi.nlm.nih.gov/41862476/) |
| 7 | Idiopathic pulmonary fibrosis | TNIK | rentosertib | 10 | [PMID 40461817](https://pubmed.ncbi.nlm.nih.gov/40461817/) |
| 8 | Melanoma | IGF1R | dapagliflozin | 10 | [PMID 41843384](https://pubmed.ncbi.nlm.nih.gov/41843384/) |
| 9 | Multiple sclerosis | IL17A | niraparib | 10 | [PMID 40924614](https://pubmed.ncbi.nlm.nih.gov/40924614/) |
| 10 | Non-small cell lung cancer | MAP2K1 | PD-198306 | 10 | [PMID 36499305](https://pubmed.ncbi.nlm.nih.gov/36499305/) |
| 11 | Oral cancer | EGFR | EGFR-004 | 10 | [PMID 41540015](https://pubmed.ncbi.nlm.nih.gov/41540015/) |
| 12 | Osteoarthritis | SOD1 | digoxin | 10 | [PMID 42814102](https://pubmed.ncbi.nlm.nih.gov/42814102/) |
| 13 | Polycystic ovary syndrome | AMH | letrozole | 10 | [PMID 41389252](https://pubmed.ncbi.nlm.nih.gov/41389252/) |
| 14 | Polycystic ovary syndrome | ESR1 | insulin | 10 | [PMID 42941737](https://pubmed.ncbi.nlm.nih.gov/42941737/) |
| 15 | Sepsis | AMPK | IL-17 | 10 | [PMID 42291321](https://pubmed.ncbi.nlm.nih.gov/42291321/) |
| 16 | Atopic dermatitis | IL18 | IL-18 | 9 | [PMID 42843327](https://pubmed.ncbi.nlm.nih.gov/42843327/) |
| 17 | Bipolar disorder | PI3K | lithium | 9 | [PMID 41155319](https://pubmed.ncbi.nlm.nih.gov/41155319/) |
| 18 | Leukemia | TNF | IL-17 | 9 | [PMID 42941839](https://pubmed.ncbi.nlm.nih.gov/42941839/) |
| 19 | Psoriasis | TNF | IL-17 | 9 | [PMID 40414760](https://pubmed.ncbi.nlm.nih.gov/40414760/) |
| 20 | Sarcoma | BRAF | sirolimus | 9 | [PMID 37334778](https://pubmed.ncbi.nlm.nih.gov/37334778/) |
| 21 | Sepsis | GLS | AM-807 | 9 | [PMID 43103404](https://pubmed.ncbi.nlm.nih.gov/43103404/) |
| 22 | Age-related macular degeneration | PI3K | ARPE-19 | 8 | [PMID 42804496](https://pubmed.ncbi.nlm.nih.gov/42804496/) |
| 23 | Alzheimer's disease | ACHE | propranolol | 8 | [PMID 41322300](https://pubmed.ncbi.nlm.nih.gov/41322300/) |
| 24 | Alzheimer's disease | ACHE | donepezil | 8 | [PMID 42912939](https://pubmed.ncbi.nlm.nih.gov/42912939/) |
| 25 | Alzheimer's disease | PCSK9 | statins | 8 | [PMID 43021970](https://pubmed.ncbi.nlm.nih.gov/43021970/) |
| 26 | Alzheimer's disease | SPP1 | insulin | 8 | [PMID 38809924](https://pubmed.ncbi.nlm.nih.gov/38809924/) |
| 27 | Amyloidosis | JAK1 | upadacitinib | 8 | [PMID 42840039](https://pubmed.ncbi.nlm.nih.gov/42840039/) |
| 28 | Ankylosing spondylitis | TNF | IL-17 | 8 | [PMID 43015834](https://pubmed.ncbi.nlm.nih.gov/43015834/) |
| 29 | Ankylosing spondylitis | TNF | IL-17 | 8 | [PMID 40296690](https://pubmed.ncbi.nlm.nih.gov/40296690/) |
| 30 | Asthma | IL13 | IL-13 | 8 | [PMID 42812201](https://pubmed.ncbi.nlm.nih.gov/42812201/) |
| 31 | Asthma | IL33 | dexamethasone | 8 | [PMID 43077975](https://pubmed.ncbi.nlm.nih.gov/43077975/) |
| 32 | Atherosclerosis | TNF | IL-17 | 8 | [PMID 41150817](https://pubmed.ncbi.nlm.nih.gov/41150817/) |
| 33 | Breast cancer | ERBB2 | trastuzumab | 8 | [PMID 32318098](https://pubmed.ncbi.nlm.nih.gov/32318098/) |
| 34 | Breast cancer | MAPT | raloxifene | 8 | [PMID 38251461](https://pubmed.ncbi.nlm.nih.gov/38251461/) |
| 35 | Breast cancer | PI3K | MB-231 | 8 | [PMID 43063569](https://pubmed.ncbi.nlm.nih.gov/43063569/) |
| 36 | Breast cancer | VEGFR2 | MB-231 | 8 | [PMID 42629463](https://pubmed.ncbi.nlm.nih.gov/42629463/) |
| 37 | COVID-19 | REN | nifedipine | 8 | [PMID 34812146](https://pubmed.ncbi.nlm.nih.gov/34812146/) |
| 38 | Chronic kidney disease | JAK1 | baricitinib | 8 | [PMID 41585231](https://pubmed.ncbi.nlm.nih.gov/41585231/) |
| 39 | Chronic kidney disease | JAK2 | fedratinib | 8 | [PMID 41414679](https://pubmed.ncbi.nlm.nih.gov/41414679/) |
| 40 | Chronic kidney disease | SLC5A2 | empagliflozin | 8 | [PMID 42195274](https://pubmed.ncbi.nlm.nih.gov/42195274/) |

### New-area candidates are especially noisy

The new disease lexicons are broad, so many new-area candidates are false positives. Examples that should not be read as findings:

- `Respiratory syncytial virus infection / RdRp / micafungin` — micafungin is an antifungal.
- `Leishmaniasis / IL10 / IL-12` — IL-12 is a cytokine, not a drug.
- `Dry eye disease / AKT1 / MK-2206` — target/drug pair is plausible but the disease link needs full-text review.
- `Oral cancer / EGFR / EGFR-004` — compound code, not an established drug.
- `Influenza / HA / oseltamivir` — oseltamivir targets neuraminidase, not hemagglutinin.
- `Dengue / TP53 / entrectinib` — entrectinib is a TRK/ROS1 inhibitor.

The high tier is a **review queue**, not an answer key.

### Known v7 false positives still in the table

- `Age-related macular degeneration / TP53 / ARPE-19` — ARPE-19 is a cell line.
- `Idiopathic pulmonary fibrosis / IL33 / IL-33` — drug name equals target.
- `Colorectal cancer / KCNQ2 / ataluren` — ataluren is a CFTR read-through drug.
- `Melanoma / IGF1R / dapagliflozin` — dapagliflozin is an SGLT2 inhibitor.
- `Breast cancer / MAPT / raloxifene` — MAPT is tau; raloxifene is an ER modulator.
- `Breast cancer / PI3K / MB-231` — MB-231 is a cell line.
- `Sepsis / AMPK / IL-17` — IL-17 is a pathway/cytokine, not a drug.

## Database schema

| Table | Rows | Purpose |
|---|---:|---|
| `papers` | 31,899 | title, abstract, journal, year, PMID, DOI, arXiv ID, source, tier, type, lexicon hits |
| `triples` | 35 | curated disease–target–drug evidence |
| `candidate_triples` | 854 | auto nominations with evidence sentence |
| `paper_triples` | 38 | curated triple ↔ paper links |
| `queries` | 71 | search query, hit count, fetch log |
| `methods` | 5 | method papers |

### Quick start

```bash
sqlite3 data/disease_target_drug_v8.db
```

```sql
-- New v8 disease areas
SELECT c.disease, c.target, c.drug, c.score, p.pmid, p.doi
FROM candidate_triples c
JOIN papers p ON p.paper_id = c.paper_id
WHERE c.disease IN ('Leishmaniasis','Dengue','Neuroblastoma','Sickle cell disease',
                    'Vitiligo','Uveitis','Oral cancer','Amyloidosis')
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
con = sqlite3.connect("data/disease_target_drug_v8.db")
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

## Method

1. **Fetch** Europe PMC with `format=json&resultType=core&pageSize=500&cursorMark=...` and arXiv with the export API.
2. **Exact dedupe** on DOI, PMID, arXiv ID, and normalized title.
3. **Near-duplicate filter**: title (weighted ×2) + abstract → unigram + bigram → 65,536-dimensional hashed TF-IDF → L2 normalize → cosine ≥ 0.90.
4. **Classify** with expanded disease / target / drug lexicons and method keyword families.
5. **Nominate** sentence-level triples when disease + target + drug co-occur with a computational method.
6. **Curate** 35 triples manually with primary paper, supporting papers, stage, and caveat.
7. **Reuse** the v7 classification for the 27,154 old records; only the 4,721 new records are reclassified with the expanded lexicons.

## Limitations

1. **Title/abstract level, not full text.** No tables, figures, supplements, or full-text extraction.
2. **Europe PMC is not exhaustive.** 21.0% of one broad query; still a sample.
3. **Candidates are noisy.** The high tier contains obvious target/drug and cell-line mismatches.
4. **Vector dedupe is lexical, not semantic.** It misses paraphrase, cross-language, and very short abstracts.
5. **35 curated triples ≠ 35 clinical validations.** Only one A+.
6. **Lexicon expansion increases false positives.** New disease terms are broad; `flu`, `mds`, `mpn`, `frail` and similar short tokens need review.
7. **No ClinicalTrials.gov / FDA / EMA cross-check yet.** Stage labels come from paper text.

## Reproduce

```bash
python3 fetch_v8.py
python3 build_corpus_fast.py
python3 build_v7_db.py
python3 seen_index.py --db disease_target_drug_v8.db --out seen_index
```

`build_corpus_fast.py` reuses `../v7/corpus_v7.jsonl` and classifies only the new v8 records. `build_v7_db.py` loads the v4–v8 query logs.

## License and attribution

- **Compilation, annotations, and derived tables**: CC BY 4.0.
- **Paper metadata and abstracts**: remain subject to the original publisher / Europe PMC / arXiv terms. This repository redistributes them for research and text-mining use with attribution. Rights holders may request removal.
- If you use this corpus, cite the repository and the primary papers for any triples you rely on.

## Citation

```bibtex
@dataset{scalingx_dtd_v8_2026,
  title  = {Disease–Target–Drug Literature Corpus v8},
  author = {scalingX},
  year   = {2026},
  note   = {31,899 papers; 35 curated triples; 854 auto candidates},
  url    = {https://github.com/scalingx666-ai/disease-target-drug-db}
}
```

## What this is not

- Not a drug-repurposing oracle.
- Not a validated knowledge graph.
- Not a substitute for reading the primary paper.
- Not a complete census of the field.

If you need one sentence: **31,899 papers are searchable, 35 triples are curated, 854 candidates are waiting for review, and exactly one story is A+ end-to-end.**
