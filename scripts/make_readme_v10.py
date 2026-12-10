# -*- coding: utf-8 -*-
import json
import os
import sqlite3
from pathlib import Path

from curated_v9 import V9_TRIPLES
from curated_v10 import V10_TRIPLES

con = sqlite3.connect("disease_target_drug_v10.db")
con.row_factory = sqlite3.Row


def esc(x):
    return str(x or "").replace("|", "\\|")


def paper_cell(r):
    authors = []
    try:
        authors = json.loads(r["authors_json"] or "[]")
    except Exception:
        pass
    first = (authors[0] if authors else "").strip()
    if first:
        first = first.split(",")[0] + " et al."
    journal = (r["journal"] or "").strip()
    year = r["year"] or ""
    if r["pmid"]:
        link = f"[PMID {r['pmid']}](https://pubmed.ncbi.nlm.nih.gov/{r['pmid']}/)"
    elif r["doi"]:
        link = f"[DOI](https://doi.org/{r['doi']})"
    else:
        link = ""
    return f"{esc(first)} *{esc(journal)}* {year}; {link}".strip()


triples = con.execute(
    """select t.*, p.pmid, p.doi, p.journal, p.year, p.authors_json
    from triples t join papers p on p.paper_id=t.primary_paper_id"""
).fetchall()
rank = {"A+": 0, "A": 1, "A-": 2, "B+": 3, "B": 4, "B-": 5, "C": 6}
triples = sorted(triples, key=lambda r: (rank.get(r["grade"], 9), (r["disease"] or "").lower(), (r["target"] or "").lower()))
v9ids = {t["triple_id"] for t in V9_TRIPLES}
v10ids = {t["triple_id"] for t in V10_TRIPLES}
triple_rows = []
for i, r in enumerate(triples, 1):
    version = "v10" if r["triple_id"] in v10ids else ("v9" if r["triple_id"] in v9ids else "")
    triple_rows.append(
        f"| {i} | {esc(r['disease'])} | {esc(r['target'])} | {esc(r['drug'])} | **{r['grade']}** | {esc(r['clinical_stage'])} | {version} | {paper_cell(r)} |"
    )
triple_table = "\n".join(triple_rows)

v10_tags = [
    "E_heme_leukemia_ai", "E_lymphoma_ai", "E_gi_functional_ai", "E_hepatobiliary_ai",
    "E_derm_inflammatory_ai", "E_women_repro_ai", "E_cardio_myopathy_ai", "E_resp_ild_ai",
    "E_neuro_movement_ai", "E_infectious_emerging_ai", "E_fungal_ai", "E_rare_genetic_ai",
    "E_ent_eye_ai", "E_msk_onc_ai",
]
where = " OR ".join(["p.query_tags_json LIKE ?"] * len(v10_tags))
cands = con.execute(
    f"""select c.*, p.pmid, p.doi, p.journal, p.year, p.authors_json
    from candidate_triples c join papers p on p.paper_id=c.paper_id
    where ({where}) and c.confidence='high'
    order by c.score desc, c.disease, c.target limit 25""",
    [f"%{t}%" for t in v10_tags],
).fetchall()
cand_rows = []
for i, r in enumerate(cands, 1):
    link = f"[PMID {r['pmid']}](https://pubmed.ncbi.nlm.nih.gov/{r['pmid']}/)" if r["pmid"] else (f"[DOI](https://doi.org/{r['doi']})" if r["doi"] else "")
    cand_rows.append(f"| {i} | {esc(r['disease'])} | {esc(r['target'])} | {esc(r['drug'])} | {r['score']} | {link} |")
cand_table = "\n".join(cand_rows)

queries = json.load(open("raw/queries_v10.json"))
qrows = []
for q in queries:
    if q["source"] == "europepmc":
        qrows.append(f"| `{q['tag']}` | {q['hits']:,} | {q['fetched_new']} |")
    else:
        qrows.append(f"| `{q['tag']}` (arXiv) | — | {q['fetched_new']} |")
qtable = "\n".join(qrows)


def mb(p):
    return os.path.getsize(p) / 1024 / 1024


