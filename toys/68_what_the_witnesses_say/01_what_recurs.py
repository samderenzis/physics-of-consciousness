"""Level 1 - What recurs across kinds of experience, and what doesn't.

Status: [Proposed here]
Counts what people mention in their own story, before any question, in six kinds
of experience and in ordinary dreams. A feature passes if at least a quarter
mention it in three or more kinds, and at least twice as many as in dreams, in
one half of the accounts and again in the half kept back.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig, toy_title  # noqa: E402
from _account_tools import NAMES, NEAR_DEATH, accounts, clean, told  # noqa: E402

KINDS = (("near death", NEAR_DEATH), ("out of body", ("OBE",)), ("visit from the dead", ("ADC",)),
         ("haunting", ("HAUNT",)), ("old ghost cases", ("OLDGHOST",)), ("sleep paralysis", ("SLEEPPAR",)),
         ("ordinary dreams", ("DREAM",)))
SHOWN = ("light", "being", "outbody", "tunnel", "border", "sentback", "dead", "peace", "fear",
         "time", "one", "knowing", "mindtalk", "vanish", "partial")
FLOOR = 0.25


def passes(feature, half):
    """The kinds, dreams left out, in which the feature clears both marks in one half."""
    k, n = told([r for r in accounts(("DREAM",)) if r["half"] == half], feature)
    bar = max(FLOOR, 2 * k / n)
    good = []
    for name, codes in KINDS[:-1]:
        rows = [r for r in accounts(codes) if r["half"] == half]
        k, n = told(rows, feature)
        if k / n >= bar:
            good.append(name)
    return good


def main(quick=False):
    print(toy_title(__file__))
    share = np.array([[told(accounts(c), f)[0] / len(accounts(c)) for _, c in KINDS] for f in SHOWN])
    print("  people: " + ", ".join(f"{name} {len(accounts(c))}" for name, c in KINDS))
    for f, row in zip(SHOWN, share):
        print(f"  {NAMES[f]:28s}" + "".join(f"{100 * v:5.0f} %" for v in row))
    for f in NAMES:
        a, b = passes(f, "B"), passes(f, "K")
        if len(a) >= 3 or len(b) >= 3:
            print(f"  {NAMES[f]:28s} first half {len(a)} kinds, kept back {len(b)} kinds ->"
                  f" {'PASS' if min(len(a), len(b)) >= 3 else 'no'}")
    print("  a presence can't be set against dreams, which are full of strangers: there only the quarter counts")
    if quick:
        return
    fig, ax = plt.subplots(figsize=(9.2, 6.4))
    ax.imshow(share, cmap="Blues", vmin=0, vmax=1.15, aspect="auto")
    for i in range(share.shape[0]):
        for j in range(share.shape[1]):
            skip = SHOWN[i] == "being" and j == len(KINDS) - 1    # dream strangers can't be compared
            ax.text(j, i, "n/a" if skip else f"{100 * share[i, j]:.0f}", ha="center", va="center", fontsize=9,
                    color="white" if share[i, j] > 0.6 else "#191919")
    clean(ax, title="Share who mention it unasked, in percent")
    ax.grid(False)
    ax.set_xticks(range(len(KINDS)), [f"{n}\n({len(accounts(c))})" for n, c in KINDS], fontsize=8)
    ax.set_yticks(range(len(SHOWN)), [NAMES[f] for f in SHOWN], fontsize=9)
    ax.tick_params(length=0)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
