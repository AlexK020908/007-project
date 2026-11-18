"""The agent's exploring tools, and the base the agent's own tools (tools2.py) build on. Everything the
agent sees comes from the training part of the data: held-out time is never loaded here, and it is scored
only by `judge`, after the agent finishes. train_xgb and evaluate here are the earlier, simpler form
(yes/no rules, --version 1); tools2.py replaces them with the ones the agent uses.

- compare:         for any columns, the share of buys vs the share of skipped coins with each value.
- leaders:         who the wallet copies: other wallets' big buys it bought right after, against big buys in general.
- sample_examples: show some rows, bought or skipped, optionally only those a rule says yes to.
- add_feature:     add a column computed by a small Python function; returns how it differs
                   between bought and skipped coins.
- train_xgb:       XGBoost on the training part (cross-validated): how predictable the buys are,
                   and which columns matter most.
- evaluate:        score a playbook (a list of rules) on the training part; `final=true` submits it.

Every call is logged, and the features and rules are saved, so a run can be replayed and audited.
"""
import json
import keyword
import os
import time

import numpy as np
import pandas as pd

from . import data, sandbox, scorekeeper

MAX_SAMPLE = 25
MAX_RULES = 12
MAX_COMPARE = 15
# Above this many rows, agent code must name the columns it reads (row.get('name')): handing every
# column of every row to it would be too slow.
ALL_COLUMNS_LIMIT = 20000
TEXT_LIMIT = 100
DEFAULT_VIEW = [
    "coin_name", "coin_ticker", "coin_age_s", "coin_launch_host", "coin_quote", "coin_mayhem",
    "tape_trades", "tape_buyers", "tape_sol_in", "tape_sol_in_30s", "tape_mcap_sol", "tape_change_30s",
    "tape_curve_progress", "holders", "holders_top10_share", "holders_creator_share", "launch_snipers",
    "launch_dev_buy_sol", "launch_buys_5s", "who_known_names", "who_buyers_30s", "waiters_failed_txs",
    "creator_launches_24h", "creator_prior_hit_2x", "creator_prior_completed", "trend_same_ticker_6h",
    "meta_similar_1h", "vamp_rising_similar", "habit_buys_1h", "habit_median_buy_sol_20",
    "info_twitter_kind", "info_description",
]


