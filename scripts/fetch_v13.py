# -*- coding: utf-8 -*-
"""v13 expansion: PubMed/Europe PMC recent rare-disease and precision-medicine
evidence (2024-2026). Reuses the v12 seen index so no paper already in the
corpus is re-added. The PubMed connector is used separately to verify the
curated clinical-translation triples.
"""
import json
import os
import time
import urllib.parse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed

from fetch_large import curl, parse_epmc
from seen_index import SeenIndex

BASE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(BASE, "raw")
os.makedirs(RAW, exist_ok=True)
PAGE_SIZE = 500
WORKERS = 4

EPMC_QUERIES = [
    {
        "tag": "E13_rare_metabolic",
        "query": '("Gaucher disease" OR "Fabry disease" OR "Pompe disease" OR "phenylketonuria" OR "primary hyperoxaluria" OR "Wilson disease" OR "hereditary tyrosinemia") AND ("drug repurposing" OR "target identification" OR "therapeutic target" OR "enzyme replacement" OR "pharmacological chaperone") AND (FIRST_PDATE:[2024-01-01 TO 2026-12-31])',
        "sources": ["MED", "PMC"],
        "max_pages": 2,
    },
    {
        "tag": "E13_amyloidosis",
        "query": '("transthyretin amyloidosis" OR "ATTR amyloidosis" OR "AL amyloidosis" OR "light chain amyloidosis" OR "amyloid cardiomyopathy") AND ("RNA interference" OR "stabilizer" OR "fibril" OR "drug repurposing" OR "therapeutic target") AND (FIRST_PDATE:[2024-01-01 TO 2026-12-31])',
        "sources": ["MED", "PMC"],
        "max_pages": 2,
    },
    {
        "tag": "E13_neuromuscular",
        "query": '("spinal muscular atrophy" OR "Duchenne muscular dystrophy" OR "myotonic dystrophy" OR "facioscapulohumeral dystrophy" OR "amyotrophic lateral sclerosis") AND ("drug repurposing" OR "target identification" OR "therapeutic target" OR "splice switching" OR "gene therapy") AND (FIRST_PDATE:[2024-01-01 TO 2026-12-31])',
        "sources": ["MED", "PMC"],
        "max_pages": 2,
    },
    {
        "tag": "E13_complement",
        "query": '("neuromyelitis optica" OR "myasthenia gravis" OR "atypical hemolytic uremic syndrome" OR "C3 glomerulopathy" OR "hereditary angioedema") AND ("complement" OR "target" OR "drug") AND (FIRST_PDATE:[2024-01-01 TO 2026-12-31])',
        "sources": ["MED", "PMC"],
        "max_pages": 2,
    },
    {
        "tag": "E13_precision_onc",
        "query": '("NTRK fusion" OR "RET fusion" OR "ROS1 fusion" OR "ALK fusion" OR "KRAS G12C" OR "IDH1 mutant" OR "FLT3 ITD") AND ("targeted therapy" OR "resistance" OR "drug repurposing") AND (FIRST_PDATE:[2024-01-01 TO 2026-12-31])',
        "sources": ["MED", "PMC"],
        "max_pages": 2,
    },
    {
        "tag": "E13_rna_therapeutics",
        "query": '("small interfering RNA" OR "antisense oligonucleotide" OR "mRNA therapeutic" OR "RNA editing" OR "CRISPR therapy") AND ("rare disease" OR "target" OR "clinical trial") AND (FIRST_PDATE:[2024-01-01 TO 2026-12-31])',
        "sources": ["MED", "PMC"],
        "max_pages": 2,
    },
    {
        "tag": "E13_genetic_lung",
        "query": '("cystic fibrosis" OR "primary ciliary dyskinesia" OR "alpha-1 antitrypsin deficiency" OR "Birt-Hogg-Dube syndrome" OR "lymphangioleiomyomatosis") AND ("target" OR "drug" OR "CFTR modulator") AND (FIRST_PDATE:[2024-01-01 TO 2026-12-31])',
        "sources": ["MED", "PMC"],
        "max_pages": 2,
    },
    {
        "tag": "E13_rare_kidney",
        "query": '("autosomal dominant polycystic kidney disease" OR "Alport syndrome" OR "focal segmental glomerulosclerosis" OR "nephrotic syndrome" OR "primary hyperoxaluria") AND ("drug repurposing" OR "target identification" OR "therapeutic target") AND (FIRST_PDATE:[2024-01-01 TO 2026-12-31])',
        "sources": ["MED", "PMC"],
        "max_pages": 2,
    },
]


