"""Level 5 - Four roads run backwards: do they meet at one number?

Status: [Speculative] The third number for experience is this study's invention. The people are made up.
"""
import os
import sys

from scipy.stats import chi2

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng  # noqa: E402
from _weird import AQUA, BLUE, INK, ORANGE, SOFT, VIOLET, faint_grid, finish  # noqa: E402

ROADS = (("dying", -.45, BLUE, "o"), ("a drug", .30, ORANGE, "s"), ("deep sleep", -.75, VIOLET, "^"), ("sitting still", .10, AQUA, "D"))
WEIGHT_SELF, WEIGHT_CONTENT, NOISE, BIRTH, SPREAD = .5, .6, 1.0, 1.0, .5


def people(world, n, g):
    """For each road: handling x, and awareness, self and content as told."""
    if world == "one birth value":
        starts = np.full(4, BIRTH)
    elif world == "each road its own":
        starts = BIRTH + SPREAD * g.normal(size=4)
    else:
        starts = np.zeros(4)
    for (name, slope, *_), start in zip(ROADS, starts):
        x = g.uniform(0, 3, n)
        me, content = g.normal(size=n), g.normal(size=n)
        awake = start + slope * x + WEIGHT_SELF * me + WEIGHT_CONTENT * content + NOISE * g.normal(size=n)
        yield name, x, awake, me, content


def birth_values(world, n, g):
    """Take self and content out of awareness, then run each road back to no handling. Returns values and errors."""
    out = []
    for name, x, awake, me, content in people(world, n, g):
        X = np.column_stack([np.ones(n), x, me, content])
        b, *_ = np.linalg.lstsq(X, awake, rcond=None)
        left = awake - X @ b
        cov = np.linalg.inv(X.T @ X) * (left @ left) / (n - 4)
        out.append((name, b[0], np.sqrt(cov[0, 0]), x, awake - X[:, 2:] @ b[2:], b[1]))
    return out


def meet(rows):
    """Chance of lines this far apart if they truly meet, and the shared value with its error."""
    v, e = np.array([r[1] for r in rows]), np.array([r[2] for r in rows])
    w = 1 / e ** 2
    mean = np.sum(w * v) / w.sum()
    return chi2.sf(np.sum(w * (v - mean) ** 2), 3), mean, 1 / np.sqrt(w.sum())


def main(quick=False):
    g = rng(5)
    tries = 100 if quick else 1500
    for n in (30, 60, 120, 240, 480):
        caught = np.mean([meet(birth_values("each road its own", n, g))[0] < .05 for _ in range(tries)])
        false = np.mean([meet(birth_values("one birth value", n, g))[0] < .05 for _ in range(tries)])
        nothing = np.mean([abs(m / e) > 1.96 for _, m, e in (meet(birth_values("nothing left over", n, g)) for _ in range(tries))])
        print(f"{n:3d} people a road: four separate births caught {100*caught:.0f} %, a true meeting wrongly denied {100*false:.0f} %, a number seen where none is {100*nothing:.0f} %")
    fig, axes = plt.subplots(1, 2, figsize=(12, 5.4), sharey=True)
    for ax, world, title in zip(axes, ("one birth value", "each road its own"), ("One birth: the lines meet", "Four births: they don't")):
        rows = birth_values(world, 120, rng(11))
        p, m, e = meet(rows)
        print(f"drawn, {world}: chance of being this far apart if they meet {p:.3f}; shared value {m:.2f} give or take {1.96*e:.2f}")
        for (name, _, c, mark), r in zip(ROADS, rows):
            t = np.array([0, 3])
            ax.plot(t, r[1] + r[5] * t, color=c, lw=3, label=name)
            edges = np.linspace(0, 3, 6)
            for lo, hi in zip(edges, edges[1:]):
                pick = (r[3] >= lo) & (r[3] < hi)
                ax.scatter((lo + hi) / 2, r[4][pick].mean(), color=c, marker=mark, s=46, edgecolor="white", zorder=3)
        ax.axvline(0, color=INK, lw=1)
        ax.set_xlim(-.08, 3.05)
        ax.set_xticks([0, 1, 2, 3], ["none", "a little", "more", "a lot"])
        ax.set_xlabel("handling: time, memory, retelling")
        ax.set_title(title)
        faint_grid(ax)
    axes[0].set_ylabel("awareness left when self\nand content are taken out")
    axes[0].text(.05, 2.35, "simulated people", color=SOFT)
    axes[1].legend(loc="lower left", ncol=2)
    finish(fig, __file__, "If awareness has one birthplace, four roads run back to the same number.", 74)


if __name__ == "__main__":
    main(quick=quick_flag())
