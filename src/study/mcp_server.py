"""The agent's eight tools, served over MCP (stdio), for one wallet (study.tools2, on top of study.tools).
With --version 1, the earlier seven (yes/no rules), kept so earlier runs can be reproduced.

The agent starts this itself. To use the same tools from Claude Code, add it as an MCP server:

    claude mcp add trader-study -- <path to .venv python> -m study.mcp_server --wallet decu

(run from the trader-strategy folder). Nothing is printed to the screen: the screen is the MCP
channel. Calls go to --log, features and rules to --state.
"""
import argparse
import logging

from mcp.server.mcpserver import MCPServer

from .tools import MAX_COMPARE, MAX_RULES, MAX_SAMPLE, Study
from .tools2 import MAX_POINTS, Study2

# The launch index's client logs every HTTP request; keep those lines off the screen during a run.
logging.getLogger("httpx").setLevel(logging.WARNING)

INSTRUCTIONS = (
    "Tools for studying one crypto wallet's buying decisions on pump.fun. Each row is a moment when the "
    "wallet bought a coin (label 1) or a coin it could have bought at that same moment but didn't (label 0), "
    "described only by what was known before the moment. You only ever see the training part of the data."
)

CODE_HELP = (
    "`row` is a dict from column name to value (None when empty); use row.get(...). Only built-ins, math, re and "
    "statistics are available: no imports, files or network. Keep it simple and fast."
)


