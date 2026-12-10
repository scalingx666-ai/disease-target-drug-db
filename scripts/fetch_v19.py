# -*- coding: utf-8 -*-
"""Fetch the 20 v19 primary papers from Europe PMC into raw JSONL.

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
    "23084240",  # aflibercept, VIEW 1/2
    "35085502",  # faricimab, TENAYA/LUCERNE
    "32882310",  # avacincaptad pegol, GATHER1
    "22330964",  # ranibizumab, RISE/RIDE
    "36791160",  # RSVPreF3 OA, AReSVi-006
    "25693011",  # 9-valent HPV vaccine
    "34940806",  # PCV20, pivotal phase 3
    "31693803",  # TAK-003, TIDES
    "35172054",  # nirmatrelvir/ritonavir, EPIC-HR
    "32445440",  # remdesivir, ACTT-1 final
    "32212519",  # fostemsavir, BRIGHTE
    "35544387",  # lenacapavir, CAPELLA
    "29171821",  # erenumab, STRIVE
    "31311674",  # rimegepant, phase 3
    "31109201",  # esketamine, TRANSFORM-2
    "28320223",  # valbenazine, KINECT 3
    "32222134",  # vericiguat, VICTORIA
    "33185990",  # omecamtiv mecarbil, GALACTIC-HF
    "37931634",  # sparsentan, PROTECT 2-year
    "31851795",  # anifrolumab, TULIP-2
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
        print(pmid, rec.get("pubYear"), rec.get("_journal_title"), (rec.get("title") or "")[:90], len(rec.get("abstractText") or ""))
        time.sleep(0.5)
    path = os.path.join(RAW, "curated_v19_papers.jsonl")
    with open(path, "w", encoding="utf-8") as f:
        for r in out:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print("wrote", path, len(out))


if __name__ == "__main__":
    main()
