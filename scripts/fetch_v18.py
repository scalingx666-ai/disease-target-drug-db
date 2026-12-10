# -*- coding: utf-8 -*-
"""Fetch the 20 v18 papers from Europe PMC into raw JSONL.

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
    "33567185",  # semaglutide, STEP 1
    "31535829",  # dapagliflozin, DAPA-HF
    "33264825",  # finerenone, FIDELIO-DKD
    "36876740",  # bempedoic acid, CLEAR Outcomes
    "32813947",  # evinacumab, ELIPSE HoFH
    "32871100",  # mavacamten, EXPLORER-HCM
    "33979488",  # tezepelumab, NAVIGATOR
    "33891379",  # bimekizumab, BE SURE
    "34023008",  # upadacitinib, Measure Up 1/2
    "35644154",  # risankizumab, ADVANCE/MOTIVATE
    "38477987",  # iptacopan, APPLY-PNH
    "33730455",  # pegcetacoplan, PEGASUS
    "30510079",  # ravulizumab, 302 study
    "34146511",  # efgartigimod, ADAPT
    "37059507",  # rozanolixizumab, MycarinG
    "37059508",  # zilucoplan, RAISE
    "28002679",  # ocrelizumab, OPERA I/II
    "32757523",  # ofatumumab, ASCLEPIOS I/II
    "36001711",  # ublituximab, ULTIMATE I/II
    "35687757",  # sutimlimab, CADENZA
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
    path = os.path.join(RAW, "curated_v18_papers.jsonl")
    with open(path, "w", encoding="utf-8") as f:
        for r in out:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print("wrote", path, len(out))


if __name__ == "__main__":
    main()
