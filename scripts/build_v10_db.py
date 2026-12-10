# -*- coding: utf-8 -*-
"""Build the v10 database: 40,000+ paper corpus + 51 curated triples + auto candidates."""

import csv
import json
import os
import sqlite3
import sys
from collections import Counter
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
PARENT = os.path.dirname(HERE)
sys.path.insert(0, PARENT)

from papers import PAPERS as V2_PAPERS  # noqa: E402
from triples import TRIPLES as V2_TRIPLES  # noqa: E402
from curated_v10 import NEW_PAPERS, NEW_TRIPLES  # noqa: E402

DB_PATH = os.path.join(HERE, "disease_target_drug_v10.db")
RETRIEVED_AT = "2026-12-10"

T1_JOURNALS = {
    "nature", "science", "cell", "nature medicine", "nature biotechnology",
    "nature communications", "science translational medicine",
    "cell reports medicine", "nature chemical biology", "cell chemical biology",
    "nature genetics", "nature methods", "nature machine intelligence",
    "the lancet", "lancet", "new england journal of medicine",
}


def infer_tier(journal):
    j = (journal or "").lower()
    return "T1" if any(x in j for x in T1_JOURNALS) else "T2"



SCHEMA = """
PRAGMA foreign_keys = ON;

DROP TABLE IF EXISTS candidate_triples;
DROP TABLE IF EXISTS paper_triples;
DROP TABLE IF EXISTS triples;
DROP TABLE IF EXISTS papers;
DROP TABLE IF EXISTS queries;
DROP TABLE IF EXISTS methods;

CREATE TABLE papers (
    paper_id TEXT PRIMARY KEY,
    source TEXT,
    source_id TEXT,
    pmid TEXT,
    pmcid TEXT,
    doi TEXT,
    arxiv_id TEXT,
    title TEXT,
    abstract TEXT,
    authors_json TEXT,
    journal TEXT,
    year INTEGER,
    publication_type TEXT,
    tier TEXT,
    url TEXT,
    query_tags_json TEXT,
    method_families_json TEXT,
    method_keywords_json TEXT,
    disease_mentions_json TEXT,
    target_mentions_json TEXT,
    drug_mentions_json TEXT,
    candidate_score INTEGER,
    candidate_confidence TEXT,
    candidate_sentence TEXT,
    curated INTEGER DEFAULT 0,
    retrieved_at TEXT
);

CREATE TABLE triples (
    triple_id TEXT PRIMARY KEY,
    disease TEXT,
    disease_category TEXT,
    target TEXT,
    target_type TEXT,
    drug TEXT,
    drug_status TEXT,
    drug_modality TEXT,
    link_coverage TEXT,
    discovery_mode TEXT,
    grade TEXT,
    primary_paper_id TEXT REFERENCES papers(paper_id),
    supporting_paper_ids_json TEXT,
    method_summary TEXT,
    computational_methods TEXT,
    validation_summary TEXT,
    public_data TEXT,
    clinical_stage TEXT,
    caveat TEXT,
    curation_status TEXT DEFAULT 'curated'
);

CREATE TABLE candidate_triples (
    candidate_id TEXT PRIMARY KEY,
    paper_id TEXT REFERENCES papers(paper_id),
    disease TEXT,
    target TEXT,
    drug TEXT,
    score INTEGER,
    confidence TEXT,
    sentence TEXT,
    matched_terms_json TEXT,
    method_families_json TEXT,
    method_keywords_json TEXT,
    status TEXT DEFAULT 'auto_candidate'
);

CREATE TABLE paper_triples (
    paper_id TEXT REFERENCES papers(paper_id),
    triple_id TEXT REFERENCES triples(triple_id),
    role TEXT,
    PRIMARY KEY (paper_id, triple_id)
);

CREATE TABLE queries (
    query_id INTEGER PRIMARY KEY AUTOINCREMENT,
    source TEXT,
    tag TEXT,
    query TEXT,
    hits INTEGER,
    fetched INTEGER,
    notes TEXT
);

CREATE TABLE methods (
    method_id TEXT PRIMARY KEY,
    name TEXT,
    category TEXT,
    description TEXT,
    paper_id TEXT REFERENCES papers(paper_id),
    url TEXT
);

CREATE INDEX idx_papers_pmid ON papers(pmid);
CREATE INDEX idx_papers_doi ON papers(doi);
CREATE INDEX idx_papers_year ON papers(year);
CREATE INDEX idx_papers_tier ON papers(tier);
CREATE INDEX idx_triples_grade ON triples(grade);
CREATE INDEX idx_candidates_paper ON candidate_triples(paper_id);
CREATE INDEX idx_candidates_confidence ON candidate_triples(confidence);
"""


