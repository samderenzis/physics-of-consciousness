"""Level 2 - one made-up mind, twelve states, ten verdicts.
Status: [Proposed here].

The same small network is put in twelve states, from seeing clearly to having no cortex. Each main theory
reads the run by its own rule and says whether anything is felt, or, for three states, whether the picture is. The mind is a made-up one, so the toy
can't say who is right. It shows where they part.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, toy_title  # noqa: E402
from _one_mind import ABOUT_THE_PICTURE, JUDGES, STATES, verdicts  # noqa: E402
from _weird import INK, SOFT, blank, finish  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap  # noqa: E402

BRAIN = [j for j in JUDGES if j not in ("Panpsychism", "Consciousness first", "Orch OR")]


def main(quick=False):
    print(toy_title(__file__))
    names = list(STATES)
    table, says = np.empty((len(names), len(JUDGES))), []
    for i, n in enumerate(names):
        v, s = verdicts(n)
        table[i] = [v[j] for j in JUDGES]
        says.append(s)
    brain = [JUDGES.index(j) for j in BRAIN]
    agree = []
    for n, row, s in zip(names, table, says):
        speak = [b for b in brain if abs(row[b] - 0.5) > 0.17]
        yes = int((row[speak] > 0.5).sum())
        if yes in (0, len(speak)):
            agree.append(n)
        print(f"  {n:20s} " + " ".join(f"{x:4.2f}" for x in row) + f"   brain theories saying yes: {yes} of {len(speak)}; can say so: {'yes' if s else 'no'}")
    print(f"  columns: {', '.join(JUDGES)}")
    print(f"  the brain theories that speak agree on {len(agree)} of {len(names)} states: {', '.join(agree)}")
    same = np.array([[((table[:, a] > 0.5) == (table[:, b] > 0.5)).mean() for b in brain] for a in brain])
    np.fill_diagonal(same, np.nan)
    hi, lo = np.unravel_index(np.nanargmax(same), same.shape), np.unravel_index(np.nanargmin(same), same.shape)
    print(f"  closest pair: {BRAIN[hi[0]]} and {BRAIN[hi[1]]} ({100 * same[hi]:.0f} %); furthest: {BRAIN[lo[0]]} and {BRAIN[lo[1]]} ({100 * same[lo]:.0f} %)")
    fig, ax = plt.subplots(figsize=(11, 8))
    shown = np.where(np.abs(table - 0.5) < 0.17, np.nan, table)
    ax.imshow(shown, cmap=LinearSegmentedColormap.from_list("w", ["#eeeeee", "#f7c98b", "#f47230"]), vmin=0, vmax=1, aspect="auto")
    for i in range(len(names)):
        for j in range(len(JUDGES)):
            ax.text(j, i, "yes" if table[i, j] > 0.67 else "no" if table[i, j] < 0.33 else "·", ha="center", va="center", color=INK if table[i, j] > 0.67 else SOFT, fontsize=11)
    blank(ax)
    ax.set_xticks(range(len(JUDGES)), [j.replace(" ", "\n") for j in JUDGES], fontsize=10.5)
    ax.set_yticks(range(len(names)), [n + (" *" if n in ABOUT_THE_PICTURE else "") for n in names])
    ax.text(-0.5, len(names) - 0.25, "* here the question is whether the picture is felt. A dot: the theory has no say", color=SOFT, fontsize=11, va="top")
    ax.xaxis.tick_top()
    ax.tick_params(length=0)
    finish(fig, __file__, "Is anything felt? Ten theories look at one mind in twelve states", 74)


if __name__ == "__main__":
    main(quick=quick_flag())
