# -*- coding: utf-8 -*-
"""Fetch the 20 v17 papers from Europe PMC into raw JSONL.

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

PMIDS = [
    "36449413",  # lecanemab, Clarity AD
    "37459141",  # donanemab, TRAILBLAZER-ALZ 2
    "35661166",  # teclistamab, MajesTEC-1
    "36507686",  # talquetamab, MonumenTAL-1
    "36507690",  # glofitamab, DLBCL
    "37861218",  # tarlatamab, DeLLphi-301
    "30516102",  # T-DM1, KATHERINE
    "29224502",  # brentuximab vedotin, ECHELON-1
    "38055253",  # mirvetuximab, MIRASOL
    "26014293",  # T-VEC, OPTiM
    "38246194",  # mRNA-4157, KEYNOTE-942
    "36394838",  # DCVax-L, glioblastoma
    "17179052",  # agalsidase beta, Fabry
    "15126990",  # laronidase, MPS I
    "34533215",  # galsulfase, Cochrane
    "26352813",  # sebelipase alfa, ARISE
    "26529632",  # asfotase alfa, HPP
    "37768671",  # eplontersen, NEURO-TTRansform
    "38587247",  # olezarsen, FCS
    "37467498",  # zilebesiran, hypertension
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
    path = os.path.join(RAW, "curated_v17_papers.jsonl")
    with open(path, "w", encoding="utf-8") as f:
        for r in out:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print("wrote", path, len(out))


if __name__ == "__main__":
    main()
