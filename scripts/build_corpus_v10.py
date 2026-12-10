# -*- coding: utf-8 -*-
"""Classify the v9 corpus and nominate candidate disease-target-drug triples.

This is a triage layer, not a verification layer. The output `candidates.jsonl`
contains auto-nominated triples with the sentence and matched terms so a human
(or a later LLM pass) can review them.
"""

import json
import os
import re
from collections import Counter, defaultdict

from lexicons_v10 import DISEASES, DRUGS, TARGETS

BASE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(BASE, "raw")
OUT = BASE

METHOD_PATTERNS = {
    "AI/DL": [
        "machine learning", "deep learning", "artificial intelligence", "neural network",
        "graph neural", "transformer", "large language model", "llm", "random forest",
        "lasso", "support vector", "xgboost", "generative", "diffusion model",
        "reinforcement learning", "foundation model", "self-supervised",
    ],
    "Network/Systems": [
        "network medicine", "network proximity", "protein-protein interaction", "ppi",
        "knowledge graph", "boolean network", "co-expression", "multi-omics",
        "systems biology", "pathway enrichment", "gene network",
    ],
    "Genetics/MR": [
        "mendelian randomization", "mendelian randomisation", "pqtl", "eqtl", "gwas",
        "colocalization", "colocalisation", "twas", "smr", "genome-wide association",
        "polygenic", "drug-target mr",
    ],
    "Structure/Virtual": [
        "docking", "molecular dynamics", "virtual screening", "alphafold",
        "homology modeling", "free energy", "structure-based", "ligand-based",
        "molecular simulation",
    ],
    "Functional Genomics": [
        "crispr screen", "crispr-cas9", "rnai", "single-cell", "scrna-seq", "scrna",
        "transcriptomics", "proteomics", "spatial transcriptomics", "perturb-seq",
    ],
    "Clinical/Translational": [
        "phase 1", "phase i", "phase 2", "phase ii", "phase 3", "phase iii",
        "clinical trial", "first-in-human", "patient-derived", "organoid", "xenograft",
        "in vivo", "randomized", "randomised",
    ],
}

METHOD_KEYWORDS = sorted({k for v in METHOD_PATTERNS.values() for k in v}, key=len, reverse=True)


def compile_pattern(term):
    term = term.strip()
    if not term:
        return None
    # Short all-caps tokens (gene symbols) are case-sensitive; full names are not.
    if term.isupper() or any(ch.isdigit() for ch in term):
        return re.compile(r"(?<![A-Za-z0-9])" + re.escape(term) + r"(?![A-Za-z0-9])")
    return re.compile(r"(?<![A-Za-z0-9])" + re.escape(term) + r"(?![A-Za-z0-9])", re.I)


DISEASE_PATTERNS = []
for canon, syns in DISEASES.items():
    for s in syns:
        p = compile_pattern(s)
        if p:
            DISEASE_PATTERNS.append((canon, s, p))

TARGET_PATTERNS = []
for canon, syns in TARGETS.items():
    for s in syns:
        p = compile_pattern(s)
        if p:
            TARGET_PATTERNS.append((canon, s, p))

DRUG_PATTERNS = []
for canon, syns in DRUGS.items():
    for s in syns:
        p = compile_pattern(s)
        if p:
            DRUG_PATTERNS.append((canon, s, p))

# Compound codes such as BAY-1816032, ISM042-2-048, C-298, CVL218.
COMPOUND_CODE = re.compile(r"\b(?:[A-Z]{1,5}[- ]?\d{2,5}(?:[- ]?\d{1,4})?|[A-Z]{2,5}\d{2,5})\b")

# Prefixes that are commonly used for real preclinical/clinical compounds.
COMPOUND_PREFIXES = {
    "ISM", "BAY", "CVL", "C", "PF", "AZD", "GSK", "BMS", "LY", "MK", "JNJ",
    "AG", "ABT", "AMG", "ONO", "SHR", "TAS", "VX", "GW", "SB", "PD", "RU",
    "NVP", "OSI", "ZD", "KU", "WZ", "EVP", "CG", "HMPL", "QL", "IMM",
    "APG", "AST", "BI", "BGB", "SNDX", "TPX", "XPO", "KPT", "AC", "CH",
    "CP", "DSP", "EP", "FK", "GLPG", "INCB", "LCL", "MCC", "MLN", "NX",
    "PBI", "PLX", "PRN", "RAD", "RG", "RO", "SCH", "SGX", "SNX", "TAK",
    "TMC", "UCN", "VRT", "XL", "YM", "ZK",
}
DATASET_PREFIX = re.compile(r"^(GSE|GSM|PXD|PRJ|SAMN|SRR|ERR|E-MTAB|E-GEOD)\d+", re.I)


