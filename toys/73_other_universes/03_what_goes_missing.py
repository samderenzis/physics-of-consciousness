"""Level 1 - What goes missing.
Status: [Proposed here]. The measured limits are published; turning them into a size for the source is ours.

If other slivers lie across ours here and now, then once in a while something of ours should end up in
one of them, and vanish. Physicists have looked for exactly that. If ours is a random sliver among n
sides, a fair guess for each try is

    chance of vanishing ~ overlap^2 ~ 1 / n ,    so    n > 1 / (the limit) .

The guess that every decay is one fair try is the weak link, and it is ours.

There is a second limit, on anything unlisted that ever shared the heat of the young universe. It
would have counted as extra kinds of neutrino (Planck 2018: 2.99 give or take 0.17, theory 3.044):

    unlisted share of energy = 0.2271 dN / (1 + 0.2271 (3.044 + dN)) .
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, toy_title  # noqa: E402

from _weird import BLUE, INK, ORANGE, faint_grid, finish  # noqa: E402

KINDS_SEEN, KINDS_ERR, KINDS_THEORY = 2.99, 0.17, 3.044
KAON_SEEN, KAON_ERR, KAON_THEORY, KAON_THEORY_ERR = 13.0e-11, 3.15e-11, 8.4e-11, 1.0e-11
SEARCHES = (
    ("an atom of electron and\nantielectron (positronium)", 4.2e-7, "Badertscher and others 2007, 90 %"),
    ("an electron meeting an\nantielectron directly", 2.1e-8, "Badertscher and others 2007, 90 %"),
    ("a kaon that turns into a pion\nand something unseen", KAON_SEEN - KAON_THEORY + 1.645 * np.hypot(KAON_ERR, KAON_THEORY_ERR),
     "worked out here from NA62 2024, about 95 %"),
)


def main(quick=False):
    print(toy_title(__file__) + "\n")
    rows = []
    for name, limit, source in SEARCHES:
        rows.append((name, 1 / limit))
        print(f"   {name.replace(chr(10), ' '):<55} vanishes in at most {limit:.1e}   so n > {1 / limit:.1e}   ({source})")
    print(f"\n   The kaon does sometimes leave unseen partners, 13.0 in 10^11 times. Neutrinos explain 8.4 of those, so")
    print("   only the rest, and its error, is room for anything else.")
    best = max(v for _, v in rows)
    print("   Either no other sliver crosses ours in this way, or the source is vast: at least ten billion sides.")
    print("   A null result fits both. It does not say that a source exists.")
    extra = KINDS_SEEN + 2 * KINDS_ERR - KINDS_THEORY
    hot = 0.2271 * extra / (1 + 0.2271 * (KINDS_THEORY + extra))
    print(f"\n   Anything unlisted that shared the early heat was under {100 * hot:.1f} % of all the energy then (two error bars).")
    print(f"\nIn one line: nothing is seen to go missing, so if other slivers cross ours, ours is at most 1 part in {best:.0e} of the whole.")
    if quick:
        return
    fig, ax = plt.subplots(figsize=(10.5, 4.6))
    y = np.arange(len(rows))[::-1]
    vals = [np.log10(v) for _, v in rows]
    ax.barh(y, vals, color=BLUE, height=0.55)
    ax.barh(y, [12.4 - v for v in vals], left=vals, color=ORANGE, alpha=0.25, height=0.55)
    for yi, v in zip(y, vals):
        ax.text(v - 0.15, yi, "ruled out", ha="right", va="center", color="white")
        ax.text(v + 0.15, yi, "still allowed", va="center", color=INK)
    ax.set_yticks(y, [r[0] for r in rows])
    ax.tick_params(axis="y", labelcolor=INK)
    ax.set_xlim(0, 12.4)
    ax.set_xticks([0, 3, 6, 9, 12], ["1", "thousand", "million", "billion", "trillion"])
    ax.set_xlabel("sides the source would have")
    faint_grid(ax, "x")
    finish(fig, __file__, "Nothing has been seen to slip out of our world. So any source it slips into is vast.", 60)


if __name__ == "__main__":
    main(quick=quick_flag())
