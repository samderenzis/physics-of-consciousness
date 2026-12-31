"""Level 4 - Two tests that could tell: a hidden picture, and a key nobody else has.
Status: [Proposed here] (labels as in the README's label table).

Two hospital studies hid pictures for people who might leave their bodies during a cardiac arrest, and
nobody saw one. The first half counts how many people were ever in a position to, and sizes a better
study, where every patient takes part. The second half takes the sealed messages and set locks that several
people left to be opened only by a word from them after death. None has been. It asks what that silence
shows, and designs a version that would work if mediums are as good as their best published results.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scipy.stats import binom  # noqa: E402

from _common import np, plt, quick_flag, savefig, toy_title  # noqa: E402
from _cross_tools import BLUE, INK, MUTED, ORANGE, clean  # noqa: E402

FUNNEL = [("hearts that stopped", 2060), ("lived", 330), ("interviewed", 140), ("interviewed in full", 101),
          ("saw or heard the room", 2)]
NO_SHELF = 0.78        # share of the arrests that happened in rooms with no hidden picture
BEST = 38 / 58         # best published blind score, picking the right reading out of two
SILENT = 7             # people named in the review who left a test and then died; none opened by a message


def needed(q, power=0.95):
    """Arrests needed so that at least one viewer is expected with this power, if a share q of viewers see the picture."""
    per_arrest = FUNNEL[-1][1] / FUNNEL[0][1]
    return np.log(1 - power) / np.log(1 - q * per_arrest)


def forced(rate, choices, alpha, power):
    """Patients and pass mark when each picks one of several pictures and a share of them really perceived it."""
    p1 = 1 / choices + rate * (1 - 1 / choices)
    n = 20
    while True:
        k = binom.isf(alpha, n, 1 / choices) + 1
        if binom.sf(k - 1, n, p1) >= power:
            return n, int(k), p1
        n = int(n * 1.03) + 1


def hidden_picture(quick, ax):
    """Who could have seen the picture, and how large a study has to be."""
    print("  The first study, step by step:")
    for name, n in FUNNEL:
        print(f"    {name:24s} {n:5d}")
    viewers = FUNNEL[-1][1]
    print(f"    expected to have had a picture above them: {viewers * (1 - NO_SHELF):.2f} of a person")
    print(f"  If leaving the body were real and never missed, the chance of a blank was still {NO_SHELF ** viewers:.0%}.\n")
    print("  Arrests needed, with a picture in every room, before a blank counts against it (19 times in 20):")
    qs = (1.0, 0.5, 0.2, 0.1)
    for q in qs:
        print(f"    if {q:.0%} of those who look down would notice it: {needed(q):,.0f}")
    print("\n  The other way: a planned stop, and every patient picks 1 of 4 pictures afterwards.")
    rows = [(r, *forced(r, 4, 0.001, 0.9)) for r in (0.2, 0.1, 0.05, 0.02)]
    for r, n, k, p in rows:
        print(f"    if {r:.0%} really perceived it: {n:,} patients, pass at {k:,} right (luck gives {n / 4:,.0f})")
    print()
    if quick:
        return
    names = [f[0] for f in FUNNEL] + ["with a picture there"]
    vals = [f[1] for f in FUNNEL] + [viewers * (1 - NO_SHELF)]
    ax[0].barh(range(6), vals, color=[BLUE] * 5 + [ORANGE], height=0.6, left=0.1)
    ax[0].set_xscale("log")
    ax[0].set_xlim(0.1, 20000)
    ax[0].set_yticks(range(6))
    ax[0].set_yticklabels(names)
    ax[0].invert_yaxis()
    for i, v in enumerate(vals):
        ax[0].text((v + 0.1) * 1.15, i, f"{v:,.0f}" if v >= 1 else f"{v:.2f}", va="center", color=INK)
    clean(ax[0], "people (each step is ten times)", "", "The test nobody was there to take")
    r = np.array([x[0] for x in rows]) * 100
    ax[1].plot(r, [x[1] for x in rows], "o-", color=BLUE, lw=2.4, label="planned stops, everyone picks 1 of 4")
    ax[1].plot(np.array(qs) * 100, [needed(q) for q in qs], "s-", color=MUTED, lw=2, label="cardiac arrests, waiting for a viewer")
    ax[1].set_xscale("log")
    ax[1].set_yscale("log")
    ax[1].set_xticks([2, 5, 10, 20, 50, 100])
    ax[1].set_xticklabels([2, 5, 10, 20, 50, 100])
    ax[1].legend(frameon=False, fontsize=9, loc="lower right", bbox_to_anchor=(1, 0.02))
    ax[1].set_ylim(40, 60000)
    clean(ax[1], "share who would perceive the picture (%)", "people needed", "What a real test would take")


def bit_right(readings, p=BEST):
    """Chance that the majority of an odd number of readings gives one yes-or-no answer rightly."""
    return binom.sf(readings // 2, readings, p)


def opened(bits, readings, p=BEST):
    """Chance that every answer of the key comes out right."""
    return bit_right(readings, p) ** bits


def sealed_key(quick, ax):
    """How often a key of yes-or-no answers opens, by readings per answer."""
    print(f"  People who left a sealed test and have died: {SILENT}. Opened by a message: 0.")
    print(f"  That still allows up to {1 - 0.05 ** (1 / SILENT):.0%} of the dead to be able to do it, so it proves little.\n")
    h = 1 + BEST * np.log2(BEST) + (1 - BEST) * np.log2(1 - BEST)
    print(f"  Best published blind score: {BEST:.1%} where luck gives 50 %. That carries {h:.3f} bits a reading.")
    bits = 20
    print(f"  A key of {bits} yes-or-no answers: a blind guess opens it 1 time in {2**bits:,}.")
    ns = np.arange(1, 122, 20 if quick else 2)
    for n in (15, 45, 75):
        print(f"    {n} readings for each answer, {n * bits:,} in all: opens {opened(bits, n):.0%} of the time if that score is real")
    print("  One opened key settles whether information gets through. It would not show where it came from,")
    print("  so half the keys should belong to people who are still alive.\n")
    if quick:
        return
    for p, col, name in ((BEST, ORANGE, "as good as the best published score"), (0.55, BLUE, "a much weaker 55 %"), (0.5, MUTED, "luck")):
        ax.plot(ns * bits, [opened(bits, n, p) * 100 for n in ns], color=col, lw=2.6)
        ax.text(ns[-1] * bits * 1.01, opened(bits, ns[-1], p) * 100 + (2 if p == 0.55 else 0), name, fontsize=9.5, color=INK, va="center")
    ax.set_xlim(0, 3500)
    ax.set_ylim(-2, 104)
    clean(ax, "blind readings in all", "chance that the key opens (%)", "")
    ax.set_title("If mediums are as good as reported, they could open a box that nobody can guess", fontsize=10.5, loc="left")


def main(quick=False):
    print(toy_title(__file__), "\n")
    fig = None if quick else plt.figure(figsize=(11.5, 9.4))
    g = None if quick else fig.add_gridspec(2, 2)
    hidden_picture(quick, None if quick else [fig.add_subplot(g[0, 0]), fig.add_subplot(g[0, 1])])
    sealed_key(quick, None if quick else fig.add_subplot(g[1, :]))
    if quick:
        return
    fig.suptitle("Almost nobody could have seen the hidden picture, and a key could be opened if mediums are as good as reported", fontsize=12)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
