"""Reads the shared list of every launch and answers, for one row's moment:

- creator_: what this coin's creator launched before it, and how many of those had taken off by then.
- trend_:   other coins launched with exactly the same ticker or name shortly before.
- meta_:    how many coins with similar names were launching around then (a meta), and how old that wave was.
- vamp_:    whether this coin copies the name of an earlier coin that had already taken off by then.

Only milestones reached before the row's moment count, so nothing here looks into the future.
"""
import csv
import math
import os
from collections import defaultdict

import numpy as np

HOUR = 3600.0
WSOL = "So11111111111111111111111111111111111111112"
SYSTEM = "11111111111111111111111111111111"  # how pump.fun's trade log names SOL
DAY = 86_400.0

COLUMNS = [
    "creator_launches_1h", "creator_launches_24h", "creator_launches_7d",
    "creator_prior_coins", "creator_prior_hit_2x", "creator_prior_hit_5x", "creator_prior_completed",
    "trend_same_ticker_1h", "trend_same_ticker_6h", "trend_same_name_6h",
    "meta_similar_1h", "meta_similar_prev_1h", "meta_similar_6h", "meta_age_s", "meta_best_similarity_6h",
    "vamp_rising_similar", "vamp_best_similarity", "vamp_target", "vamp_target_lead_s",
]


def _t(text):
    return float(text) if text not in ("", None, "<nil>") else math.nan


def key(text):
    """Names and tickers count as the same when equal apart from case and outer spaces."""
    return (text or "").strip().lower()