class Study:
    def __init__(self, wallet, hide=(), seed=0, state_path=None, log_path=None):
        df, train, _, self.unit, held = data.prepare(wallet, seed)
        self.wallet, self.held = wallet, set(held)
        self.columns = data.feature_columns(df, hide)
        # The held-out part is dropped right here, and hidden columns with it.
        self.df = df.loc[train, ["t", "decision_id", "label"] + self.columns].reset_index(drop=True)
        # Each training row's coin, kept apart: the agent never sees an address, but similar_launches
        # needs it to find the coin in the launch index.
        self._coins = df.loc[train, "coin"].reset_index(drop=True).to_numpy()
        self.labels = self.df["label"].to_numpy()
        self.view = [c for c in DEFAULT_VIEW if c in self.columns]
        self.features = {}  # name -> {"code", "description"}
        self.state_path, self.log_path = state_path, log_path
        self.state = {"wallet": wallet, "hide": list(hide), "seed": seed, "features": [], "last_rules": None, "final_rules": None}
        self._save()

    def available(self):
        return self.columns + list(self.features)

    def run_code(self, code, func, idx=None):
        """Run agent code on the training rows (or those at idx), giving it only the columns it reads.
        Returns (values, problem, unknown column names)."""
        available = self.available()
        reads = sandbox.columns_read(code, func)
        if reads is None:
            if len(self.df) > ALL_COLUMNS_LIMIT:
                raise ValueError("on this much data, read columns as row.get('column_name') with each name written out")
            reads = available
        unknown = [c for c in reads if c not in available]  # including the answer: label is never given
        frame = self.df if idx is None else self.df.iloc[idx]
        values, problem = sandbox.run(code, func, data.records(frame, [c for c in reads if c in available]))
        if values is not None and len(values) != len(frame):
            raise ValueError(f"got {len(values)} values for {len(frame)} rows")
        return values, problem, unknown

    # Called by the MCP server: runs a tool, logs it, returns JSON text.
    def call(self, tool, **args):
        started = time.time()
        try:
            result = getattr(self, tool)(**args)
        except ValueError as e:
            result = {"error": str(e)}
        except Exception as e:  # noqa: BLE001 - any failure goes back to the agent as a message
            result = {"error": f"{type(e).__name__}: {e}"}
        text = json.dumps(result, default=_plain, ensure_ascii=False)
        if self.log_path:
            with open(self.log_path, "a", encoding="utf-8") as f:
                f.write(json.dumps({"at": round(started, 3), "seconds": round(time.time() - started, 2), "tool": tool,
                                    "args": args, "result": text[:4000]}, default=_plain, ensure_ascii=False) + "\n")
        return text

    def sample_examples(self, n=8, label=None, where=None, columns=None, seed=None):
        n = max(1, min(int(n), MAX_SAMPLE))
        idx = np.arange(len(self.df))
        if label is not None:
            idx = idx[self.labels[idx] == int(label)]
        if where and len(idx):
            fired, problem, _ = self.run_code(where, "rule", idx)
            if fired is None:
                raise ValueError(f"`where` rule failed: {problem}")
            idx = idx[np.array([bool(v) for v in fired], dtype=bool)]
        chosen = sorted(np.random.default_rng(seed).choice(idx, size=min(n, len(idx)), replace=False)) if len(idx) else []
        cols = [c for c in (columns or self.view + list(self.features)) if c in self.df.columns and c in self.available()]
        unknown = [c for c in (columns or []) if c not in cols]
        rows = data.records(self.df.iloc[chosen], cols) if len(chosen) else []
        examples = [{"label": int(self.labels[i]), "moment": str(self.df.at[i, "t"]), **{c: _short(v) for c, v in r.items()}}
                    for i, r in zip(chosen, rows)]
        return {"matching_rows": int(len(idx)), "shown": len(examples), "unknown_columns": unknown, "examples": examples}

    def similar_launches(self, n=5, label=None, where=None, hours=6, top=8, seed=None):
        """Example rows, each beside the launches most like it by name launched in the `hours` before
        its moment (never after), from the launch index in Qdrant: their names, how long before the
        moment, how alike (cosine, 0 to 1), and whether they had reached 5x or finished their curve by
        then. For metas (many alike at once) and vamps (a copy of a coin that took off)."""
        from collect import qdrant_index
        n, top = max(1, min(int(n), 10)), max(1, min(int(top), 20))
        hours = max(0.1, min(float(hours), 48.0))
        idx = np.arange(len(self.df))
        if label is not None:
            idx = idx[self.labels[idx] == int(label)]
        if where and len(idx):
            fired, problem, _ = self.run_code(where, "rule", idx)
            if fired is None:
                raise ValueError(f"`where` rule failed: {problem}")
            idx = idx[np.array([bool(v) for v in fired], dtype=bool)]
        chosen = sorted(np.random.default_rng(seed).choice(idx, size=min(n, len(idx)), replace=False)) if len(idx) else []
        try:
            qc = qdrant_index.client()
            url, coll, _ = qdrant_index.settings()
            qc.get_collection(coll)
        except Exception as e:  # noqa: BLE001 - the index is optional; say so plainly
            raise ValueError(f"the launch index (Qdrant) is not reachable: {type(e).__name__}")
        examples = []
        for i in chosen:
            moment = self.df.at[i, "t"]
            got = qdrant_index.similar(self._coins[i], moment.timestamp(), hours, top, qc=qc, name=coll)
            if got is None:
                continue
            for s in got["similar"]:
                s.pop("mint", None)  # no addresses for the agent
            examples.append({"label": int(self.labels[i]), "moment": str(moment), "name": got["name"],
                             "symbol": got["symbol"], "similar_before": got["similar"]})
        return {"matching_rows": int(len(idx)), "shown": len(examples), "hours": hours, "examples": examples}

    def leaders(self, top=20):
        """Who the wallet copies, on training time: every buy of 0.5+ SOL by another wallet, and whether
        this wallet bought the same coin right after (same or next block)."""
        from collect.build import copy_table, read_csv
        path = os.path.join(data.FINAL, f"{self.wallet}_leader_hours.csv")
        rows = read_csv(path) if os.path.exists(path) else []
        if not rows:
            raise ValueError("no leaders data for this wallet yet (the collector's leaders step)")
        groups = data.period_of(pd.to_numeric(pd.Series([r["hour"] for r in rows])).astype("int64") * 10**9, self.unit)
        rows = [r for r, g in zip(rows, groups) if g not in self.held]
        overall, sizes, leaders = copy_table(rows, data.known_wallets())
        top = max(1, min(int(top), 50))
        return {
            "how_to_read": "follow_rate: of that wallet's big buys, the share this wallet bought right after. "
                           "lift: that rate against all big buys (1 = no more than any big buyer). A few wallets "
                           "with high lift means it follows a list; similar rates for everyone, rising with "
                           "size, means it reacts to any big buy.",
            "all_big_buys": overall,
            "by_size_and_place": sizes,
            "wallets_followed_at_least_once": len(leaders),
            "leaders": leaders[:top],
        }

    def compare(self, columns, where=None):
        """For each column: the share of buys and the share of skipped coins with each value (numbers in
        four ranges, or zero and three ranges when zeros are common)."""
        if isinstance(columns, str):
            columns = [columns]
        if not columns or len(columns) > MAX_COMPARE:
            raise ValueError(f"give 1 to {MAX_COMPARE} columns")
        idx = np.arange(len(self.df))
        if where:
            fired, problem, _ = self.run_code(where, "rule")
            if fired is None:
                raise ValueError(f"`where` rule failed: {problem}")
            idx = idx[np.array([bool(v) for v in fired], dtype=bool)]
        labels = self.labels[idx]
        out = {}
        for c in columns:
            if c not in self.available():
                out[c] = {"error": "unknown column"}
                continue
            col = self.df[c].iloc[idx].reset_index(drop=True)
            out[c] = compare_values(col.astype(object).where(col.notna(), None), labels)
        return {"rows": int(len(idx)), "buys": int(labels.sum()), "skipped": int(len(labels) - labels.sum()), "columns": out}

    def add_feature(self, name, code, description=""):
        if not name.isidentifier() or keyword.iskeyword(name) or name.startswith("_"):
            raise ValueError("name must be a plain identifier, like hot_last_30s")
        if name in self.columns:
            raise ValueError(f"{name} is already a column")
        values, problem, unknown = self.run_code(code, "feature")
        if values is None:
            raise ValueError(f"feature failed: {problem}")
        self.df[name] = pd.Series(values, dtype=object)
        self.features[name] = {"code": code, "description": description}
        self.state["features"] = [{"name": k, **v} for k, v in self.features.items()]
        self._save()
        out = {"added": name, "warning": problem, **describe(pd.Series(values, dtype=object), self.labels)}
        if unknown:
            out["unknown_columns"] = f"{unknown} don't exist, so row.get() gave None for them"
        return out

    def train_xgb(self, columns=None):
        from . import baseline
        use = [c for c in (columns or self.available()) if c in self.available()]
        history = [name for _, _, name in data.LEADER_HISTORY if name in use]
        X = data.matrix(self.df, [c for c in use if c not in history])
        folds = _folds(self.df, self.unit)
        scores = np.zeros(len(X))
        gains = {}
        for k in range(folds.max() + 1):
            test = folds == k
            if self.labels[~test].sum() == 0 or test.sum() == 0:
                continue
            Xk = X
            if history:
                # Who it followed before is counted on this fold's training rows only.
                Xk = X.copy()
                for name, values in data.leader_history(self.df, ~test).items():
                    if name in history:
                        Xk[name] = values
            model = baseline.fit(Xk[~test], self.labels[~test])
            scores[test] = model.predict_proba(Xk[test])[:, 1]
            for c, g in model.get_booster().get_score(importance_type="gain").items():
                gains[c] = gains.get(c, 0) + g
        total = sum(gains.values()) or 1
        top = sorted(((g / total, c) for c, g in gains.items()), reverse=True)[:15]
        return {
            "cross_validated_on": f"{folds.max() + 1} folds of the training part",
            "scores": scorekeeper.ranking_scores(scores, self.labels, self.df["decision_id"].to_numpy()),
            "top_columns": [{"column": c, "share_of_gain": round(s, 4)} for s, c in top],
        }

    def evaluate(self, rules, final=False):
        if not isinstance(rules, list) or not rules:
            raise ValueError("rules must be a non-empty list of {name, description, code}")
        if len(rules) > MAX_RULES:
            raise ValueError(f"at most {MAX_RULES} rules")
        fired, problems = {}, {}
        for r in rules:
            if not isinstance(r, dict) or not r.get("name") or not r.get("code"):
                raise ValueError("each rule needs a name and code")
            values, problem, unknown = self.run_code(r["code"], "rule")
            if values is None:
                raise ValueError(f"rule {r['name']} failed: {problem}")
            fired[r["name"]] = values
            if problem or unknown:
                problems[r["name"]] = problem or f"{unknown} don't exist, so row.get() gave None for them"
        clean = [{"name": r["name"], "description": r.get("description", ""), "code": r["code"]} for r in rules]
        self.state["last_rules"] = clean
        if final:
            self.state["final_rules"] = clean
        self._save()
        result = scorekeeper.playbook_scores(fired, self.labels)
        result["scored_on"] = "training part only"
        result["submitted"] = bool(final)
        if problems:
            result["warnings"] = problems
        return result

    def _save(self):
        if self.state_path:
            with open(self.state_path, "w", encoding="utf-8") as f:
                json.dump(self.state, f, indent=2, ensure_ascii=False)


