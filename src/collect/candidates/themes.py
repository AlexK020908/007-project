"""F8 `themes`: what a coin's name and description are about, as numbers XGBoost can use.

- name_theme: one of 40 clusters of name embeddings (the same embeddings as the meta and vamp columns),
  learned on the week before the study window so no theme is fit to the outcome; name_theme_dist: how
  typical the name is of its cluster;
- name_cjk, name_all_caps, name_has_digit, name_has_emoji, name_words, ticker_is_name;
- desc_cjk, desc_has_link, desc_cto (community takeover), desc_community, desc_promise (burn, lock,
  airdrop, roadmap, utility, presale), desc_ai.

All from the coin's launch details, so known at the moment.

    python -m collect.candidates.themes build
"""
import argparse, glob, os, re

import numpy as np
import pandas as pd
from sklearn.cluster import MiniBatchKMeans

from project_paths import DATA_DIR
from .common import humans, rows, write

LAUNCHES = os.path.join(DATA_DIR, "launches")
K = 40
COLUMNS = ["name_theme", "name_theme_dist", "name_cjk", "name_all_caps", "name_has_digit", "name_has_emoji", "name_words",
           "ticker_is_name", "desc_cjk", "desc_has_link", "desc_cto", "desc_community", "desc_promise", "desc_ai"]
CJK = re.compile(r"[぀-ヿ㐀-鿿가-힯]")
EMOJI = re.compile(r"[\U0001F300-\U0001FAFF☀-➿]")
LINK = re.compile(r"https?://|www\.|\.com\b|t\.me/", re.I)
CTO = re.compile(r"\bcto\b|community take ?over", re.I)
COMMUNITY = re.compile(r"\bcommunity\b|\bcommunities\b", re.I)
PROMISE = re.compile(r"\bburn|\block|\bairdrop|\broadmap|\butility|\bpresale|\bstaking|\bdao\b", re.I)
AI = re.compile(r"\bai\b|\bagent\b|\bgpt\b|\bllm\b|artificial intelligence", re.I)


def week_files():
    return sorted(glob.glob(os.path.join(LAUNCHES, "launches_*.csv")))


def fit():
    first = week_files()[0]  # the week before the window
    vec = np.load(first.replace(".csv", ".npy")).astype(np.float32)
    rng = np.random.default_rng(0)
    sample = vec[rng.choice(len(vec), size=min(200_000, len(vec)), replace=False)]
    km = MiniBatchKMeans(n_clusters=K, random_state=0, batch_size=4096, n_init=3).fit(sample)
    names = pd.read_csv(first, usecols=["name"])["name"].astype(str).to_numpy()
    labels = km.predict(vec[:50_000])
    for c in range(0, K, 8):  # a few clusters by example, for the notes
        print(f"  theme c{c}: " + ", ".join(names[:50_000][labels == c][:8]), flush=True)
    return km


def embeddings_for(coins):
    """{mint: embedding} for the given coins, from the weekly launch files."""
    out = {}
    for path in week_files():
        mints = pd.read_csv(path, usecols=["mint"])["mint"].to_numpy()
        hit = np.flatnonzero(np.isin(mints, list(coins - set(out))))
        if len(hit):
            vec = np.load(path.replace(".csv", ".npy"), mmap_mode="r")
            for i in hit:
                out[mints[i]] = np.asarray(vec[i], dtype=np.float32)
    return out


def flags(text, pattern):
    return text.fillna("").astype(str).map(lambda s: int(bool(pattern.search(s))))


def build():
    km = fit()
    for name in humans():
        df = rows(name, ["coin_name", "coin_ticker", "info_description"])
        emb = embeddings_for(set(df["coin"]))
        have = df["coin"].map(lambda c: c in emb).to_numpy()
        X = np.stack([emb[c] for c in df.loc[have, "coin"]]) if have.any() else np.zeros((0, km.cluster_centers_.shape[1]))
        df["name_theme"], df["name_theme_dist"] = None, np.nan
        if len(X):
            lab = km.predict(X)
            df.loc[have, "name_theme"] = [f"c{x}" for x in lab]
            df.loc[have, "name_theme_dist"] = np.linalg.norm(X - km.cluster_centers_[lab], axis=1)
        nm, tk, de = df["coin_name"].fillna("").astype(str), df["coin_ticker"].fillna("").astype(str), df["info_description"]
        df["name_cjk"] = flags(nm, CJK)
        df["name_all_caps"] = nm.map(lambda s: int(s.isupper() and len(s) > 1))
        df["name_has_digit"] = nm.map(lambda s: int(any(ch.isdigit() for ch in s)))
        df["name_has_emoji"] = flags(nm, EMOJI)
        df["name_words"] = nm.map(lambda s: len(s.split()))
        df["ticker_is_name"] = (nm.str.lower().str.replace(r"\W", "", regex=True) == tk.str.lower().str.replace(r"\W", "", regex=True)).astype(int)
        df["desc_cjk"] = flags(de, CJK)
        df["desc_has_link"] = flags(de, LINK)
        df["desc_cto"] = flags(de, CTO)
        df["desc_community"] = flags(de, COMMUNITY)
        df["desc_promise"] = flags(de, PROMISE)
        df["desc_ai"] = flags(de, AI)
        write(name, "themes", df, COLUMNS)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("step", choices=["build"])
    ap.parse_args()
    build()


if __name__ == "__main__":
    main()
