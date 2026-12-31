"""Level 5 - awake as an upside-down pendulum, and the recordings that sank it.
Status: [Proposed here] (labels as in the README's label table).

Shake the pivot of a pendulum fast enough and it stands on its head, stable, with nothing holding it
(Kapitza 1951). The idea: being awake is such a state, and stops when the brain's shaking falls below
a limit. The limit is on the mean square speed of the shake. In 20 people given propofol that number
went up and not down, so the idea fails. Data: OpenNeuro ds005620,
data/section64_tests/shaking_result.tsv.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig, toy_title  # noqa: E402
from _cross_tools import BLUE, INK, ORANGE, clean  # noqa: E402

TABLE = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "data", "section64_tests", "shaking_result.tsv")


def stands(shake, freq=60.0, tilt=0.1, drag=0.4, t_end=30.0):
    """True if a pendulum started nearly upside down stays up. shake is a*w over sqrt(2 g l); g = l = 1."""
    w = freq
    a = shake * np.sqrt(2) / w
    dt = 2 * np.pi / w / 24
    th, v, t = tilt, 0.0, 0.0
    while t < t_end:
        for _ in range(24):
            acc = (1 - a * w * w * np.cos(w * t)) * np.sin(th) - drag * v
            v += dt * acc
            th += dt * v
            t += dt
        if abs(th) > 1.5:
            return False
    return True


def main(quick=False):
    print(toy_title(__file__), "\n")
    grid = (0.8, 1.2) if quick else (0.6, 0.8, 0.9, 0.95, 1.05, 1.1, 1.3)
    for s in grid:
        print(f"  shake at {s:.2f} of the limit: {'stands' if stands(s, t_end=15.0 if quick else 30.0) else 'falls'}")
    d = np.loadtxt(TABLE, delimiter="\t", skiprows=1)
    d[:, 1:] /= 100  # the recordings store tenths of a microvolt; this puts the table in microvolts
    j = d[:, 4] / d[:, 3]
    f = j / (d[:, 2] / d[:, 1])
    print(f"\n  Real people, sedated against awake: shaking lower in {(j < 1).sum()} of {len(j)} (needed 15)")
    print(f"  shaking changed by {np.median(j):.2f} times, its mean square frequency by {np.median(f):.2f} times\n")
    if quick:
        return
    fig, ax = plt.subplots(figsize=(7.6, 5.0))
    u = np.sort(np.r_[d[:, 3], d[:, 4]])
    lim = (u[0] * 0.7, u[-1] * 1.4)
    ax.loglog(lim, lim, color=INK, lw=1.2, ls=(0, (4, 3)))
    ax.fill_between(lim, (lim[0], lim[0]), lim, color=ORANGE, alpha=0.10, lw=0)
    ax.loglog(d[:, 3], d[:, 4], "o", color=BLUE, ms=9, mec="white")
    ax.text(lim[1] * 0.75, lim[0] * 1.5, "where the theory\nneeds everyone to be", ha="right", fontsize=10, color=INK)
    ax.text(lim[0] * 1.5, lim[1] * 0.55, "where everyone is", fontsize=10, color=INK)
    ax.set_xlim(lim)
    ax.set_ylim(lim)
    clean(ax, "shaking while awake (squared microvolts per second squared)", "shaking under sedation", "Each dot is one of 20 people")
    fig.suptitle("The shaking brain idea fails: sedated brains shake harder", fontsize=12)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
