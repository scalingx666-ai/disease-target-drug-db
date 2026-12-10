# -*- coding: utf-8 -*-
"""Lightweight seen-paper index: hashed TF-IDF vectors + cosine similarity.

This is intentionally dependency-light: no FAISS, no sentence-transformers,
no network calls.  It is a *dedupe filter* for the corpus builder, not a
semantic search engine.
"""

import hashlib
import json
import math
import os
import pickle
import re
from collections import Counter

import numpy as np
from scipy import sparse

DIM = 1 << 16  # 65,536 hashed dimensions; sparse, so the file stays small.
STOPWORDS = {
    "the", "and", "for", "with", "from", "that", "this", "are", "was", "were",
    "has", "have", "had", "not", "but", "its", "their", "into", "using", "used",
    "can", "may", "our", "these", "those", "than", "then", "also", "such",
    "which", "who", "whom", "will", "would", "could", "should", "been", "being",
    "more", "most", "some", "any", "all", "both", "each", "other", "among",
    "between", "within", "without", "after", "before", "during", "under",
    "over", "about", "against", "through", "during", "into", "onto", "upon",
    "study", "studies", "results", "result", "conclusion", "conclusions",
    "background", "methods", "method", "objective", "aim", "aims", "here",
    "we", "our", "they", "them", "it", "is", "of", "to", "in", "on", "by",
    "as", "at", "or", "an", "a", "be", "this", "these", "those", "may",
}