sizes = {
    "db": mb("disease_target_drug_v10.db"),
    "papers": mb("papers_v10.csv"),
    "corpus": mb("corpus_v10.jsonl"),
    "index": sum(os.path.getsize(os.path.join("seen_index", f)) for f in os.listdir("seen_index")) / 1024 / 1024,
}

readme = f'''# Disease–Target–Drug Literature Corpus v10

> **Snapshot: 2026-12-10** · **44,139 unique papers** · **51 curated triples** · **1,212 auto-nominated candidates** · 14 new disease-area queries
>
> v10 adds **8,035 papers** and **234 candidates** on top of v9, plus **8 manually curated triples** in heme, hepatobiliary, sarcoma, cardiomyopathy, IBD, neuroblastoma, endometriosis, and ovarian cancer. **Paper count is not triple count.**

[![Papers](https://img.shields.io/badge/papers-44%2C139-blue)](#what-is-inside)
[![Curated](https://img.shields.io/badge/curated%20triples-51-green)](#curated-triples-51)
[![Candidates](https://img.shields.io/badge/auto%20candidates-1%2C212-orange)](#auto-nominated-candidates)
[![License](https://img.shields.io/badge/data-CC%20BY%204.0-lightgrey)](LICENSE)

## The one-paragraph result

This repository is a **literature-scale paper pool plus a small, manually curated evidence layer** for computational disease–target–drug discovery. It answers a narrow question: *which papers actually connect a specific disease, a specific target, a specific drug, and a computational or data-driven discovery method?*

The honest answer is still:

> **Only one triad reaches A+ end-to-end evidence: IPF → TNIK → rentosertib (ISM001-055), PMID 40461817, DOI 10.1038/s41591-025-03743-2.** Generative AI target discovery → generative chemistry → preclinical validation → randomized phase 2a.

Everything else is earlier-stage, preclinical, Mendelian-randomization, network-pharmacology, or in-silico evidence. The **1,212 candidates are nominations, not validated triples**. Do not treat abstract co-occurrence as a finding.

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
| v9 | 36,104 | 43 | 978 | pain / sleep / addiction / allergy-autoimmune / critical care / geriatric / endocrine / cardio / resp / bone / derm / rare-metabolic |
| **v10** | **44,139** | **51** | **1,212** | **heme / lymphoma / functional GI / hepatobiliary / inflammatory skin / women's health / cardiomyopathy / ILD / movement disorders / emerging infections / fungal / rare genetic / ENT-eye / sarcoma** |

## What is inside

```text
data/
  disease_target_drug_v10.db.gz  # SQLite, {sizes['db']:.0f} MiB raw, gzipped for GitHub
  papers_v10.csv                 # 44,139 rows
  triples_v10.csv                # 51 curated triples
  candidates_v10.csv             # 1,212 auto candidates
  queries_v10.csv                # 70 unique query rows
  methods_v10.csv                # 5 method papers
  corpus_stats_v10.json
corpus/
  corpus_v10.jsonl               # 44,108 classified records ({sizes['corpus']:.0f} MiB)
  candidates_v10.jsonl           # candidate records with evidence sentence
index/
  seen_index/                    # 44,139 x 65,536 hashed TF-IDF matrix ({sizes['index']:.0f} MiB)
raw/
  epmc_v10.jsonl                 # 8,034 new Europe PMC records
  arxiv_v10.jsonl                # 0 new arXiv records
  queries_v10.json               # v10 query log and filter counts
scripts/
  fetch_v10.py                   # 14 new disease-area queries + seen-index filter
  build_corpus_fast_v10.py       # classify only new records, reuse v9 corpus
  build_v10_db.py                # SQLite / CSV builder
  lexicons_v10.py                # +57 diseases, +8 targets, +10 drugs
  curated_v10.py                 # 8 new curated triples
  seen_index.py
```

> GitHub carries `data/disease_target_drug_v10.db.gz` because the raw DB is **{sizes['db']:.0f} MiB**, above GitHub's 100 MiB file limit. The uncompressed DB is on Hugging Face and the v10 release asset. `gunzip -c data/disease_target_drug_v10.db.gz > disease_target_drug_v10.db` restores it.

## Corpus composition

| Dimension | Count |
|---|---:|
| Unique papers | **44,139** |
| Europe PMC | 42,560 |
| arXiv | 1,548 |
| v2-only / curated-only | 31 |
| Journal articles | 22,667 |
| Reviews | 17,075 |
| Preprints | 4,397 |
| T1 | 6,918 |
| T2 | 32,824 |
| Preprint tier | 4,397 |

The `E_broad` Europe PMC query returns **151,709** records. v10 covers about **29.1%** of that broad query. This is a progress indicator, not a claim of completeness.

## v10 expansion

v10 adds 14 Europe PMC queries for disease areas that were still thin in v6–v9. Each query fetches up to four 500-record pages, filtered against the v9 seen-index.

| Query | Europe PMC hits | Accepted records (tags overlap) |
|---|---:|---:|
{qtable}

The v10 batch checked **22,849** records, reduced to **17,533** exact-unique records, and accepted **8,034** new Europe PMC papers. The arXiv queries returned only papers already covered by v9, so the corpus gains **8,030** records; the database gains **8,035** papers including curated-only records.

| Filter step | Count |
|---|---:|
| Records checked | 22,849 |
| Exact-unique before seen-index | 17,533 |
| Accepted new papers | **8,034** |
| Exact DOI duplicate | 8,251 |
| Exact title duplicate | 63 |
| Exact PMID duplicate | 9 |
| Vector near-duplicate (cosine ≥ 0.90) | 4 |
| Missing title / abstract | 1,172 |

The expanded lexicon adds **57 diseases, 8 targets, and 10 drugs**, including ITGB2, IRF1, SCD, PHD1/PHD2, MNK1, eIF4E, lifitegrast, TYA-018, tubastatin A, dimaprit, belinostat, B1, ISM012-042, pitavastatin, and prochlorperazine.

## Curated triples (51)

Grades are evidence grades, not drug efficacy grades.

- **A+**: end-to-end computational discovery → design → clinical validation.
- **A / A-**: strong causal or clinical support, with at least one link still inferred.
- **B+ / B / B-**: preclinical, MR, network, or early clinical evidence.
- **C**: in-silico only.

| # | Disease | Target | Drug | Grade | Stage | Version | Paper |
|---|---|---|---|---|---|---|---|
{triple_table}

The full machine-readable table, including caveats and supporting paper IDs, is `data/triples_v10.csv`. The eight v10 entries are marked `v10` in the Version column.

### The A+ case

**IPF → TNIK → rentosertib (ISM001-055)** — Xu Z et al., *Nature Medicine* 2025, PMID 40461817. PandaOmics target discovery, Chemistry42 generative chemistry, preclinical anti-fibrotic activity, phase 1 safety/PK, randomized phase 2a FVC signal. Caveat: the phase 2a primary endpoint was safety and the study was not powered for efficacy; the discovery platform is proprietary.

## Auto-nominated candidates

Nomination rule: one sentence containing disease + target + drug = 6 points; T1 +2; journal +1; ≥2 method families +1; document-level fallback = 3 points. `high ≥ 8`, `medium ≥ 5`, `low < 5`.

**1,212 candidates: 177 high, 685 medium, 350 low.** v10 adds **234 candidates**. The table below shows the {len(cands)} highest-scoring **v10-only** high candidates; the complete list is `data/candidates_v10.csv`.

| # | Disease | Target | Drug | Score | Paper |
|---|---|---|---|---|---|
{cand_table}

### New-area candidates are especially noisy

The new disease lexicons are broad, so many v10 candidates are false positives. Examples that should not be read as findings:

- `Leukemia / mTOR / sirolimus` — a pathway-inhibitor resistance paper, not a new AML target.
- `Lymphoma / BCL2 / CG-806` — CG-806 is a dual BTK/SYK inhibitor; BCL2 appears as a signaling node.
- `Chondrosarcoma / mTOR / chloroquine` — andrographolide paper; chloroquine is not the nominated chondrosarcoma drug.
- `Breast cancer / ERBB2 / MB-231` — `MB-231` is an MDA-MB-231 cell-line token, not a drug.
- `Asthma / IL13 / IL-13` — drug name equals target.
- `Idiopathic pulmonary fibrosis / IL33 / IL-33` — drug name equals target.

The high tier is a **review queue**, not an answer key.

## Database schema

| Table | Rows | Purpose |
|---|---:|---|
| `papers` | 44,139 | title, abstract, journal, year, PMID, DOI, arXiv ID, source, tier, type, lexicon hits |
| `triples` | 51 | curated disease–target–drug evidence |
| `candidate_triples` | 1,212 | auto nominations with evidence sentence |
| `paper_triples` | 54 | curated triple ↔ paper links |
| `queries` | 70 | unique search queries, hit count, fetch log |
| `methods` | 5 | method papers |

### Quick start

```bash
gunzip -c data/disease_target_drug_v10.db.gz > /tmp/disease_target_drug_v10.db
sqlite3 /tmp/disease_target_drug_v10.db
```

```sql
-- New v10 disease areas
SELECT c.disease, c.target, c.drug, c.score, p.pmid, p.doi
FROM candidate_triples c
JOIN papers p ON p.paper_id = c.paper_id
WHERE c.disease IN ('Dilated cardiomyopathy','Cholangiocarcinoma','Osteosarcoma',
                    'Irritable bowel syndrome','Neuroblastoma','Endometriosis')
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
con = sqlite3.connect("disease_target_drug_v10.db")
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
6. **Curate** 51 triples manually with primary paper, supporting papers, stage, and caveat.
7. **Reuse** the v9 classification for the 36,078 old records; only the 8,030 new records are reclassified with the v10 lexicons.

## Limitations

1. **Title/abstract level, not full text.** No tables, figures, supplements, or full-text extraction.
2. **Europe PMC is not exhaustive.** 29.1% of one broad query; still a sample.
3. **Candidates are noisy.** The high tier contains obvious target/drug and cell-line mismatches.
4. **Vector dedupe is lexical, not semantic.** It misses paraphrase, cross-language, and very short abstracts.
5. **51 curated triples ≠ 51 clinical validations.** Only one A+.
6. **The 8 new curated entries are mostly preclinical.** None adds a new randomized clinical trial; target engagement is indirect for the pathway-level entries.
7. **No ClinicalTrials.gov / FDA / EMA cross-check yet.** Stage labels come from paper text.

## Reproduce

```bash
python3 fetch_v10.py
python3 build_corpus_fast_v10.py
python3 build_v10_db.py
python3 seen_index.py --db disease_target_drug_v10.db --out seen_index
```

`build_corpus_fast_v10.py` reuses `../v9/corpus_v9.jsonl` and classifies only the new v10 records; to rerun the incremental build, check out the `v9.0.0` tag into a sibling `v9/` directory. `build_v10_db.py` loads the v4–v10 query logs. The full v10 corpus is provided as `corpus/corpus_v10.jsonl.gz`.

## License and attribution

- **Compilation, annotations, and derived tables**: CC BY 4.0.
- **Paper metadata and abstracts**: remain subject to the original publisher / Europe PMC / arXiv terms. This repository redistributes them for research and text-mining use with attribution. Rights holders may request removal.
- If you use this corpus, cite the repository and the primary papers for any triples you rely on.

## Citation

```bibtex
@dataset{{scalingx_dtd_v10_2026,
  title  = {{Disease–Target–Drug Literature Corpus v10}},
  author = {{scalingX}},
  year   = {{2026}},
  note   = {{44,139 papers; 51 curated triples; 1,212 auto candidates}},
  url    = {{https://github.com/scalingx666-ai/disease-target-drug-db}}
}}
```

## What this is not

- Not a drug-repurposing oracle.
- Not a validated knowledge graph.
- Not a substitute for reading the primary paper.
- Not a complete census of the field.

If you need one sentence: **44,139 papers are searchable, 51 triples are curated, 1,212 candidates are waiting for review, and exactly one story is A+ end-to-end.**
'''

Path("README.md").write_text(readme)
print("wrote README.md", len(readme))
print(readme[:400])
