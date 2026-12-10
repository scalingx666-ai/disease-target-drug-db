# -*- coding: utf-8 -*-
"""Fetch the 20 v16 papers from Europe PMC into raw JSONL.

PubMed MCP is the verification source; Europe PMC is used only to materialize
the structured abstract and metadata already indexed there.
"""

import json
import os
import time
import urllib.parse

from fetch_large import curl

BASE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(BASE, "raw")

PMIDS = [
    "34175021",  # ciltacabtagene, CARTITUDE-1
    "36600653",  # lifileucel, C-144-01
    "38554725",  # afamitresgene, SPEARHEAD-1
    "17602732",  # bivalent HPV vaccine, PATRICIA
    "33378609",  # mRNA-1273, COVE
    "33301246",  # BNT162b2, C4591001
    "25916341",  # recombinant zoster vaccine, ZOE-50
    "20818862",  # sipuleucel-T, IMPACT
    "25812601",  # imiglucerase, Cochrane
    "38425665",  # alglucosidase alfa, meta-analysis
    "26845288",  # idursulfase, Cochrane
    "25284089",  # elosulfase alfa, STRIVE
    "23863050",  # radium-223, ALSYMPCA
    "37096495",  # FMT, Cochrane
    "22443478",  # TAVR, PARTNER
    "11794191",  # LVAD, REMATCH
    "27232073",  # cochlear implant, systematic review
    "28697252",  # CPAP, meta-analysis
    "36757706",  # allogeneic HCT, AML
    "40544428",  # zimislecel, VX-880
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
        print(pmid, rec.get("pubYear"), rec.get("_journal_title"), (rec.get("title") or "")[:80], len(rec.get("abstractText") or ""))
        time.sleep(0.5)
    path = os.path.join(RAW, "curated_v16_papers.jsonl")
    with open(path, "w", encoding="utf-8") as f:
        for r in out:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print("wrote", path, len(out))


if __name__ == "__main__":
    main()