def epmc_page(query, cursor="*"):
    url = (
        "https://www.ebi.ac.uk/europepmc/webservices/rest/search?"
        "format=json&resultType=core&pageSize="
        + str(PAGE_SIZE)
        + "&cursorMark="
        + urllib.parse.quote(str(cursor))
        + "&query="
        + urllib.parse.quote(query)
    )
    last_err = None
    for attempt in range(1, 5):
        try:
            txt = curl(url, timeout=180)
            if not txt:
                raise ValueError("empty response")
            data = json.loads(txt)
            return (
                data.get("resultList", {}).get("result", []),
                int(data.get("hitCount", 0)),
                data.get("nextCursorMark") or "",
            )
        except Exception as e:
            last_err = e
            print(f"  epmc retry {attempt}/4: {type(e).__name__}: {e}")
            time.sleep(3 * attempt)
    raise RuntimeError(f"Europe PMC failed after retries: {last_err}")


def key_of(r):
    return (
        (r.get("doi") or "").lower()
        or (r.get("pmid") or "")
        or (r.get("arxiv_id") or "")
        or (r.get("source_id") or "")
    )


def fetch_one_query(spec):
    cursor = "*"
    pages = 0
    hits = 0
    recs_out = []
    while pages < spec["max_pages"]:
        q = spec["query"]
        if spec.get("sources"):
            q += " AND (" + " OR ".join(f"SRC:{x}" for x in spec["sources"]) + ")"
        recs, hits, next_cursor = epmc_page(q, cursor)
        parsed = [parse_epmc(x) for x in recs]
        parsed = [x for x in parsed if x]
        for r in parsed:
            r["query_tags"] = [spec["tag"]]
        recs_out.extend(parsed)
        pages += 1
        print(f"{spec['tag']} page={pages} hits={hits} page_recs={len(parsed)} total={len(recs_out)} next={bool(next_cursor)}")
        if not next_cursor or not recs:
            break
        cursor = next_cursor
        time.sleep(0.5)
    return spec, recs_out, hits, pages


def write_jsonl(records, filename):
    with open(os.path.join(RAW, filename), "w", encoding="utf-8") as f:
        for r in records:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def main():
    idx = SeenIndex(os.path.join(BASE, "seen_index"))
    print("loaded seen index", len(idx.ids))

    all_raw = []
    meta = {}
    with ThreadPoolExecutor(max_workers=WORKERS) as ex:
        futures = [ex.submit(fetch_one_query, s) for s in EPMC_QUERIES]
        for fut in as_completed(futures):
            spec, recs, hits, pages = fut.result()
            meta[spec["tag"]] = {"hits": hits, "pages": pages}
            all_raw.extend(recs)

    by_key = {}
    for r in all_raw:
        k = key_of(r) or (r.get("title") or "").lower()
        if not k:
            continue
        if k not in by_key:
            by_key[k] = r
        else:
            by_key[k].setdefault("query_tags", [])
            by_key[k]["query_tags"] = sorted(set(by_key[k]["query_tags"] + r.get("query_tags", [])))
    records = list(by_key.values())
    print("raw", len(all_raw), "exact unique", len(records))

    accepted = []
    reasons = Counter()
    for start in range(0, len(records), 500):
        chunk = records[start:start + 500]
        checks = idx.check_batch(chunk)
        for r, check in zip(chunk, checks):
            if not r.get("title") or not r.get("abstract"):
                reasons["missing_title_or_abstract"] += 1
                continue
            dup, reason, score, match = check
            if dup:
                reasons[reason] += 1
                continue
            r["paper_id"] = f"{r.get('source','')}:{r.get('source_id','')}"
            r["dedupe_score"] = round(float(score), 4)
            r["dedupe_reason"] = reason
            accepted.append(r)
            reasons["accepted"] += 1
    print("filter", dict(reasons))

    log = []
    for spec in EPMC_QUERIES:
        tag = spec["tag"]
        n = sum(1 for r in accepted if tag in r.get("query_tags", []))
        m = meta.get(tag, {})
        log.append({
            "source": "europepmc",
            "tag": tag,
            "query": spec["query"],
            "hits": m.get("hits"),
            "pages": m.get("pages"),
            "fetched_new": n,
            "skipped": dict(reasons),
        })

    write_jsonl(accepted, "epmc_v13.jsonl")
    with open(os.path.join(RAW, "queries_v13.json"), "w", encoding="utf-8") as f:
        json.dump(log, f, ensure_ascii=False, indent=2)

    print("NEW EuropePMC", len(accepted))
    print("filter reasons", dict(reasons))


if __name__ == "__main__":
    main()
