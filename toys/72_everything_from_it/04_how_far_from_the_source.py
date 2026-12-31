"""Level 4 - How far from the source.
Status: [Proposed here]. The amounts are published or rounded; the measure is ours.

Call something far from the source if many choices had to be made, and kept, before it could be
this thing and not another. Count yes-or-no choices (bits). Two counts:

    kept = choices frozen into the thing
    used = the part of them that the thing needs in order to go on being what it is

A rock freezes in which kind of silicon atom sits at every spot, and none of it matters to the
rock. A cell keeps a text and dies without it.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, toy_title  # noqa: E402

from _weird import BLUE, INK, ORANGE, faint_grid, finish  # noqa: E402

AVOGADRO = 6.022e23


def mix_bits(parts):
    p = np.array(parts)
    return float(-(p * np.log2(p)).sum())


def main(quick=False):
    print(toy_title(__file__) + "\n")
    # about 26 constants of nature, each known to so many digits (rounded, Particle Data Group)
    digits = [10, 6, 3, 5, 4, 5, 3, 3] + [9, 8, 5] + [2, 2, 2, 3, 3, 3] + [2, 3, 3, 2] + [2, 2, 2, 1, 1]
    laws = sum(digits) * np.log2(10)
    quartz = 1.0 / 0.06008 * AVOGADRO
    rock = quartz * (mix_bits([0.922, 0.047, 0.031]) + 2 * mix_bits([0.9976, 0.0004, 0.0020]))
    hole = 3 * 10 * np.log2(10)
    rows = (
        ("empty space, with its laws", laws, laws),
        ("a black hole, seen from outside", laws + hole, laws),
        ("a rock, 1 kg", rock, laws),
        ("a virus (MS2, 3,569 letters)", 2 * 3569, 2 * 3569),
        ("a gut bacterium", 2 * 4.64e6, 2 * 4.64e6),
        ("a dog", 1.7e13, 1.7e13),
        ("a person", 4.7e14, 4.7e14),
    )
    print("   thing                               choices kept   choices used")
    for name, kept, used in rows:
        print(f"   {name:<36} {kept:10.1e}   {used:10.1e}")
    beats = rock / rows[-1][1]
    print(f"\n   Counting what is kept puts a rock {beats:.0e} times further from the source than a person. That is absurd,")
    print("   so counting choices alone fails. Counting the choices that are used gives a sensible order.")
    sun_hidden = 1.5e77
    print(f"   A black hole of one Sun shows about {hole:.0f} choices of its own (weight, spin, charge) and hides {sun_hidden:.0e}.")
    print("   Of all big things it is the one that looks most like the source: almost nothing to say about it.")
    print("   The dog and the person are counted by brain links at 4.7 bits each; the dog's links are a rough estimate.")
    print("   This measures how much is built up. It does not measure how conscious anything is.")
    print(f"\nIn one line: by choices used, a person is about 10^{np.log10(rows[-1][2] / laws):.0f} times further from the source than empty space.")
    if quick:
        return
    fig, ax = plt.subplots(figsize=(11, 5.6))
    y = np.arange(len(rows))[::-1]
    for yi, (name, kept, used) in zip(y, rows):
        ax.plot([np.log10(used), np.log10(kept)], [yi, yi], color="#cfcfcf", lw=3, zorder=1)
        ax.scatter(np.log10(kept), yi, s=95, color=ORANGE, zorder=2)
        ax.scatter(np.log10(used), yi, s=95, color=BLUE, zorder=3)
    ax.set_yticks(y, [r[0] for r in rows])
    ax.tick_params(axis="y", labelcolor=INK)
    ax.set_xlim(0, 27)
    ax.set_xticks([0, 5, 10, 15, 20, 25], ["1", "$10^5$", "$10^{10}$", "$10^{15}$", "$10^{20}$", "$10^{25}$"])
    ax.set_xlabel("yes-or-no choices: further right is further from the source")
    ax.scatter([], [], s=95, color=BLUE, label="choices it uses to go on")
    ax.scatter([], [], s=95, color=ORANGE, label="choices it only keeps (hidden under the blue where equal)")
    ax.legend(loc="lower center", bbox_to_anchor=(0.4, 1.0), ncol=2, fontsize=11)
    faint_grid(ax, "x")
    finish(fig, __file__, "A rock keeps more than a person does, and uses none of it.", 60)


if __name__ == "__main__":
    main(quick=quick_flag())
