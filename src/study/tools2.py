"""The agent's tools. The exploring tools (compare, leaders, sample_examples, similar_launches,
add_feature) come from tools.py; this file adds what scoring a checklist needs:

- validation: some training weeks are kept from every exploring tool and used only by `evaluate`, so the
  agent can tell a sign that holds from one fitted to the rows it looked at;
- points: each sign is worth 1 to 3 points and a coin's score is the points of the signs it shows. Fixed
  code sets two thresholds on the rows explored: the score from which a coin judged alone is a yes, and
  the lowest score at which the top coin of a moment is picked (a wallet buys one coin at a moment);
- suggest_checklist: a first checklist from the rule learner (study.checklist), the bar to beat;
- train_xgb also gives each top column's typical value for bought and for skipped coins;
- evaluate also says where XGBoost disagrees: of the playbook's wrong picks and of the moments it picks
  nothing, how often the model picks the bought coin, and which columns separate wrong picks from right
  ones and missed buys from caught ones.
"""
import numpy as np
import pandas as pd
from sklearn.metrics import roc_auc_score

from . import baseline, checklist, data, sandbox, scorekeeper
from .tools import ALL_COLUMNS_LIMIT, MAX_RULES, Study, _folds, _r

VALIDATION_SHARE = 0.15  # of the training part's moments, at least; and at most twice that
MAX_POINTS = 3
SEPARATORS = 5  # columns named per comparison in where_the_model_disagrees
MIN_GROUP = 20  # rows a group needs before its columns are compared


