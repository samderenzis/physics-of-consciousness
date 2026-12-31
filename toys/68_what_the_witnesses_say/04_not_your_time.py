"""Level 1 - What people were told when they were sent back.

Status: [Proposed here]
Counts the reasons given in accounts where the person is sent back or turns back,
and compares them with a published series from India, where the reason is nearly
always a mistake.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from math import comb  # noqa: E402

from _common import np, plt, quick_flag, savefig, toy_title  # noqa: E402
from _account_tools import BLUE, INK, NEAR_DEATH, accounts, clean  # noqa: E402

REASONS = (("nottime", "not your time, or not ready"), ("family", "someone needs you"), ("choice", "it was my choice"),
           ("none", "no reason told"), ("work", "work left to do"), ("cantstay", "you can't stay"), ("mistake", "a mistake"))
HOW = {"w": "heard as words", "m": "understood without speech", "f": "only felt", "": "not clear"}
WHO = {"being": "a being", "dead": "someone who had died", "voice": "a voice"}
INDIA = (33, 37)               # Hoskote, sent back for a mistake (its other table says mistake or not yet time)


def exact_test(a, n, b, m):
    """One-sided chance of a split at least this uneven if both groups were alike (Fisher)."""
    total = a + b
    return sum(comb(n, i) * comb(m, total - i) for i in range(a, min(n, total) + 1)) / comb(n + m, total)


def main(quick=False):
    print(toy_title(__file__))
    everyone = accounts(NEAR_DEATH + ("OBE",))
    back = [r for r in everyone if r["sentback_T"] == "y"]
    n = [sum((r["why"] or "none") == c for r in back) for c, _ in REASONS]
    print(f"  {len(back)} of {len(everyone)} tell of being sent back or turning back")
    for (_, word), k in zip(REASONS, n):
        print(f"  {word:30s} {k:2d} = {100 * k / len(back):.0f} %")
    now = [r for r in back if r["why"] == "nottime"]
    for table, key in ((WHO, "who"), (HOW, "how")):
        print("  not your time: " + ", ".join(f"{w} {sum(r[key] == c for r in now)}" for c, w in table.items()))
    print(f"  not your time, never heard of such experiences before: {sum(r['heard'] == 'n' for r in now)} of"
          f" {sum(r['heard'] in ('y', 'n') for r in now)} who say")
    sure = [r for r in back if r["why"] not in ("", "none")]
    p = exact_test(INDIA[0], INDIA[1], n[-1], len(sure))
    print(f"  a mistake: {n[-1]} of {len(sure)} here with a reason, {INDIA[0]} of {INDIA[1]} in the Indian series;"
          f" chance of that by luck about 1 in 10^{-np.log10(p):.0f}")
    if quick:
        return
    fig, ax = plt.subplots(figsize=(7.8, 4))
    order = np.argsort(n, kind="stable")
    ax.barh(range(len(n)), [n[i] for i in order], height=0.62, color=BLUE)
    for j, i in enumerate(order):
        ax.text(n[i] + 0.2, j, str(n[i]), va="center", fontsize=9.5, color=INK)
    ax.set_yticks(range(len(n)), [REASONS[i][1] for i in order])
    clean(ax, "people", title=f"Reasons given, among {len(back)} people sent back or turning back")
    ax.grid(axis="y", visible=False)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
