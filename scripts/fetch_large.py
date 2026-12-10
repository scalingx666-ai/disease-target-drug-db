# -*- coding: utf-8 -*-
"""Large corpus fetch via Europe PMC + arXiv (NCBI efetch is unstable here)."""

import json
import os
import re
import subprocess
import time
import urllib.parse
import xml.etree.ElementTree as ET

BASE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(BASE, "raw")
os.makedirs(RAW, exist_ok=True)

T1_JOURNALS = {
    "nature", "science", "cell", "nature medicine", "nature biotechnology",
    "nature communications", "science translational medicine",
    "cell reports medicine", "nature chemical biology", "cell chemical biology",
    "nature genetics", "nature methods", "nature machine intelligence",
    "the lancet", "lancet", "new england journal of medicine",
}

QUERIES = [
    {
        "tag": "E_broad",
        "query": '("machine learning" OR "deep learning" OR "artificial intelligence" OR "computational" OR "network medicine" OR "Mendelian randomization") AND ("drug repurposing" OR "target identification" OR "drug discovery" OR "target validation" OR "therapeutic target")',
        "sources": ["MED", "PMC", "PPR"],
        "pageSize": 1000,
    },
    {
        "tag": "E_clinical",
        "query": '("artificial intelligence" OR "generative AI" OR "deep learning") AND ("phase 1" OR "phase I" OR "first-in-human" OR "clinical trial") AND (drug OR inhibitor)',
        "sources": ["MED", "PMC", "PPR"],
        "pageSize": 500,
    },
    {
        "tag": "E_ai_discovered",
        "query": '("AI-discovered" OR "AI-designed" OR "artificial intelligence-discovered" OR "generative AI-designed") AND drug',
        "sources": ["MED", "PMC", "PPR"],
        "pageSize": 300,
    },
    {
        "tag": "E_multiomics",
        "query": '("CRISPR screen" OR "single-cell RNA" OR "proteome-wide" OR "pQTL" OR "Mendelian randomization" OR "multi-omics") AND ("drug target" OR "therapeutic target" OR "drug repurposing" OR "target identification")',
        "sources": ["MED", "PMC", "PPR"],
        "pageSize": 1000,
    },
    {
        "tag": "E_preprints",
        "query": '("drug repurposing" OR "target identification" OR "drug discovery") AND ("machine learning" OR "deep learning" OR "artificial intelligence")',
        "sources": ["PPR"],
        "pageSize": 1000,
    },
    {
        "tag": "E_biorxiv_medrxiv",
        "query": '(JOURNAL:"bioRxiv" OR JOURNAL:"medRxiv") AND ("machine learning" OR "deep learning" OR "artificial intelligence") AND (drug OR target)',
        "sources": ["PPR"],
        "pageSize": 500,
    },
]

ARXIV_QUERIES = [
    {"tag": "A_drug_ml", "query": 'all:"drug discovery" AND (all:"machine learning" OR all:"deep learning")', "max_results": 400},
    {"tag": "A_repurposing", "query": 'all:"drug repurposing"', "max_results": 300},
    {"tag": "A_target", "query": 'all:"target identification" AND (all:"machine learning" OR all:"deep learning" OR all:"artificial intelligence")', "max_results": 300},
]


def curl(url, timeout=180):
    cmd = ["curl", "-sL", "--http1.1", "--retry", "3", "--max-time", str(timeout), "-A", "Mozilla/5.0 (research corpus builder)"]
    proc = subprocess.run(cmd + [url], capture_output=True, text=True)
    if proc.returncode != 0:
        raise RuntimeError(f"curl failed {proc.returncode}: {url}")
    return proc.stdout


def text_of(el):
    if el is None:
        return ""
    return re.sub(r"\s+", " ", "".join(el.itertext())).strip()


def parse_epmc(rec):
    rid = rec.get("id") or rec.get("pmid") or ""
    if not rid:
        return None
    ji = rec.get("journalInfo") or {}
    journal = (ji.get("journal") or {}).get("title") or (ji.get("journal") or {}).get("medlineAbbreviation") or ""
    year = rec.get("pubYear") or ji.get("yearOfPublication") or ""
    pub_types = (rec.get("pubTypeList") or {}).get("pubType") or []
    if isinstance(pub_types, str):
        pub_types = [pub_types]
    is_review = any("review" in str(x).lower() for x in pub_types)
    is_preprint = rec.get("source") == "PPR" or "preprint" in str(pub_types).lower()
    tier = "preprint" if is_preprint else ("T1" if any(j in journal.lower() for j in T1_JOURNALS) else "T2")
    authors = []
    for a in ((rec.get("authorList") or {}).get("author") or [])[:8]:
        name = a.get("fullName") or a.get("lastName") or ""
        if name:
            authors.append(name)
    return {
        "source": "europepmc",
        "source_id": f"{rec.get('source','')}:{rid}",
        "pmid": rec.get("pmid", ""),
        "pmcid": rec.get("pmcid", ""),
        "doi": rec.get("doi", ""),
        "arxiv_id": "",
        "title": rec.get("title", ""),
        "abstract": rec.get("abstractText", ""),
        "authors": authors,
        "journal": journal,
        "year": int(year) if str(year).isdigit() else None,
        "publication_type": "review" if is_review else ("preprint" if is_preprint else "journal"),
        "tier": tier,
        "url": f"https://europepmc.org/article/{rec.get('source','')}/{rid}",
        "query_tags": [],
    }


