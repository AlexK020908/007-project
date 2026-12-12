"""The agent: Claude works through its eight MCP tools on its own until it submits a playbook, then
the fixed judge scores that playbook on held-out time.

    python -m study.agent --wallet decu                       # the agent (Claude Opus 5.5)
    python -m study.agent --wallet decu --hide offchain       # without description and links
    python -m study.agent --wallet decu --hide copytrading    # without who-bought-before and waiting bots
    python -m study.agent --wallet decu --no-starter          # without the rule learner's first checklist
    python -m study.agent --wallet decu --mode single-prompt  # comparison: one prompt, no tools
    python -m study.agent --wallet decu --mode fake           # scripted stand-in for Claude: tests the plumbing, free

The playbook is a checklist: up to twelve signs, each worth 1 to 3 points. A coin's score is the points of
the signs it shows, and fixed code sets two thresholds on training rows: the score from which a coin,
judged alone, counts as a buy, and the lowest score at which the top-scoring coin of a moment is picked.

Each run writes results/<wallet>/<run>/: playbook.md (for people), playbook.json, run.json (cost, turns,
tokens), transcript.jsonl (everything Claude said and every tool call), tool_calls.jsonl, state.json.

Claude is reached with the regular Claude API and this file's own loop, not the Agent SDK: the Agent SDK
is Claude Code with file and terminal access, which would let the agent open the held-out data. Here it
has its tools and nothing else. Needs ANTHROPIC_API_KEY (or an `ant auth login` profile), except
in fake mode.
"""
import argparse
import asyncio
import json
import os
import re
import sys
import time
from datetime import datetime, timezone
from types import SimpleNamespace

from mcp import ClientSession
from mcp.client.stdio import StdioServerParameters, stdio_client

from . import data, judge, prompts, tools, tools2
from project_paths import RESULTS_DIR
from project_paths import child_env

MODEL = "claude-opus-5-5"
# Dollars per million tokens for Claude Opus 5.5: input, output, cache write, cache read.
PRICE = {"input": 4.00, "output": 20.00, "cache_write": 5.00, "cache_read": 0.20}


class Claude:
    def __init__(self, model, effort):
        import anthropic
        # A key that belongs to the organization rather than one workspace must name the workspace.
        workspace = os.environ.get("ANTHROPIC_WORKSPACE_ID")
        self.client = anthropic.AsyncAnthropic(default_headers={"anthropic-workspace-id": workspace} if workspace else None)
        self.model, self.effort = model, effort

    async def create(self, system, tool_defs, messages):
        args = dict(
            model=self.model,
            max_tokens=32000,
            system=[{"type": "text", "text": system}],
            messages=messages,
            thinking={"type": "adaptive"},
            output_config={"effort": self.effort},
            cache_control={"type": "ephemeral"},  # the instructions and history are re-sent every turn
            # If a request is ever declined by a safety check, the API retries it on a fallback model.
            betas=["server-side-fallback-2026-07-01"],
            fallbacks="default",
        )
        if tool_defs:
            args["tools"] = tool_defs
        async with self.client.beta.messages.stream(**args) as stream:
            return await stream.get_final_message()


class Fake:
    """A scripted stand-in for Claude that calls each tool once, to test everything around it for free."""

    def __init__(self):
        self.turn = 0
        rules = [
            {"name": "hot", "description": "more than 5 SOL bought in the last 30 seconds",
             "code": "def rule(row):\n    return bool(row.get('hot_30s'))"},
            {"name": "crowded", "description": "30 or more buyers so far",
             "code": "def rule(row):\n    return (row.get('tape_buyers') or 0) >= 30"},
        ]
        self.script = [
            ("compare", {"columns": ["coin_launch_host", "info_twitter_kind", "launch_dev_buy_sol", "coin_mayhem"]}),
            ("leaders", {"top": 5}),
            ("sample_examples", {"n": 3, "label": 1}),
            ("add_feature", {"name": "hot_30s", "description": "more than 5 SOL bought in the last 30 s",
                             "code": "def feature(row):\n    return (row.get('tape_sol_in_30s') or 0) > 5"}),
            ("train_xgb", {}),
            ("evaluate", {"rules": rules, "final": True}),
        ]

    async def create(self, system, tool_defs, messages):
        usage = SimpleNamespace(input_tokens=0, output_tokens=0, cache_creation_input_tokens=0, cache_read_input_tokens=0)
        if self.turn < len(self.script):
            name, args = self.script[self.turn]
            self.turn += 1
            block = SimpleNamespace(type="tool_use", id=f"toolu_fake_{self.turn}", name=name, input=args)
            return SimpleNamespace(content=[block], stop_reason="tool_use", usage=usage)
        text = SimpleNamespace(type="text", text="Scripted run: buys coins with heavy buying in the last 30 seconds.")
        return SimpleNamespace(content=[text], stop_reason="end_turn", usage=usage)


