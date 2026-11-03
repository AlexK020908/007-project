"""Shared pieces for the candidate sets: which wallets, their rows, and writing a set's side file."""
import os, tomllib

import numpy as np
import pandas as pd

from project_paths import CONFIG, DATA_DIR

FINAL = os.path.join(DATA_DIR, "final")


def config():
    with open(CONFIG, "rb") as f:
        return tomllib.load(f)


def humans():
    return [w["name"] for w in config()["wallets"] if w.get("kind") == "human" and not w.get("exclude")]


def epochs(series):
    """Moment strings ('2026-08-26 13:07:30.000 UTC') as unix seconds, whatever unit pandas stores."""
    t = pd.to_datetime(series.astype(str).str.replace(" UTC", "", regex=False), utc=True)
    return ((t - pd.Timestamp(0, tz="UTC")) // pd.Timedelta(seconds=1)).astype(np.int64)


def rows(name, columns=()):
    """The wallet's rows: decision_id, coin, t_epoch (unix seconds) and any other columns asked for."""
    cols = ["decision_id", "coin", "t"] + [c for c in columns if c not in ("decision_id", "coin", "t")]
    df = pd.read_csv(os.path.join(FINAL, f"{name}.csv"), usecols=cols, low_memory=False)
    df["t_epoch"] = epochs(df["t"])
    return df


def write(name, set_name, df, columns):
    out = df[["decision_id", "coin"] + list(columns)]
    path = os.path.join(FINAL, f"{name}_{set_name}.csv")
    out.to_csv(path, index=False)
    filled = out[list(columns)].notna().any(axis=1).mean()
    print(f"{name}: {len(out):,} rows, {filled:.0%} with any {set_name} value -> {path}", flush=True)
    return path
