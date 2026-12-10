# -*- coding: utf-8 -*-
import json, sqlite3
from pathlib import Path
from curated_v9 import V9_TRIPLES

con = sqlite3.connect('disease_target_drug_v9.db')
con.row_factory = sqlite3.Row

def esc(x):
    return str(x or '').replace('|', '\\|')

def paper_cell(r):
    authors = []
    try:
        authors = json.loads(r['authors_json'] or '[]')
    except Exception:
        pass
    first = (authors[0] if authors else '').strip()
    if first:
        first = first.split(',')[0]
        first = first + ' et al.'
    journal = (r['journal'] or '').strip()
    year = r['year'] or ''
    if r['pmid']:
        link = f"[PMID {r['pmid']}](https://pubmed.ncbi.nlm.nih.gov/{r['pmid']}/)"
    elif r['doi']:
        link = f"[DOI](https://doi.org/{r['doi']})"
    else:
        link = ''
    return f"{esc(first)} *{esc(journal)}* {year}; {link}".strip()

triples = con.execute('''select t.*, p.pmid, p.doi, p.journal, p.year, p.authors_json
from triples t join papers p on p.paper_id=t.primary_paper_id''').fetchall()
rank={'A+':0,'A':1,'A-':2,'B+':3,'B':4,'B-':5,'C':6}
triples = sorted(triples, key=lambda r:(rank.get(r['grade'],9), (r['disease'] or '').lower(), (r['target'] or '').lower()))
v9ids={t['triple_id'] for t in V9_TRIPLES}
triple_rows = []
for i, r in enumerate(triples, 1):
    version='v9' if r['triple_id'] in v9ids else ''
    triple_rows.append(f"| {i} | {esc(r['disease'])} | {esc(r['target'])} | {esc(r['drug'])} | **{r['grade']}** | {esc(r['clinical_stage'])} | {version} | {paper_cell(r)} |")
triple_table = '\n'.join(triple_rows)

tags = ['E_pain_ai','E_sleep_ai','E_addiction_psych_ai','E_allergy_autoimmune_ai','E_critical_ai',
        'E_geriatric_ai','E_endocrine_ai','E_cardio2_ai','E_resp2_ai','E_bone_ai','E_derm_ai2',
        'E_rare_metab_ai','A_v9_biomed']
where = ' OR '.join(['p.query_tags_json LIKE ?'] * len(tags))
cands = con.execute(f'''select c.*, p.pmid, p.doi, p.journal, p.year, p.authors_json
from candidate_triples c join papers p on p.paper_id=c.paper_id
where ({where}) and c.confidence='high'
order by c.score desc, c.disease, c.target limit 25''', [f'%{t}%' for t in tags]).fetchall()
cand_rows = []
for i, r in enumerate(cands, 1):
    link = f"[PMID {r['pmid']}](https://pubmed.ncbi.nlm.nih.gov/{r['pmid']}/)" if r['pmid'] else (f"[DOI](https://doi.org/{r['doi']})" if r['doi'] else '')
    cand_rows.append(f"| {i} | {esc(r['disease'])} | {esc(r['target'])} | {esc(r['drug'])} | {r['score']} | {link} |")
cand_table = '\n'.join(cand_rows)

queries = json.load(open('raw/queries_v9.json'))
qrows = []
for q in queries:
    if q['source'] == 'europepmc':
        qrows.append(f"| `{q['tag']}` | {q['hits']:,} | {q['fetched_new']} |")
    else:
        qrows.append(f"| `{q['tag']}` (arXiv) | — | {q['fetched_new']} |")
qtable = '\n'.join(qrows)

# sizes
import os
def mb(p):
    return os.path.getsize(p) / 1024 / 1024
sizes = {
    'db': mb('disease_target_drug_v9.db'),
    'papers': mb('papers_v9.csv'),
    'corpus': mb('corpus_v9.jsonl'),
    'index': sum(os.path.getsize(os.path.join('seen_index', f)) for f in os.listdir('seen_index')) / 1024 / 1024,
}

readme = f'''# Disease–Target–Drug Literature Corpus v9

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

## What is inside

```text
data/
  disease_target_drug_v9.db.gz   # SQLite, {sizes['db']:.0f} MiB raw, gzipped for GitHub
  papers_v9.csv                  # 36,104 rows
  triples_v9.csv                 # 43 curated triples
  candidates_v9.csv              # 978 auto candidates
  queries_v9.csv                 # 54 unique query rows
  methods_v9.csv                 # 5 method papers
  corpus_stats_v9.json
corpus/
  corpus_v9.jsonl                # 36,078 classified records ({sizes['corpus']:.0f} MiB)
  candidates_v9.jsonl            # candidate records with evidence sentence
index/
  seen_index/                    # 36,104 x 65,536 hashed TF-IDF matrix ({sizes['index']:.0f} MiB)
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

> GitHub carries `data/disease_target_drug_v9.db.gz` because the raw DB is **{sizes['db']:.0f} MiB**, above GitHub's 100 MiB file limit. The uncompressed DB is on Hugging Face and the v9 release asset. `gunzip -c data/disease_target_drug_v9.db.gz > disease_target_drug_v9.db` restores it.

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
{qtable}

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
{triple_table}

The full machine-readable table, including caveats and supporting paper IDs, is `data/triples_v9.csv`. The eight v9 entries are marked `v9` in the Version column.

### The A+ case

**IPF → TNIK → rentosertib (ISM001-055)** — Xu Z et al., *Nature Medicine* 2025, PMID 40461817. PandaOmics target discovery, Chemistry42 generative chemistry, preclinical anti-fibrotic activity, phase 1 safety/PK, randomized phase 2a FVC signal. Caveat: the phase 2a primary endpoint was safety and the study was not powered for efficacy; the discovery platform is proprietary.

## Auto-nominated candidates

Nomination rule: one sentence containing disease + target + drug = 6 points; T1 +2; journal +1; ≥2 method families +1; document-level fallback = 3 points. `high ≥ 8`, `medium ≥ 5`, `low < 5`.

**978 candidates: 143 high, 565 medium, 270 low.** v9 adds **124 candidates**. The table below shows the {len(cands)} highest-scoring **v9-only** high candidates; the complete list is `data/candidates_v9.csv`.

| # | Disease | Target | Drug | Score | Paper |
|---|---|---|---|---|---|
{cand_table}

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
@dataset{{scalingx_dtd_v9_2026,
  title  = {{Disease–Target–Drug Literature Corpus v9}},
  author = {{scalingX}},
  year   = {{2026}},
  note   = {{36,104 papers; 43 curated triples; 978 auto candidates}},
  url    = {{https://github.com/scalingx666-ai/disease-target-drug-db}}
}}
```

## What this is not

- Not a drug-repurposing oracle.
- Not a validated knowledge graph.
- Not a substitute for reading the primary paper.
- Not a complete census of the field.

If you need one sentence: **36,104 papers are searchable, 43 triples are curated, 978 candidates are waiting for review, and exactly one story is A+ end-to-end.**
'''

Path('README.md').write_text(readme)
print('wrote README.md', len(readme))
print(readme[:400])
