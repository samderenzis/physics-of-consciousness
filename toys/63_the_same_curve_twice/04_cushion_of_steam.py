"""Level 2 - numb with shock: the boiling curve as a curve of feeling.
Status: [Proposed here] (labels as in the README's label table).

Drop water on a hot pan and it boils off at once. On a much hotter pan it skates about for a minute,
because a cushion of its own steam keeps the heat out. So past a certain heat, hotter means less gets
through, and when the pan cools the cushion collapses and everything gets through at once. Here felt
pain follows the same curve against the size of an injury that is slowly settling down.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig, toy_title  # noqa: E402
from _cross_tools import BLUE, INK, ORANGE, clean  # noqa: E402

PEAK, LOW = 30.0, 120.0  # deg C above boiling: strongest boiling, and where the cushion collapses (water, round numbers)
QMAX, QMIN = 1.1e6, 4.0e4  # W/m^2 at those two points (water, round numbers)


def through(x, cushion):
    """What gets through (W/m^2) at a heat x above boiling, with or without a cushion already in place."""
    open_ = QMAX * (np.minimum(x, PEAK) / PEAK) ** 3
    film = QMIN * (x / LOW) ** 0.75
    return np.where(cushion, film, open_)


def settle(x0, dt=0.02, c=4.0e4, leak=8.0e-3):
    """An injury of size x0 settling: heat lost through the surface and by a slow leak of its own."""
    t, x, cushion, out = 0.0, x0, x0 > LOW, []
    while x > 2 and t < 400:
        if cushion and x < LOW:
            cushion = False
        q = float(through(x, cushion))
        out.append((t, x, q))
        x -= dt * (q / c + leak * x)
        t += dt
    return np.array(out)


def main(quick=False):
    print(toy_title(__file__), "\n")
    x = np.array([10, 20, 30, 120, 200, 400.0])
    for v in x:
        print(f"  {v:5.0f} above boiling: {float(through(v, v >= LOW)) / 1e3:7.0f} kW/m2 gets through")
    print("\n  size of injury   wait before the burst   peak felt at once   peak felt later")
    runs = {}
    for x0 in (25.0, 130.0, 200.0, 400.0):
        r = settle(x0, dt=0.05 if quick else 0.01)
        k = r[:, 2].argmax()
        runs[x0] = r
        print(f"  {x0:8.0f}         {r[k, 0]:8.1f}              {r[0, 2] / QMAX:6.2f}              {r[k, 2] / QMAX:6.2f}")
    print("  (times in units set by the made-up size of the store of heat)")
    print("\n  The model says worse injuries wait longer. In the one study found, deep injuries waited less often")
    print("  (28 % had a pain-free spell) than skin injuries (53 %), which counts against it.\n")
    if quick:
        return
    fig, ax = plt.subplots(1, 2, figsize=(11.5, 4.6))
    a, b = np.linspace(1, PEAK, 100), np.linspace(LOW, 400, 100)
    ax[0].plot(a, through(a, False) / QMAX, color=BLUE, lw=2.6)
    ax[0].plot(b, through(b, True) / QMAX, color=ORANGE, lw=2.6)
    ax[0].plot([PEAK, LOW], [1, QMIN / QMAX], color=INK, lw=1.2, ls=(0, (4, 3)))
    ax[0].text(38, 0.97, "worst that is felt", fontsize=9.5, color=INK)
    ax[0].text(260, 0.12, "cushion: numb", ha="center", fontsize=9.5, color=INK)
    ax[0].text(84, 0.55, "no steady state", fontsize=9.5, color=INK)
    clean(ax[0], "how bad it is (heat above boiling, deg C)", "how much gets through (worst = 1)", "Past a point, worse feels like less")
    for x0, col, name in ((25.0, BLUE, "small injury"), (200.0, ORANGE, "large injury")):
        r = runs[x0]
        ax[1].plot(r[:, 0], r[:, 2] / QMAX, color=col, lw=2.4)
        k = r[:, 2].argmax()
        ax[1].text(r[k, 0] + (4.5 if name == "large injury" else 1.6), r[k, 2] / QMAX * 0.97, name, fontsize=9.5, color=INK, va="top")
    ax[1].set_xlim(-1, runs[200.0][-1, 0] + 14)
    ax[1].set_ylim(0, 1.1)
    clean(ax[1], "time", "felt (worst = 1)", "The large one is felt late, and all at once")
    fig.suptitle("Numbness after a shock may be a cushion, and cushions collapse", fontsize=12)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
