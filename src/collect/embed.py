"""Turns every launched coin's name and ticker into an embedding: a list of numbers where coins
with similar names land close together. Metas (many similar coins at once) and vamps (copies of a
coin that's already rising) are found with these.

Uses OpenAI's text-embedding-3-small through OpenRouter (or OpenAI directly: set the url in
experiments/config.toml), shortened to `dims` numbers per coin. One file of embeddings sits next to each
launches file, row for row. About $0.02 per million words.
"""
import csv
import os
import time

import numpy as np
import requests

BATCH = 1000


def text_of(row):
    name, symbol = (row.get("name") or "").strip(), (row.get("symbol") or "").strip()
    text = f"{name} ({symbol})" if name and symbol else name or symbol
    return text[:200] or "(no name)"


class Embedder:
    def __init__(self, api_key, url, model, dims):
        if not api_key:
            raise SystemExit("OPENROUTER_API_KEY is empty in .env; the embed step needs it.")
        self.http = requests.Session()
        self.http.headers["Authorization"] = f"Bearer {api_key}"
        self.url, self.model, self.dims = url, model, dims

    def embed_file(self, launches_csv, out_npy):
        """Embed every row of a launches file into `out_npy` (float16, one row per launch)."""
        with open(launches_csv, newline="", encoding="utf-8") as f:
            texts = [text_of(r) for r in csv.DictReader(f)]
        vectors = np.zeros((len(texts), self.dims), dtype=np.float16)
        for start in range(0, len(texts), BATCH):
            vectors[start:start + BATCH] = self._embed(texts[start:start + BATCH])
            if start and start % 50_000 == 0:
                print(f"    embedded {start}/{len(texts)}")
        part = out_npy + ".part.npy"
        np.save(part, vectors)
        os.replace(part, out_npy)
        return len(texts)

    def _embed(self, texts, tries=6):
        for attempt in range(tries):
            r = self.http.post(self.url, json={"model": self.model, "input": texts, "dimensions": self.dims}, timeout=120)
            if r.status_code in (429, 500, 502, 503, 504) and attempt < tries - 1:
                time.sleep(5 * (attempt + 1))
                continue
            r.raise_for_status()
            data = sorted(r.json()["data"], key=lambda d: d["index"])
            if len(data) != len(texts):
                raise RuntimeError(f"asked for {len(texts)} embeddings, got {len(data)}")
            # If the full-length embedding comes back, its first `dims` numbers are the short
            # one (this model is built so it can be cut), once rescaled.
            out = np.array([d["embedding"][:self.dims] for d in data], dtype=np.float32)
            out /= np.linalg.norm(out, axis=1, keepdims=True) + 1e-12
            return out
