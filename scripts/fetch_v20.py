# -*- coding: utf-8 -*-
"""Fetch the 20 v20 primary papers from Europe PMC into raw JSONL.

PubMed is the verification source; Europe PMC is used only to materialize the
structured abstract and metadata already indexed there.
"""

import json
import os
import time
import urllib.parse

from fetch_large import curl

BASE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(BASE, "raw")
os.makedirs(RAW, exist_ok=True)

PMIDS = [
    "25199059",  # mepolizumab, MENSA
    "27609406",  # benralizumab, CALIMA
    "25046337",  # omalizumab, ASTERIA I
    "33971155",  # voclosporin, AURORA 1
    "35235726",  # nirsevimab, MELODY
    "38310910",  # R21/Matrix-M, phase 3
    "37321235",  # VLA1553, phase 3
    "30184455",  # baloxavir, CAPSTONE-1
    "23121377",  # tolvaptan, TEMPO 3:4
    "32212518",  # luspatercept, BELIEVE
    "30625070",  # caplacizumab, HERCULES
    "31340089",  # roxadustat, non-dialysis CKD
    "29171818",  # fremanezumab, HALO CM
    "34407343",  # atogepant, ADVANCE
    "31913424",  # lumateperone, schizophrenia
    "31628698",  # cariprazine, bipolar I depression
    "27959607",  # ustekinumab, UNITI
    "23964932",  # vedolizumab, GEMINI 1
    "33137293",  # setmelanotide, POMC/LEPR deficiency
    "31104833",  # burosumab, XLH phase 3
]


def fetch(pmid):
    q = f"EXT_ID:{pmid} AND SRC:MED"
    url = (
        "https://www.ebi.ac.uk/europepmc/webservices/rest/search?"
        "format=json&resultType=core&pageSize=5&query="
        + urllib.parse.quote(q)
    )
    last = None
    for attempt in range(1, 5):
        try:
            data = json.loads(curl(url, timeout=90))
            recs = data.get("resultList", {}).get("result", [])
            if not recs:
                raise ValueError("no record")
            rec = recs[0]
            journal = (
                ((rec.get("journalInfo") or {}).get("journal") or {}).get("title")
                or ((rec.get("journalInfo") or {}).get("journal") or {}).get("medlineAbbreviation")
                or ""
            )
            rec["_journal_title"] = journal
            if not rec.get("pmid"):
                raise ValueError("missing pmid")
            return rec
        except Exception as e:
            last = e
            print(f"{pmid} retry {attempt}/4: {type(e).__name__}: {e}")
            time.sleep(3 * attempt)
    raise RuntimeError(f"failed: {pmid}: {last}")


def main():
    out = []
    for pmid in PMIDS:
        rec = fetch(pmid)
        out.append(rec)
        print(pmid, rec.get("pubYear"), rec.get("_journal_title"), (rec.get("title") or "")[:100], len(rec.get("abstractText") or ""))
        time.sleep(0.5)
    path = os.path.join(RAW, "curated_v20_papers.jsonl")
    with open(path, "w", encoding="utf-8") as f:
        for r in out:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print("wrote", path, len(out))


if __name__ == "__main__":
    main()