def validation_mask(df, unit, seed):
    """Whole weeks (or days or hours: the study's unit) of the training part to keep for validation, added
    in a seeded random order until they hold VALIDATION_SHARE of its moments, skipping any that would take
    it past twice that (a wallet's buys can bunch into a few weeks) and leaving at least two to explore.
    Returns (mask over df's rows, the stretches chosen)."""
    groups = data.period_of(df["t"], unit).to_numpy()
    per = pd.Series(df["decision_id"].to_numpy()).groupby(groups).nunique()
    names, total = sorted(per.index), per.sum()
    chosen, got = [], 0
    for g in np.random.default_rng(seed + 1000).permutation(names):
        if got >= VALIDATION_SHARE * total or len(chosen) >= len(names) - 2:
            break
        if got + per[g] <= 2 * VALIDATION_SHARE * total:
            chosen.append(g)
            got += per[g]
    if got >= VALIDATION_SHARE * total / 2:
        return np.isin(groups, chosen), set(chosen)
    ids = df["decision_id"].unique()  # no stretches of the right size: a random fifth of the moments
    keep = np.random.default_rng(seed + 1000).choice(ids, size=max(1, len(ids) // 5), replace=False)
    return df["decision_id"].isin(keep).to_numpy(), set()


def sig(x):
    """A number to three significant digits (medians can be as small as a price in SOL)."""
    return None if x is None or np.isnan(x) else float(f"{float(x):.3g}")


def brief(s):
    return {"precision": s["precision"], "recall": s["recall"], "f1": s["f1"]}


class Study2(Study):
    version = 2

    def __init__(self, wallet, hide=(), seed=0, state_path=None, log_path=None):
        super().__init__(wallet, hide, seed, state_path, log_path)
        val, stretches = validation_mask(self.df, self.unit, seed)
        self.held |= stretches  # the leaders tool leaves the validation stretches out too
        self.val_df = self.df[val].reset_index(drop=True)
        self.val_labels = self.labels[val]
        # From here on every inherited tool sees the rows left: the part the agent explores ("fit").
        self.df = self.df[~val].reset_index(drop=True)
        self._coins = self._coins[~val]
        self.labels = self.df["label"].to_numpy()
        self.moments = pd.factorize(self.df["decision_id"])[0]
        self.val_moments = pd.factorize(self.val_df["decision_id"])[0]
        self._model = None  # (columns it was fitted on, XGBoost's score of every row, gains, folds)
        self._numbers = None  # (columns, the number columns as floats)
        self._fired = {}  # a sign's code -> whether each row shows it (explored rows, validation rows)
        self.evaluations = []  # validation scores of every evaluate call, in order
        self.state.update({"version": 2, "thresholds": None, "final_thresholds": None, "evaluations": self.evaluations})
        self._save()

    # --- running agent code on the validation rows too

    def _on_validation(self, code, func):
        available = [c for c in self.val_df.columns if c not in ("t", "decision_id", "label")]
        reads = sandbox.columns_read(code, func)
        cols = [c for c in (reads if reads is not None else available) if c in available]
        values, problem = sandbox.run(code, func, data.records(self.val_df, cols))
        if values is not None and len(values) != len(self.val_df):
            values, problem = None, f"got {len(values)} values for {len(self.val_df)} rows"
        return values, problem

    def _on_both(self, code, func):
        """The code run once over the explored rows and then the validation rows (one process, not two).
        Returns (values on explored rows, values on validation rows, problem, unknown column names)."""
        available = self.available()
        reads = sandbox.columns_read(code, func)
        if reads is None:
            if len(self.df) > ALL_COLUMNS_LIMIT:
                raise ValueError("on this much data, read columns as row.get('column_name') with each name written out")
            reads = available
        cols = [c for c in reads if c in available]
        rows = data.records(self.df, cols) + data.records(self.val_df, cols)
        values, problem = sandbox.run(code, func, rows)
        if values is None or len(values) != len(rows):
            return None, None, problem or f"got {len(values)} values for {len(rows)} rows", []
        return values[:len(self.df)], values[len(self.df):], problem, [c for c in reads if c not in available]

    def add_feature(self, name, code, description=""):
        out = super().add_feature(name, code, description)
        values, problem = self._on_validation(code, "feature")
        self.val_df[name] = pd.Series(values if values is not None else [None] * len(self.val_df), dtype=object)
        if values is None:
            out["warning"] = f"on the validation rows the feature failed ({problem}); signs using it will not show there"
        self._fired = {}  # signs may read this feature
        return out

    # --- XGBoost

    def _cv(self, use):
        """XGBoost cross-validated over separate stretches of the explored rows: every row's score from a
        model that never saw its stretch, each column's gain, and the number of stretches."""
        history = [name for _, _, name in data.LEADER_HISTORY if name in use]
        X = data.matrix(self.df, [c for c in use if c not in history])
        folds = _folds(self.df, self.unit)
        scores, gains = np.zeros(len(X)), {}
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
        return scores, gains, int(folds.max() + 1)

    def model(self):
        """The cross-validated model on every column and feature there is now (fitted again when a feature is added)."""
        key = tuple(self.available())
        if self._model is None or self._model[0] != key:
            self._model = (key, *self._cv(list(key)))
        return self._model

    def numbers(self):
        key = tuple(self.available())
        if self._numbers is None or self._numbers[0] != key:
            self._numbers = (key, checklist.numbers(self.df, list(key)))
        return self._numbers[1]

    def train_xgb(self, columns=None):
        use = [c for c in (columns or self.available()) if c in self.available()]
        scores, gains, k = self._cv(use) if columns else self.model()[1:]
        total = sum(gains.values()) or 1
        top = sorted(((g / total, c) for c, g in gains.items()), reverse=True)[:15]
        N, bought = self.numbers(), self.labels == 1
        columns_out = []
        for share, c in top:
            entry = {"column": c, "share_of_gain": round(share, 4)}
            if c in N.columns:
                entry.update({"median_bought": sig(N.loc[bought, c].median()), "median_skipped": sig(N.loc[~bought, c].median())})
            columns_out.append(entry)
        return {"cross_validated_on": f"{k} stretches of the rows you explore",
                "scores": scorekeeper.ranking_scores(scores, self.labels, self.df["decision_id"].to_numpy()),
                "top_columns": columns_out}

    # --- checklists

    def _shown(self, rule):
        """Whether each explored row and each validation row shows the sign (kept until a feature changes)."""
        code = rule["code"]
        if code not in self._fired:
            values, on_val, problem, unknown = self._on_both(code, "rule")
            if values is None:
                raise ValueError(f"sign {rule['name']} failed: {problem}")
            warning = problem or (f"{unknown} don't exist, so row.get() gave None for them" if unknown else None)
            self._fired[code] = (np.array([bool(v) for v in values]), np.array([bool(v) for v in on_val]), warning)
        return self._fired[code]

    def _score(self, rules, tie=None):
        if not isinstance(rules, list) or not rules:
            raise ValueError("signs must be a non-empty list of {name, description, code, points}")
        if len(rules) > MAX_RULES:
            raise ValueError(f"at most {MAX_RULES} signs")
        if tie is not None and tie not in self.columns:
            raise ValueError("tie must be one of the data's own columns (not an added feature)")
        shown, shown_val, points, warnings, clean = {}, {}, {}, {}, []
        for r in rules:
            if not isinstance(r, dict) or not r.get("name") or not r.get("code"):
                raise ValueError("each sign needs a name and code")
            pts = r.get("points", 1)
            if isinstance(pts, bool) or not isinstance(pts, (int, float)) or int(pts) != pts or not 1 <= pts <= MAX_POINTS:
                raise ValueError(f"points must be a whole number from 1 to {MAX_POINTS} (sign {r['name']})")
            if r["name"] in shown:
                raise ValueError(f"two signs are named {r['name']}")
            shown[r["name"]], shown_val[r["name"]], warning = self._shown(r)
            points[r["name"]] = int(pts)
            if warning:
                warnings[r["name"]] = warning
            clean.append({"name": r["name"], "description": r.get("description", ""), "code": r["code"], "points": int(pts)})
        score = np.sum([points[n] * shown[n] for n in shown], axis=0).astype(float)
        score_val = np.sum([points[n] * shown_val[n] for n in shown], axis=0).astype(float)
        ties = checklist.tie_values(self.df, [tie] if tie else None)
        th = scorekeeper.best_thresholds(score, self.labels, self.moments, ties or None)
        tie_fit = ties.get(th["tie"])
        tie_val = pd.to_numeric(self.val_df[th["tie"]], errors="coerce").to_numpy() if th["tie"] else None
        fit = scorekeeper.points_scores(score, self.labels, self.moments, th["buy_at"], th["pick_at"], tie_fit)
        val = scorekeeper.points_scores(score_val, self.val_labels, self.val_moments, th["buy_at"], th["pick_at"], tie_val)
        return {"clean": clean, "thresholds": th, "fit": fit, "validation": val, "shown": shown, "shown_val": shown_val,
                "points": points, "score": score, "score_val": score_val, "tie_fit": tie_fit, "tie_val": tie_val,
                "warnings": warnings}

    @staticmethod
    def _report(s):
        th = s["thresholds"]
        return {
            "thresholds": {"each_coin_alone": f"a score of {th['buy_at']:g} or more",
                           "one_pick": f"the top score of the moment, if {th['pick_at']:g} or more", "tie": th["tie"],
                           "highest_possible_score": int(sum(s["points"].values()))},
            "fit": {"each_coin_alone": brief(s["fit"]["playbook"]), "one_pick": brief(s["fit"]["one_pick"])},
            "validation": {"each_coin_alone": brief(s["validation"]["playbook"]), "one_pick": brief(s["validation"]["one_pick"])},
        }

    def suggest_checklist(self, signs=10):
        n = max(3, min(int(signs), MAX_RULES))
        learned = checklist.learn(self.numbers(), self.labels.astype(bool), np.ones(len(self.df), dtype=bool),
                                  self.moments, n, self.state["seed"])
        if not learned:
            raise ValueError("no single column separates bought from skipped coins here")
        rules = [checklist.as_rule(s) for s in learned]
        s = self._score(rules)
        bar = {"each_coin_alone_f1": s["validation"]["playbook"]["f1"], "one_pick_f1": s["validation"]["one_pick"]["f1"]}
        self.state["suggested"] = {"signs": s["clean"], "thresholds": s["thresholds"], "validation": bar}
        self._save()
        return {
            "how_it_was_made": "a simple learner: one threshold per column, signs added while the count of signs "
                               "shown ranks the rows better; 1 point each. It only knows what single columns say.",
            "signs": [{**r, "share_of_buys": _r(l["share_of_buys"]), "share_of_skipped": _r(l["share_of_skipped"])}
                      for r, l in zip(s["clean"], learned)],
            **self._report(s),
            "the_bar_to_beat_on_validation": bar,
        }

    def evaluate(self, rules, tie=None, final=False):
        s = self._score(rules, tie)
        th, points, shown, shown_val = s["thresholds"], s["points"], s["shown"], s["shown_val"]
        bought = self.labels == 1
        signs = []
        for name in shown:
            entry = {"sign": name, "points": points[name], "share_of_buys": _r(shown[name][bought].mean()),
                     "share_of_skipped": _r(shown[name][~bought].mean())}
            if len(shown) > 1:  # the playbook without this sign: thresholds chosen again, the same tie-break
                less, less_val = s["score"] - points[name] * shown[name], s["score_val"] - points[name] * shown_val[name]
                th2 = scorekeeper.best_thresholds(less, self.labels, self.moments, {th["tie"]: s["tie_fit"]} if th["tie"] else None)
                v2 = scorekeeper.points_scores(less_val, self.val_labels, self.val_moments, th2["buy_at"], th2["pick_at"], s["tie_val"])
                entry["validation_without_it"] = {"each_coin_alone_f1": v2["playbook"]["f1"], "one_pick_f1": v2["one_pick"]["f1"]}
            signs.append(entry)
        self.evaluations.append({"each_coin_alone_f1": s["validation"]["playbook"]["f1"], "one_pick_f1": s["validation"]["one_pick"]["f1"]})
        total = lambda e: e["each_coin_alone_f1"] + e["one_pick_f1"]
        best = max(range(len(self.evaluations)), key=lambda i: total(self.evaluations[i]))
        result = {
            **self._report(s),
            "this_is_evaluate_call": len(self.evaluations),
            "best_validation_so_far": {"evaluate_call": best + 1, **self.evaluations[best]},
            "signs": signs,
            "where_the_model_disagrees": self._disagreements(s),
            "scored_on": "fit: the training rows your other tools show. validation: training weeks no other tool shows; judge by it.",
            "submitted": bool(final),
        }
        if self.state.get("suggested"):
            result["the_bar_to_beat_on_validation"] = self.state["suggested"]["validation"]
        if s["warnings"]:
            result["warnings"] = s["warnings"]
        self.state["last_rules"], self.state["thresholds"] = s["clean"], th
        if final:
            self.state["final_rules"], self.state["final_thresholds"] = s["clean"], th
        self._save()
        return result

    # --- where XGBoost disagrees with the playbook's picks

    def _separators(self, first, second, first_name, second_name):
        """The columns that most separate two groups of rows: which way, and each group's median."""
        if first.sum() < MIN_GROUP or second.sum() < MIN_GROUP:
            return f"too few rows to compare ({int(first.sum())} against {int(second.sum())})"
        N, found = self.numbers(), []
        for c in N.columns:
            a, b = N.loc[first, c].dropna().to_numpy(), N.loc[second, c].dropna().to_numpy()
            if len(a) < MIN_GROUP or len(b) < MIN_GROUP or (a.min() == a.max() == b.min() == b.max()):
                continue
            auc = roc_auc_score(np.r_[np.ones(len(a)), np.zeros(len(b))], np.r_[a, b])
            found.append((abs(auc - 0.5), c, auc, float(np.median(a)), float(np.median(b))))
        found.sort(reverse=True)
        return [{"column": c, f"{first_name}_are": "higher" if auc > 0.5 else "lower", f"median_{first_name}": sig(ma),
                 f"median_{second_name}": sig(mb)} for strength, c, auc, ma, mb in found[:SEPARATORS] if strength >= 0.08]

    def _disagreements(self, s):
        model = self.model()[1]
        y, m, th = self.labels.astype(bool), self.moments, s["thresholds"]
        picked = scorekeeper.one_pick(s["score"] >= th["pick_at"], m, s["score"], s["tie_fit"])
        model_pick = scorekeeper.one_pick(np.ones(len(y), dtype=bool), m, model)
        n = int(m.max()) + 1
        per_moment = lambda rows: np.bincount(m[rows], minlength=n) > 0
        right, any_pick, model_right = per_moment(picked & y), per_moment(picked), per_moment(model_pick & y)
        wrong, nothing = any_pick & ~right, ~any_pick
        share = lambda mask: _r(model_right[mask].mean()) if mask.any() else None
        return {
            "moments": n, "playbook_picks_the_bought_coin": int(right.sum()), "model_picks_the_bought_coin": int(model_right.sum()),
            "playbook_picked_a_skipped_coin": {"moments": int(wrong.sum()), "of_which_the_model_picks_the_bought_coin": share(wrong)},
            "playbook_picked_nothing": {"moments": int(nothing.sum()), "of_which_the_model_picks_the_bought_coin": share(nothing)},
            "wrong_picks_against_right_picks": self._separators(picked & ~y, picked & y, "wrong_picks", "right_picks"),
            "missed_buys_against_caught_buys": self._separators(y & ~picked, y & picked, "missed_buys", "caught_buys"),
        }
