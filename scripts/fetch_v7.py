# -*- coding: utf-8 -*-
"""v7 expansion: pages 3-4 of the same disease-area queries, filtered by v6 seen index.

Europe PMC is fetched in parallel (pageSize=500). The seen-index is used
read-only during fetching; accepted records are deduped globally afterwards.
"""

import json
import os
import time
import urllib.parse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed

from fetch_large import arxiv_search, curl, parse_epmc
from seen_index import SeenIndex

BASE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(BASE, "raw")
os.makedirs(RAW, exist_ok=True)
PAGE_SIZE = 500
WORKERS = 4

EPMC_QUERIES = [
    {
        "tag": "E_cardio_ai",
        "query": '("heart failure" OR "atherosclerosis" OR "hypertension" OR "cardiomyopathy" OR "coronary artery disease" OR "atrial fibrillation") AND ("drug repurposing" OR "target identification" OR "therapeutic target") AND ("machine learning" OR "deep learning" OR "artificial intelligence" OR "computational")',
        "sources": ["MED", "PMC", "PPR"],
        "max_pages": 4,
    },
    {
        "tag": "E_resp_ai",
        "query": '("asthma" OR "COPD" OR "pulmonary hypertension" OR "idiopathic pulmonary fibrosis" OR "acute lung injury") AND ("drug repurposing" OR "target identification" OR "therapeutic target") AND ("machine learning" OR "deep learning" OR "artificial intelligence" OR "computational")',
        "sources": ["MED", "PMC", "PPR"],
        "max_pages": 4,
    },
    {
        "tag": "E_gi_liver_ai",
        "query": '("inflammatory bowel" OR "Crohn" OR "ulcerative colitis" OR "NAFLD" OR "NASH" OR "cirrhosis" OR "hepatocellular carcinoma") AND ("drug repurposing" OR "target identification" OR "therapeutic target") AND ("machine learning" OR "deep learning" OR "artificial intelligence" OR "computational")',
        "sources": ["MED", "PMC", "PPR"],
        "max_pages": 4,
    },
    {
        "tag": "E_psych_ai",
        "query": '("depression" OR "schizophrenia" OR "bipolar disorder" OR "epilepsy" OR "migraine" OR "obsessive-compulsive") AND ("drug repurposing" OR "target identification" OR "therapeutic target") AND ("machine learning" OR "deep learning" OR "artificial intelligence" OR "computational")',
        "sources": ["MED", "PMC", "PPR"],
        "max_pages": 4,
    },
    {
        "tag": "E_ophtho_ai",
        "query": '("age-related macular degeneration" OR "glaucoma" OR "diabetic retinopathy" OR "uveitis" OR "retinitis pigmentosa") AND ("drug repurposing" OR "target identification" OR "therapeutic target") AND ("machine learning" OR "deep learning" OR "artificial intelligence" OR "computational")',
        "sources": ["MED", "PMC", "PPR"],
        "max_pages": 4,
    },
    {
        "tag": "E_derm_ai",
        "query": '("psoriasis" OR "atopic dermatitis" OR "vitiligo" OR "alopecia areata" OR "systemic sclerosis") AND ("drug repurposing" OR "target identification" OR "therapeutic target") AND ("machine learning" OR "deep learning" OR "artificial intelligence" OR "computational")',
        "sources": ["MED", "PMC", "PPR"],
        "max_pages": 4,
    },
    {
        "tag": "E_renal_ai",
        "query": '("chronic kidney disease" OR "acute kidney injury" OR "diabetic nephropathy" OR "lupus nephritis" OR "IgA nephropathy") AND ("drug repurposing" OR "target identification" OR "therapeutic target") AND ("machine learning" OR "deep learning" OR "artificial intelligence" OR "computational")',
        "sources": ["MED", "PMC", "PPR"],
        "max_pages": 4,
    },
    {
        "tag": "E_rare_ai",
        "query": '("rare disease" OR "orphan drug" OR "inherited disease" OR "genetic disease" OR "undiagnosed disease") AND ("drug repurposing" OR "target identification" OR "therapeutic target") AND ("machine learning" OR "deep learning" OR "artificial intelligence" OR "computational")',
        "sources": ["MED", "PMC", "PPR"],
        "max_pages": 4,
    },
    {
        "tag": "E_bone_ai",
        "query": '("osteoporosis" OR "osteoarthritis" OR "sarcopenia" OR "rheumatoid arthritis" OR "bone metastasis") AND ("drug repurposing" OR "target identification" OR "therapeutic target") AND ("machine learning" OR "deep learning" OR "artificial intelligence" OR "computational")',
        "sources": ["MED", "PMC", "PPR"],
        "max_pages": 4,
    },
    {
        "tag": "E_aging_ai",
        "query": '("aging" OR "senescence" OR "frailty" OR "longevity" OR "age-related disease") AND ("drug repurposing" OR "target identification" OR "therapeutic target") AND ("machine learning" OR "deep learning" OR "artificial intelligence" OR "computational")',
        "sources": ["MED", "PMC", "PPR"],
        "max_pages": 4,
    },
]

