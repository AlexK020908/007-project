"""The report's result figures, drawn from results/uncertainty.json (python -m study.uncertainty first)
and, for the rule learner, results/compare.json (python -m study.compare):

- agent_vs_single.pdf: per wallet, the held-out F1 of the agent's playbook (mean of its runs) beside the
  single prompt's, each with its 95% range over held-out days, and the rule learner's F1 as a mark; one
  panel for each way of scoring (each coin alone; one pick per moment);
- ablations.pdf: per wallet, the change in F1 when the off-chain or the copy-trading columns are hidden
  from the agent, with the 95% range of that change; the same two panels.

Writes PDFs (and PNGs, for slides) to results/figures/.

    python -m study.figures
"""
import json, os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from . import evaluate

RESULTS = evaluate.RESULTS
OUT = os.path.join(RESULTS, "figures")
INK, INK_2, GRID, SURFACE = "#0b0b0b", "#52514e", "#e4e3df", "#ffffff"
AGENT, SINGLE = "#2a78d6", "#eb6834"         # categorical slots 1 and 2
OFFCHAIN, COPYTRADING = "#1baf7a", "#6250d6"  # different entities, so different hues from the first figure
KIND_ORDER = {"bot": 0, "copytrader": 1, "human": 2}
SHORT = {"bot": "bot", "copytrader": "copy", "human": "human"}
WAYS = [("alone", "Each coin alone"), ("pick", "One pick per moment")]

plt.rcParams.update({
    "font.size": 8, "axes.labelsize": 8, "axes.titlesize": 8.5, "xtick.labelsize": 7.5, "ytick.labelsize": 7.5,
    "legend.fontsize": 7.5, "axes.edgecolor": GRID, "axes.labelcolor": INK, "xtick.color": INK_2, "ytick.color": INK,
    "text.color": INK, "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False,
    "pdf.fonttype": 42, "font.family": "DejaVu Sans",
})


def load():
    with open(os.path.join(RESULTS, "uncertainty.json"), encoding="utf-8") as f:
        u = json.load(f)
    kinds = dict(evaluate.wallets())
    rows = [w for w in u["wallets"] if "agent" in w["conditions"]]
    # Bots and copytraders first, then humans by the agent's one-pick F1, so the panel reads top to bottom.
    rows.sort(key=lambda w: (KIND_ORDER.get(kinds.get(w["wallet"]), 9), -w["conditions"]["agent"]["pick"]["f1"]))
    cmp = evaluate.load_json(os.path.join(RESULTS, "compare.json"))
    learner = {r["wallet"]: r["learner"]["holdout"] for r in cmp["wallets"]} if isinstance(cmp, dict) else {}
    return rows, kinds, learner


def interval(ax, y, c, metric, color, label, scale=100):
    lo, hi = (v * scale for v in c[f"{metric}_95"])
    ax.plot([lo, hi], [y, y], color=color, lw=1.6, solid_capstyle="round", zorder=2)
    ax.plot([c[metric] * scale], [y], "o", ms=5, color=color, mec=SURFACE, mew=1.0, zorder=3, label=label)


def style(ax, labels, xlabel, xlim):
    ax.set_yticks(range(len(labels)))
    ax.set_yticklabels(labels)
    ax.set_xlim(*xlim)
    ax.set_xlabel(xlabel, color=INK_2)
    ax.grid(axis="x", color=GRID, lw=0.6)
    ax.tick_params(axis="y", length=0)
    ax.set_axisbelow(True)


def agent_vs_single(rows, kinds, learner):
    labels = [f"{w['wallet']} ({SHORT.get(kinds.get(w['wallet']), '?')})" for w in rows]
    fig, axes = plt.subplots(1, 2, figsize=(7.0, 3.5), sharey=True)
    for ax, (way, title) in zip(axes, WAYS):
        for i, w in enumerate(rows):
            a, s = w["conditions"]["agent"][way], (w["conditions"].get("single-prompt") or {}).get(way)
            interval(ax, i - 0.22, a, "f1", AGENT, "Agent (mean of 2 runs)" if i == 0 else None)
            if s:
                interval(ax, i, s, "f1", SINGLE, "Single prompt, no tools" if i == 0 else None)
            if w["wallet"] in learner:
                ax.plot([learner[w["wallet"]][way]["f1"] * 100], [i + 0.22], "D", ms=4, mfc=SURFACE, mec=INK_2, mew=1.0, zorder=3,
                        label="Rule learner, no LLM" if i == 0 else None)
        style(ax, labels, "F1 on held-out time (%)", (0, 100))
        ax.set_title(title, loc="left", color=INK)
    axes[0].invert_yaxis()  # once: the panels share the axis, so inverting each would undo it
    handles, names = axes[0].get_legend_handles_labels()
    fig.legend(handles, names, loc="upper center", ncol=3, frameon=False, bbox_to_anchor=(0.55, 1.0))
    fig.tight_layout(rect=(0, 0, 1, 0.93))
    save(fig, "agent_vs_single")


def ablations(rows, kinds):
    labels = [f"{w['wallet']} ({SHORT.get(kinds.get(w['wallet']), '?')})" for w in rows]
    fig, axes = plt.subplots(1, 2, figsize=(7.0, 3.5), sharey=True)
    ends = [0.0]
    for ax, (way, title) in zip(axes, WAYS):
        ax.axvline(0, color=INK_2, lw=0.8, zorder=1)
        for i, w in enumerate(rows):
            for dy, key, color, name in ((-0.17, "agent-without-offchain", OFFCHAIN, "Without off-chain columns"),
                                        (0.17, "agent-without-copytrading", COPYTRADING, "Without copy-trading columns")):
                c = (w["conditions"].get(key) or {}).get(way)
                if not c or "f1_minus_agent" not in c:
                    continue
                d = {"f1": c["f1_minus_agent"], "f1_95": c["f1_minus_agent_95"]}
                ends += [v * 100 for v in d["f1_95"]]
                interval(ax, i + dy, d, "f1", color, name if i == 0 else None)
        ax.set_title(title, loc="left", color=INK)
    lo, hi = 5 * int(min(ends) // 5) - 5, 5 * int(max(ends) // 5) + 10
    for ax in axes:
        style(ax, labels, "points of F1, ablated minus full agent", (lo, hi))
    axes[0].invert_yaxis()  # once: the panels share the axis, so inverting each would undo it
    handles, names = axes[0].get_legend_handles_labels()
    fig.legend(handles, names, loc="upper center", ncol=2, frameon=False, bbox_to_anchor=(0.55, 1.0))
    fig.tight_layout(rect=(0, 0, 1, 0.93))
    save(fig, "ablations")


def save(fig, name):
    os.makedirs(OUT, exist_ok=True)
    for ext in ("pdf", "png"):
        fig.savefig(os.path.join(OUT, f"{name}.{ext}"), dpi=220, facecolor=SURFACE)
    plt.close(fig)
    print(f"-> {os.path.join(OUT, name)}.pdf")


def main():
    rows, kinds, learner = load()
    agent_vs_single(rows, kinds, learner)
    ablations(rows, kinds)


if __name__ == "__main__":
    main()
