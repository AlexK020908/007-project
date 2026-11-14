"""A wallet's CSV, which of its columns may be used, and the held-out part.

Columns known only after the moment (own_*, after_*) and the row's identity are never features.
Held-out time is whole weeks, as the proposal says: a random 20% of them, the same every run. With
too few weeks (the one-day trial files), whole days are used instead, then whole hours. A buy and
the coins skipped at the same moment always fall on the same side.
"""
import os
import re

import numpy as np
import pandas as pd

from project_paths import CONFIG, DATA_DIR, ENV_FILE, ROOT
FINAL = os.path.join(DATA_DIR, "final")

IDENTITY = ["wallet", "wallet_address", "decision_id", "label", "coin", "t", "t_slot", "t_place_in_block", "sample_rank"]
AFTER_PREFIXES = ("own_", "after_")
# Known only today, not at the moment: whether Codex knows the coin now mostly says whether it went on
# to trade, so it would leak the future.
NOT_FEATURES = {"info_found", "info_source"}
# Column groups that can be hidden, for the proposal's comparisons.
GROUPS = {
    "offchain": ("info_",),               # description, image, links: from outside the chain
    "copytrading": ("who_", "lead_", "waiters_"),  # who bought just before, and bots waiting on the coin
}
# Text columns too varied to hand to XGBoost directly; the agent can still use them in its code.
FREE_TEXT = {
    "coin_creator", "coin_name", "coin_ticker", "coin_uri", "info_description", "info_image_url",
    "info_twitter", "info_website", "info_telegram", "who_known_names", "who_buyers_30s",
    "who_first_buyers", "vamp_target", "coin_quote", "lead_prev_wallet", "lead_big_wallet",
}
# A buy this many slots or fewer before the wallet's counts as "right behind it" (0 = same block).
NEAR_SLOTS = 1
MIN_GROUPS = 5


def path_for(wallet):
    return os.path.join(FINAL, f"{wallet}.csv")


def load(path):
    df = pd.read_csv(path, low_memory=False, keep_default_na=True)
    df["t"] = pd.to_datetime(df["t"].str.replace(" UTC", "", regex=False), utc=True)
    df["label"] = df["label"].astype(int)
    return df.sort_values(["t", "decision_id", "label"], ascending=[True, True, False]).reset_index(drop=True)


def comparable(df):
    """The moments whose bought coin some skipped coin could have resembled. Skipped coins are drawn
    only from the launch lists, only up to the skip window, and only among coins that traded in the
    last alive_seconds. So a bought coin whose launch is not on record, that is older than every
    skipped coin, that had no trade before the moment, or that had been quiet longer than any skipped
    coin, is told apart by construction: "older than a day" or "no trades yet" would be right every
    time. Those moments are set aside from training and scoring alike. Returns (rows to keep, moments
    set aside, moments in all, the oldest skipped coin's age in seconds)."""
    age = pd.to_numeric(df["coin_age_s"], errors="coerce")
    skipped = df["label"] == 0
    cap = age[skipped].max()
    bought = df["label"] == 1
    outside = bought & (age.isna() | (age > cap))
    if "tape_trades" in df and "tape_secs_since_last_trade" in df:
        trades = pd.to_numeric(df["tape_trades"], errors="coerce").fillna(0)
        quiet = pd.to_numeric(df["tape_secs_since_last_trade"], errors="coerce")
        outside |= bought & ((trades == 0) | quiet.isna() | (quiet > quiet[skipped].max()))
    drop = set(df.loc[outside, "decision_id"])
    keep = ~df["decision_id"].isin(drop)
    return keep.to_numpy(), len(drop), int(bought.sum()), float(cap) if pd.notna(cap) else None


def prepare(wallet, seed=0, path=None):
    """The wallet's rows, its training and held-out masks, and the columns the study adds from training
    time only. Returns (df, train, holdout, unit, held groups). Moments no skipped coin could match are
    set aside first (see comparable); df.attrs says how many. path: another table of the wallet's (a
    later collection's), else its file in DATA_DIR."""
    df = load(path or path_for(wallet))
    keep, outside, moments, cap = comparable(df)
    df = df[keep].reset_index(drop=True).copy()  # one block per type, so adding columns stays fast
    df.attrs.update({"moments_set_aside": outside, "moments_in_file": moments, "oldest_skipped_s": cap})
    train, holdout, unit, held = split(df, seed=seed)
    add_leader_history(df, train)
    return df, train, holdout, unit, held


def add_leader_history(df, train):
    """lead_prev_wallet_followed / lead_big_wallet_followed: how many times, in training time, the wallet
    bought right after a buy by this same wallet (not counting the row itself). High means it seems to
    follow that wallet. Counted on training rows only, so held-out time stays unseen."""
    for out, values in leader_history(df, train).items():
        df[out] = values


LEADER_HISTORY = (("lead_prev_wallet", "lead_prev_slots_before", "lead_prev_wallet_followed"),
                  ("lead_big_wallet", "lead_big_slots_before", "lead_big_wallet_followed"))


