"""The buys behind a finished playbook: for each sign, real buys from held-out time that show it, with the
wallet that bought just before, or the known traders already in, when the sign looks at that; then a few
buys the playbook says no to (their score is below its cut-off).

Fixed code, like the judge, run after the agent is done: it reruns the playbook's saved features and rules
on held-out time (judge.fire) and reads every coin, block, size and wallet from the data, never from text
the model wrote, so each line can be checked on Solscan. The data keeps each buy's block, not its
transaction id; the block's page lists the buy and, for a copy, the buy it followed. A buy's result (the
own_ columns) is what happened after it, shown for interest only: nothing here changes a score.

    python -m study.examples --wallet tried [--run results/tried/agent-...] [--per-rule 3]

Writes examples.md into the run's folder and prints the same buys. The demo calls it after the playbook.
"""
import argparse, json, os, re

import numpy as np
import pandas as pd

from . import data, judge, sandbox

SOLSCAN = "https://solscan.io"
NEAR_BLOCKS = 2        # a buy at most this many blocks (0.4 s each) behind another can be following it
FOLLOWED_OFTEN = 2     # shown as a wallet it follows, even when no rule asks, from this many follows on
LEADERS = {"prev": "the last buy before it", "big": "the biggest buy in the 2 s before it"}


def signal_kinds(rule, features):
    """Which copy-trading signals the rule reads, directly or through the agent's features it uses: 'prev'
    (lead_prev_*, lead_same_block_*), 'big' (lead_big_*) and 'known' (the known traders already in,
    who_known_* and who_secs_since_known_buy). Code that reads the row some other way counts as 'prev'."""
    feats = {f["name"]: f for f in features or []}
    kinds, seen = set(), set()

    def visit(code, func):
        cols = sandbox.columns_read(code, func)
        if cols is None:
            kinds.add("prev")
            return
        for c in cols:
            if c.startswith("lead_big_"):
                kinds.add("big")
            elif c.startswith("lead_"):
                kinds.add("prev")
            elif c.startswith("who_known") or c == "who_secs_since_known_buy":
                kinds.add("known")
            elif c in feats and c not in seen:
                seen.add(c)
                visit(feats[c]["code"], "feature")

    visit(rule["code"], "rule")
    return kinds


def num(v):
    v = pd.to_numeric(v, errors="coerce")
    return None if pd.isna(v) else float(v)


def text(v):
    return v.strip() if isinstance(v, str) and v.strip() else None


def leader(row, kind):
    """The wallet behind one of the lead_ column groups, or None."""
    wallet = text(row.get(f"lead_{kind}_wallet"))
    if not wallet:
        return None
    blocks, places = num(row.get(f"lead_{kind}_slots_before")), num(row.get(f"lead_{kind}_places_before"))
    return {"which": LEADERS[kind], "wallet": wallet, "known": text(row.get(f"lead_{kind}_known")),
            "sol": num(row.get(f"lead_{kind}_sol")),
            "blocks_before": None if blocks is None else int(blocks),
            "places_before": None if places is None else int(places),
            "followed_before": int(num(row.get(f"lead_{kind}_wallet_followed")) or 0)}


def known_in(row, addresses):
    """The known traders (experiments/config.toml) who bought the coin before this buy, or None."""
    names = [n for n in (text(row.get("who_known_names")) or "").split("|") if n]
    if not names:
        return None
    return {"names": names, "secs_before": num(row.get("who_secs_since_known_buy")),
            "addresses": {n: addresses[n] for n in names if n in addresses}}


def describe(row, kinds, addresses=None):
    """One buy, as plain values. kinds: the copy-trading signals the rule reads (signal_kinds); with none,
    the last buy before it is still shown when it came from a wallet this one has often bought right
    behind. addresses: {known trader's name: address}, for links."""
    place = num(row.get("t_place_in_block"))
    e = {"time": pd.Timestamp(row["t"]).strftime("%Y-%m-%d %H:%M"), "coin": str(row["coin"]),
         "ticker": text(row.get("coin_ticker")), "name": text(row.get("coin_name")),
         "block": int(num(row.get("t_slot")) or 0), "place": None if place is None else int(place),
         "sol": num(row.get("own_first_buy_sol")), "pnl": num(row.get("own_pnl_sol")), "leaders": [], "known": None}
    for kind in sorted(kinds & set(LEADERS)):
        lead = leader(row, kind)
        if lead:
            e["leaders"].append(lead)
    if "known" in kinds:
        e["known"] = known_in(row, addresses or {})
    if not kinds:
        lead = leader(row, "prev")
        if lead and lead["followed_before"] >= FOLLOWED_OFTEN and (lead["blocks_before"] or 0) <= NEAR_BLOCKS:
            e["leaders"].append(lead)
    return e


