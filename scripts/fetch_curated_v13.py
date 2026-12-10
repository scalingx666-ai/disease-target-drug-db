# -*- coding: utf-8 -*-
"""Fetch the 12 PubMed-verified clinical-translation papers into the local
corpus format. The PubMed connector is the verification source; Europe PMC is
used only for the structured full abstract and metadata already indexed there.
"""
import json
import os
import time
import urllib.parse

from fetch_large import curl, parse_epmc

BASE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(BASE, "raw")

PMIDS = [
    "30145929",  # tafamidis, ATTR-ACT
    "39213194",  # vutrisiran, HELIOS-B
    "29972753",  # patisiran, APOLLO
    "33626251",  # risdiplam, FIREFISH
    "30480729",  # lanadelumab, HELP
    "36543533",  # migalastat, long-term phase 3
    "25812600",  # sapropterin, Cochrane review
    "31050279",  # eculizumab, PREVENT
    "36007597",  # nedosiran, PHYOX2
    "31697873",  # elexacaftor/tezacaftor/ivacaftor
    "27613521",  # everolimus, EXIST-3
    "29710166",  # lonafarnib, HGPS observational cohort
]


def fetch(pmid):
    q = f"EXT_ID:{pmid} AND SRC:MED"
    url = (
        "https://www.ebi.ac.uk/europepmc/webservices/rest/search?"
        "format=json&resultType=core&pageSize=5&query="
        + urllib.parse.quote(q)
    )
    for attempt in range(1, 4):
        try:
            data = json.loads(curl(url, timeout=120))
            recs = data.get("resultList", {}).get("result", [])
            if not recs:
                raise ValueError("no record")
            rec = parse_epmc(recs[0])
            if not rec:
                raise ValueError("parse failed")
            rec["query_tags"] = ["C_v13_pubmed_clinical"]
            rec["paper_id"] = f"pmid:{pmid}"
            rec["dedupe_score"] = 0.0
            rec["dedupe_reason"] = "curated_pubmed"
            return rec
        except Exception as e:
            print(f"{pmid} retry {attempt}/3: {type(e).__name__}: {e}")
            time.sleep(2 * attempt)
    raise RuntimeError(f"failed: {pmid}")


def main():
    out = []
    for pmid in PMIDS:
        rec = fetch(pmid)
        out.append(rec)
        print(pmid, rec["year"], rec["journal"], rec["title"][:80], len(rec["abstract"]))
        time.sleep(0.4)
    path = os.path.join(RAW, "curated_v13_papers.jsonl")
    with open(path, "w", encoding="utf-8") as f:
        for r in out:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print("wrote", path, len(out))


if __name__ == "__main__":
    main()
