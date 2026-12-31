"""Level 3 - the answer depends on how the eye was set, and on which formula is asked.
Status: [Proposed here].

Left: the industry's two formulas walked on rings of rising colourfulness, with the later one also
without its stretch of pale reds and greens, the one term that section 58 leaves out for comparison.
Right: the turn on one ring in every set of measured people found in the open.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from _common import np, plt, quick_flag, toy_title  # noqa: E402
from _walk import formula, ring, table, turn  # noqa: E402
from _weird import AQUA, BLUE, INK, ORANGE, SOFT, VIOLET, faint_grid, finish  # noqa: E402


def main(quick=False):
    print(toy_title(__file__))
    size, n = np.array([10, 20, 30, 40]), 90 if quick else 720
    kinds = [("1994", formula(1994), BLUE), ("2000, without one term", formula(2000, stretch=False), SOFT), ("2000, whole", formula(2000), ORANGE)]
    print("  chroma of the ring            " + "  ".join(f"{c:6d}" for c in size))
    for name, g, _ in kinds:
        print(f"  {name:28s}  " + "  ".join(f"{turn(g, ring(c, n), 1e-3):6.0f}" for c in size))
    rows = table("turns_by_set.tsv")
    print("\n  measured people                              eye                          ring 0.4  ring 0.6")
    for r in rows:
        print(f"  {r['set']:44s} {r['eye']:28s} {float(r['turn_0.4']):6.0f}    {float(r['turn_0.6']):6.0f}")
    older = [float(r["turn_0.6"]) for r in rows if r["people"] == "1"]
    print(f"  The six older people turn by {np.mean(older):.0f} on average on ring 0.6, {sum(v < 0 for v in older)} of 6 against the walk.")
    if quick:
        return
    fig, ax = plt.subplots(1, 2, figsize=(13.5, 6.2), width_ratios=[1, 1.15])
    c = np.linspace(4, 42, 60)
    for (name, g, col), (x, y) in zip(kinds, ((16, -38), (4.5, -91), (25.8, 50))):
        ax[0].plot(c, [turn(g, ring(v, 360), 1e-3) for v in c], color=col, lw=3)
        ax[0].text(x, y, name, color=col, fontweight="bold")
    ax[0].axhline(0, color=INK, lw=1)
    ax[0].set(xlabel="how colourful the ring is", ylabel="turned on coming home, degrees", title="Three versions of the formula")
    faint_grid(ax[0])
    look = {"used to one grey": ORANGE, "used to each colour in turn": AQUA, "matching lights by hand": VIOLET}
    v = [float(r["turn_0.6"]) for r in rows]
    y = np.arange(len(rows))[::-1]
    ax[1].barh(y, v, color=[look[r["eye"]] for r in rows], height=0.62)
    for k, r in zip(y, rows):
        err = float(r["spread_0.6"] or 0)
        if err:
            ax[1].plot([float(r["turn_0.6"]) - 2 * err, float(r["turn_0.6"]) + 2 * err], [k, k], color=INK, lw=1.5)
    ax[1].set_yticks(y, [r["set"].replace(", ", ",\n", 1) if len(r["set"]) > 30 else r["set"] for r in rows], fontsize=10.5)
    ax[1].axvline(0, color=INK, lw=1)
    for k, (name, col) in enumerate(look.items()):
        ax[1].text(158, 2.4 - 0.75 * k, name, color=col, fontweight="bold", ha="right")
    ax[1].set(xlabel="turned on coming home, degrees (ring 0.6)", title="Measured people, by how the eye was set")
    faint_grid(ax[1], "x")
    finish(fig, __file__, "The big turn was seen only in eyes used to one grey, and the formulas disagree on its direction", 78)


if __name__ == "__main__":
    main(quick=quick_flag())
