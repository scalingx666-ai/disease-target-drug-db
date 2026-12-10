# -*- coding: utf-8 -*-
"""Build v11: v10 corpus + a cardinality-aware benchmark-anchor table.

The 51 literature-curated triples stay in `triples`. Approved-drug anchors,
textbook/label rows, and target-less negative rows go into `benchmark_anchors`
so they do not get forced into a single-target schema they do not satisfy.
"""

import csv
import json
import os
import shutil
import sqlite3

HERE = os.path.dirname(os.path.abspath(__file__))
SRC_DB = os.path.join(HERE, "disease_target_drug_v10.db")
OUT_DB = os.path.join(HERE, "disease_target_drug_v11.db")

SCHEMA = """
CREATE TABLE benchmark_anchors (
    anchor_id TEXT PRIMARY KEY,
    anchor_type TEXT,
    disease TEXT,
    disease_category TEXT,
    target TEXT,
    target_type TEXT,
    drug TEXT,
    drug_status TEXT,
    drug_modality TEXT,
    source_type TEXT,
    target_cardinality TEXT,
    components_json TEXT,
    link_coverage TEXT,
    evidence_basis TEXT,
    primary_paper_id TEXT,
    method_summary TEXT,
    public_data TEXT,
    clinical_stage TEXT,
    caveat TEXT,
    grade TEXT,
    dt_level INTEGER,
    td_level INTEGER,
    benchmark_ready TEXT,
    ready_reason TEXT,
    curation_status TEXT
);
"""


def load_csv(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def insert_rows(con, rows):
    cols = [
        "anchor_id", "anchor_type", "disease", "disease_category", "target",
        "target_type", "drug", "drug_status", "drug_modality", "source_type",
        "target_cardinality", "components_json", "link_coverage", "evidence_basis",
        "primary_paper_id", "method_summary", "public_data", "clinical_stage",
        "caveat", "grade", "dt_level", "td_level", "benchmark_ready",
        "ready_reason", "curation_status",
    ]
    placeholders = ",".join("?" for _ in cols)
    con.executemany(
        f"INSERT INTO benchmark_anchors ({','.join(cols)}) VALUES ({placeholders})",
        [[r.get(c) or None for c in cols] for r in rows],
    )


def main():
    if os.path.exists(OUT_DB):
        os.remove(OUT_DB)
    shutil.copy2(SRC_DB, OUT_DB)
    con = sqlite3.connect(OUT_DB)
    con.execute("DROP TABLE IF EXISTS benchmark_anchors")
    con.executescript(SCHEMA)

    approved = load_csv(os.path.join(HERE, "triples_v10_additions.csv"))
    approved_rows = []
    for r in approved:
        approved_rows.append({
            **r,
            "anchor_id": r["triple_id"],
            "anchor_type": "approved_drug_anchor",
            "source_type": r.get("source_type") or "paper",
            "target_cardinality": r.get("target_cardinality") or "single",
            "components_json": r.get("components_json") or "[]",
            "evidence_basis": r.get("evidence_basis") or r.get("discovery_mode") or "",
            "curation_status": r.get("curation_status") or "curated",
        })

    textbook = load_csv(os.path.join(HERE, "triples_v11_additions.csv"))
    textbook_rows = []
    for r in textbook:
        target_text = (r.get("target") or "").strip().lower()
        if target_text == "none" or "no established single target" in target_text or r.get("target_cardinality") == "none":
            anchor_type = "negative_no_single_target"
        elif r.get("target_cardinality") == "primary_plus_minor" and (r.get("components_json") or "[]") not in ("", "[]"):
            anchor_type = "label_component"
        else:
            anchor_type = "textbook_or_label"
        textbook_rows.append({
            **r,
            "anchor_id": r["triple_id"],
            "anchor_type": anchor_type,
            "evidence_basis": r.get("evidence_basis") or "",
            "curation_status": r.get("curation_status") or "curated",
        })

    insert_rows(con, approved_rows + textbook_rows)
    con.commit()

    # Export the anchor table.
    cols = [d[1] for d in con.execute("PRAGMA table_info(benchmark_anchors)").fetchall()]
    with open(os.path.join(HERE, "benchmark_anchors_v11.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(cols)
        for row in con.execute("SELECT * FROM benchmark_anchors ORDER BY anchor_type, anchor_id"):
            w.writerow(row)

    counts = {
        "papers": con.execute("SELECT COUNT(*) FROM papers").fetchone()[0],
        "triples": con.execute("SELECT COUNT(*) FROM triples").fetchone()[0],
        "candidates": con.execute("SELECT COUNT(*) FROM candidate_triples").fetchone()[0],
        "benchmark_anchors": con.execute("SELECT COUNT(*) FROM benchmark_anchors").fetchone()[0],
    }
    print(counts)
    print("integrity", con.execute("PRAGMA integrity_check").fetchone()[0])
    con.close()

    # Keep v11 CSV names aligned with the database version.
    for src, dst in [
        ("papers_v10.csv", "papers_v11.csv"),
        ("triples_v10.csv", "triples_v11.csv"),
        ("candidates_v10.csv", "candidates_v11.csv"),
        ("candidate_triples_v10.csv", "candidate_triples_v11.csv"),
        ("queries_v10.csv", "queries_v11.csv"),
        ("methods_v10.csv", "methods_v11.csv"),
    ]:
        shutil.copy2(os.path.join(HERE, src), os.path.join(HERE, dst))

    stats = json.load(open(os.path.join(HERE, "corpus_stats_v10.json"), encoding="utf-8"))
    stats["benchmark_anchors"] = counts["benchmark_anchors"]
    with open(os.path.join(HERE, "corpus_stats_v11.json"), "w", encoding="utf-8") as f:
        json.dump(stats, f, ensure_ascii=False, indent=2)
    print("built", OUT_DB)


if __name__ == "__main__":
    main()
