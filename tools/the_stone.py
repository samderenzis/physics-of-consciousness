"""A stone that shows both kinds of mark, one made on the way and one that holds.

Status: [Established] The measurements are published (Bhattacharjee and others 2026, table 1); the fits are redone here.

The worked example of section 89. It is a tool because a section holds five toys.
"""
import csv
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "toys"))
from _common import np, plt, quick_flag  # noqa: E402
from _weird import BLUE, INK, ORANGE, SOFT, faint_grid, finish  # noqa: E402

DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "section89_birthmarks", "stone_spots.tsv")


def spots(column):
    """Mineral, gauge of processing and one measured number, for every spot that has it."""
    with open(DATA, newline="") as f:
        rows = [r for r in csv.DictReader(f, delimiter="\t") if r[column]]
    return (np.array([r["mineral"] for r in rows]), np.log(np.array([float(r["gauge_MnFe"]) for r in rows])),
            np.array([float(r[column]) for r in rows]))


def share_explained(x, y):
    """How much of y a straight line in x accounts for (R squared), with the line."""
    slope, base = np.polyfit(x, y, 1)
    return 1 - np.var(y - slope * x - base) / np.var(y), slope, base


def main(quick=False):
    fig, axes = plt.subplots(1, 2, figsize=(11.5, 5.4))
    out = {}
    labels = {"d13C": "heavy carbon, parts per thousand", "D17O": "three-oxygen number, parts per thousand"}
    titles = {"d13C": "Moves with processing: a later mark", "D17O": "Holds still: processing can't make it"}
    for ax, col in zip(axes, ("d13C", "D17O")):
        who, x, y = spots(col)
        r2, slope, base = share_explained(x, y)
        out[col] = r2
        early, late = y[who == "dolomite"], y[who == "breunnerite"]
        print(f"{labels[col]}: {len(y)} spots, the gauge explains {100*r2:.0f} %; early mineral {early.mean():.1f}, late {late.mean():.1f}, "
              f"apart by {early.mean()-late.mean():.2f} give or take {1.96*np.sqrt(early.var(ddof=1)/len(early)+late.var(ddof=1)/len(late)):.2f}")
        for m, c, s in (("dolomite", BLUE, "o"), ("breunnerite", ORANGE, "s")):
            ax.scatter(np.exp(x[who == m]), y[who == m], color=c, marker=s, s=52, edgecolor="white", lw=1,
                       label={"dolomite": "early mineral", "breunnerite": "late mineral"}[m])
        g = np.linspace(x.min(), x.max(), 20 if quick else 200)
        ax.plot(np.exp(g), slope * g + base, color=INK, lw=1.5)
        ax.set_xscale("log")
        ax.set_xticks([.2, .5, 1, 2, 3], ["0.2", "0.5", "1", "2", "3"])
        ax.minorticks_off()
        ax.invert_xaxis()
        ax.set_xlabel("manganese over iron: more processed to the right")
        ax.set_ylabel(labels[col])
        ax.set_title(titles[col])
        faint_grid(ax)
    axes[0].set_ylim(0, 75)
    axes[1].set_ylim(-3, 5)
    axes[1].text(3.2, 4.3, f"the gauge explains {100*out['D17O']:.0f} %", color=SOFT)
    axes[0].text(3.2, 6, f"the gauge explains {100*out['d13C']:.0f} %", color=SOFT)
    axes[0].legend(loc="upper right")
    _, x, y = spots("d18O")
    print(f"ordinary oxygen, by comparison: the gauge explains {100*share_explained(x, y)[0]:.0f} %")
    finish(fig, __file__, "One stone, two kinds of mark. The carbon was made on the way. The oxygen number wasn't.", 74)
    return out


if __name__ == "__main__":
    main(quick=quick_flag())
