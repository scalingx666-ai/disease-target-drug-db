"""Build v19: extend the disease-target-intervention layer without breaking v18.

The v18 DB is copied, the existing intervention columns are reused, 20 curated
phase-3 therapeutic interventions are inserted, and the paper table is extended
by the 20 primary papers. The v18 tables remain queryable; `drug` is preserved
as a legacy column and is NULL for all v19 rows.
"""

import csv
import gzip
import html
import json
import re
import shutil
import sqlite3
from pathlib import Path

from curated_v19 import ENTRIES

BASE = Path(__file__).resolve().parent
if not (BASE / "disease_target_drug_v18.db").exists():
    BASE = BASE.parent
V18 = BASE / "disease_target_drug_v18.db"
V19 = BASE / "disease_target_drug_v19.db"
PAPERS_JSONL = BASE / "raw" / "curated_v19_papers.jsonl"

if not V18.exists():
    for gz in [BASE / "data" / "disease_target_drug_v18.db.gz", BASE / "disease_target_drug_v18.db.gz"]:
        if gz.exists():
            with gzip.open(gz, "rb") as fi, V18.open("wb") as fo:
                shutil.copyfileobj(fi, fo)
            break
if not V18.exists():
    raise FileNotFoundError("disease_target_drug_v18.db (or data/disease_target_drug_v18.db.gz) is required")

TODAY = "2026-12-10"


def clean_text(value):
    value = html.unescape(value or "")
    # Strip real HTML tags but preserve p<0.0001-style text.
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


def normalize_doi(value):
    return (value or "").strip()