def cost_of(usage):
    get = lambda k: getattr(usage, k, 0) or 0
    return (get("input_tokens") * PRICE["input"] + get("output_tokens") * PRICE["output"]
            + get("cache_creation_input_tokens") * PRICE["cache_write"]
            + get("cache_read_input_tokens") * PRICE["cache_read"]) / 1e6


def blocks_for_log(content):
    out = []
    for b in content:
        if b.type == "text":
            out.append({"type": "text", "text": b.text})
        elif b.type == "tool_use":
            out.append({"type": "tool_use", "name": b.name, "input": b.input})
        elif b.type == "thinking":
            out.append({"type": "thinking", "text": getattr(b, "thinking", "")})
        else:
            out.append({"type": b.type})
    return out


def service_error(e):
    """One plain sentence for a Claude API failure, or None for anything else. The MCP client wraps errors in
    (nested) exception groups, so those are searched too."""
    import anthropic
    if isinstance(e, BaseExceptionGroup):
        return next((m for m in map(service_error, e.exceptions) if m), None)
    if isinstance(e, (anthropic.AuthenticationError, anthropic.PermissionDeniedError)):
        return "The Claude API refused the key: check ANTHROPIC_API_KEY in .env (platform.claude.com -> API keys)."
    if isinstance(e, anthropic.RateLimitError):
        return "The Claude API's rate limit was reached: wait a minute and run it again."
    if isinstance(e, anthropic.APIConnectionError):
        return "The Claude API could not be reached: check the network and run it again."
    if isinstance(e, anthropic.APIStatusError) and "usage limits" in str(e.message):
        return ("The Claude API account has reached its monthly usage limit: raise it at platform.claude.com -> "
                "Settings -> Limits, or wait for the new month.")
    if isinstance(e, anthropic.APIStatusError):
        return f"The Claude API returned an error (HTTP {e.status_code}): {e.message}"
    return None


async def run_agent(args, folder, hide):
    state_path, log_path = os.path.join(folder, "state.json"), os.path.join(folder, "tool_calls.jsonl")
    server = StdioServerParameters(
        command=sys.executable,
        args=["-m", "study.mcp_server", "--wallet", args.wallet, "--hide", ",".join(hide), "--seed", str(args.seed),
              "--state", state_path, "--log", log_path, "--version", str(args.version)] + (["--no-starter"] if args.no_starter else []),
        cwd=data.ROOT,
        env=child_env(),  # the default would drop TRADER_DATA_DIR and TRADER_RESULTS_DIR
    )
    model = Fake() if args.mode == "fake" else Claude(args.model, args.effort)
    system = prompts.system_prompt(hide, turns=args.max_turns, version=args.version, starter=not args.no_starter)
    messages = [{"role": "user", "content": prompts.TASK.format(wallet=args.wallet)}]
    spent, turns, tokens, summary = 0.0, 0, {}, ""
    wrap_left = None  # turns left after the budget notice: one to submit, one to summarize
    transcript = open(os.path.join(folder, "transcript.jsonl"), "w", encoding="utf-8")

    async with stdio_client(server) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            listed = await session.list_tools()
            tool_defs = [{"name": t.name, "description": t.description, "input_schema": t.input_schema} for t in listed.tools]

            while True:
                response = await model.create(system, tool_defs, messages)
                turns += 1
                spent += cost_of(response.usage)
                for k in ("input_tokens", "output_tokens", "cache_creation_input_tokens", "cache_read_input_tokens"):
                    tokens[k] = tokens.get(k, 0) + (getattr(response.usage, k, 0) or 0)
                transcript.write(json.dumps({"turn": turns, "role": "assistant", "stop_reason": response.stop_reason,
                                             "cost_so_far": round(spent, 4), "content": blocks_for_log(response.content)},
                                            ensure_ascii=False, default=str) + "\n")
                transcript.flush()
                # The whole response goes back as it came, thinking included: the API checks history is unedited.
                messages.append({"role": "assistant", "content": response.content})
                texts = [b.text for b in response.content if b.type == "text"]
                if texts:
                    summary = "\n".join(texts)
                print(f"  turn {turns}: {', '.join(b.name for b in response.content if b.type == 'tool_use') or response.stop_reason}"
                      f"  (${spent:.2f})")

                if response.stop_reason == "refusal":
                    print("  Claude declined to continue; stopping.")
                    break
                calls = [b for b in response.content if b.type == "tool_use"]
                if not calls:
                    if response.stop_reason == "max_tokens" and wrap_left is None:
                        messages.append({"role": "user", "content": "Continue."})
                        continue
                    break

                results = []
                for call in calls:
                    res = await session.call_tool(call.name, call.input)
                    text = "".join(c.text for c in res.content if getattr(c, "type", "") == "text")
                    is_error = bool(getattr(res, "is_error", False)) or text.startswith('{"error"')
                    results.append({"type": "tool_result", "tool_use_id": call.id, "content": text, "is_error": is_error})
                    transcript.write(json.dumps({"turn": turns, "role": "tool", "name": call.name, "result": text[:4000]},
                                                ensure_ascii=False) + "\n")
                if wrap_left is None and (spent >= args.budget_usd or turns >= args.max_turns):
                    wrap_left = 2
                    results.append({"type": "text", "text": prompts.WRAP_UP})
                elif wrap_left is not None:
                    wrap_left -= 1
                    if wrap_left <= 0:
                        break
                messages.append({"role": "user", "content": results})

    transcript.close()
    with open(state_path, encoding="utf-8") as f:
        state = json.load(f)
    return state, {"turns": turns, "cost_usd": round(spent, 4), "tokens": tokens, "summary": summary,
                   "submitted": state["final_rules"] is not None}


