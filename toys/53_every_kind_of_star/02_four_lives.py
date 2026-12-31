"""Level 1 - a human life beside three star lives, each stretched to the same length.
Status: [Established] inputs, in round textbook figures.

A star of 25 Suns burns hydrogen for 7 million years and silicon for a day. Stretched to an
80-year life, everything after helium happens in the last days. The Sun is given 10 billion
years of steady burning and about 1 billion as a giant. Sources: data/section53_star_kinds.tsv.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import plt, quick_flag, savefig  # noqa: E402

INK, SOFT = "#191919", "#666666"
BIG = [("hydrogen", 7e6), ("helium", 5e5), ("carbon", 600), ("neon", 1), ("oxygen", .5), ("silicon", 1 / 365.25)]
TOTAL = sum(v for _, v in BIG)
ROWS = [
 ("A person", "about 80 years", [(0, 18, "grows up", "#9cc6f5"), (18, 65, "adult", "#257de0"), (65, 80, "old age", "#9cc6f5")], "memory builds all the way through"),
 ("The Sun", "about 11 billion years", [(0, .4, "", "#fbc9a8"), (.4, 72.7, "steady burning (now, at 33)", "#f47230"), (72.7, 80, "giant", "#fbc9a8")], "then a white dwarf that cools for longer than all of this"),
 ("A star of 25 Suns", "about 7.5 million years", [(0, 74.6, "steady burning", "#f47230"), (74.6, 80, "helium", "#fbc9a8")],
  "carbon starts 2 days before the end; the last fuel burns in the last second"),
 ("A red dwarf", "trillions of years", [(0, 80, "steady burning, and none has ever died of old age", "#f47230")], "the universe is too young for one to have finished"),
]


def main(quick=False):
    print("a 25-Sun star's life stretched to 80 human years:")
    for n, v in BIG:
        print(f"  {n:9s} {v / TOTAL * 80:12.7f} years = {v / TOTAL * 80 * 365.25 * 24 * 3600:14.1f} seconds")
    print("  the collapse, under 1 s:   %.1e seconds" % (1 / (TOTAL * 3.156e7) * 80 * 3.156e7))
    print("the Sun at 4.57 of about 11 billion years is %.0f in an 80-year life" % (4.57 / 11 * 80))
    if quick:
        return
    fig, ax = plt.subplots(figsize=(13, 6.6))
    ax.set(xlim=(-24, 81), ylim=(-5.0, 1.25)); ax.axis("off")
    ax.text(-23.5, .55, "A person fills up with their past. A star's past is mostly burnt, and a big star does its most complex work in the last moments.", fontsize=11.5, color=SOFT, va="center")
    for i, (n, span, parts, note) in enumerate(ROWS):
        y = -.35 - 1.15 * i
        ax.text(-23.5, y + .1, n, fontsize=13, weight="bold", color=INK, va="center"); ax.text(-23.5, y - .18, span, fontsize=10.5, color=SOFT, va="center")
        for a, b, t, c in parts:
            ax.barh(y, b - a - .25, left=a, height=.42, color=c)
            dark = c in ("#257de0", "#f47230")
            ax.text((a + b) / 2, y, t, ha="center", va="center", fontsize=10.5, color="white" if dark else INK, weight="bold" if dark else "normal")
        ax.text(0, y - .4, note, fontsize=10.5, color=SOFT, va="center")
    for x in range(0, 81, 20):
        ax.text(x, -4.6, f"{x}", ha="center", fontsize=10.5, color=SOFT)
    ax.text(-23.5, -4.6, "Age if every life lasted 80 years", fontsize=10.5, color=SOFT)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