def leader_history(df, counted):
    """{column: values}: for every row, how many rows in `counted` were buys right behind a buy by the
    same wallet (the row itself not included)."""
    out = {}
    for wallet_col, slots_col, name in LEADER_HISTORY:
        if wallet_col not in df or slots_col not in df:
            continue
        near = (pd.to_numeric(df[slots_col], errors="coerce") <= NEAR_SLOTS).to_numpy()
        hit = np.asarray(counted) & (df["label"] == 1).to_numpy() & near & df[wallet_col].notna().to_numpy()
        counts = df.loc[hit, wallet_col].value_counts()
        out[name] = df[wallet_col].map(counts).fillna(0).to_numpy() - hit.astype(int)
    return out


def known_wallets():
    """{address: name} of the known wallets in experiments/config.toml."""
    import tomllib
    with open(CONFIG, "rb") as f:
        return {k["address"]: k["name"] for k in tomllib.load(f).get("known", [])}


def period_of(timestamps, unit):
    """The held-out group (week, day or hour) each time falls in, named as split() names them."""
    freq = {"week": "W-SUN", "day": "D", "hour": "h"}[unit]
    return pd.Series(pd.to_datetime(timestamps)).dt.tz_localize(None).dt.to_period(freq).astype(str)


def feature_columns(df, hide=()):
    """Every column known before the moment, minus hidden groups."""
    hidden = tuple(p for g in hide for p in GROUPS[g])
    return [
        c for c in df.columns
        if c not in IDENTITY and c not in NOT_FEATURES and not c.startswith(AFTER_PREFIXES)
        and not (hidden and c.startswith(hidden))
    ]


def split(df, seed=0, holdout_share=0.2):
    """(train mask, holdout mask, unit): a random holdout_share of whole weeks, else days, else hours.
    A wallet whose buys bunch into a few weeks can draw weeks with almost none of them (tried: 2 of
    142); when the drawn groups hold under half the share of its moments, more groups are added in the
    same random order until they hold the share, skipping any that would take it past twice the share."""
    for unit, freq in (("week", "W-SUN"), ("day", "D"), ("hour", "h")):
        groups = df["t"].dt.tz_localize(None).dt.to_period(freq).astype(str)
        names = sorted(groups.unique())
        if len(names) >= MIN_GROUPS:
            break
    rng = np.random.default_rng(seed)
    k = max(1, int(round(holdout_share * len(names))))
    held = set(rng.choice(names, size=k, replace=False))
    ids = df["decision_id"] if "decision_id" in df else pd.Series(df.index, index=df.index)
    per_group = ids.groupby(groups).nunique()
    total, got = per_group.sum(), per_group[sorted(held)].sum()
    if got < holdout_share / 2 * total:
        for g in rng.permutation([n for n in names if n not in held]):
            if got >= holdout_share * total:
                break
            if got + per_group[g] <= 2 * holdout_share * total:
                held.add(g)
                got += per_group[g]
    holdout = groups.isin(held).to_numpy()
    return ~holdout, holdout, unit, sorted(held)


def matrix(df, columns):
    """Columns as numbers for XGBoost: numbers stay, true/false become 1/0, short lists of labels
    become categories, free text is left out (the agent's own features can use it)."""
    out = pd.DataFrame(index=df.index)
    for c in columns:
        if c in FREE_TEXT:
            continue
        s = df[c]
        if s.dtype == bool or set(s.dropna().astype(str).str.lower().unique()) <= {"true", "false"}:
            out[c] = s.astype(str).str.lower().map({"true": 1.0, "false": 0.0})
        elif pd.api.types.is_numeric_dtype(s):
            out[c] = s.astype(float)
        else:
            numeric = pd.to_numeric(s, errors="coerce")
            if numeric.notna().sum() >= 0.9 * s.notna().sum():
                out[c] = numeric
            elif s.nunique() <= 50:
                out[c] = s.astype("category")
    return out


def load_env():
    """Put keys from .env into the environment (ANTHROPIC_API_KEY for the agent)."""
    path = ENV_FILE
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    key, value = line.split("=", 1)
                    if value.strip() and not os.environ.get(key.strip()):
                        os.environ[key.strip()] = value.strip()


def records(df, columns):
    """Rows as plain dicts of the given columns (empty cells become None), for agent-written code."""
    if not columns:
        return [{} for _ in range(len(df))]
    part = df[columns].astype(object).where(df[columns].notna(), None)
    out = part.to_dict("records")
    for row in out:
        for k, v in row.items():
            if isinstance(v, np.generic):
                row[k] = v.item()
    return out


def column_meanings():
    """{column: meaning} from COLUMNS.md, for the agent's instructions."""
    meanings = {}
    with open(os.path.join(ROOT, "docs", "data_columns.md"), encoding="utf-8") as f:
        for line in f:
            if not line.startswith("| ") or line.startswith("| Column") or line.startswith("|---"):
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) < 2:
                continue
            for name in re.findall(r"[a-z][a-z0-9_]*", cells[0]):
                meanings[name] = cells[1]
    return meanings