EXAMPLE_MOMENTS = 40  # buy moments shown to the single prompt, each with its skipped coins: about 440 rows


def example_moments(study, n=EXAMPLE_MOMENTS, seed=0):
    """A seeded random sample of n buy moments from across the training weeks, each with every coin
    skipped at that moment. Not the first n, which would bunch at the start of the window."""
    import numpy as np
    ids = study.df.loc[study.labels == 1, "decision_id"].drop_duplicates().to_numpy()
    chosen = set(np.random.default_rng(seed).choice(ids, size=min(n, len(ids)), replace=False))
    return study.df[study.df["decision_id"].isin(chosen)]


def rules_from_text(text):
    """The rules in the single prompt's answer: the first JSON list of objects in it that parses. Returns
    (rules, problem): an answer with no readable list gives no rules and says why, rather than stopping the
    run with a traceback. An answer that is one list, with or without words around it, reads as that list."""
    decoder = json.JSONDecoder()
    for m in re.finditer(r"\[", text):
        try:
            value, _ = decoder.raw_decode(text, m.start())
        except json.JSONDecodeError:
            continue
        if isinstance(value, list) and value and all(isinstance(r, dict) for r in value):
            return value, None
    return [], "the answer held no JSON list of rules that could be read"


def usable_signs(study, rules):
    """The single prompt's signs as the scoring code needs them: at most MAX_RULES, each with a name, code
    that runs, and whole points from 1 to MAX_POINTS. Returns (signs kept, {name: why one was dropped})."""
    kept, dropped = [], {}
    for i, r in enumerate(rules if isinstance(rules, list) else []):
        if not isinstance(r, dict) or not r.get("code"):
            continue
        name = str(r.get("name") or f"sign_{i + 1}")
        pts = r.get("points", 1)
        pts = int(min(max(round(pts), 1), tools2.MAX_POINTS)) if isinstance(pts, (int, float)) and not isinstance(pts, bool) else 1
        sign = {"name": name, "description": r.get("description", ""), "code": r["code"], "points": pts}
        if name in {k["name"] for k in kept}:
            dropped[name] = "a second sign with this name"
        elif len(kept) >= tools2.MAX_RULES:
            dropped[name] = f"over the limit of {tools2.MAX_RULES} signs"
        else:
            try:
                study._shown(sign)
                kept.append(sign)
            except ValueError as e:
                dropped[name] = str(e)
    return kept, dropped