def spread(idx, n):
    """n of the indices, evenly spread (they are in time order), so the examples are not all from one day."""
    if len(idx) <= n:
        return list(idx)
    if n <= 1:
        return [idx[len(idx) // 2]][:n]
    return [idx[round(i * (len(idx) - 1) / (n - 1))] for i in range(n)]


def pick(sub, fired, playbook, per_rule=3, unexplained=2, addresses=None, explained=None):
    """The examples, from held-out rows `sub` and each sign's yes/no per row (`fired`, as judge.fire gives).
    Each sign shows buys no earlier sign showed when it has enough of them. `explained`: per row, whether
    the playbook as a whole says yes (its score reaches the cut-off); by default, whether any sign shows."""
    sub = sub.reset_index(drop=True)
    order = np.argsort(pd.to_datetime(sub["t"], utc=True).to_numpy(), kind="stable")
    rank = {i: k for k, i in enumerate(order)}
    bought = (sub["label"] == 1).to_numpy()
    yes = {r: np.asarray([bool(v) for v in vals], dtype=bool) for r, vals in fired.items()}
    out = {"buys": int(bought.sum()), "rules": []}
    shown = set()
    for r in playbook.get("rules") or []:
        hit = yes.get(r["name"], np.zeros(len(sub), dtype=bool)) & bought
        idx = [i for i in order if hit[i]]
        chosen = spread([i for i in idx if i not in shown], per_rule)
        if len(chosen) < per_rule:
            chosen += spread([i for i in idx if i not in chosen], per_rule - len(chosen))
        chosen = sorted(chosen, key=rank.get)
        shown.update(chosen)
        kinds = signal_kinds(r, playbook.get("features"))
        out["rules"].append({"name": r["name"], "description": r.get("description", ""), "caught": len(idx),
                             "examples": [describe(sub.iloc[i], kinds, addresses) for i in chosen]})
    any_yes = np.any(np.vstack(list(yes.values())), axis=0) if yes else np.zeros(len(sub), dtype=bool)
    if explained is not None:
        any_yes = np.asarray(explained, dtype=bool)
    missed = [i for i in order if bought[i] and not any_yes[i]]
    out["missed"] = len(missed)
    out["unexplained"] = [describe(sub.iloc[i], set(), addresses) for i in spread(missed, unexplained)]
    return out


def find(wallet, playbook, seed=0, hide=(), per_rule=3, unexplained=2):
    """The examples for a playbook of this wallet, on the same held-out time the judge scored."""
    df, _, holdout, _, _ = data.prepare(wallet, seed)
    fired, _ = judge.fire(df, {"holdout": holdout}, hide, playbook.get("features"), playbook.get("rules"))
    addresses = {name: address for address, name in data.known_wallets().items()}
    explained, _ = judge.answers(df[holdout], fired["holdout"], playbook.get("rules") or [], playbook.get("thresholds"))
    return pick(df[holdout], fired["holdout"], playbook, per_rule, unexplained, addresses, explained)


def for_run(wallet, folder, playbook, per_rule=3):
    """find() with the run's own seed and hidden columns (from its run.json)."""
    path = os.path.join(folder, "run.json")
    run = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else {}
    return find(wallet, playbook, run.get("seed", 0), tuple(run.get("hide") or ()), per_rule)


# --- showing them -----------------------------------------------------------------------------------------

def short(wallet):
    return f"{wallet[:4]}..{wallet[-4:]}" if len(wallet) > 10 else wallet


# Coin names are chosen by anyone who launches a coin, and some are crude. The demo is shown to an audience,
# so a name matching this list is replaced by the coin's short address; the Solscan link still opens it.
# Substrings for words that are crude anywhere; whole words (or a word start) for short ones that occur
# inside ordinary words ("class", "document", "scunthorpe" aside).
CRUDE = re.compile(
    r"fuck|shit|cunt|pussy|porn|nigg|faggot|penis|vagina|labia|dildo|blowjob|handjob|boob|titty|titties|"
    r"cumshot|horny|hentai|onlyfans|retard|hitler|nazi|whore|slut|bitch|jizz|semen|"
    r"\b(?:cum|cums|cumming|ass|asses|arse|anal|anus|tits?|sex|sexy|cock|cocks|dick|dicks|rape|nude|nudes|"
    r"piss|poop|fap|milf|kkk|gay|negro|coon|spic|chink|kike|nsfw|xxx)\b",
    re.IGNORECASE)


def crude(e):
    return bool(CRUDE.search(f"{e['ticker'] or ''} {e['name'] or ''}"))


def coin_label(e, width=28):
    if crude(e):
        return f"{short(e['coin'])} (name hidden)"
    label = f"${e['ticker']}" if e["ticker"] else short(e["coin"])
    if e["name"] and e["name"] != e["ticker"]:
        label += f" ({e['name']})"
    return label if len(label) <= width else label[:width - 2] + ".."


def when(lead):
    b, p = lead["blocks_before"], lead["places_before"]
    if b is None:
        return "just before"
    if b == 0:
        return "same block" + (f", {p} places ahead" if p is not None else "")
    return f"{b} block{'s' if b > 1 else ''} ({b * 0.4:.1f} s) earlier"


def leader_text(lead):
    who = short(lead["wallet"]) + (f" ({lead['known']})" if lead["known"] else "")
    size = f" bought {lead['sol']:.2f} SOL," if lead["sol"] is not None else ""
    times = lead["followed_before"]
    followed = f"; it bought right behind this wallet {times} time{'s' if times != 1 else ''} before" if times else ""
    return f"{lead['which']}: {who}{size} {when(lead)}{followed}"


def known_text(k):
    secs = k["secs_before"]
    ago = f" (the latest {secs:.0f} s before it)" if secs is not None else ""
    return f"known traders in before it: {', '.join(k['names'])}{ago}"


def buy_line(e):
    size = f"{e['sol']:.2f} SOL" if e["sol"] is not None else "? SOL"
    result = f"result {e['pnl']:+.2f} SOL" if e["pnl"] is not None else ""
    return f"{e['time']}  {coin_label(e):<28}  {size:>9}  {result:<18}"


def example_lines(e):
    out = [f"    {buy_line(e)}  {SOLSCAN}/block/{e['block']}"]
    for lead in e["leaders"]:
        out.append(f"      {leader_text(lead)}  {SOLSCAN}/account/{lead['wallet']}")
    if e["known"]:
        first = next(iter(e["known"]["addresses"].values()), None)
        out.append(f"      {known_text(e['known'])}" + (f"  {SOLSCAN}/account/{first}" if first else ""))
    return out


def text_lines(found):
    """The examples for a terminal: one line per buy, one more per wallet it followed or known traders in."""
    out = ["", "What the signs caught: real buys from held-out time, read from the data, not written by the model.",
           "(the SOL figure is its first buy; result: SOL it got back minus all the SOL it put into the coin,",
           " including later buys, unsold counting as nothing; each block opens on Solscan)"]
    for r in found["rules"]:
        out.append(f"\n  {r['name']}: caught {r['caught']} of {found['buys']} held-out buys")
        for e in r["examples"]:
            out += example_lines(e)
    if found["unexplained"]:
        out.append(f"\n  below the cut-off: {found['missed']} of {found['buys']} held-out buys, for example")
        for e in found["unexplained"]:
            out += example_lines(e)
    return out


def cell(s):
    return str(s).replace("|", "/").replace("\n", " ")


def markdown(found, wallet):
    """The examples as examples.md, every coin, block and wallet a Solscan link."""
    lines = [f"# What the signs caught: {wallet}", "",
             "Real buys from held-out time (weeks the agent never saw), read from the data by fixed code after the "
             "run, never written by the model. Result: SOL the wallet got back from the coin minus SOL it put in "
             "(unsold counts as nothing), known only after the buy and never used to score. The data keeps each "
             "buy's block, not its transaction id: the block's page lists the buy and, for a copy, the buy before it.", ""]

    def table(examples):
        rows = ["| When (UTC) | Coin | Size | Result | Block | Who was in before it |", "|---|---|---|---|---|---|"]
        for e in examples:
            coin = f"[{cell(coin_label(e, 40))}]({SOLSCAN}/token/{e['coin']})"
            size = f"{e['sol']:.2f} SOL" if e["sol"] is not None else ""
            result = f"{e['pnl']:+.2f} SOL" if e["pnl"] is not None else ""
            block = f"[{e['block']}]({SOLSCAN}/block/{e['block']})" + (f" #{e['place']}" if e["place"] is not None else "")
            who = [cell(leader_text(lead)).replace(short(lead["wallet"]), f"[{short(lead['wallet'])}]({SOLSCAN}/account/{lead['wallet']})", 1)
                   for lead in e["leaders"]]
            if e["known"]:
                k = cell(known_text(e["known"]))
                for name, address in e["known"]["addresses"].items():
                    k = k.replace(name, f"[{name}]({SOLSCAN}/account/{address})", 1)
                who.append(k)
            rows.append(f"| {e['time']} | {coin} | {size} | {result} | {block} | {'<br>'.join(who)} |")
        return rows

    for r in found["rules"]:
        lines += [f"## {r['name']}: caught {r['caught']} of {found['buys']} held-out buys", "", cell(r["description"]), ""]
        lines += table(r["examples"]) if r["examples"] else ["(none in held-out time)"]
        lines.append("")
    lines += [f"## Below the playbook's cut-off: {found['missed']} of {found['buys']} held-out buys", ""]
    lines += table(found["unexplained"]) if found["unexplained"] else ["(none)"]
    return "\n".join(lines) + "\n"


def write(folder, wallet, found):
    path = os.path.join(folder, "examples.md")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(markdown(found, wallet))
    return path


def main():
    from .demo import latest_playbook
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--wallet", required=True)
    ap.add_argument("--run", help="a run's folder; default: the wallet's latest full-agent run")
    ap.add_argument("--per-rule", type=int, default=3)
    a = ap.parse_args()
    if a.run:
        folder = a.run
        playbook = json.load(open(os.path.join(folder, "playbook.json"), encoding="utf-8"))
    else:
        folder, playbook = latest_playbook(a.wallet)
        if not playbook:
            raise SystemExit(f"no finished agent run for {a.wallet}")
    found = for_run(a.wallet, folder, playbook, a.per_rule)
    print("\n".join(text_lines(found)))
    print(f"\n-> {write(folder, a.wallet, found)}")


if __name__ == "__main__":
    main()
