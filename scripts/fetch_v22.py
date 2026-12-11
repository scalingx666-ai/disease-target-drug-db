# -*- coding: utf-8 -*-
"""Fetch the 20 v22 primary papers from Europe PMC into raw JSONL.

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
    "33779698",  # ponesimod, OPTIMUM
    "24107292",  # pitolisant, HARMONY I
    "30694576",  # solriamfetol, TONES 2
    "35065036",  # daridorexant, two phase 3 trials
    "37491938",  # zuranolone, SKYLARK
    "24183563",  # pimavanserin, Parkinson psychosis phase 3
    "31708380",  # brexpiprazole, two AAD trials
    "28446646",  # deutetrabenazine, ARM-TD
    "32865377",  # empagliflozin, EMPEROR-Reduced
    "30415628",  # icosapent ethyl, REDUCE-IT
    "38324483",  # resmetirom, MAESTRO-NASH
    "31390500",  # volanesorsen, APPROACH
    "37870973",  # selpercatinib, LIBRETTO-431
    "33207094",  # lorlatinib, CROWN
    "31665578",  # gilteritinib, ADMIRAL
    "31229240",  # pexidartinib, ENLIVEN
    "34379922",  # cabotegravir, HPTN 083
    "29211658",  # letermovir, CMV prophylaxis
    "40608864",  # marstacimab, BASIS without inhibitors
    "33789010",  # lumasiran, ILLUMINATE-A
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
    path = os.path.join(RAW, "curated_v22_papers.jsonl")
    with open(path, "w", encoding="utf-8") as f:
        for r in out:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print("wrote", path, len(out))


if __name__ == "__main__":
    main()
