"""Level 2 - what the turn measures: how far one colour dial disturbs the other.
Status: [Proposed here].

The eye sends colour on along two dials, roughly red against green and blue against yellow. Here each
dial grows less exact as its own reading moves away from grey, and by a share m as the other's does.
With m = 0 the dials are strangers and the ground is level. With m above 0 it is curved.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from _common import np, plt, quick_flag, toy_title  # noqa: E402
from _walk import ring, turn  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, VIOLET, faint_grid, finish  # noqa: E402


def eye(m):
    """Steps on each dial grow as sqrt(1 + own^2 + m other^2), with readings in units of the smallest step's scale."""
    def ruler(p):
        x, y = p.T
        g = np.zeros((len(p), 2, 2))
        g[:, 0, 0], g[:, 1, 1] = 1 / (1 + x ** 2 + m * y ** 2), 1 / (1 + m * x ** 2 + y ** 2)
        return g
    return ruler


def main(quick=False):
    print(toy_title(__file__))
    sizes, shares, n = np.array([0.25, 0.5, 1, 1.5, 2, 3]), (0, 0.25, 0.5, 1), 90 if quick else 360
    got = np.array([[turn(eye(m), ring(r, n)) for r in sizes] for m in shares])
    print("  share m      " + "  ".join(f"ring {r:<4g}" for r in sizes))
    for m, row in zip(shares, got):
        print(f"  {m:<10g} " + "  ".join(f"{round(v, 1) + 0.0:8.1f} " for v in row))
    exact = 360 * sizes ** 2 / (1 + sizes ** 2)
    print(f"  Full share against the exact answer 360 r^2/(1+r^2): largest miss {np.abs(got[-1] - exact).max():.2f} degrees")
    print(f"  Dials that never disturb each other: largest turn {np.abs(got[0]).max():.4f} degrees, on every ring.")
    if quick:
        return
    fig, ax = plt.subplots(figsize=(10.5, 6))
    r = np.linspace(0.05, 3, 30)
    for m, c in zip(shares, (SOFT, BLUE, VIOLET, ORANGE)):
        y = [turn(eye(m), ring(q)) for q in r]
        ax.plot(r, y, color=c, lw=3)
        ax.text(3.05, y[-1], {0: "not at all", 0.25: "a quarter", 0.5: "half", 1: "as much as itself"}[m], color=c, va="center")
    ax.set(xlim=(0, 3.75), xlabel="how far the ring is from grey", ylabel="turned on coming home, degrees", title="How much each dial is disturbed by the other:")
    faint_grid(ax)
    finish(fig, __file__, "Two dials that leave each other alone make level ground, and any mixing curves it", 60)


if __name__ == "__main__":
    main(quick=quick_flag())
