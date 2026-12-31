"""Level 4 - Why a pointless detail proves a shared birth and a useful one doesn't.

Status: [Proposed here] The rule is Darwin's and the manuscript scholars'. The numbers are chosen.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng  # noqa: E402
from _weird import BLUE, INK, ORANGE, SOFT, faint_grid, finish  # noqa: E402

CHOICES, SLIP, NEED = 8, .10, .80


def agree_chances(useful):
    """Chance that two agree on one detail: if they share a source, and if they don't."""
    same = (1 - SLIP) ** 2 + SLIP ** 2 / (CHOICES - 1)
    if useful:
        return max(same, NEED), NEED                       # need alone makes strangers agree
    return same, 1 / CHOICES


def tipping(k, useful, g, tries):
    """How often k details give 100 to 1 for a shared source when there is one."""
    a, b = agree_chances(useful)
    hits = g.binomial(k, a, tries)
    return np.mean(hits * np.log(a / b) + (k - hits) * np.log((1 - a) / (1 - b)) >= np.log(100))


def main(quick=False):
    g = rng(4)
    tries = 2000 if quick else 40000
    ks = np.arange(1, 13)
    out = {}
    for name, useful in (("pointless details", False), ("useful details", True)):
        out[name] = np.array([tipping(k, useful, g, tries) for k in ks])
        a, b = agree_chances(useful)
        first = next((k for k, v in zip(ks, out[name]) if v >= .9), None)
        print(f"{name}: two with one source agree {100*a:.0f} %, two strangers {100*b:.0f} %; one match is worth {a/b:.1f} to 1; "
              + (f"{first} settle it 9 times in 10" if first else "a dozen never settle it"))
    heard = np.array([0, .05, .2])
    for h in heard:
        a, b = agree_chances(False)
        b = h * a + (1 - h) * b
        print(f"if {100*h:.0f} % of strangers met the same story first, one match is worth {a/b:.1f} to 1")
    fig, ax = plt.subplots(figsize=(10.5, 5.4))
    width = .38
    for i, ((name, y), c) in enumerate(zip(out.items(), (BLUE, ORANGE))):
        ax.bar(ks + (i - .5) * (width + .04), 100 * y, width, color=c, label=name + (" (never, so no bars)" if y.max() < .01 else ""))
    ax.axhline(90, color=SOFT, lw=1, ls="--")
    ax.set_xticks(ks)
    ax.set_ylim(0, 104)
    ax.set_xlabel("details compared between two accounts")
    ax.set_ylabel("shared source shown at 100 to 1, %")
    ax.legend(loc="upper left", bbox_to_anchor=(0, 1.18), ncol=2)
    ax.text(.55, 92, "9 in 10", color=INK)
    faint_grid(ax)
    finish(fig, __file__, "Eight pointless details show a shared source. A dozen useful ones don't.", 70)
    return out


if __name__ == "__main__":
    main(quick=quick_flag())
