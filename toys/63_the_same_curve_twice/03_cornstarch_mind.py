"""Level 2 - choking under pressure as cornstarch going solid.
Status: [Proposed here] (labels as in the README's label table).

Push a thick mix of cornstarch and water gently and it flows; push hard and it locks. The accepted
model (Wyart and Cates 2014) says pressure turns slippery contacts into rubbing ones, and rubbing
grains jam when less crowded. Read crowding as how much a task holds in mind and pressure as how much
is at stake, and the old finding on stress falls out: harder is better for easy tasks, too hard is
worse for hard ones.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig, toy_title  # noqa: E402
from _cross_tools import BLUE, GREEN, INK, MUTED, ORANGE, clean  # noqa: E402

SLIDE, RUB = 0.64, 0.55  # crowding at which slippery and rubbing grains jam (typical values)


def flow(push, load):
    """Speed of flow, in units of push* / base thickness, for a push in units of push*."""
    rubbing = np.exp(-1 / push)
    jam = RUB * rubbing + SLIDE * (1 - rubbing)
    return np.where(load < jam, push * np.clip(1 - load / jam, 0, None) ** 2, 0.0)


def main(quick=False):
    print(toy_title(__file__), "\n")
    push = np.geomspace(0.05, 60, 400 if quick else 6000)
    print("  load    best push   flow at best   flow at 60 times push*")
    for load in (0.30, 0.45, 0.52, 0.545, 0.56, 0.58, 0.60, 0.62):
        v = flow(push, load)
        k = v.argmax()
        best = "none, more is better" if k == len(push) - 1 else f"{push[k]:.2f}"
        print(f"  {load:.3f}   {best:>20s}   {v[k]:.4f}   {v[-1]:.4f}")
    grid = np.linspace(0.40, 0.56, 321)
    edge = next(x for x in grid if (np.diff(flow(push, x)) < 0).any())
    loads = np.linspace(edge + 0.002, 0.635, 60)
    opt = np.array([push[(np.diff(flow(push, x)) < 0).argmax()] for x in loads])  # first peak
    print(f"\n  Below a load of about {edge:.2f} more push always helps. Above it the best push falls from {opt[0]:.2f} to {opt[-1]:.2f} as the load grows.\n")
    if quick:
        return
    fig, ax = plt.subplots(1, 2, figsize=(11.5, 4.6))
    for load, col, name in ((0.40, GREEN, "easy task"), (0.565, BLUE, "middling"), (0.60, ORANGE, "hard task")):
        q = np.geomspace(0.05, 12, 600)
        v = flow(q, load)
        ax[0].plot(q, v / v.max(), color=col, lw=2.6)
        k = {"easy task": 545, "middling": 440, "hard task": 330}[name]
        ax[0].annotate(name, (q[k], (v / v.max())[k]), xytext=((-62, 8) if name == "easy task" else (10, 8)), textcoords="offset points", fontsize=9.5, color=INK)
    ax[0].set_ylim(0, 1.12)
    ax[0].set_xlim(0, 13.5)
    clean(ax[0], "pressure (times the pressure where rubbing starts)", "how well it goes (best = 1)", "Pressure helps easy tasks and jams hard ones")
    ax[1].plot(loads, opt, color=BLUE, lw=2.6)
    ax[1].axvspan(0.50, edge, color=GREEN, alpha=0.12, lw=0)
    ax[1].text((0.50 + edge) / 2, opt.max() * 0.5, "no such\nthing as\ntoo much", ha="center", fontsize=9.5, color=INK)
    ax[1].axvline(SLIDE, color=MUTED, lw=1)
    ax[1].text(SLIDE - 0.002, opt.max() * 0.93, "solid at\nany push", ha="right", fontsize=9.5, color=INK)
    ax[1].set_xlim(0.50, 0.645)
    clean(ax[1], "load: how much must be held in mind", "best pressure", "The harder the task, the gentler the best push")
    fig.suptitle("A mind under pressure may jam the way cornstarch does", fontsize=12)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
