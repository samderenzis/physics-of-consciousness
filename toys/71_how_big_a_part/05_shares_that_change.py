"""Level 1 - Shares that change.
Status: [Proposed here]. The shares of the universe are standard cosmology (Planck 2018); the comparison is ours.

Is a share of the fundamental fixed for ever? Known ingredients are not. As the universe grows by
a factor a, light thins as 1/a^4, matter as 1/a^3, and dark energy does not thin at all:

    share_i = w_i a^-p_i / ( w_light a^-4 + w_matter a^-3 + w_dark ) .

We ask how fast a share that behaved like each of them would be changing now.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, toy_title  # noqa: E402

from _weird import BLUE, INK, ORANGE, YELLOW, faint_grid, finish  # noqa: E402

LIGHT, MATTER = 9.2e-5, 0.315
DARK = 1 - LIGHT - MATTER
RATE = 67.4 / 3.0857e19 * 3.156e7       # expansion per year


def shares(a):
    parts = np.array([LIGHT * a ** -4.0, MATTER * a ** -3.0, DARK * np.ones_like(a)])
    return parts / parts.sum(axis=0)


def main(quick=False):
    print(toy_title(__file__) + "\n")
    names = ("light", "matter", "dark energy")
    for word, a in (("when the oldest light set out", 1 / 1090), ("when the universe was a tenth its size", 0.1),
                    ("now", 1.0), ("when it is ten times larger", 10.0)):
        s = shares(np.array([a]))[:, 0]
        print(f"   {word:<40}", "  ".join(f"{n} {100 * v:7.3f} %" for n, v in zip(names, s)))
    step = 1e-4
    now, later = shares(np.array([1.0]))[:, 0], shares(np.array([1.0 + step]))[:, 0]
    change = (later - now) / now / step * RATE * 80
    print("\n   change of each share during one life of 80 years:")
    for n, c in zip(names, change):
        print(f"      {n:<12} {c:+.1e} of itself")
    print("\n   So a share of consciousness that behaved like any known ingredient would change by less than two parts")
    print("   in a hundred million in a lifetime. No test on people could see it.")
    print(f"\nIn one line: real shares do change, from {100 * shares(np.array([1 / 1090]))[1, 0]:.0f} % matter to {100 * now[1]:.0f} %, but by at most {np.abs(change).max():.0e} in a lifetime.")
    if quick:
        return
    a = np.logspace(-5, 2, 400)
    s = shares(a)
    fig, ax = plt.subplots(figsize=(10.5, 5.2))
    ax.stackplot(a, 100 * s, colors=[YELLOW, BLUE, "#c9c9c9"], edgecolor="white", linewidth=1.5)
    ax.set_xscale("log")
    ax.axvline(1, color=ORANGE, lw=2)
    ax.text(1.15, 93, "now", color=INK)
    ax.text(3e-5, 45, "light", color=INK)
    ax.text(0.02, 45, "matter", color="white", ha="center")
    ax.text(12, 45, "dark energy", color=INK, ha="center")
    ax.set_ylim(0, 100)
    ax.set_xlim(1e-5, 100)
    ax.set_xticks([1e-4, 1e-2, 1, 100], ["1/10,000", "1/100", "today's size", "100 times"])
    ax.set_xlabel("size of the universe")
    ax.set_ylabel("share of everything, %")
    faint_grid(ax)
    finish(fig, __file__, "The known ingredients have traded places. A share need not be fixed.", 60)


if __name__ == "__main__":
    main(quick=quick_flag())