async def run_single_prompt(args, folder, hide):
    """The comparison from the proposal: the same model, one prompt, example rows, no tools. It writes
    the same kind of playbook as the agent (signs with points), and the same fixed code sets the two
    thresholds on the same training rows."""
    study = tools.Study(args.wallet, hide, args.seed)
    sample = example_moments(study, seed=args.seed)
    cols = study.view
    rows = sample[["label"] + cols].to_csv(index=False)
    system = prompts.system_prompt(hide, version=args.version)
    model = Claude(args.model, args.effort)
    ask = prompts.SINGLE if args.version == 1 else prompts.SINGLE_POINTS
    response = await model.create(system, None, [{"role": "user", "content": ask.format(rows=rows)}])
    text = "".join(b.text for b in response.content if b.type == "text")
    with open(os.path.join(folder, "transcript.jsonl"), "w", encoding="utf-8") as f:
        f.write(json.dumps({"role": "assistant", "content": blocks_for_log(response.content)}, ensure_ascii=False) + "\n")
    rules, problem = rules_from_text(text)
    if problem:
        print(f"  {problem}; the playbook is empty")
    state = {"wallet": args.wallet, "hide": list(hide), "seed": args.seed, "features": [], "last_rules": rules, "final_rules": rules}
    if problem:
        state["answer_problem"] = problem
    if args.version != 1:
        scorer = tools2.Study2(args.wallet, hide, args.seed)
        rules, dropped = usable_signs(scorer, rules)
        thresholds = scorer._score(rules)["thresholds"] if rules else None
        state.update({"version": 2, "last_rules": rules, "final_rules": rules or None, "thresholds": thresholds,
                      "final_thresholds": thresholds, "dropped_signs": dropped})
    with open(os.path.join(folder, "state.json"), "w", encoding="utf-8") as f:
        json.dump(state, f, indent=2, ensure_ascii=False)
    return state, {"turns": 1, "cost_usd": round(cost_of(response.usage), 4), "summary": "", "submitted": bool(rules),
                   "tokens": {k: getattr(response.usage, k, 0) for k in ("input_tokens", "output_tokens")}}


