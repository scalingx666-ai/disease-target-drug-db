# -*- coding: utf-8 -*-
"""v8 expansion: new disease areas (infectious, NTD, pediatric, women, urology, hep/GI, neuro, heme, derm, eye/ENT, oral, rare), filtered by v7 seen index.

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
        "tag": "E_infectious_ai",
        "query": '("influenza" OR "respiratory syncytial virus" OR "dengue" OR "zika" OR "ebola" OR "marburg" OR "antimicrobial resistance" OR "antibiotic resistance" OR "aspergillosis" OR "candidiasis") AND ("drug repurposing" OR "target identification" OR "therapeutic target" OR "drug target") AND ("machine learning" OR "deep learning" OR "artificial intelligence" OR "computational")',
        "sources": ["MED", "PMC", "PPR"],
        "max_pages": 2,
    },
    {
        "tag": "E_ntd_ai",
        "query": '("leishmaniasis" OR "chagas" OR "schistosomiasis" OR "lymphatic filariasis" OR "onchocerciasis" OR "sleeping sickness" OR "buruli ulcer" OR "trachoma") AND ("drug repurposing" OR "target identification" OR "therapeutic target" OR "drug target") AND ("machine learning" OR "deep learning" OR "artificial intelligence" OR "computational")',
        "sources": ["MED", "PMC", "PPR"],
        "max_pages": 2,
    },
    {
        "tag": "E_peds_ai",
        "query": '("pediatric cancer" OR "childhood cancer" OR "neuroblastoma" OR "medulloblastoma" OR "congenital heart disease" OR "neonatal sepsis" OR "pediatric metabolic disease") AND ("drug repurposing" OR "target identification" OR "therapeutic target" OR "drug target") AND ("machine learning" OR "deep learning" OR "artificial intelligence" OR "computational")',
        "sources": ["MED", "PMC", "PPR"],
        "max_pages": 2,
    },
    {
        "tag": "E_women_ai",
        "query": '("endometriosis" OR "polycystic ovary syndrome" OR "preeclampsia" OR "uterine fibroids" OR "menopause" OR "primary ovarian insufficiency") AND ("drug repurposing" OR "target identification" OR "therapeutic target" OR "drug target") AND ("machine learning" OR "deep learning" OR "artificial intelligence" OR "computational")',
        "sources": ["MED", "PMC", "PPR"],
        "max_pages": 2,
    },
    {
        "tag": "E_urology_ai",
        "query": '("benign prostatic hyperplasia" OR "interstitial cystitis" OR "kidney stones" OR "IgA nephropathy" OR "autosomal dominant polycystic kidney disease" OR "focal segmental glomerulosclerosis") AND ("drug repurposing" OR "target identification" OR "therapeutic target" OR "drug target") AND ("machine learning" OR "deep learning" OR "artificial intelligence" OR "computational")',
        "sources": ["MED", "PMC", "PPR"],
        "max_pages": 2,
    },
    {
        "tag": "E_hep_gi2_ai",
        "query": '("primary biliary cholangitis" OR "primary sclerosing cholangitis" OR "autoimmune hepatitis" OR "chronic pancreatitis" OR "celiac disease" OR "eosinophilic esophagitis") AND ("drug repurposing" OR "target identification" OR "therapeutic target" OR "drug target") AND ("machine learning" OR "deep learning" OR "artificial intelligence" OR "computational")',
        "sources": ["MED", "PMC", "PPR"],
        "max_pages": 2,
    },
    {
        "tag": "E_neuro2_ai",
        "query": '("Huntington disease" OR "frontotemporal dementia" OR "Lewy body dementia" OR "vascular dementia" OR "traumatic brain injury" OR "spinal cord injury" OR "myasthenia gravis" OR "Guillain-Barre") AND ("drug repurposing" OR "target identification" OR "therapeutic target" OR "drug target") AND ("machine learning" OR "deep learning" OR "artificial intelligence" OR "computational")',
        "sources": ["MED", "PMC", "PPR"],
        "max_pages": 2,
    },
    {
        "tag": "E_heme_ai",
        "query": '("sickle cell disease" OR "beta-thalassemia" OR "hemophilia" OR "venous thromboembolism" OR "aplastic anemia" OR "myelodysplastic syndrome" OR "myeloproliferative neoplasm") AND ("drug repurposing" OR "target identification" OR "therapeutic target" OR "drug target") AND ("machine learning" OR "deep learning" OR "artificial intelligence" OR "computational")',
        "sources": ["MED", "PMC", "PPR"],
        "max_pages": 2,
    },
    {
        "tag": "E_derm2_ai",
        "query": '("vitiligo" OR "alopecia areata" OR "hidradenitis suppurativa" OR "chronic wound" OR "keloid" OR "urticaria") AND ("drug repurposing" OR "target identification" OR "therapeutic target" OR "drug target") AND ("machine learning" OR "deep learning" OR "artificial intelligence" OR "computational")',
        "sources": ["MED", "PMC", "PPR"],
        "max_pages": 2,
    },
    {
        "tag": "E_eye_ent_ai",
        "query": '("uveitis" OR "retinitis pigmentosa" OR "dry eye" OR "hearing loss" OR "tinnitus" OR "chronic rhinosinusitis") AND ("drug repurposing" OR "target identification" OR "therapeutic target" OR "drug target") AND ("machine learning" OR "deep learning" OR "artificial intelligence" OR "computational")',
        "sources": ["MED", "PMC", "PPR"],
        "max_pages": 2,
    },
    {
        "tag": "E_oral_ai",
        "query": '("periodontitis" OR "oral cancer" OR "oral squamous cell carcinoma" OR "temporomandibular joint disorder") AND ("drug repurposing" OR "target identification" OR "therapeutic target" OR "drug target") AND ("machine learning" OR "deep learning" OR "artificial intelligence" OR "computational")',
        "sources": ["MED", "PMC", "PPR"],
        "max_pages": 2,
    },
    {
        "tag": "E_rare2_ai",
        "query": '("sarcoidosis" OR "amyloidosis" OR "Behcet" OR "IgG4-related disease" OR "mastocytosis" OR "vasculitis" OR "aortic aneurysm" OR "lymphedema") AND ("drug repurposing" OR "target identification" OR "therapeutic target" OR "drug target") AND ("machine learning" OR "deep learning" OR "artificial intelligence" OR "computational")',
        "sources": ["MED", "PMC", "PPR"],
        "max_pages": 2,
    },
]

ARXIV_QUERIES = [
    {"tag": "A_v8_biomed", "query": 'cat:q-bio.QM AND (all:"drug repurposing" OR all:"drug target" OR all:"therapeutic target")', "max_results": 500},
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
    idx = SeenIndex(os.path.join(BASE, "..", "v7", "seen_index"))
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

    write_jsonl(accepted, "epmc_v8.jsonl")
    write_jsonl(all_arxiv, "arxiv_v8.jsonl")
    with open(os.path.join(RAW, "queries_v8.json"), "w", encoding="utf-8") as f:
        json.dump(log, f, ensure_ascii=False, indent=2)

    print("NEW EuropePMC", len(accepted))
    print("NEW arXiv", len(all_arxiv))
    print("TOTAL NEW", len(accepted) + len(all_arxiv))
    print("filter reasons", dict(reasons))


if __name__ == "__main__":
    main()
