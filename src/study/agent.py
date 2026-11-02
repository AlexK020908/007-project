"""The agent: Claude works through the four MCP tools on its own until it submits a playbook, then
the fixed judge scores that playbook on held-out time.

    python -m study.agent --wallet decu                       # the agent (Claude Opus 5.5)
    python -m study.agent --wallet decu --hide offchain       # without description and links
    python -m study.agent --wallet decu --hide copytrading    # without who-bought-before and waiting bots
    python -m study.agent --wallet decu --mode single-prompt  # comparison: one prompt, no tools
    python -m study.agent --wallet decu --mode fake           # scripted stand-in for Claude: tests the plumbing, free

Each run writes results/<wallet>/<run>/: playbook.md (for people), playbook.json, run.json (cost, turns,
tokens), transcript.jsonl (everything Claude said and every tool call), tool_calls.jsonl, state.json.

Claude is reached with the regular Claude API and this file's own loop, not the Agent SDK: the Agent SDK
is Claude Code with file and terminal access, which would let the agent open the held-out data. Here it
has the four tools and nothing else. Needs ANTHROPIC_API_KEY (or an `ant auth login` profile), except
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

from . import data, judge, prompts, tools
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


async def run_agent(args, folder, hide):
    state_path, log_path = os.path.join(folder, "state.json"), os.path.join(folder, "tool_calls.jsonl")
    server = StdioServerParameters(
        command=sys.executable,
        args=["-m", "study.mcp_server", "--wallet", args.wallet, "--hide", ",".join(hide), "--seed", str(args.seed),
              "--state", state_path, "--log", log_path],
        cwd=data.ROOT,
        env=child_env(),  # the default would drop TRADER_DATA_DIR and TRADER_RESULTS_DIR
    )
    model = Fake() if args.mode == "fake" else Claude(args.model, args.effort)
    system = prompts.system_prompt(hide, turns=args.max_turns)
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


async def run_single_prompt(args, folder, hide):
    """The comparison from the proposal: the same model, one prompt, example rows, no tools."""
    study = tools.Study(args.wallet, hide, args.seed)
    ids = study.df.loc[study.labels == 1, "decision_id"].drop_duplicates().head(40)
    sample = study.df[study.df["decision_id"].isin(ids)]
    cols = study.view
    rows = sample[["label"] + cols].to_csv(index=False)
    system = prompts.system_prompt(hide)
    model = Claude(args.model, args.effort)
    response = await model.create(system, None, [{"role": "user", "content": prompts.SINGLE.format(rows=rows)}])
    text = "".join(b.text for b in response.content if b.type == "text")
    with open(os.path.join(folder, "transcript.jsonl"), "w", encoding="utf-8") as f:
        f.write(json.dumps({"role": "assistant", "content": blocks_for_log(response.content)}, ensure_ascii=False) + "\n")
    match = re.search(r"\[.*\]", text, re.S)
    rules = json.loads(match.group(0)) if match else []
    state = {"wallet": args.wallet, "hide": list(hide), "seed": args.seed, "features": [], "last_rules": rules, "final_rules": rules}
    with open(os.path.join(folder, "state.json"), "w", encoding="utf-8") as f:
        json.dump(state, f, indent=2, ensure_ascii=False)
    return state, {"turns": 1, "cost_usd": round(cost_of(response.usage), 4), "summary": "", "submitted": bool(rules),
                   "tokens": {k: getattr(response.usage, k, 0) for k in ("input_tokens", "output_tokens")}}


def playbook_md(wallet, mode, hide, run, scores, rules, features):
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
        lines.append(f"| {r['name']} | {r.get('description', '')} | {hs.get('precision')} | {hs.get('recall')} | "
                     f"{hs.get('lift')} | {ts.get('precision')} | {ts.get('recall')} |")
    p = h["playbook"]
    lines += [
        f"| **any rule** | | **{p['precision']}** | **{p['recall']}** | {p['lift']} | {t['playbook']['precision']} | {t['playbook']['recall']} |",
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
    args = parser.parse_args()
    hide = tuple(h for h in args.hide.split(",") if h)
    data.load_env()
    if args.mode != "fake" and not (os.environ.get("ANTHROPIC_API_KEY") or os.environ.get("ANTHROPIC_AUTH_TOKEN")):
        raise SystemExit("ANTHROPIC_API_KEY is empty in .env. Create one at platform.claude.com -> API keys.")
    if not os.path.exists(data.path_for(args.wallet)):
        raise SystemExit(f"no data/final/{args.wallet}.csv; run the collector first")

    stamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
    folder = os.path.join(RESULTS_DIR, args.wallet, f"{args.mode}{'-' + '-'.join(hide) if hide else ''}-{stamp}")
    os.makedirs(folder)
    print(f"{args.wallet}: {args.mode}" + (f", hiding {', '.join(hide)}" if hide else "") + f" -> {folder}")
    started = time.time()
    runner = run_single_prompt if args.mode == "single-prompt" else run_agent
    state, run = asyncio.run(runner(args, folder, hide))

    rules = state["final_rules"] or state["last_rules"] or []
    print("  scoring the playbook on held-out time")
    scores = judge.judge(args.wallet, hide, args.seed, state["features"], rules)
    run.update({"wallet": args.wallet, "mode": args.mode, "model": args.model if args.mode != "fake" else "fake",
                "effort": args.effort, "hide": list(hide), "seed": args.seed, "seconds": round(time.time() - started, 1)})
    with open(os.path.join(folder, "run.json"), "w", encoding="utf-8") as f:
        json.dump(run, f, indent=2, ensure_ascii=False)
    with open(os.path.join(folder, "playbook.json"), "w", encoding="utf-8") as f:
        json.dump({"features": state["features"], "rules": rules, "scores": scores}, f, indent=2, ensure_ascii=False)
    with open(os.path.join(folder, "playbook.md"), "w", encoding="utf-8") as f:
        f.write(playbook_md(args.wallet, args.mode, hide, run, scores, rules, state["features"]))
    p = scores["holdout"]["playbook"]
    print(f"  held-out: precision {p['precision']}, recall {p['recall']}, unexplained {p['unexplained_buys']}"
          f"  ({run['turns']} turns, ${run['cost_usd']:.2f})")
    print(f"  -> {os.path.join(folder, 'playbook.md')}")


if __name__ == "__main__":
    main()