class LaunchIndex:
    def __init__(self, files, needed_mints, needed_creators, needed_tickers, needed_names, meta_threshold, vamp_threshold):
        """files: (launches csv, embeddings npy or None) pairs, in time order."""
        self.meta_threshold, self.vamp_threshold = meta_threshold, vamp_threshold
        created, completed, x2, x5, vectors = [], [], [], [], []
        self.pos, self.rising_mint, self.quote = {}, {}, {}
        creators = defaultdict(list)
        tickers, names = defaultdict(list), defaultdict(list)
        self.has_vectors = bool(files) and all(npy and os.path.exists(npy) for _, npy in files)
        n = 0
        for csv_path, npy in files:
            with open(csv_path, newline="", encoding="utf-8") as f:
                for r in csv.DictReader(f):
                    c, g, a, b = _t(r["created_at"]), _t(r["completed_at"]), _t(r["x2_at"]), _t(r["x5_at"])
                    created.append(c)
                    completed.append(g)
                    x2.append(a)
                    x5.append(b)
                    if r["mint"] in needed_mints:
                        self.pos[r["mint"]] = n
                        quote = r.get("quote_mint") or ""
                        self.quote[r["mint"]] = WSOL if quote == SYSTEM else quote
                    if r["creator"] and r["creator"] in needed_creators:
                        creators[r["creator"]].append((c, a, b, g))
                    if key(r["symbol"]) in needed_tickers:
                        tickers[key(r["symbol"])].append(c)
                    if key(r["name"]) in needed_names:
                        names[key(r["name"])].append(c)
                    if not (math.isnan(b) and math.isnan(g)):
                        self.rising_mint[n] = r["mint"]
                    n += 1
            if self.has_vectors:
                vectors.append(np.load(npy, mmap_mode="r"))
        self.created = np.array(created)
        self.completed, self.x2, self.x5 = np.array(completed), np.array(x2), np.array(x5)
        self.vectors = np.concatenate(vectors) if self.has_vectors else None
        if np.any(np.diff(self.created) < 0):
            raise ValueError("launches files must be in time order (each is sorted by launch time)")
        if self.has_vectors and len(self.vectors) != n:
            raise ValueError("an embeddings file doesn't match its launches file; rerun the embed step with --force")
        self.creators = {k: np.array(sorted(v)) for k, v in creators.items()}
        self.tickers = {k: np.array(sorted(v)) for k, v in tickers.items()}
        self.names = {k: np.array(sorted(v)) for k, v in names.items()}
        self.start = self.created[0] if n else math.nan

    def features(self, rows):
        """rows: dicts with coin, coin_creator, coin_created_at (datetime or None) and _t (datetime).
        Returns one dict per row, in the same order."""
        out = [dict.fromkeys(COLUMNS) for _ in rows]
        groups = defaultdict(list)
        for i, r in enumerate(rows):
            groups[r["_t"].timestamp()].append(i)
            self._creator(r, out[i])
        if self.has_vectors:
            for t, idx in groups.items():
                self._similar(t, [rows[i] for i in idx], [out[i] for i in idx])
        return out

    def _creator(self, row, out):
        t = row["_t"].timestamp()
        # Exact same ticker or name, launched before the moment (the coin itself not counted).
        own = 1 if row["coin"] in self.pos else 0
        for column, table, hours, text in (
            ("trend_same_ticker_1h", self.tickers, 1, row["coin_ticker"]),
            ("trend_same_ticker_6h", self.tickers, 6, row["coin_ticker"]),
            ("trend_same_name_6h", self.names, 6, row["coin_name"]),
        ):
            times = table.get(key(text))
            if times is None or not key(text):
                continue
            launched = row["coin_created_at"].timestamp() if row["coin_created_at"] else None
            launched_self = launched is not None and t - hours * HOUR <= launched < t
            n = int(np.searchsorted(times, t) - np.searchsorted(times, t - hours * HOUR))
            out[column] = max(0, n - (own if launched_self else 0))

        history = self.creators.get(row["coin_creator"]) if row["coin_creator"] else None
        if history is None or row["coin_created_at"] is None:
            return
        launched = row["coin_created_at"].timestamp()
        prior = history[history[:, 0] < launched]
        out["creator_launches_1h"] = int(np.sum(prior[:, 0] >= launched - HOUR))
        out["creator_launches_24h"] = int(np.sum(prior[:, 0] >= launched - DAY))
        out["creator_launches_7d"] = int(np.sum(prior[:, 0] >= launched - 7 * DAY))
        out["creator_prior_coins"] = len(prior)
        out["creator_prior_hit_2x"] = int(np.sum(prior[:, 1] < t))
        out["creator_prior_hit_5x"] = int(np.sum(prior[:, 2] < t))
        out["creator_prior_completed"] = int(np.sum(prior[:, 3] < t))

    def _similar(self, t, rows, outs):
        # Coins with neither a name nor a ticker all look alike, so they get no similarity at all.
        have = [(row, out, self.pos[row["coin"]]) for row, out in zip(rows, outs)
                if row["coin"] in self.pos and (key(row["coin_name"]) or key(row["coin_ticker"]))]
        if not have:
            return
        v = np.asarray(self.vectors[[p for _, _, p in have]], dtype=np.float32)

        # Metas: similar names among launches in the 6 hours before the moment.
        a, b = np.searchsorted(self.created, [t - 6 * HOUR, t])
        window = np.asarray(self.vectors[a:b], dtype=np.float32)
        when = self.created[a:b]
        sims = v @ window.T if len(window) else np.zeros((len(have), 0), dtype=np.float32)
        for k, (_, out, p) in enumerate(have):
            s = sims[k]
            if a <= p < b:
                s[p - a] = -1.0  # not itself
            close = s >= self.meta_threshold
            out["meta_similar_6h"] = int(close.sum())
            out["meta_similar_1h"] = int((close & (when >= t - HOUR)).sum())
            out["meta_similar_prev_1h"] = int((close & (when >= t - 2 * HOUR) & (when < t - HOUR)).sum())
            out["meta_age_s"] = round(t - when[close].min(), 1) if close.any() else None
            out["meta_best_similarity_6h"] = round(float(s.max()), 4) if len(s) else None

        # Vamps: earlier coins (launched up to a day before this one) that had taken off before
        # the moment, and how close this coin's name is to theirs.
        for k, (row, out, p) in enumerate(have):
            launched = self.created[p]
            a, b = np.searchsorted(self.created, [launched - DAY, launched])
            rose = (self.x5[a:b] < t) | (self.completed[a:b] < t)
            idx = np.arange(a, b)[rose]
            out["vamp_rising_similar"] = 0
            if not len(idx):
                continue
            s = np.asarray(self.vectors[idx], dtype=np.float32) @ v[k]
            best = int(np.argmax(s))
            out["vamp_rising_similar"] = int((s >= self.vamp_threshold).sum())
            out["vamp_best_similarity"] = round(float(s[best]), 4)
            if s[best] >= self.vamp_threshold:
                out["vamp_target"] = self.rising_mint.get(int(idx[best]), "")
                out["vamp_target_lead_s"] = round(launched - self.created[idx[best]], 1)
