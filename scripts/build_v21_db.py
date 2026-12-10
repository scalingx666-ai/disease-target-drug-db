"""Build v21: add 20 curated interventions on top of v20.

The v20 SQLite file is copied, 20 new papers and 20 new intervention triples are
inserted, and every v20 table is left intact. `drug` remains a legacy NULL
column; `intervention` is the canonical intervention column.
"""

import csv
import gzip
import html
import json
import re
import shutil
import sqlite3
from pathlib import Path

from curated_v21 import ENTRIES

BASE = Path(__file__).resolve().parent
ROOT = BASE.parent
BASE_VERSION = Path("/home/user/Doubao/chats/38458436307955970/disease-target-drug-db-v20")
V20 = BASE_VERSION / "disease_target_drug_v20.db"
V21 = ROOT / "disease_target_drug_v21.db"
PAPERS_JSONL = BASE / "raw" / "curated_v21_papers.jsonl"

if not V20.exists():
    raise FileNotFoundError(f"v20 base database not found: {V20}")
if not PAPERS_JSONL.exists():
    raise FileNotFoundError(f"v21 paper metadata not found: {PAPERS_JSONL}")

TODAY = "2026-12-10"


def clean_text(value):
    value = html.unescape(value or "")
    value = re.sub(
        r"</?(?:h[1-6]|p|b|i|sup|sub|br|em|strong|span|div|ul|ol|li|table|tr|td|th|a)(?:\s[^>]*)?>",
        " ",
        value,
        flags=re.I,
    )
    value = re.sub(r"\s+", " ", value)
    return value.strip()


def json_text(value):
    return json.dumps(value, ensure_ascii=False)


def normalize_journal(value):
    j = clean_text(value)
    mapping = {
        "the new england journal of medicine": "The New England Journal of Medicine",
        "lancet (london, england)": "The Lancet",
        "the lancet. haematology": "The Lancet Haematology",
        "journal of bone and mineral research : the official journal of the american society for bone and mineral research": "Journal of Bone and Mineral Research",
    }
    return mapping.get(j.lower(), j)


def load_epmc():
    records = {}
    with PAPERS_JSONL.open(encoding="utf-8") as f:
        for line in f:
            if not line.strip():
                continue
            rec = json.loads(line)
            records[str(rec.get("pmid"))] = rec
    return records


def paper_row(entry, rec):
    pmid = entry["pmid"]
    authors = []
    for a in rec.get("authorList", {}).get("author", []):
        name = a.get("fullName") or a.get("collectiveName")
        if name:
            authors.append(name)
    abstract = clean_text(rec.get("abstractText"))
    title = clean_text(rec.get("title"))
    journal = normalize_journal(rec.get("_journal_title") or rec.get("journalTitle"))
    year = int(rec["pubYear"]) if str(rec.get("pubYear", "")).isdigit() else None
    tier = "T1" if any(x in journal.lower() for x in [
        "new england journal of medicine",
        "lancet",
        "nature medicine",
        "journal of clinical oncology",
        "jama",
        "american journal of psychiatry",
    ]) else "T2"
    first_sentence = re.split(r"(?<=[.!?])\s+", abstract)[0] if abstract else entry.get("method_summary", "")
    return {
        "paper_id": f"pmid:{pmid}",
        "source": "europepmc",
        "source_id": f"MED:{pmid}",
        "pmid": pmid,
        "pmcid": rec.get("pmcid") or "",
        "doi": (rec.get("doi") or "").strip(),
        "arxiv_id": "",
        "title": title,
        "abstract": abstract,
        "authors_json": json_text(authors),
        "journal": journal,
        "year": year,
        "publication_type": "journal",
        "tier": tier,
        "url": f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/",
        "query_tags_json": json_text(["v21_curated_intervention"]),
        "method_families_json": json_text(["Clinical/Translational"]),
        "method_keywords_json": json_text(["clinical trial", "randomized"]),
        "disease_mentions_json": json_text([entry["disease"]]),
        "target_mentions_json": json_text([entry["target"]]),
        "drug_mentions_json": json_text([entry["intervention"]]),
        "candidate_score": 10,
        "candidate_confidence": "high",
        "candidate_sentence": first_sentence[:500],
        "curated": 1,
        "retrieved_at": TODAY,
    }