def norm_title(s):
    s = (s or "").lower()
    s = re.sub(r"<[^>]+>", " ", s)
    s = re.sub(r"[^a-z0-9]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def tokens(text):
    text = (text or "").lower()
    text = re.sub(r"<[^>]+>", " ", text)
    words = [w for w in re.findall(r"[a-z0-9]+", text) if len(w) > 2 and w not in STOPWORDS]
    # Unigrams + bigrams; bigrams capture "drug repurposing", "base editing", etc.
    grams = words + [f"{a}_{b}" for a, b in zip(words, words[1:])]
    return grams


def hash_token(tok):
    return int(hashlib.md5(tok.encode("utf-8")).hexdigest()[:8], 16) % DIM


def doc_text(rec):
    title = rec.get("title") or ""
    abstract = rec.get("abstract") or ""
    # Title repeated to give it more weight.
    return f"{title} {title} {abstract}"


def vectorize(rec):
    counts = Counter(hash_token(t) for t in tokens(doc_text(rec)))
    if not counts:
        return sparse.csr_matrix((1, DIM), dtype=np.float32)
    cols = np.fromiter(counts.keys(), dtype=np.int32)
    vals = np.fromiter((1.0 + math.log(c) for c in counts.values()), dtype=np.float32)
    return sparse.csr_matrix((vals, (np.zeros_like(cols), cols)), shape=(1, DIM))


def build_index(papers, out_dir, dim=DIM):
    """papers: list of dicts with paper_id/title/abstract/doi/pmid/arxiv_id."""
    global DIM
    DIM = dim
    os.makedirs(out_dir, exist_ok=True)

    # First pass: token counts per document (bucketed).
    doc_counts = []
    df = np.zeros(DIM, dtype=np.int32)
    for rec in papers:
        counts = Counter(hash_token(t) for t in tokens(doc_text(rec)))
        doc_counts.append(counts)
        for col in counts:
            df[col] += 1

    n = len(papers)
    idf = np.log((1.0 + n) / (1.0 + df)) + 1.0

    rows, cols, vals = [], [], []
    for i, counts in enumerate(doc_counts):
        if not counts:
            continue
        cs = np.fromiter(counts.keys(), dtype=np.int32)
        raw = np.fromiter((1.0 + math.log(c) for c in counts.values()), dtype=np.float32)
        w = raw * idf[cs].astype(np.float32)
        norm = float(np.linalg.norm(w))
        if norm == 0:
            continue
        rows.extend([i] * len(cs))
        cols.extend(cs.tolist())
        vals.extend((w / norm).tolist())

    matrix = sparse.csr_matrix((np.asarray(vals, dtype=np.float32), (rows, cols)), shape=(n, DIM))
    matrix.sort_indices()

    ids = [p["paper_id"] for p in papers]
    exact_doi = {}
    exact_pmid = {}
    exact_arxiv = {}
    exact_title = {}
    for p in papers:
        pid = p["paper_id"]
        if p.get("doi"):
            exact_doi[str(p["doi"]).lower()] = pid
        if p.get("pmid"):
            exact_pmid[str(p["pmid"])] = pid
        if p.get("arxiv_id"):
            exact_arxiv[str(p["arxiv_id"])] = pid
        t = norm_title(p.get("title"))
        if t:
            exact_title.setdefault(t, pid)

    sparse.save_npz(os.path.join(out_dir, "matrix.npz"), matrix)
    np.save(os.path.join(out_dir, "idf.npy"), idf)
    with open(os.path.join(out_dir, "paper_ids.json"), "w", encoding="utf-8") as f:
        json.dump(ids, f, ensure_ascii=False)
    meta = {
        "n": n,
        "dim": DIM,
        "threshold": 0.90,
        "exact_doi": exact_doi,
        "exact_pmid": exact_pmid,
        "exact_arxiv": exact_arxiv,
        "exact_title": exact_title,
    }
    with open(os.path.join(out_dir, "meta.json"), "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False)
    print(f"built index: {n} papers, dim={DIM}, nnz={matrix.nnz}, dir={out_dir}")
    return matrix, ids, meta


class SeenIndex:
    def __init__(self, out_dir):
        self.dir = out_dir
        global DIM
        self.matrix = sparse.load_npz(os.path.join(out_dir, "matrix.npz"))
        self.idf = np.load(os.path.join(out_dir, "idf.npy"))
        with open(os.path.join(out_dir, "paper_ids.json"), encoding="utf-8") as f:
            self.ids = json.load(f)
        with open(os.path.join(out_dir, "meta.json"), encoding="utf-8") as f:
            self.meta = json.load(f)
        self.threshold = float(self.meta.get("threshold", 0.90))
        self.dim = int(self.meta.get("dim", DIM))
        DIM = self.dim

    def _vec(self, rec):
        counts = Counter(hash_token(t) for t in tokens(doc_text(rec)))
        if not counts:
            return sparse.csr_matrix((1, self.dim), dtype=np.float32)
        cs = np.fromiter(counts.keys(), dtype=np.int32)
        raw = np.fromiter((1.0 + math.log(c) for c in counts.values()), dtype=np.float32)
        vals = raw * self.idf[cs].astype(np.float32)
        norm = float(np.linalg.norm(vals))
        if norm:
            vals = vals / norm
        return sparse.csr_matrix((vals, (np.zeros_like(cs), cs)), shape=(1, self.dim))

    def _exact_check(self, rec):
        doi = (rec.get("doi") or "").lower()
        pmid = str(rec.get("pmid") or "")
        arxiv = str(rec.get("arxiv_id") or "")
        title = norm_title(rec.get("title"))
        if doi and doi in self.meta.get("exact_doi", {}):
            return True, "exact_doi", 1.0, self.meta["exact_doi"][doi]
        if pmid and pmid in self.meta.get("exact_pmid", {}):
            return True, "exact_pmid", 1.0, self.meta["exact_pmid"][pmid]
        if arxiv and arxiv in self.meta.get("exact_arxiv", {}):
            return True, "exact_arxiv", 1.0, self.meta["exact_arxiv"][arxiv]
        if title and title in self.meta.get("exact_title", {}):
            return True, "exact_title", 1.0, self.meta["exact_title"][title]
        return None

    def check(self, rec):
        r = self._exact_check(rec)
        if r:
            return r
        vec = self._vec(rec)
        if vec.nnz == 0 or self.matrix.shape[0] == 0:
            return False, "empty", 0.0, ""
        scores = (self.matrix @ vec.T).toarray().ravel()
        j = int(scores.argmax())
        score = float(scores[j])
        if score >= self.threshold:
            return True, "vector", score, self.ids[j]
        return False, "new", score, self.ids[j]

    def check_batch(self, records):
        """Return [(is_dup, reason, score, match_id), ...] for a batch.

        This avoids one sparse matrix-vector product per record; the sparse
        matrix-matrix product is substantially faster for 500-1000 records.
        """
        results = [None] * len(records)
        pending = []
        pending_idx = []
        for i, rec in enumerate(records):
            exact = self._exact_check(rec)
            if exact:
                results[i] = exact
            else:
                pending.append(rec)
                pending_idx.append(i)
        if not pending or self.matrix.shape[0] == 0:
            return results
        q = sparse.vstack([self._vec(r) for r in pending], format="csr")
        scores = (self.matrix @ q.T).toarray()
        best = scores.argmax(axis=0)
        maxs = scores.max(axis=0)
        for j, i in enumerate(pending_idx):
            score = float(maxs[j])
            match = self.ids[int(best[j])]
            if score >= self.threshold:
                results[i] = (True, "vector", score, match)
            else:
                results[i] = (False, "new", score, match)
        return results

    def add_many(self, records):
        """Append records to the in-memory index (not persisted)."""
        vecs = [self._vec(r) for r in records]
        if not vecs:
            return
        self.matrix = sparse.vstack([self.matrix] + vecs, format="csr")
        self.ids.extend([r["paper_id"] for r in records])
        for r in records:
            if r.get("doi"):
                self.meta.setdefault("exact_doi", {})[str(r["doi"]).lower()] = r["paper_id"]
            if r.get("pmid"):
                self.meta.setdefault("exact_pmid", {})[str(r["pmid"])] = r["paper_id"]
            if r.get("arxiv_id"):
                self.meta.setdefault("exact_arxiv", {})[str(r["arxiv_id"])] = r["paper_id"]
            t = norm_title(r.get("title"))
            if t:
                self.meta.setdefault("exact_title", {}).setdefault(t, r["paper_id"])


def load_papers_from_db(db_path):
    import sqlite3
    con = sqlite3.connect(db_path)
    con.row_factory = sqlite3.Row
    rows = con.execute("SELECT paper_id, title, abstract, doi, pmid, arxiv_id FROM papers").fetchall()
    con.close()
    return [dict(r) for r in rows]


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", default=os.path.join(os.path.dirname(__file__), "disease_target_drug_v3.db"))
    ap.add_argument("--out", default=os.path.join(os.path.dirname(__file__), "seen_index"))
    args = ap.parse_args()
    papers = load_papers_from_db(args.db)
    build_index(papers, args.out)
