"""Build v16: extend the disease-target-intervention layer without breaking v15.

The v15 DB is copied, the existing intervention columns are reused, 20 curated
cell-therapy, vaccine, enzyme-replacement, device, microbiome, and transplant
interventions are inserted, and the paper table is extended by the 20 primary
papers. The v15 tables remain queryable; `drug` is preserved as a legacy column
and is NULL for all v16 rows.
"""

import csv
import gzip
import html
import json
import re
import shutil
import sqlite3
from pathlib import Path

from curated_v16 import ENTRIES

BASE = Path(__file__).resolve().parent
if not (BASE / "disease_target_drug_v15.db").exists():
    BASE = BASE.parent
V15 = BASE / "disease_target_drug_v15.db"
V16 = BASE / "disease_target_drug_v16.db"
PAPERS_JSONL = BASE / "raw" / "curated_v16_papers.jsonl"

if not V15.exists():
    for gz in [BASE / "data" / "disease_target_drug_v15.db.gz", BASE / "disease_target_drug_v15.db.gz"]:
        if gz.exists():
            with gzip.open(gz, "rb") as fi, V15.open("wb") as fo:
                shutil.copyfileobj(fi, fo)
            break
if not V15.exists():
    raise FileNotFoundError("disease_target_drug_v15.db (or data/disease_target_drug_v15.db.gz) is required")

TODAY = "2026-12-10"


def clean_text(value):
    value = html.unescape(value or "")
    value = re.sub(r"<[^>]+>", " ", value)
    value = re.sub(r"\s+", " ", value)
    return value.strip()


def json_text(value):
    return json.dumps(value, ensure_ascii=False)


def target_entity_type(target, target_type):
    t = (target or "").lower()
    tt = (target_type or "").lower()
    if "no established single target" in t or "contested" in t:
        return "none"
    if "mrna" in tt or "pre-mrna" in tt:
        return "rna"
    if "pathway" in tt:
        return "pathway"
    if "gene (dna)" in tt or "enhancer dna" in tt or tt == "dna":
        return "dna"
    if "anatomical region" in tt:
        return "anatomical_region"
    if "tissue" in tt:
        return "tissue"
    if "physiological process" in tt:
        return "physiological_process"
    if "behavioral construct" in tt:
        return "behavioral_construct"
    return "protein"


def target_cardinality(target):
    t = (target or "").lower()
    if "no established single target" in t or "contested" in t:
        return "0"
    if "multiple" in t:
        return "multi"
    if " / " in t or " and " in t or "+" in t:
        return "2"
    return "1"


def broad_modality(drug_modality):
    m = (drug_modality or "").lower()
    if "car t" in m:
        return "CAR_T"
    if "sirna" in m:
        return "siRNA"
    if "monoclonal antibody" in m or "antibody" in m:
        return "antibody"
    if "peptide" in m:
        return "peptide"
    if "herbal formula" in m:
        return "herbal_formula"
    if "herbal extract" in m or "herbal" in m:
        return "herbal_extract"
    if "fixed-dose" in m:
        return "fixed_dose_combination"
    if "natural product" in m or "microbial" in m:
        return "natural_product"
    if "small molecule" in m:
        return "small_molecule"
    return "other"


def broad_status(drug_status):
    s = (drug_status or "").lower()
    if s.startswith("approved"):
        return "approved"
    if "preclinical" in s:
        return "preclinical"
    if "textbook" in s or "label" in s or "guideline" in s:
        return "guideline"
    if "phase" in s or "investigational" in s:
        return "clinical"
    return "other"


def computational_role(mode):
    m = (mode or "").lower()
    if "clinical_translation" in m:
        return "none"
    roles = []
    if any(x in m for x in ["target discovery", "target identification", "target selection", "crispr screen", "genome-wide crispr", "mendelian", "drug-target mr", "causal validation", "phewas", "gwas"]):
        roles.append("target_identification")
    if any(x in m for x in ["generative", "generative-ai", "generative ai"]):
        if "chemistry" in m or "target discovery" in m:
            roles.append("candidate_design")
    if any(x in m for x in ["virtual screening", "docking", "repurposing", "machine", " ml", "ml ", "deep learning", "network", "cmap", "transcriptomic", "proteomic", "phenotypic screening", "llm"]):
        roles.append("candidate_prioritization")
    if "alphafold" in m or "molecular dynamics" in m or "mechanism elucidation" in m:
        roles.append("mechanism_simulation")
    if "clinical" in m and "translation" not in m:
        roles.append("outcome_prediction")
    # stable de-duplication
    seen = []
    for r in roles:
        if r not in seen:
            seen.append(r)
    return ";".join(seen) if seen else "none"


