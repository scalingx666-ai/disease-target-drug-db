# -*- coding: utf-8 -*-
"""v10 expansion: heme, lymphoma, functional GI, hepatobiliary, inflammatory
dermatology, women's reproductive health, cardiomyopathy, ILD, movement
disorders, emerging infections, fungal/parasitic disease, rare genetic disease,
ENT/eye, and musculoskeletal oncology. Filters against the v9 seen index."""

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
        "tag": "E_heme_leukemia_ai",
        "query": '("acute myeloid leukemia" OR "acute promyelocytic leukemia" OR "chronic lymphocytic leukemia" OR "myelodysplastic syndrome" OR "myelofibrosis") AND ("drug repurposing" OR "target identification" OR "therapeutic target" OR "drug target") AND ("machine learning" OR "deep learning" OR "artificial intelligence" OR "computational")',
        "sources": ["MED", "PMC", "PPR"],
        "max_pages": 4,
    },
    {
        "tag": "E_lymphoma_ai",
        "query": '("diffuse large B-cell lymphoma" OR "hodgkin lymphoma" OR "follicular lymphoma" OR "mantle cell lymphoma") AND ("drug repurposing" OR "target identification" OR "therapeutic target" OR "drug target") AND ("machine learning" OR "deep learning" OR "artificial intelligence" OR "computational")',
        "sources": ["MED", "PMC", "PPR"],
        "max_pages": 4,
    },
    {
        "tag": "E_gi_functional_ai",
        "query": '("irritable bowel syndrome" OR "functional dyspepsia" OR "gastroparesis" OR "short bowel syndrome") AND ("drug repurposing" OR "target identification" OR "therapeutic target" OR "drug target") AND ("machine learning" OR "deep learning" OR "artificial intelligence" OR "computational")',
        "sources": ["MED", "PMC", "PPR"],
        "max_pages": 4,
    },
    {
        "tag": "E_hepatobiliary_ai",
        "query": '("cholangiocarcinoma" OR "gallbladder cancer" OR "biliary tract cancer" OR "primary sclerosing cholangitis") AND ("drug repurposing" OR "target identification" OR "therapeutic target" OR "drug target") AND ("machine learning" OR "deep learning" OR "artificial intelligence" OR "computational")',
        "sources": ["MED", "PMC", "PPR"],
        "max_pages": 4,
    },
    {
        "tag": "E_derm_inflammatory_ai",
        "query": '("acne vulgaris" OR "rosacea" OR "lichen planus" OR "pemphigus vulgaris" OR "bullous pemphigoid") AND ("drug repurposing" OR "target identification" OR "therapeutic target" OR "drug target") AND ("machine learning" OR "deep learning" OR "artificial intelligence" OR "computational")',
        "sources": ["MED", "PMC", "PPR"],
        "max_pages": 4,
    },
    {
        "tag": "E_women_repro_ai",
        "query": '("endometriosis" OR "adenomyosis" OR "polycystic ovary syndrome" OR "preterm birth" OR "gestational diabetes" OR "postpartum depression") AND ("drug repurposing" OR "target identification" OR "therapeutic target" OR "drug target") AND ("machine learning" OR "deep learning" OR "artificial intelligence" OR "computational")',
        "sources": ["MED", "PMC", "PPR"],
        "max_pages": 4,
    },
    {
        "tag": "E_cardio_myopathy_ai",
        "query": '("dilated cardiomyopathy" OR "hypertrophic cardiomyopathy" OR "myocarditis" OR "pericarditis" OR "peripheral artery disease") AND ("drug repurposing" OR "target identification" OR "therapeutic target" OR "drug target") AND ("machine learning" OR "deep learning" OR "artificial intelligence" OR "computational")',
        "sources": ["MED", "PMC", "PPR"],
        "max_pages": 4,
    },
    {
        "tag": "E_resp_ild_ai",
        "query": '("hypersensitivity pneumonitis" OR "pulmonary alveolar proteinosis" OR "bronchiolitis obliterans" OR "interstitial lung disease" OR "sarcoidosis") AND ("drug repurposing" OR "target identification" OR "therapeutic target" OR "drug target") AND ("machine learning" OR "deep learning" OR "artificial intelligence" OR "computational")',
        "sources": ["MED", "PMC", "PPR"],
        "max_pages": 4,
    },
    {
        "tag": "E_neuro_movement_ai",
        "query": '("essential tremor" OR "dystonia" OR "ataxia" OR "huntington disease" OR "spinal muscular atrophy") AND ("drug repurposing" OR "target identification" OR "therapeutic target" OR "drug target") AND ("machine learning" OR "deep learning" OR "artificial intelligence" OR "computational")',
        "sources": ["MED", "PMC", "PPR"],
        "max_pages": 4,
    },
    {
        "tag": "E_infectious_emerging_ai",
        "query": '("clostridioides difficile infection" OR "helicobacter pylori infection" OR "lyme disease" OR "syphilis" OR "gonorrhea" OR "chlamydia infection" OR "mpox" OR "measles") AND ("drug repurposing" OR "target identification" OR "therapeutic target" OR "drug target") AND ("machine learning" OR "deep learning" OR "artificial intelligence" OR "computational")',
        "sources": ["MED", "PMC", "PPR"],
        "max_pages": 4,
    },
    {
        "tag": "E_fungal_ai",
        "query": '("cryptococcosis" OR "mucormycosis" OR "histoplasmosis" OR "toxoplasmosis" OR "cysticercosis" OR "echinococcosis") AND ("drug repurposing" OR "target identification" OR "therapeutic target" OR "drug target") AND ("machine learning" OR "deep learning" OR "artificial intelligence" OR "computational")',
        "sources": ["MED", "PMC", "PPR"],
        "max_pages": 4,
    },
    {
        "tag": "E_rare_genetic_ai",
        "query": '("fabry disease" OR "gaucher disease" OR "pompe disease" OR "wilson disease" OR "hereditary angioedema" OR "alpha-1 antitrypsin deficiency") AND ("drug repurposing" OR "target identification" OR "therapeutic target" OR "drug target") AND ("machine learning" OR "deep learning" OR "artificial intelligence" OR "computational")',
        "sources": ["MED", "PMC", "PPR"],
        "max_pages": 4,
    },
    {
        "tag": "E_ent_eye_ai",
        "query": '("meniere disease" OR "otitis media" OR "vestibular schwannoma" OR "keratoconus" OR "cataract") AND ("drug repurposing" OR "target identification" OR "therapeutic target" OR "drug target") AND ("machine learning" OR "deep learning" OR "artificial intelligence" OR "computational")',
        "sources": ["MED", "PMC", "PPR"],
        "max_pages": 4,
    },
    {
        "tag": "E_msk_onc_ai",
        "query": '("osteosarcoma" OR "ewing sarcoma" OR "chondrosarcoma" OR "bone sarcoma") AND ("drug repurposing" OR "target identification" OR "therapeutic target" OR "drug target") AND ("machine learning" OR "deep learning" OR "artificial intelligence" OR "computational")',
        "sources": ["MED", "PMC", "PPR"],
        "max_pages": 4,
    },
]

ARXIV_QUERIES = [
    {"tag": "A_v10_biomed", "query": 'cat:q-bio.QM AND (all:"drug repurposing" OR all:"drug target" OR all:"therapeutic target")', "max_results": 400},
    {"tag": "A_v10_ml", "query": 'cat:cs.LG AND (all:"drug discovery" OR all:"drug repurposing")', "max_results": 500},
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
    idx = SeenIndex(os.path.join(BASE, "..", "v9", "seen_index"))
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

    write_jsonl(accepted, "epmc_v10.jsonl")
    write_jsonl(all_arxiv, "arxiv_v10.jsonl")
    with open(os.path.join(RAW, "queries_v10.json"), "w", encoding="utf-8") as f:
        json.dump(log, f, ensure_ascii=False, indent=2)

    print("NEW EuropePMC", len(accepted))
    print("NEW arXiv", len(all_arxiv))
    print("TOTAL NEW", len(accepted) + len(all_arxiv))
    print("filter reasons", dict(reasons))


if __name__ == "__main__":
    main()