ARXIV_QUERIES = [
    {"tag": "A_qbio", "query": 'cat:q-bio.QM AND (all:"drug" OR all:"target")', "max_results": 500},
    {"tag": "A_cslg_drug", "query": 'cat:cs.LG AND (all:"drug discovery" OR all:"drug repurposing")', "max_results": 600},
    {"tag": "A_kg_drug", "query": 'all:"knowledge graph" AND all:"drug repurposing"', "max_results": 400},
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
            return data.get("resultList", {}).get("result", []), int(data.get("hitCount", 0)), data.get("nextCursorMark") or ""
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


def arxiv_search_retry(spec):
    last = None
    for attempt in range(1, 4):
        try:
            return arxiv_search(spec)
        except Exception as e:
            last = e
            print(f"  arxiv retry {attempt}/3: {type(e).__name__}: {e}")
            time.sleep(5 * attempt)
    raise RuntimeError(f"arXiv failed after retries: {last}")


def write_jsonl(records, filename):
    with open(os.path.join(RAW, filename), "w", encoding="utf-8") as f:
        for r in records:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def main():
    idx = SeenIndex(os.path.join(BASE, "..", "v6", "seen_index"))
    print("loaded seen index", len(idx.ids))

    all_raw = []
    meta = {}
    with ThreadPoolExecutor(max_workers=WORKERS) as ex:
        futures = [ex.submit(fetch_one_query, s) for s in EPMC_QUERIES]
        for fut in as_completed(futures):
            spec, recs, hits, pages = fut.result()
            meta[spec["tag"]] = {"hits": hits, "pages": pages}
            all_raw.extend(recs)

    # exact dedupe across queries, merge tags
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

    # vector check against v4 index (read-only)
    accepted = []
    reasons = Counter()
    checks = idx.check_batch(records)
    for r, check in zip(records, checks):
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

    all_arxiv = []
    for spec in ARXIV_QUERIES:
        recs = arxiv_search_retry(spec)
        for r in recs:
            r["query_tags"] = [spec["tag"]]
        local = {}
        for r in recs:
            k = key_of(r) or (r.get("title") or "").lower()
            if k and k not in local:
                local[k] = r
        checks = idx.check_batch(list(local.values()))
        acc = []
        for r, check in zip(list(local.values()), checks):
            if not r.get("title") or not r.get("abstract"):
                continue
            dup, reason, score, match = check
            if dup:
                continue
            r["paper_id"] = f"{r.get('source','')}:{r.get('source_id','')}"
            r["dedupe_score"] = round(float(score), 4)
            r["dedupe_reason"] = reason
            acc.append(r)
        all_arxiv.extend(acc)
        log.append({
            "source": "arxiv",
            "tag": spec["tag"],
            "query": spec["query"],
            "hits": None,
            "pages": (spec["max_results"] + 99) // 100,
            "fetched_new": len(acc),
            "skipped": {"accepted": len(acc)},
        })
        print(f"{spec['tag']} fetched={len(recs)} accepted={len(acc)}")

    write_jsonl(accepted, "epmc_v7.jsonl")
    write_jsonl(all_arxiv, "arxiv_v7.jsonl")
    with open(os.path.join(RAW, "queries_v7.json"), "w", encoding="utf-8") as f:
        json.dump(log, f, ensure_ascii=False, indent=2)

    print("NEW EuropePMC", len(accepted))
    print("NEW arXiv", len(all_arxiv))
    print("TOTAL NEW", len(accepted) + len(all_arxiv))
    print("filter reasons", dict(reasons))


if __name__ == "__main__":
    main()