def validation_boundary(stage, grade):
    s = (stage or "").lower()
    if grade == "A+":
        return "randomized"
    if "approved" in s:
        return "regulatory_approval"
    if "phase" in s:
        return "prospective_clinical"
    if "preclinical" in s:
        return "in_vivo"
    if "in silico" in s or "repurposing hypothesis" in s:
        return "in_silico_only"
    if grade in ("B+", "B"):
        return "in_vivo"
    if grade == "B-":
        return "in_silico_only"
    return "retrospective_clinical"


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
        "the cochrane database of systematic reviews": "Cochrane Database of Systematic Reviews",
        "hpb : the official journal of the international hepato pancreato biliary association": "HPB",
        "journal of clinical sleep medicine : jcsm : official publication of the american academy of sleep medicine": "Journal of Clinical Sleep Medicine",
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
        "jama neurology",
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
        "query_tags_json": json_text(["v16_curated_intervention"]),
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
    if V16.exists():
        V16.unlink()
    shutil.copyfile(V15, V16)
    con = sqlite3.connect(V16)
    cur = con.cursor()
    cur.execute("PRAGMA foreign_keys=OFF")

    # Additive columns on the legacy tables.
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
    anchor_cols = {
        "intervention": "TEXT",
        "intervention_type": "TEXT",
        "intervention_modality": "TEXT",
        "intervention_tags": "TEXT",
        "intervention_status": "TEXT",
        "target_entity_type": "TEXT",
        "computational_role": "TEXT",
        "validation_boundary": "TEXT",
    }
    existing_triple = {row[1] for row in cur.execute("PRAGMA table_info(triples)")}
    existing_anchor = {row[1] for row in cur.execute("PRAGMA table_info(benchmark_anchors)")}
    for col, typ in triple_cols.items():
        if col not in existing_triple:
            cur.execute(f"ALTER TABLE triples ADD COLUMN {col} {typ}")
    for col, typ in anchor_cols.items():
        if col not in existing_anchor:
            cur.execute(f"ALTER TABLE benchmark_anchors ADD COLUMN {col} {typ}")

    # Backfill legacy triples.
    rows = cur.execute(
        "SELECT triple_id, target, target_type, drug, drug_status, drug_modality, discovery_mode, grade, clinical_stage FROM triples WHERE intervention IS NULL"
    ).fetchall()
    for triple_id, target, target_type, drug, drug_status, drug_modality, mode, grade, stage in rows:
        itype = "cell_gene_therapy" if "CAR T" in (drug_modality or "") else "pharmacologic"
        imod = broad_modality(drug_modality)
        istatus = broad_status(drug_status)
        tent = target_entity_type(target, target_type)
        tcard = target_cardinality(target)
        role = computational_role(mode)
        vbound = validation_boundary(stage, grade)
        tags = ["pharmacologic"] if itype == "pharmacologic" else ["cell_therapy", "gene_transfer"]
        cur.execute(
            """UPDATE triples SET intervention=?, intervention_type=?, intervention_modality=?,
               intervention_tags=?, intervention_status=?, target_entity_type=?, target_cardinality=?,
               computational_role=?, validation_boundary=?, components_json=NULL
               WHERE triple_id=?""",
            (drug, itype, imod, json_text(tags), istatus, tent, tcard, role, vbound, triple_id),
        )

    # Backfill anchors.
    anchors = cur.execute(
        "SELECT anchor_id, anchor_type, target, target_type, drug, drug_status, drug_modality, grade FROM benchmark_anchors WHERE intervention IS NULL"
    ).fetchall()
    for anchor_id, anchor_type, target, target_type, drug, drug_status, drug_modality, grade in anchors:
        m = (drug_modality or "").lower()
        if "herbal" in m:
            itype = "herbal"
        else:
            itype = "pharmacologic"
        imod = broad_modality(drug_modality)
        istatus = broad_status(drug_status)
        tent = target_entity_type(target, target_type)
        if anchor_type == "negative_no_single_target":
            vbound = "not_applicable"
            role = "none"
        elif anchor_type == "approved_drug_anchor":
            vbound = "regulatory_approval"
            role = "none"
        else:
            vbound = "regulatory_approval"
            role = "none"
        tags = [itype] if itype != "pharmacologic" else ["pharmacologic"]
        cur.execute(
            """UPDATE benchmark_anchors SET intervention=?, intervention_type=?, intervention_modality=?,
               intervention_tags=?, intervention_status=?, target_entity_type=?, computational_role=?,
               validation_boundary=? WHERE anchor_id=?""",
            (drug, itype, imod, json_text(tags), istatus, tent, role, vbound, anchor_id),
        )

    # Insert 20 new papers and triples.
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
                entry["public_data"], entry["clinical_stage"], entry["caveat"], "curated_v16",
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

    # Exports.
    def export_table(table, path):
        cur.execute(f"SELECT * FROM {table}")
        cols = [d[0] for d in cur.description]
        with path.open("w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(cols)
            w.writerows(cur.fetchall())

    OUT = BASE / "data" if (BASE / "data").is_dir() else BASE
    export_table("papers", OUT / "papers_v16.csv")
    export_table("triples", OUT / "triples_v16.csv")
    export_table("benchmark_anchors", OUT / "benchmark_anchors_v16.csv")

    for src, dst in [
        ("candidates_v15.csv", "candidates_v16.csv"),
        ("candidate_triples_v15.csv", "candidate_triples_v16.csv"),
        ("queries_v15.csv", "queries_v16.csv"),
        ("methods_v15.csv", "methods_v16.csv"),
    ]:
        src_path = BASE / src
        if not src_path.exists():
            src_path = BASE / "data" / src
        shutil.copyfile(src_path, OUT / dst)

    # Gzip the two large exports.
    for name in ["papers_v16.csv", "disease_target_drug_v16.db"]:
        src = OUT / name
        if not src.exists():
            src = BASE / name
        with src.open("rb") as fi, gzip.open(str(OUT / (name + ".gz")), "wb", compresslevel=9) as fo:
            shutil.copyfileobj(fi, fo)

    # Corpus additions: the 20 new papers in JSONL form.
    CORPUS = BASE / "corpus" if (BASE / "corpus").is_dir() else BASE
    with (CORPUS / "corpus_v16_additions.jsonl").open("w", encoding="utf-8") as f:
        for entry in ENTRIES:
            rec = records[entry["pmid"]]
            prow = paper_row(entry, rec)
            f.write(json.dumps(prow, ensure_ascii=False) + "\n")

    # Stats.
    def counts(sql):
        return {str(k): int(v) for k, v in cur.execute(sql).fetchall()}

    stats = {
        "version": "v16",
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
        "non_drug_triples": 20,
        "papers_base_v15": 50496,
        "grade_counts": counts("SELECT grade, COUNT(*) FROM triples GROUP BY grade"),
        "intervention_type_counts": counts("SELECT intervention_type, COUNT(*) FROM triples GROUP BY intervention_type"),
        "target_entity_type_counts": counts("SELECT target_entity_type, COUNT(*) FROM triples GROUP BY target_entity_type"),
        "computational_role_counts": counts("SELECT computational_role, COUNT(*) FROM triples GROUP BY computational_role"),
        "validation_boundary_counts": counts("SELECT validation_boundary, COUNT(*) FROM triples GROUP BY validation_boundary"),
        "anchor_type_counts": counts("SELECT anchor_type, COUNT(*) FROM benchmark_anchors GROUP BY anchor_type"),
    }
    (OUT / "corpus_stats_v16.json").write_text(json.dumps(stats, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # Integrity and summary.
    print("integrity:", cur.execute("PRAGMA integrity_check").fetchone()[0])
    for k in ["papers", "triples", "benchmark_anchors", "candidates", "queries", "methods", "paper_triples"]:
        print(k, stats[k])
    print("grades", stats["grade_counts"])
    print("intervention_types", stats["intervention_type_counts"])
    print("computational_roles", stats["computational_role_counts"])
    con.close()


if __name__ == "__main__":
    main()
