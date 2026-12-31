"""Level 5 - What a blind urge would be proud of.
Status: [Proposed here]. The amounts of disorder are published (Egan and Lineweaver 2010).

One portrait of the source is not wise and not kind. It only wants differences to run down and
spread, as fast as they can. Then its works should be ranked by how much disorder they made.
The published table counts disorder in units of k. It leaves out the edge of the visible universe,
which the same paper counts apart at 2.6e122. The last two lines are worked out here:

    disorder made each second = power / temperature,

with the sunlight the whole Earth throws back into space at 255 K over 4.5 billion years, and
the body heat of everyone alive, 100 W each at 310 K, over 80 years.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, toy_title  # noqa: E402

from _common import KB  # noqa: E402
from _weird import BLUE, INK, ORANGE, faint_grid, finish  # noqa: E402

YEAR = 3.156e7
LEDGER = (
    ("giant black holes", 3.1e104),
    ("black holes from stars", 5.9e97),
    ("the oldest light", 5.4e89),
    ("the oldest neutrinos", 5.16e89),
    ("dark matter, a guess", 2e88),
    ("ripples in space, a guess", 6.2e87),
    ("gas between stars", 7.1e81),
    ("all the stars", 9.5e80),
)


def main(quick=False):
    print(toy_title(__file__) + "\n")
    earth = 1.2e17 / 255 / KB * 4.5e9 * YEAR
    people = 8.2e9 * 100 / 310 / KB * 80 * YEAR
    rows = list(LEDGER) + [("the Earth, all its life", earth), ("everyone alive, for 80 years", people)]
    total = sum(v for _, v in rows)
    for name, v in rows:
        print(f"   {name:<30} 10^{np.log10(v):5.1f}   share {v / total:.1e}")
    rest = sum(v for _, v in rows[2:]) / total
    print(f"\n   black holes hold all but {rest:.1e} of it.")
    # rough order check against sampling error in the published figure
    gen = rng(740)
    draws = 10 ** (np.log10(3.1e104) + gen.normal(0, 0.3, 100 if quick else 100000))
    print(f"   the published figure is good to a factor of about 2; that moves the leftover share between "
          f"{rest * total / np.percentile(draws, 97.5):.0e} and {rest * total / np.percentile(draws, 2.5):.0e}.")
    print(f"\nIn one line: a source that only wanted disorder would point to black holes; people are 1 part in 10^{np.log10(total / people):.0f} of its work.")
    fig, ax = plt.subplots(figsize=(10.5, 5.4))
    y = np.arange(len(rows))[::-1]
    ax.barh(y, [np.log10(v) for _, v in rows], color=[BLUE] * (len(rows) - 1) + [ORANGE], height=0.6)
    for yi, (name, v) in zip(y, rows):
        ax.text(np.log10(v) + 1, yi, f"$10^{{{np.log10(v):.0f}}}$", va="center", color=INK)
    ax.set_yticks(y, [r[0] for r in rows])
    ax.tick_params(axis="y", labelcolor=INK)
    ax.set_xlim(0, 118)
    ax.set_xlabel("disorder made, as a power of ten")
    ax.set_title("Each step to the right is ten times more")
    faint_grid(ax, "x")
    finish(fig, __file__, "If the source only wanted disorder, black holes are its masterpiece and we are dust.", 58)


if __name__ == "__main__":
    main(quick=quick_flag())