def main():
    if V21.exists():
        V21.unlink()
    shutil.copyfile(V20, V21)
    con = sqlite3.connect(V21)
    cur = con.cursor()
    cur.execute("PRAGMA foreign_keys=OFF")

    records = load_epmc()
    missing = [e["pmid"] for e in ENTRIES if e["pmid"] not in records]
    if missing:
        raise RuntimeError(f"Missing Europe PMC records: {missing}")

    paper_fields = [
        "paper_id", "source", "source_id", "pmid", "pmcid", "doi", "arxiv_id", "title",
        "abstract", "authors_json", "journal", "year", "publication_type", "tier", "url",
        "query_tags_json", "method_families_json", "method_keywords_json", "disease_mentions_json",
        "target_mentions_json", "drug_mentions_json", "candidate_score", "candidate_confidence",
        "candidate_sentence", "curated", "retrieved_at",
    ]

    for entry in ENTRIES:
        rec = records[entry["pmid"]]
        prow = paper_row(entry, rec)
        cur.execute(
            f"INSERT OR REPLACE INTO papers ({','.join(paper_fields)}) VALUES ({','.join(['?'] * len(paper_fields))})",
            [prow[k] for k in paper_fields],
        )
        pid = prow["paper_id"]
        cur.execute(
            """INSERT INTO triples (
                triple_id, disease, disease_category, target, target_type, drug, drug_status, drug_modality,
                link_coverage, discovery_mode, grade, primary_paper_id, supporting_paper_ids_json,
                method_summary, computational_methods, validation_summary, public_data, clinical_stage, caveat,
                curation_status, intervention, intervention_type, intervention_modality, intervention_tags,
                intervention_status, target_entity_type, target_cardinality, computational_role,
                validation_boundary, components_json
            ) VALUES (?,?,?,?,?,NULL,NULL,NULL,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
            (
                entry["triple_id"], entry["disease"], entry["disease_category"], entry["target"],
                entry["target_type"], entry["link_coverage"], entry["discovery_mode"], entry["grade"],
                pid, json_text([]), entry["method_summary"], json_text([]), entry["method_summary"],
                entry["public_data"], entry["clinical_stage"], entry["caveat"], "curated_v21",
                entry["intervention"], entry["intervention_type"], entry["intervention_modality"],
                json_text(entry["intervention_tags"]), entry["intervention_status"],
                entry["target_entity_type"], entry["target_cardinality"], entry["computational_role"],
                entry["validation_boundary"], json_text(entry["components_json"]),
            ),
        )
        cur.execute(
            "INSERT OR REPLACE INTO paper_triples (paper_id, triple_id, role) VALUES (?,?,?)",
            (pid, entry["triple_id"], "primary"),
        )

    con.commit()

    def export_table(table, path):
        cur.execute(f"SELECT * FROM {table}")
        cols = [d[0] for d in cur.description]
        with path.open("w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(cols)
            w.writerows(cur.fetchall())

    OUT = ROOT / "data"
    OUT.mkdir(exist_ok=True)
    export_table("papers", OUT / "papers_v21.csv")
    export_table("triples", OUT / "triples_v21.csv")
    export_table("benchmark_anchors", OUT / "benchmark_anchors_v21.csv")

    side_tables = [
        ("candidates_v20.csv", "candidates_v21.csv"),
        ("candidate_triples_v20.csv", "candidate_triples_v21.csv"),
        ("queries_v20.csv", "queries_v21.csv"),
        ("methods_v20.csv", "methods_v21.csv"),
    ]
    for src, dst in side_tables:
        source = BASE_VERSION / "data" / src
        if not source.exists():
            raise FileNotFoundError(f"missing v20 side table: {source}")
        shutil.copyfile(source, OUT / dst)

    for path in [OUT / "papers_v21.csv", V21]:
        with path.open("rb") as fi, gzip.open(str(OUT / (path.name + ".gz")), "wb", compresslevel=9) as fo:
            shutil.copyfileobj(fi, fo)

    with (ROOT / "corpus" / "corpus_v21_additions.jsonl").open("w", encoding="utf-8") as f:
        for entry in ENTRIES:
            rec = records[entry["pmid"]]
            f.write(json.dumps(paper_row(entry, rec), ensure_ascii=False) + "\n")

    def counts(sql):
        return {str(k): int(v) for k, v in cur.execute(sql).fetchall()}

    stats = {
        "version": "v21",
        "snapshot_date": TODAY,
        "papers": cur.execute("SELECT COUNT(*) FROM papers").fetchone()[0],
        "triples": cur.execute("SELECT COUNT(*) FROM triples").fetchone()[0],
        "benchmark_anchors": cur.execute("SELECT COUNT(*) FROM benchmark_anchors").fetchone()[0],
        "candidates": cur.execute("SELECT COUNT(*) FROM candidate_triples").fetchone()[0],
        "queries": cur.execute("SELECT COUNT(*) FROM queries").fetchone()[0],
        "methods": cur.execute("SELECT COUNT(*) FROM methods").fetchone()[0],
        "paper_triples": cur.execute("SELECT COUNT(*) FROM paper_triples").fetchone()[0],
        "new_papers": 20,
        "new_triples": 20,
        "intervention_only_triples": 20,
        "papers_base_v20": 50596,
        "grade_counts": counts("SELECT grade, COUNT(*) FROM triples GROUP BY grade"),
        "intervention_type_counts": counts("SELECT intervention_type, COUNT(*) FROM triples GROUP BY intervention_type"),
        "intervention_modality_counts": counts("SELECT intervention_modality, COUNT(*) FROM triples GROUP BY intervention_modality"),
        "target_entity_type_counts": counts("SELECT target_entity_type, COUNT(*) FROM triples GROUP BY target_entity_type"),
        "computational_role_counts": counts("SELECT computational_role, COUNT(*) FROM triples GROUP BY computational_role"),
        "validation_boundary_counts": counts("SELECT validation_boundary, COUNT(*) FROM triples GROUP BY validation_boundary"),
        "anchor_type_counts": counts("SELECT anchor_type, COUNT(*) FROM benchmark_anchors GROUP BY anchor_type"),
        "new_grade_counts": counts("SELECT grade, COUNT(*) FROM triples WHERE curation_status='curated_v21' GROUP BY grade"),
        "new_modality_counts": counts("SELECT intervention_modality, COUNT(*) FROM triples WHERE curation_status='curated_v21' GROUP BY intervention_modality"),
    }
    (OUT / "corpus_stats_v21.json").write_text(json.dumps(stats, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print("integrity:", cur.execute("PRAGMA integrity_check").fetchone()[0])
    print("foreign_key_check:", cur.execute("PRAGMA foreign_key_check").fetchall())
    for k in ["papers", "triples", "benchmark_anchors", "candidates", "queries", "methods", "paper_triples"]:
        print(k, stats[k])
    print("grades", stats["grade_counts"])
    print("new grades", stats["new_grade_counts"])
    print("new modalities", stats["new_modality_counts"])
    print("target entity types", stats["target_entity_type_counts"])
    con.close()


if __name__ == "__main__":
    main()