def describe(values, labels):
    """How a feature differs between bought and skipped coins (training part)."""
    labels = np.asarray(labels)
    out = {"filled_share": round(float(values.notna().mean()), 3)}
    numeric = pd.to_numeric(values.map(lambda v: float(v) if isinstance(v, bool) else v), errors="coerce")
    if numeric.notna().sum() >= 0.9 * max(1, values.notna().sum()) and numeric.notna().any():
        b, s = numeric[labels == 1], numeric[labels == 0]
        out["bought"] = {"mean": _r(b.mean()), "median": _r(b.median())}
        out["skipped"] = {"mean": _r(s.mean()), "median": _r(s.median())}
        mask = numeric.notna().to_numpy()
        if 0 < labels[mask].sum() < mask.sum():
            from sklearn.metrics import roc_auc_score
            auc = roc_auc_score(labels[mask], numeric[mask])
            out["auc_alone"] = _r(max(auc, 1 - auc))
            out["bought_coins_are"] = "higher" if auc >= 0.5 else "lower"
    else:
        table = pd.DataFrame({"v": values.astype(str), "y": labels}).groupby("v")["y"].agg(["count", "mean"])
        top = table.sort_values("count", ascending=False).head(8)
        out["top_values"] = [{"value": _short(v), "rows": int(r["count"]), "share_bought": _r(r["mean"])} for v, r in top.iterrows()]
    return out