def normalize_journal(value):
    j = clean_text(value)
    mapping = {
        "the new england journal of medicine": "The New England Journal of Medicine",
        "the lancet. oncology": "The Lancet Oncology",
        "lancet (london, england)": "The Lancet",
        "european heart journal": "European Heart Journal",
        "annals of neurology": "Annals of Neurology",
        "nature medicine": "Nature Medicine",
        "journal of clinical oncology : official journal of the american society of clinical oncology": "Journal of Clinical Oncology",
        "jama neurology": "JAMA Neurology",
        "jama oncology": "JAMA Oncology",
        "the cochrane database of systematic reviews": "Cochrane Database of Systematic Reviews",
        "the journal of pediatrics": "The Journal of Pediatrics",
        "the journal of clinical endocrinology and metabolism": "The Journal of Clinical Endocrinology & Metabolism",
        "the lancet. neurology": "The Lancet Neurology",
        "lancet neurology": "The Lancet Neurology",
        "blood": "Blood",
        "clinical infectious diseases : an official publication of the infectious diseases society of america": "Clinical Infectious Diseases",
        "clinical infectious diseases": "Clinical Infectious Diseases",
        "the american journal of psychiatry": "The American Journal of Psychiatry",
        "american journal of psychiatry": "The American Journal of Psychiatry",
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
    role = entry.get("computational_role", "none")
    if role in ("treatment_matching", "outcome_prediction"):
        families = ["ML", "Clinical/Translational"]
        keywords = ["machine learning", "prediction", "clinical"]
    elif role in ("mechanism_simulation",):
        families = ["Modeling", "Clinical/Translational"]
        keywords = ["simulation", "modeling", "clinical"]
    else:
        families = ["Clinical/Translational"]
        keywords = ["clinical trial", "randomized"] if "phase" in entry.get("clinical_stage", "").lower() else ["clinical evidence"]
    first_sentence = re.split(r"(?<=[.!?])\s+", abstract)[0] if abstract else entry.get("method_summary", "")
    return {
        "paper_id": f"pmid:{pmid}",
        "source": "europepmc",
        "source_id": f"MED:{pmid}",
        "pmid": pmid,
        "pmcid": rec.get("pmcid") or "",
        "doi": normalize_doi(rec.get("doi")),
        "arxiv_id": "",
        "title": title,
        "abstract": abstract,
        "authors_json": json_text(authors),
        "journal": journal,
        "year": year,
        "publication_type": "journal",
        "tier": tier,
        "url": f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/",
        "query_tags_json": json_text(["v19_curated_intervention"]),
        "method_families_json": json_text(families),
        "method_keywords_json": json_text(keywords),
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
    if V19.exists():
        V19.unlink()
    shutil.copyfile(V18, V19)
    con = sqlite3.connect(V19)
    cur = con.cursor()
    cur.execute("PRAGMA foreign_keys=OFF")

    triple_cols = {
        "intervention": "TEXT",
        "intervention_type": "TEXT",
        "intervention_modality": "TEXT",
        "intervention_tags": "TEXT",
        "intervention_status": "TEXT",
        "target_entity_type": "TEXT",
        "target_cardinality": "TEXT",
        "computational_role": "TEXT",
        "validation_boundary": "TEXT",
        "components_json": "TEXT",
    }
    existing_triple = {row[1] for row in cur.execute("PRAGMA table_info(triples)")}
    for col, typ in triple_cols.items():
        if col not in existing_triple:
            cur.execute(f"ALTER TABLE triples ADD COLUMN {col} {typ}")

    records = load_epmc()
    paper_fields = [
        "paper_id", "source", "source_id", "pmid", "pmcid", "doi", "arxiv_id", "title",
        "abstract", "authors_json", "journal", "year", "publication_type", "tier", "url",
        "query_tags_json", "method_families_json", "method_keywords_json", "disease_mentions_json",
        "target_mentions_json", "drug_mentions_json", "candidate_score", "candidate_confidence",
        "candidate_sentence", "curated", "retrieved_at",
    ]
    for entry in ENTRIES:
        rec = records.get(entry["pmid"])
        if not rec:
            raise RuntimeError(f"Missing Europe PMC record for PMID {entry['pmid']}")
        prow = paper_row(entry, rec)
        cur.execute(
            f"INSERT OR REPLACE INTO papers ({','.join(paper_fields)}) VALUES ({','.join(['?']*len(paper_fields))})",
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
                entry["public_data"], entry["clinical_stage"], entry["caveat"], "curated_v19",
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

    OUT = BASE / "data" if (BASE / "data").is_dir() else BASE
    export_table("papers", OUT / "papers_v19.csv")
    export_table("triples", OUT / "triples_v19.csv")
    export_table("benchmark_anchors", OUT / "benchmark_anchors_v19.csv")

    for src, dst in [
        ("candidates_v18.csv", "candidates_v19.csv"),
        ("candidate_triples_v18.csv", "candidate_triples_v19.csv"),
        ("queries_v18.csv", "queries_v19.csv"),
        ("methods_v18.csv", "methods_v19.csv"),
    ]:
        src_path = BASE / src
        if not src_path.exists():
            src_path = BASE / "data" / src
        shutil.copyfile(src_path, OUT / dst)

    for name in ["papers_v19.csv", "disease_target_drug_v19.db"]:
        src = OUT / name
        if not src.exists():
            src = BASE / name
        with src.open("rb") as fi, gzip.open(str(OUT / (name + ".gz")), "wb", compresslevel=9) as fo:
            shutil.copyfileobj(fi, fo)

    CORPUS = BASE / "corpus" if (BASE / "corpus").is_dir() else BASE
    with (CORPUS / "corpus_v19_additions.jsonl").open("w", encoding="utf-8") as f:
        for entry in ENTRIES:
            rec = records[entry["pmid"]]
            prow = paper_row(entry, rec)
            f.write(json.dumps(prow, ensure_ascii=False) + "\n")

    def counts(sql):
        return {str(k): int(v) for k, v in cur.execute(sql).fetchall()}

    stats = {
        "version": "v19",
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
        "papers_base_v18": 50556,
        "grade_counts": counts("SELECT grade, COUNT(*) FROM triples GROUP BY grade"),
        "intervention_type_counts": counts("SELECT intervention_type, COUNT(*) FROM triples GROUP BY intervention_type"),
        "intervention_modality_counts": counts("SELECT intervention_modality, COUNT(*) FROM triples GROUP BY intervention_modality"),
        "target_entity_type_counts": counts("SELECT target_entity_type, COUNT(*) FROM triples GROUP BY target_entity_type"),
        "computational_role_counts": counts("SELECT computational_role, COUNT(*) FROM triples GROUP BY computational_role"),
        "validation_boundary_counts": counts("SELECT validation_boundary, COUNT(*) FROM triples GROUP BY validation_boundary"),
        "anchor_type_counts": counts("SELECT anchor_type, COUNT(*) FROM benchmark_anchors GROUP BY anchor_type"),
        "new_grade_counts": counts("SELECT grade, COUNT(*) FROM triples WHERE curation_status='curated_v19' GROUP BY grade"),
        "new_modality_counts": counts("SELECT intervention_modality, COUNT(*) FROM triples WHERE curation_status='curated_v19' GROUP BY intervention_modality"),
    }
    (OUT / "corpus_stats_v19.json").write_text(json.dumps(stats, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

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
