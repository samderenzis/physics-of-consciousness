"""Level 1 - Another place, or beneath?
Status: [Proposed here]. The counts are published (Charland-Verville and others 2014); the sorting is ours.

People near death describe many things. Which picture do the commonest ones suit? The guess, that
"beneath" would win, was written down before the counts were read. The sorting into two lists was
made afterwards, so this is a check on a guess and not a blind test:

    beneath (no place, no time):  time altered, oneness, understanding everything, knowing of things
                                  elsewhere, past scenes, future scenes
    another universe (a place):   another world, a border, a presence, the dead

    fit = average share of people who report the picture's own features.

One set was collected years later (140 people), the other within days (42 people).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, toy_title  # noqa: E402

from _weird import BLUE, INK, ORANGE, SOFT, faint_grid, finish  # noqa: E402

# feature, picture, years later (of 140), within days (of 42)
COUNTS = (
    ("time altered", "beneath", 105, 21),
    ("oneness", "beneath", 96, 21),
    ("understood everything", "beneath", 76, 11),
    ("knew of things elsewhere", "beneath", 47, 5),
    ("scenes from the past", "beneath", 37, 9),
    ("scenes from the future", "beneath", 26, 3),
    ("another world", "a place", 101, 25),
    ("a border", "a place", 86, 20),
    ("a presence", "a place", 71, 15),
    ("the dead or holy figures", "a place", 54, 24),
)


def fit(rows, which, col, total):
    return float(np.mean([r[col] / total for r in rows if r[1] == which]))


def main(quick=False):
    print(toy_title(__file__) + "\n")
    gen, draws = rng(1050), 500 if quick else 20000
    out = {}
    for word, col, total in (("years later, 140 people", 2, 140), ("within days, 42 people", 3, 42)):
        a, b = fit(COUNTS, "beneath", col, total), fit(COUNTS, "a place", col, total)
        diffs = []
        for _ in range(draws):
            again = [(n, p, gen.binomial(total, x / total), gen.binomial(total, x / total)) for n, p, x in
                     ((r[0], r[1], r[col]) for r in COUNTS)]
            diffs.append(fit(again, "a place", 2, total) - fit(again, "beneath", 2, total))
        lo, hi = np.percentile(diffs, [2.5, 97.5])
        out[word] = (a, b)
        print(f"   {word:<26} beneath {100 * a:.0f} %   a place {100 * b:.0f} %   place ahead by {100 * (b - a):.0f} points ({100 * lo:.0f} to {100 * hi:.0f})")
    best = [r for r in COUNTS if r[1] == "beneath"][:2]
    print(f"\n   The two strongest 'beneath' features do well by themselves: {best[0][0]} {100 * best[0][2] / 140:.0f} %, {best[1][0]} {100 * best[1][2] / 140:.0f} %.")
    print("   What pulls 'beneath' down is seeing the past, the future and things elsewhere, which few report.")
    print("   So the accounts read more like a place with people in it than like something with no place or time.")
    print("   That is about how it was experienced. It does not make another universe likely: nothing can cross to one.")
    a, b = out["within days, 42 people"]
    print(f"\nIn one line: 'a place' beats 'beneath' in both sets, {100 * b:.0f} % to {100 * a:.0f} % in the fresher one.")
    fig, ax = plt.subplots(figsize=(10.5, 6.2))
    rows = sorted(COUNTS, key=lambda r: r[2])
    for i, (name, picture, late, _) in enumerate(rows):
        ax.barh(i, 100 * late / 140, color=BLUE if picture == "beneath" else ORANGE, height=0.62)
        ax.text(100 * late / 140 + 1, i, f"{100 * late / 140:.0f} %", va="center", color=INK)
    ax.set_yticks(range(len(rows)), [r[0] for r in rows])
    ax.tick_params(axis="y", labelcolor=INK)
    ax.set_xlim(0, 92)
    ax.set_xlabel("share of 140 people who reported it")
    ax.barh([-5], [0], color=BLUE, label="fits 'beneath space and time'")
    ax.barh([-5], [0], color=ORANGE, label="fits 'another place'")
    ax.set_ylim(-0.6, len(rows) - 0.4)
    ax.legend(loc="lower right")
    ax.spines["left"].set_color(SOFT)
    faint_grid(ax, "x")
    finish(fig, __file__, "Near-death accounts read more like a place than like something beneath space and time.", 60)


if __name__ == "__main__":
    main(quick=quick_flag())