def valid_compound(code):
    c = code.strip()
    if not c or len(c) < 3:
        return False
    if DATASET_PREFIX.match(c):
        return False
    if c.upper() in TARGETS or c.lower() in {x.lower() for x in DISEASES}:
        return False
    if c.lower() in {"covid-19", "tdp-43", "il-10", "il-6", "tnf-alpha"}:
        return False
    # No-hyphen codes must come from a known compound prefix and have >=3 digits.
    if "-" not in c and " " not in c:
        m = re.match(r"^([A-Za-z]{2,5})(\d{3,5})$", c)
        if not m:
            return False
        if m.group(1).upper() not in COMPOUND_PREFIXES:
            return False
    return True

# Common drug suffixes.
DRUG_SUFFIX = re.compile(
    r"\b[A-Za-z][A-Za-z0-9-]{2,}(?:mab|nib|ib|stat|tide|zumab|tinib|ciclib|parib|degib|fenib|rafenib|siran|rsen|gene|cel)\b",
    re.I,
)


def match_terms(text, patterns, limit=8):
    found = []
    for canon, syn, pat in patterns:
        if pat.search(text):
            if canon not in [x[0] for x in found]:
                found.append((canon, syn))
                if len(found) >= limit:
                    break
    return found


def match_drugs(text, limit=8):
    found = match_terms(text, DRUG_PATTERNS, limit=limit)
    if len(found) < limit:
        for m in COMPOUND_CODE.findall(text):
            if not valid_compound(m):
                continue
            if m not in [x[0] for x in found]:
                found.append((m, m))
                if len(found) >= limit:
                    break
    return found


def method_tags(text):
    low = text.lower()
    tags = []
    for family, kws in METHOD_PATTERNS.items():
        if any(k in low for k in kws):
            tags.append(family)
    # collect specific keywords too
    specific = [k for k in METHOD_KEYWORDS if k in low]
    return tags, specific[:12]


def split_sentences(text):
    # Lightweight sentence split; abstracts are short enough.
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z0-9(])", text)
    return [p.strip() for p in parts if len(p.strip()) > 20]


def classify_record(r):
    text = (r.get("title") or "") + ". " + (r.get("abstract") or "")
    diseases = match_terms(text, DISEASE_PATTERNS, limit=5)
    targets = match_terms(text, TARGET_PATTERNS, limit=8)
    drugs = match_drugs(text, limit=8)
    families, specific = method_tags(text)
    r["disease_mentions"] = [d[0] for d in diseases]
    r["target_mentions"] = [t[0] for t in targets]
    r["drug_mentions"] = [d[0] for d in drugs]
    r["method_families"] = families
    r["method_keywords"] = specific
    r["candidate_score"] = 0
    r["candidate_confidence"] = ""
    r["candidate_sentence"] = ""
    r["candidate_terms"] = {}
    return r