def epmc_search(spec):
    q = spec["query"]
    if spec.get("sources"):
        q += " AND (" + " OR ".join(f"SRC:{s}" for s in spec["sources"]) + ")"
    url = (
        "https://www.ebi.ac.uk/europepmc/webservices/rest/search?"
        "format=json&resultType=core&pageSize="
        + str(spec["pageSize"])
        + "&query="
        + urllib.parse.quote(q)
    )
    data = json.loads(curl(url))
    hits = int(data.get("hitCount", 0))
    recs = data.get("resultList", {}).get("result", [])
    return recs, hits


def arxiv_search(spec):
    out = []
    page_size = 100
    for start in range(0, spec["max_results"], page_size):
        url = (
            "https://export.arxiv.org/api/query?search_query="
            + urllib.parse.quote(spec["query"])
            + f"&start={start}&max_results={page_size}&sortBy=relevance"
        )
        xml = curl(url, timeout=120)
        try:
            root = ET.fromstring(xml)
        except ET.ParseError:
            print("arXiv parse error", spec["tag"], start)
            continue
        ns = {"a": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}
        for entry in root.findall("a:entry", ns):
            aid = text_of(entry.find("a:id", ns)).split("/abs/")[-1]
            title = text_of(entry.find("a:title", ns))
            abstract = text_of(entry.find("a:summary", ns))
            published = text_of(entry.find("a:published", ns))[:10]
            authors = [text_of(x.find("a:name", ns)) for x in entry.findall("a:author", ns)][:8]
            doi = text_of(entry.find("arxiv:doi", ns))
            journal_ref = text_of(entry.find("arxiv:journal_ref", ns))
            out.append({
                "source": "arxiv",
                "source_id": aid,
                "pmid": "",
                "pmcid": "",
                "doi": doi or f"10.48550/arXiv.{aid.split('v')[0]}",
                "arxiv_id": aid,
                "title": title,
                "abstract": abstract,
                "authors": authors,
                "journal": journal_ref or "arXiv",
                "year": int(published[:4]) if published[:4].isdigit() else None,
                "publication_type": "preprint",
                "tier": "preprint",
                "url": f"https://arxiv.org/abs/{aid}",
                "query_tags": [],
            })
        time.sleep(3.0)
    return out


def save_jsonl(records, path):
    with open(path, "w", encoding="utf-8") as f:
        for r in records:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def dedupe(records):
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
    log = []
    all_epmc = []
    for spec in QUERIES:
        recs, hits = epmc_search(spec)
        parsed = [parse_epmc(x) for x in recs]
        parsed = [x for x in parsed if x]
        for r in parsed:
            r["query_tags"] = [spec["tag"]]
        all_epmc.extend(parsed)
        log.append({"source": "europepmc", "tag": spec["tag"], "query": spec["query"], "hits": hits, "fetched": len(parsed)})
        print(f"{spec['tag']}: hits={hits} fetched={len(parsed)}")
        time.sleep(1.0)
    all_epmc = dedupe(all_epmc)
    save_jsonl(all_epmc, os.path.join(RAW, "epmc_large.jsonl"))
    print("EuropePMC unique:", len(all_epmc))

    all_arxiv = []
    for spec in ARXIV_QUERIES:
        recs = arxiv_search(spec)
        for r in recs:
            r["query_tags"] = [spec["tag"]]
        all_arxiv.extend(recs)
        log.append({"source": "arxiv", "tag": spec["tag"], "query": spec["query"], "hits": None, "fetched": len(recs)})
        print(f"{spec['tag']}: fetched={len(recs)}")
    all_arxiv = dedupe(all_arxiv)
    save_jsonl(all_arxiv, os.path.join(RAW, "arxiv_large.jsonl"))
    print("arXiv unique:", len(all_arxiv))

    with open(os.path.join(RAW, "queries_large.json"), "w", encoding="utf-8") as f:
        json.dump(log, f, ensure_ascii=False, indent=2)
    print("TOTAL:", len(all_epmc) + len(all_arxiv))


if __name__ == "__main__":
    main()
