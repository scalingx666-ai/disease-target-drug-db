# -*- coding: utf-8 -*-
"""Build v12: v11 corpus + 14 more textbook/label anchors.

`triples` remains 51 paper-backed rows. This script only appends to
`benchmark_anchors`; it does not change papers, triples or candidates.
"""
import csv
import json
import os
import shutil
import sqlite3

HERE = os.path.dirname(os.path.abspath(__file__))
SRC_DB = os.path.join(HERE, "disease_target_drug_v11.db")
OUT_DB = os.path.join(HERE, "disease_target_drug_v12.db")

COLS = [
    "anchor_id", "anchor_type", "disease", "disease_category", "target",
    "target_type", "drug", "drug_status", "drug_modality", "source_type",
    "target_cardinality", "components_json", "link_coverage", "evidence_basis",
    "primary_paper_id", "method_summary", "public_data", "clinical_stage",
    "caveat", "grade", "dt_level", "td_level", "benchmark_ready",
    "ready_reason", "curation_status",
]


def load_csv(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def anchor_type(r):
    target = (r.get("target") or "").lower()
    if r.get("target_cardinality") == "none" or "no established single target" in target:
        return "negative_no_single_target"
    if r.get("link_coverage") == "component_level" and (r.get("components_json") or "[]") not in ("", "[]"):
        return "label_component"
    return "textbook_or_label"


def main():
    if os.path.exists(OUT_DB):
        os.remove(OUT_DB)
    shutil.copy2(SRC_DB, OUT_DB)
    con = sqlite3.connect(OUT_DB)

    rows = load_csv(os.path.join(HERE, "triples_v12_additions.csv"))
    prepared = []
    for r in rows:
        prepared.append({
            **r,
            "anchor_id": r["triple_id"],
            "anchor_type": anchor_type(r),
            "evidence_basis": r.get("evidence_basis") or "",
            "curation_status": r.get("curation_status") or "curated",
        })
    placeholders = ",".join("?" for _ in COLS)
    con.executemany(
        f"INSERT OR REPLACE INTO benchmark_anchors ({','.join(COLS)}) VALUES ({placeholders})",
        [[r.get(c) or None for c in COLS] for r in prepared],
    )
    con.commit()

    out_csv = os.path.join(HERE, "benchmark_anchors_v12.csv")
    cols = [d[1] for d in con.execute("PRAGMA table_info(benchmark_anchors)").fetchall()]
    with open(out_csv, "w", newline="", encoding="utf-8") as f:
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

    for src, dst in [
        ("papers_v11.csv", "papers_v12.csv"),
        ("triples_v11.csv", "triples_v12.csv"),
        ("candidates_v11.csv", "candidates_v12.csv"),
        ("candidate_triples_v11.csv", "candidate_triples_v12.csv"),
        ("queries_v11.csv", "queries_v12.csv"),
        ("methods_v11.csv", "methods_v12.csv"),
    ]:
        shutil.copy2(os.path.join(HERE, src), os.path.join(HERE, dst))

    stats = json.load(open(os.path.join(HERE, "corpus_stats_v11.json"), encoding="utf-8"))
    stats["benchmark_anchors"] = counts["benchmark_anchors"]
    with open(os.path.join(HERE, "corpus_stats_v12.json"), "w", encoding="utf-8") as f:
        json.dump(stats, f, ensure_ascii=False, indent=2)
    print("built", OUT_DB)


if __name__ == "__main__":
    main()
