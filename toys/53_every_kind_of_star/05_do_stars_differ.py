"""Level 3 - do stars have individuality? The pulse shapes of 43,623 real pulsing stars.
Status: [Contested]; the measure is Proposed here.

A pulsing star's light curve has a shape, given by five numbers: its height, and the strength
and timing of its first two overtones. If a star is only what its few basic numbers make it,
stars that share a period, a type and a galaxy should share a shape. Each star is predicted
from its 20 nearest twins, first by period and then by period and height, and what is left over
is the star's own, or measuring error. The catalogue (OGLE-III) is too large to ship, so its
result is read from data/section53_pulse_shapes.tsv, and the method is checked here on made-up
stars whose own share is known.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scipy.spatial import cKDTree  # noqa: E402

from _common import ROOT, np, plt, quick_flag, rng, savefig  # noqa: E402


def left(X, Y, k=20):
    """Share of the variety in Y that the k nearest twins in X do not predict."""
    X = (X - X.mean(0)) / X.std(0)
    _, i = cKDTree(X).query(X, k + 1)
    pred = np.median(Y[i[:, 1:]], axis=1)
    # middle-of-the-pack scatter, so a few bad fits do not rule the answer

    def mad(d):
        return np.median(np.abs(d - np.median(d, 0)), 0)

    return (mad(Y - pred) / mad(Y)) ** 2


def made_up(n, own, gen):
    """Stars whose shape follows period and height, except for a share `own` of the variety."""
    period, height = gen.normal(size=n), gen.normal(size=n)
    rule = np.c_[np.sin(period) + 0.5 * height, 0.7 * period - 0.4 * height, np.cos(0.8 * period) + 0.6 * height]
    rule = (rule - rule.mean(0)) / rule.std(0)
    return np.c_[period, height], np.sqrt(1 - own) * rule + np.sqrt(own) * gen.normal(size=(n, 3))


def main(quick=False):
    n = 1500 if quick else 8000
    print("Check on made-up stars: the share that is a star's own, put in and got back")
    for own in (0.0, 0.05, 0.2, 0.6):
        x, y = made_up(n, own, rng(int(100 * own) + 1))
        print(f"  put in {own:.2f}   got back {left(x, y).mean():.2f}")
    rows = [ln.rstrip("\n").split("\t") for ln in open(os.path.join(ROOT, "data", "section53_pulse_shapes.tsv"), encoding="utf-8")][2:]
    print("\nReal stars: share of the variety in pulse shape that is NOT set by the basic numbers")
    print(f"  {'galaxy, kind, mode':20s} {'stars':>7s} {'by period':>10s} {'+ height':>9s} {'independent numbers':>20s}")
    for g, kind, mode, k, a, b, dim in rows:
        print(f"  {g + ' ' + kind + ' ' + mode:20s} {int(k):7,d} {float(a):10.2f} {float(b):9.2f} {float(dim):20.1f}")
    both = [float(r[5]) for r in rows]
    print(f"\n  {sum(int(r[3]) for r in rows):,} stars. With period and height known, {min(both):.0%} to {max(both):.0%} of the variety is left, errors included.")
    if quick:
        return
    fig, ax = plt.subplots(figsize=(9.5, 5))
    y = np.arange(len(rows))[::-1]
    ax.barh(y + 0.19, [float(r[4]) for r in rows], 0.36, color="#c9c9c9", label="knowing the beat")
    ax.barh(y - 0.19, both, 0.36, color="#f47230", label="knowing the beat and the height")
    ax.set_yticks(y, [f"{r[0]} {r[1]} {r[2]} ({int(r[3]):,})" for r in rows])
    ax.set_xlim(0, 1)
    ax.set_xlabel("share of the variety in pulse shape still unexplained")
    ax.legend(frameon=False, loc="lower right")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    fig.suptitle("Pulsing stars have little that is their own", fontsize=12)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
