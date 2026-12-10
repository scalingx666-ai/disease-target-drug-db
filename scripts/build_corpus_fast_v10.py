# -*- coding: utf-8 -*-
"""Fast v10 corpus build: carry v9 records forward, classify only v10 additions."""

import json
import os
from collections import Counter

import build_corpus_v10 as bc

HERE = os.path.dirname(os.path.abspath(__file__))
V9 = os.path.join(HERE, "..", "v9")


def load(path):
    out = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line.strip():
                out.append(json.loads(line))
    return out


def key(r):
    return (r.get("doi") or "").lower() or (r.get("pmid") or "") or (r.get("arxiv_id") or "") or (r.get("source_id") or "")


v9_records = load(os.path.join(V9, "corpus_v9.jsonl"))
v9_candidates = load(os.path.join(V9, "candidates_v9.jsonl"))
print("loaded v9", len(v9_records), "candidates", len(v9_candidates))

seen = {key(r) for r in v9_records if key(r)}
seen_titles = {(r.get("title") or "").strip().lower() for r in v9_records if r.get("title")}

new_raw = []
for fn in ["raw/epmc_v10.jsonl", "raw/arxiv_v10.jsonl"]:
    p = os.path.join(HERE, fn)
    if os.path.exists(p):
        new_raw.extend(load(p))
print("loaded v10 raw", len(new_raw))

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

cand_keys = {(c["paper_id"], c["disease"], c["target"], c["drug"]) for c in v9_candidates}
all_candidates = list(v9_candidates)
for c in new_candidates:
    k = (c["paper_id"], c["disease"], c["target"], c["drug"])
    if k not in cand_keys:
        cand_keys.add(k)
        all_candidates.append(c)

records = v9_records + new_records
with open(os.path.join(HERE, "corpus_v10.jsonl"), "w", encoding="utf-8") as f:
    for r in records:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
with open(os.path.join(HERE, "candidates_v10.jsonl"), "w", encoding="utf-8") as f:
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
with open(os.path.join(HERE, "corpus_stats_v10.json"), "w", encoding="utf-8") as f:
    json.dump(stats, f, ensure_ascii=False, indent=2)
print(json.dumps(stats, ensure_ascii=False, indent=2)[:3000])