def build(study, starter=True):
    server = MCPServer(name="trader-study", instructions=INSTRUCTIONS)

    @server.tool(description=(
        f"Compare bought and skipped coins on up to {MAX_COMPARE} columns (or your added features) at once. For "
        "each value (numbers are grouped into ranges, with zero on its own when common) it returns share_of_buys "
        "(of the wallet's buys, the share with this value), share_of_skipped (the same for skipped coins), rows, and "
        "share_bought (of rows with this value, the share bought). The fastest way to profile what kind of coin "
        "the wallet buys. Optional `where` (code defining `def rule(row)`) limits the rows first. " + CODE_HELP
    ))
    def compare(columns: list[str], where: str | None = None) -> str:
        return study.call("compare", columns=columns, where=where)

    @server.tool(description=(
        "Who the wallet copies, on the training part: every buy worth 0.5+ SOL by another wallet on any pump.fun coin "
        "(bonding curve or PumpSwap, priced in SOL or another token), and whether this wallet bought the same coin "
        "right after (same or next block). Returns the follow rate for all big buys, by size and by where the buy "
        "happened, and the wallets it followed most, each with its big buys, how many it followed, "
        "follow_rate, lift (against big buys in general), how many slots after, the share in the same block, the "
        "average places behind in that block, and a name if it's a known wallet. Use it to tell copytrading from "
        "independent buying, and a fixed list of wallets from reacting to any big buy."
    ))
    def leaders(top: int = 20) -> str:
        return study.call("leaders", top=top)

    @server.tool(description=(
        f"Show up to {MAX_SAMPLE} random rows from the training part, with their label. Filter by label (1 bought, "
        "0 skipped) and/or by `where`, Python code defining `def rule(row): return True/False`. Pick columns with "
        "`columns` (default: a compact set of key columns plus your added features). Long text is cut to 100 "
        "characters. " + CODE_HELP
    ))
    def sample_examples(n: int = 8, label: int | None = None, where: str | None = None,
                        columns: list[str] | None = None, seed: int | None = None) -> str:
        return study.call("sample_examples", n=n, label=label, where=where, columns=columns, seed=seed)

    @server.tool(description=(
        "Name similarity from the launch index (Qdrant): `n` example rows (filter by `label` 1/0 and/or `where`, "
        "Python code defining `def rule(row): return True/False`), each with the `top` launches most like it by "
        "name and ticker that launched in the `hours` before its moment (never after), how alike (cosine), how "
        "long before, and whether they had reached 5x or finished their curve by then. Use it to see metas "
        "(many alike at once) and vamps (copies of a coin that took off)."))
    def similar_launches(n: int = 5, label: int | None = None, where: str | None = None, hours: float = 6,
                         top: int = 8, seed: int | None = None) -> str:
        return study.call("similar_launches", n=n, label=label, where=where, hours=hours, top=top, seed=seed)

    @server.tool(description=(
        "Add a column computed from each row: `code` defines `def feature(row): return <number, True/False, text or "
        "None>`. Returns how it differs between bought and skipped coins on the training part (means, medians, "
        "AUC alone, or the top values with their share bought). Added columns can be used in later features, "
        "rules, train_xgb and sample_examples. " + CODE_HELP
    ))
    def add_feature(name: str, code: str, description: str = "") -> str:
        return study.call("add_feature", name=name, code=code, description=description)

    if getattr(study, "version", 1) == 1:
        @server.tool(description=(
            "Train XGBoost on the training part, cross-validated over separate stretches of time, and return how well it "
            "predicts the buys (AUC; how often it picks the bought coin among those of its moment) and which columns "
            "matter most. Use it to find signal and to see how close your rules get to it. `columns` limits the "
            "columns used (default: all, plus your added features)."
        ))
        def train_xgb(columns: list[str] | None = None) -> str:
            return study.call("train_xgb", columns=columns)

        @server.tool(description=(
            f"Score a playbook on the training part: a list of up to {MAX_RULES} rules, each "
            "{name, description, code} where code defines `def rule(row): return True/False`. Returns each rule's "
            "precision (of the rows it says yes to, the share bought), recall (of the buys, the share it says yes to) "
            "and lift, and the same for the whole playbook (any rule saying yes), plus the share of buys no rule "
            "explains. Call it with final=true to submit your finished playbook; it is then scored once on held-out "
            "time you never see. " + CODE_HELP
        ))
        def evaluate(rules: list[dict], final: bool = False) -> str:
            return study.call("evaluate", rules=rules, final=final)

        return server

    @server.tool(description=(
        "Train XGBoost on the rows you explore, cross-validated over separate stretches of time. Returns how well it "
        "predicts the buys (AUC; how often it picks the bought coin among those of its moment) and the columns that "
        "matter most, each with its typical (median) value for bought and for skipped coins, so you can see which "
        "way it points. Call it again after adding features: if the scores don't move, the features add nothing the "
        "columns didn't already say. `columns` limits the columns used (default: all, plus your added features)."
    ))
    def train_xgb(columns: list[str] | None = None) -> str:
        return study.call("train_xgb", columns=columns)

    if starter:
        @server.tool(description=(
            "A first checklist, built by a simple learner with no knowledge of the market: for each column the one "
            "threshold that best separates bought from skipped coins, then up to `signs` of those added one at a time "
            "while they help, 1 point each. Returns the signs as ready-to-use rules with their share among buys and "
            "skipped coins, and the checklist's scores as evaluate would give them. This is the bar to beat on "
            "validation. Call it again after adding features to let the learner use them."
        ))
        def suggest_checklist(signs: int = 10) -> str:
            return study.call("suggest_checklist", signs=signs)

    @server.tool(description=(
        f"Score a checklist: up to {MAX_RULES} signs, each {{name, description, code, points}} where code defines "
        f"`def rule(row): return True/False` and points is a whole number from 1 to {MAX_POINTS} (default 1). A coin's "
        "score is the points of the signs it shows. Fixed code sets two thresholds on the rows you explore: the "
        "score from which a coin judged alone counts as a buy, and the lowest score at which the top-scoring coin "
        "of a moment is picked (the wallet buys one coin at a moment; ties go to the higher value of `tie`, a "
        "column you may name, else one chosen for you). Returns precision, recall and F1 both ways (each coin "
        "alone; one pick per moment), on the rows you explore (fit) and on validation: training weeks no other "
        "tool shows. Judge by validation, the two F1s added. Also returns each sign's share among buys and "
        "skipped coins and what validation would be without it; your best validation so far; and "
        "where_the_model_disagrees: of the moments where the playbook picked a skipped coin or nothing, how often "
        "XGBoost picks the bought coin, and which columns separate your wrong picks from your right ones and the "
        "buys you miss from the buys you catch. Call it with final=true to submit; the playbook is then scored "
        "once on held-out time you never see. " + CODE_HELP
    ))
    def evaluate(rules: list[dict], tie: str | None = None, final: bool = False) -> str:
        return study.call("evaluate", rules=rules, tie=tie, final=final)

    return server


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--wallet", required=True)
    parser.add_argument("--hide", default="")
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--state", help="where features and rules are saved")
    parser.add_argument("--log", help="where every tool call is logged")
    parser.add_argument("--version", type=int, choices=[1, 2], default=2, help="1: the earlier tools (yes/no rules)")
    parser.add_argument("--no-starter", action="store_true", help="without suggest_checklist")
    args = parser.parse_args()
    study = (Study2 if args.version == 2 else Study)(args.wallet, tuple(h for h in args.hide.split(",") if h), args.seed, args.state, args.log)
    build(study, not args.no_starter).run("stdio")


if __name__ == "__main__":
    main()