def compare_values(values, labels):
    """Groups of a column's values, each with its share of buys, share of skipped coins, and the
    share of its rows that were bought."""
    labels = np.asarray(labels)
    nb, ns = max(1, int(labels.sum())), max(1, int(len(labels) - labels.sum()))
    numeric = pd.to_numeric(values.map(lambda v: float(v) if isinstance(v, bool) else v), errors="coerce")
    is_number = numeric.notna().sum() >= 0.9 * max(1, values.notna().sum()) and numeric.nunique() > 6
    if is_number:
        groups = pd.Series("(empty)", index=values.index, dtype=object)
        present = numeric.notna()
        zeros = present & (numeric == 0)
        rest = present & ~zeros if zeros.mean() > 0.2 else present
        if zeros.mean() > 0.2:
            groups[zeros] = "0"
        if rest.sum():
            bins = pd.qcut(numeric[rest], q=3 if zeros.mean() > 0.2 else 4, duplicates="drop")
            groups[rest] = bins.map(lambda iv: f"{_num(iv.left)} to {_num(iv.right)}").astype(str)
    else:
        groups = values.map(lambda v: "(empty)" if v is None or (isinstance(v, float) and np.isnan(v)) else _short(str(v)))
    table = pd.DataFrame({"g": groups.to_numpy(), "y": labels}).groupby("g")["y"].agg(["sum", "count"])
    table = table.sort_values("count", ascending=False).head(10)
    return [
        {"value": g, "share_of_buys": _r(r["sum"] / nb), "share_of_skipped": _r((r["count"] - r["sum"]) / ns),
         "rows": int(r["count"]), "share_bought": _r(r["sum"] / r["count"])}
        for g, r in table.iterrows()
    ]


def _num(x):
    return f"{x:.3g}"


def _folds(df, unit):
    """Time-group folds inside the training part (whole hours/days/weeks), else 5 random groups of moments."""
    freq = {"week": "W-SUN", "day": "D", "hour": "h"}[unit]
    groups = df["t"].dt.tz_localize(None).dt.to_period(freq).astype(str)
    names = sorted(groups.unique())
    if len(names) >= 3:
        k = min(5, len(names))
        mapping = {g: i % k for i, g in enumerate(names)}
        return groups.map(mapping).to_numpy()
    moments = df["decision_id"].astype("category").cat.codes.to_numpy()
    return moments % 5


def _short(v):
    if isinstance(v, str) and len(v) > TEXT_LIMIT:
        return v[:TEXT_LIMIT] + "…"
    if isinstance(v, float):
        return round(v, 6)
    return v


def _r(x):
    return None if x is None or (isinstance(x, float) and np.isnan(x)) else round(float(x), 4)


def _plain(o):
    if isinstance(o, np.generic):
        return o.item()
    return str(o)
