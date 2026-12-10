# -*- coding: utf-8 -*-
"""Build the v13 corpus: carry v10/v12 records forward, classify only the
recent PubMed/Europe PMC additions. The v12 paper table is unchanged from v10,
so `corpus_v10.jsonl` is the correct paper base.
"""
import json
import os
from collections import Counter

import build_corpus_v10 as bc

HERE = os.path.dirname(os.path.abspath(__file__))

EXTRA_DISEASES = {
    "Transthyretin amyloid cardiomyopathy": [
        "ATTR-CM", "ATTR amyloid cardiomyopathy", "transthyretin amyloid cardiomyopathy",
    ],
    "Hereditary transthyretin amyloidosis": [
        "hATTR", "hereditary transthyretin amyloidosis", "ATTR polyneuropathy",
    ],
    "Spinal muscular atrophy": ["SMA", "spinal muscular atrophy"],
    "Hereditary angioedema": ["HAE", "hereditary angioedema"],
    "Fabry disease": ["Fabry disease", "Anderson-Fabry disease"],
    "Phenylketonuria": ["PKU", "phenylketonuria"],
    "Neuromyelitis optica spectrum disorder": ["NMOSD", "neuromyelitis optica"],
    "Primary hyperoxaluria type 1": ["PH1", "primary hyperoxaluria type 1"],
    "Cystic fibrosis": ["CF", "cystic fibrosis"],
    "Tuberous sclerosis complex": ["TSC", "tuberous sclerosis"],
    "Hutchinson-Gilford progeria syndrome": [
        "HGPS", "progeria", "Hutchinson-Gilford progeria",
    ],
    "Atypical hemolytic uremic syndrome": ["aHUS"],
}

EXTRA_TARGETS = {
    "TTR": ["transthyretin", "TTR", "prealbumin"],
    "SMN2": ["SMN2", "survival motor neuron 2"],
    "KLKB1": ["KLKB1", "plasma kallikrein", "kallikrein B1"],
    "GLA": ["GLA", "alpha-galactosidase A", "α-galactosidase A"],
    "PAH (phenylalanine hydroxylase)": ["phenylalanine hydroxylase"],
    "C5": ["complement C5", "C5"],
    "LDHA": ["LDHA", "lactate dehydrogenase A"],
    "CFTR": ["CFTR", "cystic fibrosis transmembrane conductance regulator"],
    "MTOR": ["mTOR", "mTORC1", "mechanistic target of rapamycin"],
    "FNTA/FNTB": ["farnesyltransferase", "FNTA", "FNTB"],
}

EXTRA_DRUGS = {
    "tafamidis": ["tafamidis"],
    "vutrisiran": ["vutrisiran"],
    "patisiran": ["patisiran"],
    "risdiplam": ["risdiplam"],
    "lanadelumab": ["lanadelumab"],
    "migalastat": ["migalastat"],
    "sapropterin": ["sapropterin"],
    "eculizumab": ["eculizumab"],
    "nedosiran": ["nedosiran"],
    "elexacaftor": ["elexacaftor"],
    "tezacaftor": ["tezacaftor"],
    "ivacaftor": ["ivacaftor"],
    "everolimus": ["everolimus"],
    "lonafarnib": ["lonafarnib"],
}


def extend_patterns(patterns, mapping):
    for canon, syns in mapping.items():
        for syn in syns:
            pat = bc.compile_pattern(syn)
            if pat:
                patterns.append((canon, syn, pat))


def load(path):
    out = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line.strip():
                out.append(json.loads(line))
    return out


def key(r):
    return (
        (r.get("doi") or "").lower()
        or (r.get("pmid") or "")
        or (r.get("arxiv_id") or "")
        or (r.get("source_id") or "")
    )


def main():
    extend_patterns(bc.DISEASE_PATTERNS, EXTRA_DISEASES)
    extend_patterns(bc.TARGET_PATTERNS, EXTRA_TARGETS)
    extend_patterns(bc.DRUG_PATTERNS, EXTRA_DRUGS)

    base_records = load(os.path.join(HERE, "corpus_v10.jsonl"))
    base_candidates = load(os.path.join(HERE, "candidates_v10.jsonl"))
    print("loaded base", len(base_records), "candidates", len(base_candidates))

    seen = {key(r) for r in base_records if key(r)}
    seen_titles = {(r.get("title") or "").strip().lower() for r in base_records if r.get("title")}

    new_raw = load(os.path.join(HERE, "raw", "epmc_v13.jsonl"))
    print("loaded v13 raw", len(new_raw))

    new_records = []
    for r in new_raw:
        k = key(r)
        t = (r.get("title") or "").strip().lower()
        if (k and k in seen) or (t and t in seen_titles):
            continue
        if k:
            seen.add(k)
        if t:
            seen_titles.add(t)
        new_records.append(r)
    print("new unique", len(new_records))

    new_candidates = []
    for r in new_records:
        r = bc.classify_record(r)
        c = bc.nominate(r)
        if c:
            new_candidates.append(c)
    print("new candidates", len(new_candidates))

    cand_keys = {(c["paper_id"], c["disease"], c["target"], c["drug"]) for c in base_candidates}
    all_candidates = list(base_candidates)
    for c in new_candidates:
        k = (c["paper_id"], c["disease"], c["target"], c["drug"])
        if k not in cand_keys:
            cand_keys.add(k)
            all_candidates.append(c)

    records = base_records + new_records
    with open(os.path.join(HERE, "corpus_v13.jsonl"), "w", encoding="utf-8") as f:
        for r in records:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    with open(os.path.join(HERE, "candidates_v13.jsonl"), "w", encoding="utf-8") as f:
        for c in sorted(all_candidates, key=lambda x: (-x["score"], x["disease"], x["target"])):
            f.write(json.dumps(c, ensure_ascii=False) + "\n")

    stats = {
        "papers": len(records),
        "candidates": len(all_candidates),
        "new_papers": len(new_records),
        "new_candidates": len(new_candidates),
        "by_confidence": dict(Counter(c["confidence"] for c in all_candidates)),
        "by_tier": dict(Counter(r.get("tier", "") for r in records)),
        "by_type": dict(Counter(r.get("publication_type", "") for r in records)),
        "by_source": dict(Counter(r.get("source", "") for r in records)),
        "top_diseases": Counter(c["disease"] for c in all_candidates).most_common(25),
        "top_targets": Counter(c["target"] for c in all_candidates).most_common(25),
        "top_drugs": Counter(c["drug"] for c in all_candidates).most_common(25),
    }
    with open(os.path.join(HERE, "corpus_stats_v13.json"), "w", encoding="utf-8") as f:
        json.dump(stats, f, ensure_ascii=False, indent=2)
    print(json.dumps(stats, ensure_ascii=False, indent=2)[:3000])


if __name__ == "__main__":
    main()