def canon(pmid="", doi="", arxiv_id="", fallback=""):
    if pmid:
        return f"pmid:{pmid}"
    if doi:
        return f"doi:{doi.lower()}"
    if arxiv_id:
        return f"arxiv:{arxiv_id}"
    return f"curated:{fallback}"


def load_jsonl(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def paper_to_row(p, curated=0, source=None, source_id=None):
    return {
        "paper_id": p["paper_id"],
        "source": source or p.get("source", "curated_v2"),
        "source_id": source_id or p.get("source_id", p["paper_id"]),
        "pmid": p.get("pmid", ""),
        "pmcid": p.get("pmcid", ""),
        "doi": p.get("doi", ""),
        "arxiv_id": p.get("arxiv_id", ""),
        "title": p.get("title", ""),
        "abstract": p.get("abstract", ""),
        "authors_json": json.dumps(
            p.get("authors") or ([p.get("first_author")] if p.get("first_author") else []),
            ensure_ascii=False,
        ),
        "journal": p.get("journal", ""),
        "year": p.get("year"),
        "publication_type": p.get("publication_type", "journal"),
        "tier": p.get("tier") or infer_tier(p.get("journal", "")),
        "url": p.get("url", ""),
        "query_tags_json": json.dumps(p.get("query_tags", []), ensure_ascii=False),
        "method_families_json": json.dumps(p.get("method_families", []), ensure_ascii=False),
        "method_keywords_json": json.dumps(p.get("method_keywords", []), ensure_ascii=False),
        "disease_mentions_json": json.dumps(p.get("disease_mentions", []), ensure_ascii=False),
        "target_mentions_json": json.dumps(p.get("target_mentions", []), ensure_ascii=False),
        "drug_mentions_json": json.dumps(p.get("drug_mentions", []), ensure_ascii=False),
        "candidate_score": p.get("candidate_score", 0),
        "candidate_confidence": p.get("candidate_confidence", ""),
        "candidate_sentence": p.get("candidate_sentence", ""),
        "curated": curated,
        "retrieved_at": RETRIEVED_AT,
    }


def main():
    corpus = load_jsonl(os.path.join(HERE, "corpus_v10.jsonl"))
    candidates = load_jsonl(os.path.join(HERE, "candidates_v10.jsonl"))
    queries = json.load(open(os.path.join(HERE, "..", "v4", "raw", "queries_large.json"), encoding="utf-8"))
    queries += json.load(open(os.path.join(HERE, "..", "v4", "raw", "queries_more.json"), encoding="utf-8"))
    queries += json.load(open(os.path.join(HERE, "..", "v5", "raw", "queries_v5.json"), encoding="utf-8"))
    queries += json.load(open(os.path.join(HERE, "..", "v6", "raw", "queries_v6.json"), encoding="utf-8"))
    queries += json.load(open(os.path.join(HERE, "..", "v7", "raw", "queries_v7.json"), encoding="utf-8"))
    queries += json.load(open(os.path.join(HERE, "..", "v9", "raw", "queries_v9.json"), encoding="utf-8"))
    queries += json.load(open(os.path.join(HERE, "raw", "queries_v10.json"), encoding="utf-8"))

    papers = {}
    doi_index = {}

    def merge_tags(pid, tags):
        try:
            old = json.loads(papers[pid]["query_tags_json"])
        except Exception:
            old = []
        old.extend(tags or [])
        papers[pid]["query_tags_json"] = json.dumps(sorted(set(old)), ensure_ascii=False)

    def fill_missing(pid, p):
        for key in ("pmid", "pmcid", "doi", "arxiv_id", "journal", "year", "title", "abstract"):
            if not papers[pid].get(key) and p.get(key):
                papers[pid][key] = p[key]

    for r in corpus:
        pid = canon(r.get("pmid", ""), r.get("doi", ""), r.get("arxiv_id", ""), r.get("source_id", ""))
        doi = (r.get("doi") or "").lower()
        if doi and doi in doi_index:
            pid = doi_index[doi]
        r["paper_id"] = pid
        if pid not in papers:
            papers[pid] = paper_to_row(r, curated=0)
        else:
            merge_tags(pid, r.get("query_tags", []))
            fill_missing(pid, r)
        if doi:
            doi_index[doi] = pid

    # v2 paper mapping; DOI match wins over PMID-only canonical ID.
    v2_map = {}
    for p in V2_PAPERS:
        pid = canon(p.get("pmid", ""), p.get("doi", ""), p.get("arxiv_id", ""), p["paper_id"])
        doi = (p.get("doi") or "").lower()
        if doi and doi in doi_index:
            pid = doi_index[doi]
        v2_map[p["paper_id"]] = pid
        if pid not in papers:
            row = paper_to_row(p, curated=1, source="curated_v2", source_id=p["paper_id"])
            row["paper_id"] = pid
            papers[pid] = row
        else:
            papers[pid]["curated"] = 1
            fill_missing(pid, p)
        if doi:
            doi_index[doi] = pid

    # v3 new papers; same DOI dedupe.
    new_map = {}
    for p in NEW_PAPERS:
        pid = canon(p.get("pmid", ""), p.get("doi", ""), p.get("arxiv_id", ""), p["paper_id"])
        doi = (p.get("doi") or "").lower()
        if doi and doi in doi_index:
            pid = doi_index[doi]
        new_map[p["paper_id"]] = pid
        if pid not in papers:
            row = paper_to_row(p, curated=1, source="curated_v10", source_id=p["paper_id"])
            row["paper_id"] = pid
            papers[pid] = row
        else:
            papers[pid]["curated"] = 1
            fill_missing(pid, p)
        if doi:
            doi_index[doi] = pid

    triples = []
    for t in V2_TRIPLES:
        triples.append({
            **t,
            "primary_paper_id": v2_map[t["primary_paper_id"]],
            "supporting_paper_ids": [v2_map[x] for x in t.get("supporting_paper_ids", [])],
            "curation_status": "curated",
        })
    for t in NEW_TRIPLES:
        triples.append({
            **t,
            "primary_paper_id": new_map[t["primary_paper_id"]],
            "supporting_paper_ids": [new_map[x] for x in t.get("supporting_paper_ids", [])],
            "curation_status": "curated",
        })

    # Extra supporting papers that strengthen existing v2 triples.
    extra_support = {
        "psoriasis-tyk2-deucravacitinib": [new_map["dai2025tyk2"]],
        "als-egfr-gefitinib": [new_map["myszczynska2025gefitinib"]],
    }
    for t in triples:
        if t["triple_id"] in extra_support:
            t["supporting_paper_ids"] = list(dict.fromkeys(t["supporting_paper_ids"] + extra_support[t["triple_id"]]))

    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)
    conn = sqlite3.connect(DB_PATH)
    try:
        conn.executescript(SCHEMA)
        conn.executemany(
            """
            INSERT INTO papers (
                paper_id, source, source_id, pmid, pmcid, doi, arxiv_id, title,
                abstract, authors_json, journal, year, publication_type, tier, url,
                query_tags_json, method_families_json, method_keywords_json,
                disease_mentions_json, target_mentions_json, drug_mentions_json,
                candidate_score, candidate_confidence, candidate_sentence, curated, retrieved_at
            ) VALUES (
                :paper_id, :source, :source_id, :pmid, :pmcid, :doi, :arxiv_id, :title,
                :abstract, :authors_json, :journal, :year, :publication_type, :tier, :url,
                :query_tags_json, :method_families_json, :method_keywords_json,
                :disease_mentions_json, :target_mentions_json, :drug_mentions_json,
                :candidate_score, :candidate_confidence, :candidate_sentence, :curated, :retrieved_at
            )
            """,
            list(papers.values()),
        )

        triple_rows = []
        for t in triples:
            triple_rows.append({
                **t,
                "supporting_paper_ids_json": json.dumps(t.get("supporting_paper_ids", []), ensure_ascii=False),
            })
        conn.executemany(
            """
            INSERT INTO triples (
                triple_id, disease, disease_category, target, target_type, drug,
                drug_status, drug_modality, link_coverage, discovery_mode, grade,
                primary_paper_id, supporting_paper_ids_json, method_summary,
                computational_methods, validation_summary, public_data,
                clinical_stage, caveat, curation_status
            ) VALUES (
                :triple_id, :disease, :disease_category, :target, :target_type, :drug,
                :drug_status, :drug_modality, :link_coverage, :discovery_mode, :grade,
                :primary_paper_id, :supporting_paper_ids_json, :method_summary,
                :computational_methods, :validation_summary, :public_data,
                :clinical_stage, :caveat, :curation_status
            )
            """,
            triple_rows,
        )

        paper_triples = []
        for t in triples:
            paper_triples.append((t["primary_paper_id"], t["triple_id"], "primary"))
            for pid in t.get("supporting_paper_ids", []):
                paper_triples.append((pid, t["triple_id"], "supporting"))
        conn.executemany(
            "INSERT OR IGNORE INTO paper_triples (paper_id, triple_id, role) VALUES (?, ?, ?)",
            paper_triples,
        )

        cand_rows = []
        for i, c in enumerate(candidates, 1):
            pid = canon(c.get("pmid", ""), c.get("doi", ""), "", c.get("source_id", ""))
            if pid not in papers:
                continue
            cand_rows.append({
                "candidate_id": f"cand_{i:04d}",
                "paper_id": pid,
                "disease": c["disease"],
                "target": c["target"],
                "drug": c["drug"],
                "score": c["score"],
                "confidence": c["confidence"],
                "sentence": c.get("sentence", ""),
                "matched_terms_json": json.dumps(c.get("matched_terms", {}), ensure_ascii=False),
                "method_families_json": json.dumps(c.get("method_families", []), ensure_ascii=False),
                "method_keywords_json": json.dumps(c.get("method_keywords", []), ensure_ascii=False),
                "status": "auto_candidate",
            })
        conn.executemany(
            """
            INSERT INTO candidate_triples (
                candidate_id, paper_id, disease, target, drug, score, confidence,
                sentence, matched_terms_json, method_families_json,
                method_keywords_json, status
            ) VALUES (
                :candidate_id, :paper_id, :disease, :target, :drug, :score, :confidence,
                :sentence, :matched_terms_json, :method_families_json,
                :method_keywords_json, :status
            )
            """,
            cand_rows,
        )

        seen_q = set()
        for q in queries:
            qkey = (q.get("source"), q.get("tag"), q.get("query"))
            if qkey in seen_q:
                continue
            seen_q.add(qkey)
            conn.execute(
                "INSERT INTO queries (source, tag, query, hits, fetched, notes) VALUES (?, ?, ?, ?, ?, ?)",
                (q.get("source"), q.get("tag"), q.get("query"), q.get("hits"), q.get("fetched"), ""),
            )

        arxiv_to_pid = {p.get("arxiv_id"): pid for pid, p in papers.items() if p.get("arxiv_id")}
        methods = [
            ("txbench-pp", "TxBench-PP", "Benchmark / agent evaluation", "100-evaluation benchmark for AI agents on small-molecule preclinical pharmacology, including target engagement and causal target validation.", arxiv_to_pid.get("2606.19245v2"), "https://arxiv.org/abs/2606.19245"),
            ("frogent", "FROGENT", "Multi-agent drug design", "End-to-end multi-agent system that plans and executes full-process drug design with specialized tools.", arxiv_to_pid.get("2508.10760v2"), "https://arxiv.org/abs/2508.10760"),
            ("k-paths", "K-Paths", "Knowledge-graph reasoning", "Model-agnostic retrieval of diverse multi-hop paths from biomedical knowledge graphs for drug repurposing and interaction prediction.", arxiv_to_pid.get("2502.13344v3"), "https://arxiv.org/abs/2502.13344"),
            ("drugklm", "DrugKLM", "LLM + knowledge graph", "Hybrid framework combining biomedical knowledge-graph structure with LLM mechanistic reasoning for therapeutic prioritization.", arxiv_to_pid.get("2604.19815v1"), "https://arxiv.org/abs/2604.19815"),
            ("lladr", "LLaDR", "LLM-assisted repurposing", "LLM-assisted biomedical concept representation for drug repurposing.", arxiv_to_pid.get("2510.12181v1"), "https://arxiv.org/abs/2510.12181"),
        ]
        conn.executemany(
            "INSERT INTO methods (method_id, name, category, description, paper_id, url) VALUES (?, ?, ?, ?, ?, ?)",
            methods,
        )

        conn.commit()
    finally:
        conn.close()

    # CSV exports
    conn = sqlite3.connect(DB_PATH)
    try:
        def dump(table, path):
            cols = [d[1] for d in conn.execute(f"PRAGMA table_info({table})").fetchall()]
            with open(path, "w", newline="", encoding="utf-8") as f:
                w = csv.writer(f)
                w.writerow(cols)
                for row in conn.execute(f"SELECT * FROM {table}"):
                    w.writerow(row)

        dump("papers", os.path.join(HERE, "papers_v10.csv"))
        dump("triples", os.path.join(HERE, "triples_v10.csv"))
        dump("candidate_triples", os.path.join(HERE, "candidate_triples_v10.csv"))
        dump("queries", os.path.join(HERE, "queries_v10.csv"))
        dump("methods", os.path.join(HERE, "methods_v10.csv"))
    finally:
        conn.close()

    print("built", DB_PATH)
    print("papers", len(papers), "curated triples", len(triples), "candidates", len(cand_rows))
    print("tiers", Counter(r["tier"] for r in papers.values()))
    print("types", Counter(r["publication_type"] for r in papers.values()))


if __name__ == "__main__":
    main()
