# -*- coding: utf-8 -*-
"""Build v13: v12 DB + recent PubMed/Europe PMC papers + 12 PubMed-verified
clinical-translation triples. Anchors stay at 34; the 51 v10 triples are
untouched.
"""
import csv
import json
import os
import shutil
import sqlite3
from collections import Counter

import build_corpus_v10 as bc
import build_corpus_fast_v13 as b13
from build_v10_db import canon, paper_to_row
from curated_v13 import ROWS as CURATED_TRIPLES

HERE = os.path.dirname(os.path.abspath(__file__))
SRC_DB = os.path.join(HERE, "disease_target_drug_v12.db")
OUT_DB = os.path.join(HERE, "disease_target_drug_v13.db")


def load_jsonl(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def norm_title(s):
    return " ".join((s or "").lower().split())


def main():
    if os.path.exists(OUT_DB):
        os.remove(OUT_DB)
    shutil.copy2(SRC_DB, OUT_DB)
    con = sqlite3.connect(OUT_DB)
    con.row_factory = sqlite3.Row

    existing = {}
    pmid_to_pid = {}
    doi_to_pid = {}
    title_to_pid = {}
    for r in con.execute("SELECT paper_id, pmid, doi, title FROM papers"):
        existing[r["paper_id"]] = r["paper_id"]
        if r["pmid"]:
            pmid_to_pid[str(r["pmid"])] = r["paper_id"]
        if r["doi"]:
            doi_to_pid[str(r["doi"]).lower()] = r["paper_id"]
        t = norm_title(r["title"])
        if t:
            title_to_pid[t] = r["paper_id"]

    b13.extend_patterns(bc.DISEASE_PATTERNS, b13.EXTRA_DISEASES)
    b13.extend_patterns(bc.TARGET_PATTERNS, b13.EXTRA_TARGETS)
    b13.extend_patterns(bc.DRUG_PATTERNS, b13.EXTRA_DRUGS)

    # Bulk recent records.
    bulk_raw = load_jsonl(os.path.join(HERE, "raw", "epmc_v13.jsonl"))
    bulk = []
    skipped = Counter()
    for r in bulk_raw:
        pmid = str(r.get("pmid") or "")
        doi = (r.get("doi") or "").lower()
        t = norm_title(r.get("title"))
        if (pmid and pmid in pmid_to_pid) or (doi and doi in doi_to_pid) or (t and t in title_to_pid):
            skipped["existing"] += 1
            continue
        r["paper_id"] = canon(pmid, doi, "", r.get("source_id", ""))
        r = bc.classify_record(r)
        bc.nominate(r)
        bulk.append(r)

    # Curated clinical-translation papers.
    curated_raw = load_jsonl(os.path.join(HERE, "raw", "curated_v13_papers.jsonl"))
    curated = []
    for r in curated_raw:
        pmid = str(r.get("pmid") or "")
        doi = (r.get("doi") or "").lower()
        pid = pmid_to_pid.get(pmid) or doi_to_pid.get(doi) or canon(pmid, doi, "", r.get("source_id", ""))
        r["paper_id"] = pid
        if pid not in existing:
            r = bc.classify_record(r)
            curated.append((r, 1, pid))
        else:
            con.execute("UPDATE papers SET curated=1 WHERE paper_id=?", (pid,))
        pmid_to_pid[pmid] = pid
        if doi:
            doi_to_pid[doi] = pid

    paper_cols = [
        "paper_id", "source", "source_id", "pmid", "pmcid", "doi", "arxiv_id",
        "title", "abstract", "authors_json", "journal", "year", "publication_type",
        "tier", "url", "query_tags_json", "method_families_json",
        "method_keywords_json", "disease_mentions_json", "target_mentions_json",
        "drug_mentions_json", "candidate_score", "candidate_confidence",
        "candidate_sentence", "curated", "retrieved_at",
    ]
    paper_rows = []
    for r in bulk:
        row = paper_to_row(r, curated=0, source="europepmc", source_id=r.get("source_id"))
        row["paper_id"] = r["paper_id"]
        paper_rows.append(row)
    for r, curated_flag, pid in curated:
        row = paper_to_row(r, curated=curated_flag, source="curated_v13", source_id=r.get("source_id"))
        row["paper_id"] = pid
        paper_rows.append(row)

    con.executemany(
        f"INSERT OR IGNORE INTO papers ({','.join(paper_cols)}) VALUES ({','.join('?' for _ in paper_cols)})",
        [[row.get(c) for c in paper_cols] for row in paper_rows],
    )
    con.commit()

    # Candidate layer for newly added bulk papers.
    new_pids = {r["paper_id"] for r in bulk}
    cand_rows = []
    for i, r in enumerate(bulk, 1):
        c = bc.nominate(r)
        if c:
            cand_rows.append((f"cand_v13_{i:04d}", r["paper_id"], c))
    for cid, pid, c in cand_rows:
        con.execute(
            """
            INSERT OR IGNORE INTO candidate_triples (
                candidate_id, paper_id, disease, target, drug, score, confidence,
                sentence, matched_terms_json, method_families_json,
                method_keywords_json, status
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'auto_candidate')
            """,
            (
                cid, pid, c["disease"], c["target"], c["drug"], c["score"],
                c["confidence"], c.get("sentence", ""),
                json.dumps(c.get("matched_terms", {}), ensure_ascii=False),
                json.dumps(c.get("method_families", []), ensure_ascii=False),
                json.dumps(c.get("method_keywords", []), ensure_ascii=False),
            ),
        )
    con.commit()

    # Curated v13 triples.
    triple_cols = [
        "triple_id", "disease", "disease_category", "target", "target_type",
        "drug", "drug_status", "drug_modality", "link_coverage", "discovery_mode",
        "grade", "primary_paper_id", "supporting_paper_ids_json", "method_summary",
        "computational_methods", "validation_summary", "public_data",
        "clinical_stage", "caveat", "curation_status",
    ]
    missing_primary = []
    for t in CURATED_TRIPLES:
        pid = t["primary_paper_id"]
        if pid not in pmid_to_pid.values() and con.execute("SELECT 1 FROM papers WHERE paper_id=?", (pid,)).fetchone() is None:
            missing_primary.append(pid)
            continue
        row = {**t, "supporting_paper_ids_json": json.dumps(t.get("supporting_paper_ids", []), ensure_ascii=False), "curation_status": "curated"}
        con.execute(
            f"INSERT OR REPLACE INTO triples ({','.join(triple_cols)}) VALUES ({','.join('?' for _ in triple_cols)})",
            [row.get(c) for c in triple_cols],
        )
        con.execute(
            "INSERT OR IGNORE INTO paper_triples (paper_id, triple_id, role) VALUES (?, ?, 'primary')",
            (pid, t["triple_id"]),
        )
    con.commit()
    if missing_primary:
        raise RuntimeError(f"missing primary papers: {missing_primary}")

    # Query provenance for the new slice.
    with open(os.path.join(HERE, "raw", "queries_v13.json"), encoding="utf-8") as f:
        qlog = json.load(f)
    seen_q = set()
    for q in qlog:
        key = (q.get("source"), q.get("tag"), q.get("query"))
        if key in seen_q:
            continue
        seen_q.add(key)
        con.execute(
            "INSERT INTO queries (source, tag, query, hits, fetched, notes) VALUES (?, ?, ?, ?, ?, ?)",
            (q.get("source"), q.get("tag"), q.get("query"), q.get("hits"), q.get("fetched_new"), "v13 recent PubMed/Europe PMC slice"),
        )
    con.commit()

    # Exports.
    def dump(table, path, order_by):
        cols = [d[1] for d in con.execute(f"PRAGMA table_info({table})").fetchall()]
        with open(path, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(cols)
            for row in con.execute(f"SELECT * FROM {table} ORDER BY {order_by}"):
                w.writerow(row)

    dump("papers", os.path.join(HERE, "papers_v13.csv"), "paper_id")
    dump("triples", os.path.join(HERE, "triples_v13.csv"), "grade, triple_id")
    dump("candidate_triples", os.path.join(HERE, "candidate_triples_v13.csv"), "candidate_id")
    dump("queries", os.path.join(HERE, "queries_v13.csv"), "query_id")
    dump("methods", os.path.join(HERE, "methods_v13.csv"), "method_id")
    dump("benchmark_anchors", os.path.join(HERE, "benchmark_anchors_v13.csv"), "anchor_type, anchor_id")

    # Candidate CSV alias expected by v10/v12 package layout.
    dump("candidate_triples", os.path.join(HERE, "candidates_v13.csv"), "candidate_id")

    with open(os.path.join(HERE, "triples_v13_additions.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(list(CURATED_TRIPLES[0].keys()))
        for t in CURATED_TRIPLES:
            w.writerow([t.get(k, "") for k in CURATED_TRIPLES[0].keys()])

    counts = {
        "papers": con.execute("SELECT COUNT(*) FROM papers").fetchone()[0],
        "triples": con.execute("SELECT COUNT(*) FROM triples").fetchone()[0],
        "benchmark_anchors": con.execute("SELECT COUNT(*) FROM benchmark_anchors").fetchone()[0],
        "candidates": con.execute("SELECT COUNT(*) FROM candidate_triples").fetchone()[0],
        "queries": con.execute("SELECT COUNT(*) FROM queries").fetchone()[0],
        "methods": con.execute("SELECT COUNT(*) FROM methods").fetchone()[0],
    }
    stats = json.load(open(os.path.join(HERE, "corpus_stats_v12.json"), encoding="utf-8"))
    stats.update(counts)
    stats["new_papers"] = len(bulk) + len(curated)
    stats["new_candidates"] = len(cand_rows)
    stats["by_confidence"] = dict(Counter(r[0] for r in con.execute("SELECT confidence FROM candidate_triples")))
    stats["by_tier"] = dict(Counter(r[0] for r in con.execute("SELECT tier FROM papers")))
    stats["by_type"] = dict(Counter(r[0] for r in con.execute("SELECT publication_type FROM papers")))
    stats["by_source"] = dict(Counter(r[0] for r in con.execute("SELECT source FROM papers")))
    stats["top_diseases"] = [[r[0], r[1]] for r in con.execute("SELECT disease, COUNT(*) c FROM candidate_triples GROUP BY disease ORDER BY c DESC LIMIT 25")]
    stats["top_targets"] = [[r[0], r[1]] for r in con.execute("SELECT target, COUNT(*) c FROM candidate_triples GROUP BY target ORDER BY c DESC LIMIT 25")]
    stats["top_drugs"] = [[r[0], r[1]] for r in con.execute("SELECT drug, COUNT(*) c FROM candidate_triples GROUP BY drug ORDER BY c DESC LIMIT 25")]
    with open(os.path.join(HERE, "corpus_stats_v13.json"), "w", encoding="utf-8") as f:
        json.dump(stats, f, ensure_ascii=False, indent=2)

    print("inserted bulk", len(bulk), "curated", len(curated), "skipped", dict(skipped))
    print("new candidates", len(cand_rows))
    print(counts)
    print("integrity", con.execute("PRAGMA integrity_check").fetchone()[0])
    con.close()
    print("built", OUT_DB)


if __name__ == "__main__":
    main()
