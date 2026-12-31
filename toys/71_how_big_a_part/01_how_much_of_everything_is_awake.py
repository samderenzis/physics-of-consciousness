"""Level 1 - How much of everything is awake.
Status: [Proposed here]. The inputs are published or rounded; the comparison is ours.

"How big a part" needs a measuring stick. Here are five ordinary ones, each a share:

    share = the part that belongs to human brains / the whole of the visible universe.

None of them measures the author's sliver, which would be a share of the source and not of the
universe. They show how small the known awake part is, and that the answer depends on the stick.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, toy_title  # noqa: E402

from _weird import BLUE, INK, faint_grid, finish  # noqa: E402

PEOPLE = 8.2e9
BRAIN_KG, BRAIN_M3, BRAIN_W, BRAIN_BITS = 1.4, 1.35e-3, 20.0, 4.7e14
VOLUME = 3.57e80                 # m3, visible universe
ORDINARY = 4.2e-28 * VOLUME      # kg of ordinary matter
STARLIGHT = 2.0e8 * 3.83e26 * 1.21e13   # W: light per cubic megaparsec times the volume
HORIZON_BITS = 2.6e122 / 0.6931  # Egan and Lineweaver 2010, the most our horizon can hold
YEARS_PEOPLE, YEARS_ALL = 3.0e5, 13.8e9


def main(quick=False):
    print(toy_title(__file__) + "\n")
    rows = [
        ("by how long people have existed", YEARS_PEOPLE / YEARS_ALL),
        ("by power, against starlight", PEOPLE * BRAIN_W / STARLIGHT),
        ("by weight, against ordinary matter", PEOPLE * BRAIN_KG / ORDINARY),
        ("by room taken up", PEOPLE * BRAIN_M3 / VOLUME),
        ("by what brains can store", PEOPLE * BRAIN_BITS / HORIZON_BITS),
    ]
    for name, share in rows:
        print(f"   {name:<38} 1 part in 10^{-np.log10(share):.1f}")
    alive = 5.5e14 / ORDINARY
    print(f"\n   Counting every living thing by its carbon, 550 billion tonnes, gives 1 part in 10^{-np.log10(alive):.1f} by weight.")
    spread = np.log10(rows[0][1] / rows[-1][1])
    print(f"   The five sticks disagree by 10^{spread:.0f}. So 'a small sliver' is right on every stick, and no stick says how small.")
    print(f"\nIn one line: brains are 1 part in 10^{-np.log10(rows[2][1]):.0f} of ordinary matter by weight, but 'how small' depends on the stick by a factor of 10^{spread:.0f}.")
    if quick:
        return
    fig, ax = plt.subplots(figsize=(10.5, 4.8))
    y = np.arange(len(rows))[::-1]
    vals = [-np.log10(s) for _, s in rows]
    ax.barh(y, vals, color=BLUE, height=0.58)
    for yi, v in zip(y, vals):
        ax.text(v + 1, yi, f"1 in $10^{{{v:.0f}}}$", va="center", color=INK)
    ax.set_yticks(y, [r[0] for r in rows])
    ax.tick_params(axis="y", labelcolor=INK)
    ax.set_xlim(0, 116)
    ax.set_xlabel("number of zeros: longer bars mean a smaller part")
    faint_grid(ax, "x")
    finish(fig, __file__, "The awake part is tiny on every measuring stick, and no two sticks agree.", 58)


if __name__ == "__main__":
    main(quick=quick_flag())
