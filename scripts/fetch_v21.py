# -*- coding: utf-8 -*-
"""Fetch the 20 v21 primary papers from Europe PMC into raw JSONL.

PubMed was the verification source; Europe PMC is used only to materialize the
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
    "36920778",  # lebrikizumab, ADvocate1/2
    "37888917",  # nemolizumab, OLYMPIA 2
    "34936739",  # spesolimab, Effisayil 1
    "37062298",  # ritlecitinib, ALLEGRO
    "37379135",  # mirikizumab, LUCENT-1/2
    "39706209",  # guselkumab, QUASAR
    "36871574",  # etrasimod, ELEVATE UC 52/12
    "34587385",  # ozanimod, True North
    "38197816",  # acoramidis, ATTRibute-CM
    "38739079",  # aficamten, SEQUOIA-HCM
    "36877098",  # sotatercept, STELLAR
    "39460694",  # atrasentan, ALIGN
    "35417638",  # mitapivat, ACTIVATE
    "38030318",  # danicopan, ALPHA
    "32891212",  # vosoritide, phase 3
    "36271471",  # palopegteriparatide, PaTHway 26-week
    "37018474",  # RSVpreF maternal, MATISSE
    "36460535",  # MVA-BN, phase 3 lot consistency
    "38091530",  # mRNA-1345, ConquerRSV
    "38964361",  # V116, STRIDE-3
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
    path = os.path.join(RAW, "curated_v21_papers.jsonl")
    with open(path, "w", encoding="utf-8") as f:
        for r in out:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print("wrote", path, len(out))


if __name__ == "__main__":
    main()