def playbook_md(wallet, mode, hide, run, scores, rules, features, thresholds=None):
    """thresholds: the checklist's {buy_at, pick_at, tie} (None for the earlier form, yes/no rules)."""
    h, t = scores["holdout"], scores["train"]
    lines = [
        f"# Playbook: {wallet}",
        "",
        f"Made by: {mode}" + (f", without {', '.join(hide)} columns" if hide else "") +
        f". {run['turns']} turns, ${run['cost_usd']:.2f}." + ("" if run["submitted"] else " The agent never submitted; this is its last scored playbook."),
    ]
    if run.get("summary"):
        # The agent's own headings sit one level down, under this section.
        summary = "\n".join("#" + l if l.startswith("#") else l for l in run["summary"].splitlines())
        lines += ["", "## What the agent found", "", summary]
    lines += [
        "",
        "## How the playbook scores on held-out time",
        "",
        f"Scored on {h['rows']} rows ({h['buys']} buys) from held-out {scores['holdout_unit']}s the agent never saw.",
        "",
        "| Rule | What it says | Precision | Recall | Lift | Precision (training) | Recall (training) |",
        "|---|---|---|---|---|---|---|",
    ]
    for r in rules:
        hs, ts = h["rules"].get(r["name"], {}), t["rules"].get(r["name"], {})
        points = f" ({r.get('points', 1)} point{'s' if r.get('points', 1) != 1 else ''})" if thresholds else ""
        lines.append(f"| {r['name']}{points} | {r.get('description', '')} | {hs.get('precision')} | {hs.get('recall')} | "
                     f"{hs.get('lift')} | {ts.get('precision')} | {ts.get('recall')} |")
    p = h["playbook"]
    whole = f"a score of {thresholds['buy_at']:g} or more" if thresholds else "any rule"
    lines += [
        f"| **{whole}** | | **{p['precision']}** | **{p['recall']}** | {p['lift']} | {t['playbook']['precision']} | {t['playbook']['recall']} |",
    ]
    if thresholds:
        o, ot = h["one_pick"], t["one_pick"]
        tie = f", ties to the higher {thresholds['tie']}" if thresholds.get("tie") else ""
        lines += [
            f"| **one pick per moment** | the top score of the moment, if {thresholds['pick_at']:g} or more{tie} | **{o['precision']}** | "
            f"**{o['recall']}** | {o['lift']} | {ot['precision']} | {ot['recall']} |",
            "",
            "A coin's score is the points of the signs it shows. The single-sign rows score each sign alone.",
        ]
    lines += [
        "",
        f"Buys no rule explains (held-out): **{p['unexplained_buys']}**.",
        "",
        "Precision: of the coins a rule says yes to, the share the wallet bought. Recall: of the wallet's buys, the "
        "share the rule says yes to. Lift: precision against picking at random (1 = no better).",
    ]
    baseline_path = os.path.join(RESULTS_DIR, wallet, "baseline" + ("-" + "-".join(hide) if hide else "") + ".json")
    if os.path.exists(baseline_path):
        with open(baseline_path, encoding="utf-8") as f:
            b = json.load(f)["holdout_scores"]
        lines += ["", f"For comparison, XGBoost on the same held-out rows: AUC {b['auc']}, picks the bought coin {b['picks_bought_coin']} of the time."]
    if scores.get("problems"):
        lines += ["", "## Problems while scoring", ""] + [f"- {k}: {v}" for k, v in scores["problems"].items()]
    lines += ["", "## Exact rules", ""]
    for f in features:
        lines += [f"Feature `{f['name']}`: {f.get('description', '')}", "", "```python", f["code"], "```", ""]
    for r in rules:
        lines += [f"Rule `{r['name']}`: {r.get('description', '')}", "", "```python", r["code"], "```", ""]
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--wallet", required=True)
    parser.add_argument("--mode", choices=["agent", "single-prompt", "fake"], default="agent")
    parser.add_argument("--hide", default="", help="comma-separated column groups to hide: " + ", ".join(data.GROUPS))
    parser.add_argument("--model", default=MODEL)
    parser.add_argument("--effort", default="high", choices=["low", "medium", "high", "xhigh", "max"])
    parser.add_argument("--max-turns", type=int, default=40)
    parser.add_argument("--budget-usd", type=float, default=5.0, help="stop exploring once this much is spent")
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--version", type=int, choices=[1, 2], default=2,
                        help="1: the earlier playbook form (3 to 8 yes/no rules, a coin is a yes if any rule says so), "
                             "kept so the runs under results/<wallet>/superseded-* can be reproduced")
    parser.add_argument("--no-starter", action="store_true",
                        help="without suggest_checklist, the rule learner's first checklist (study.no_starter)")
    args = parser.parse_args()
    if args.no_starter and (args.mode == "single-prompt" or args.version == 1):
        raise SystemExit("--no-starter is for the agent's own runs")
    hide = tuple(h for h in args.hide.split(",") if h)
    data.load_env()
    if args.mode != "fake" and not (os.environ.get("ANTHROPIC_API_KEY") or os.environ.get("ANTHROPIC_AUTH_TOKEN")):
        raise SystemExit("ANTHROPIC_API_KEY is empty in .env. Create one at platform.claude.com -> API keys.")
    if not os.path.exists(data.path_for(args.wallet)):
        raise SystemExit(f"no data/final/{args.wallet}.csv; run the collector first")

    stamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
    second = args.version == 2  # the playbook is a point-scored checklist
    label = "no-starter" if args.no_starter and args.mode == "agent" else args.mode + ("" if second else "1")  # results/<wallet>/agent1-...: no table reads the earlier form
    folder = os.path.join(RESULTS_DIR, args.wallet, f"{label}{'-' + '-'.join(hide) if hide else ''}-{stamp}")
    os.makedirs(folder)
    print(f"{args.wallet}: {label}" + (f", hiding {', '.join(hide)}" if hide else "") + f" -> {folder}")
    started = time.time()
    runner = run_single_prompt if args.mode == "single-prompt" else run_agent
    try:
        state, run = asyncio.run(runner(args, folder, hide))
    except BaseException as e:
        message = service_error(e)
        if message is None:
            raise
        raise SystemExit("  " + message)

    rules = state["final_rules"] or state["last_rules"] or []
    print("  scoring the playbook on held-out time")
    thresholds = (state.get("final_thresholds") if state["final_rules"] else state.get("thresholds")) if second else None
    scores = judge.judge(args.wallet, hide, args.seed, state["features"], rules, thresholds)
    run.update({"wallet": args.wallet, "mode": args.mode, "version": args.version, "model": args.model if args.mode != "fake" else "fake",
                "effort": args.effort, "hide": list(hide), "starter": not args.no_starter, "seed": args.seed, "seconds": round(time.time() - started, 1)})
    with open(os.path.join(folder, "run.json"), "w", encoding="utf-8") as f:
        json.dump(run, f, indent=2, ensure_ascii=False)
    with open(os.path.join(folder, "playbook.json"), "w", encoding="utf-8") as f:
        json.dump({**({"version": 2, "thresholds": thresholds} if thresholds else {}),
                   "features": state["features"], "rules": rules, "scores": scores}, f, indent=2, ensure_ascii=False)
    with open(os.path.join(folder, "playbook.md"), "w", encoding="utf-8") as f:
        f.write(playbook_md(args.wallet, label, hide, run, scores, rules, state["features"], thresholds))
    p = scores["holdout"]["playbook"]
    print(f"  held-out: precision {p['precision']}, recall {p['recall']}, unexplained {p['unexplained_buys']}"
          f"  ({run['turns']} turns, ${run['cost_usd']:.2f})")
    if thresholds:
        o = scores["holdout"]["one_pick"]
        print(f"  held-out, one pick per moment: precision {o['precision']}, recall {o['recall']}")
    print(f"  -> {os.path.join(folder, 'playbook.md')}")


if __name__ == "__main__":
    main()