def nominate(r):
    if r.get("publication_type") == "review":
        return None
    if not r["disease_mentions"] or not r["target_mentions"] or not r["drug_mentions"]:
        return None
    if not r["method_families"]:
        return None

    text = (r.get("title") or "") + ". " + (r.get("abstract") or "")
    sentences = split_sentences(text)
    best = None
    for sent in sentences:
        d = match_terms(sent, DISEASE_PATTERNS, limit=3)
        t = match_terms(sent, TARGET_PATTERNS, limit=4)
        dr = match_drugs(sent, limit=4)
        if d and t and dr:
            score = 6
            if r["tier"] == "T1":
                score += 2
            if r.get("publication_type") == "journal":
                score += 1
            if len(r["method_families"]) >= 2:
                score += 1
            cand = {
                "disease": d[0][0], "target": t[0][0], "drug": dr[0][0],
                "sentence": sent, "score": score,
                "terms": {"disease": d[0][1], "target": t[0][1], "drug": dr[0][1]},
            }
            if not best or cand["score"] > best["score"]:
                best = cand

    if not best:
        # Fall back to document-level co-occurrence; lower confidence.
        score = 3
        if r["tier"] == "T1":
            score += 2
        if r.get("publication_type") == "journal":
            score += 1
        if len(r["method_families"]) >= 2:
            score += 1
        best = {
            "disease": r["disease_mentions"][0],
            "target": r["target_mentions"][0],
            "drug": r["drug_mentions"][0],
            "sentence": "",
            "score": score,
            "terms": {
                "disease": r["disease_mentions"][0],
                "target": r["target_mentions"][0],
                "drug": r["drug_mentions"][0],
            },
        }

    # Reject obvious target/drug or disease/drug identity and non-computational matches.
    if best["target"].lower() == best["drug"].lower():
        return None
    if best["drug"] in TARGETS or best["target"] in DISEASES:
        return None
    if not (set(r["method_families"]) & {"AI/DL", "Network/Systems", "Genetics/MR", "Structure/Virtual", "Functional Genomics"}):
        return None

    r["candidate_score"] = best["score"]
    r["candidate_confidence"] = "high" if best["score"] >= 8 else ("medium" if best["score"] >= 5 else "low")
    r["candidate_sentence"] = best["sentence"]
    r["candidate_terms"] = best["terms"]
    return {
        "paper_id": f"{r['source']}:{r['source_id']}",
        "source": r["source"],
        "source_id": r["source_id"],
        "pmid": r.get("pmid", ""),
        "doi": r.get("doi", ""),
        "title": r.get("title", ""),
        "journal": r.get("journal", ""),
        "year": r.get("year"),
        "tier": r.get("tier", ""),
        "publication_type": r.get("publication_type", ""),
        "disease": best["disease"],
        "target": best["target"],
        "drug": best["drug"],
        "score": best["score"],
        "confidence": r["candidate_confidence"],
        "sentence": best["sentence"],
        "matched_terms": best["terms"],
        "method_families": r["method_families"],
        "method_keywords": r["method_keywords"],
        "url": r.get("url", ""),
    }


def dedupe_records(records):
    seen = set()
    out = []
    for r in records:
        key = (r.get("doi") or "").lower() or (r.get("pmid") or "") or (r.get("arxiv_id") or "") or (r.get("source_id") or "")
        if key in seen:
            continue
        seen.add(key)
        out.append(r)
    return out


def main():
    records = []
    for fn in [
        "../v4/raw/epmc_large.jsonl", "../v4/raw/arxiv_large.jsonl",
        "../v4/raw/epmc_more.jsonl", "../v4/raw/arxiv_more.jsonl",
        "../v5/raw/epmc_v5.jsonl", "../v5/raw/arxiv_v5.jsonl",
        "../v6/raw/epmc_v6.jsonl", "../v6/raw/arxiv_v6.jsonl",
        "../v7/raw/epmc_v7.jsonl", "../v7/raw/arxiv_v7.jsonl",
        "raw/epmc_v8.jsonl", "raw/arxiv_v8.jsonl",
    ]:
        path = os.path.join(BASE, fn)
        if os.path.exists(path):
            with open(path, encoding="utf-8") as f:
                records.extend(json.loads(line) for line in f if line.strip())
    records = dedupe_records(records)
    print("loaded", len(records))

    candidates = []
    for r in records:
        r = classify_record(r)
        cand = nominate(r)
        if cand:
            candidates.append(cand)

    print("candidates", len(candidates))
    print("by confidence", Counter(c["confidence"] for c in candidates))
    print("by method", Counter(c["method_families"][0] for c in candidates if c["method_families"]))

    with open(os.path.join(OUT, "corpus_v8.jsonl"), "w", encoding="utf-8") as f:
        for r in records:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    with open(os.path.join(OUT, "candidates_v8.jsonl"), "w", encoding="utf-8") as f:
        for c in sorted(candidates, key=lambda x: (-x["score"], x["disease"], x["target"])):
            f.write(json.dumps(c, ensure_ascii=False) + "\n")

    stats = {
        "papers": len(records),
        "candidates": len(candidates),
        "by_confidence": dict(Counter(c["confidence"] for c in candidates)),
        "by_tier": dict(Counter(r.get("tier", "") for r in records)),
        "by_type": dict(Counter(r.get("publication_type", "") for r in records)),
        "by_source": dict(Counter(r.get("source", "") for r in records)),
        "top_diseases": Counter(c["disease"] for c in candidates).most_common(20),
        "top_targets": Counter(c["target"] for c in candidates).most_common(20),
        "top_drugs": Counter(c["drug"] for c in candidates).most_common(20),
    }
    with open(os.path.join(OUT, "corpus_stats_v8.json"), "w", encoding="utf-8") as f:
        json.dump(stats, f, ensure_ascii=False, indent=2)
    print(json.dumps(stats, ensure_ascii=False, indent=2)[:3000])


if __name__ == "__main__":
    main()
