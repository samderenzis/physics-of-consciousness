"""Level 2 - awareness that comes in whole numbers.
Status: [Speculative].

A ring of linked rhythms can hold a wave that goes round it a whole number of times. The
number cannot be 2.7, and it cannot fade: it can only drop by one, in a sudden slip. If a
moment of awareness is such a wave, awareness would leave in steps and not by dimming.
The toy turns the noise up, counts the turns, and checks how suddenly each one goes.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import left_over, np, plt, quick_flag, rng, savefig, toy_title  # noqa: E402
from _cross_tools import BLUE, INK, MUTED, ORANGE, clean  # noqa: E402

N, START = 80, 6


def wind(x):
    """Whole number of turns round the ring in each copy."""
    d = np.angle(np.exp(1j * (np.roll(x, -1, -1) - x)))
    return d.sum(-1) / (2 * np.pi)


def run(noise, steps, copies, gen, dt=0.05):
    """Turns left in each copy at every step, when each rhythm pulls on its two neighbours."""
    x = np.tile(2 * np.pi * START * np.arange(N) / N, (copies, 1))
    out = np.empty((steps, copies))
    for t in range(steps):
        x += dt * (np.sin(np.roll(x, 1, -1) - x) + np.sin(np.roll(x, -1, -1) - x)) + np.sqrt(2 * noise * dt) * gen.normal(size=x.shape)
        out[t] = wind(x)
    return out


def main(quick=False):
    print(toy_title(__file__), "\n")
    gen = rng(921)
    steps, copies = (1500, 20) if quick else (8000, 60)
    levels = [0.05, 0.15, 0.25, 0.35, 0.5]
    runs = {}
    print("  noise   turns left (started with 6)   largest distance from a whole number")
    for q in levels:
        w = run(q, steps, copies, gen)
        runs[q] = w
        print(f"  {q:5.2f} {w[-steps // 5:].mean():18.2f} {left_over(np.abs(w - np.round(w)).max()):>36s}")
    slow = runs[0.15]
    jumps = np.abs(np.diff(np.round(slow), axis=0))
    print(f"\n  At noise 0.15, {np.mean(jumps[jumps > 0] == 1):.0%} of changes are by exactly one turn, each within one step.\n")
    if quick:
        return
    t = np.arange(steps) * 0.05
    fig, ax = plt.subplots(1, 2, figsize=(11.5, 4.6))
    pick = [i for i in range(copies) if 1 <= abs(slow[-1, i]) <= 5][:3]
    for i, c, s in zip(pick, (BLUE, ORANGE, INK), ("-", "--", ":")):
        ax[0].step(t, slow[:, i], color=c, ls=s, lw=1.8)
    ax[0].set_yticks(range(0, START + 1))
    ax[0].set_ylim(-0.3, START + 0.4)
    clean(ax[0], "time", "whole turns held by the ring", "Three runs of the same ring: it goes in steps")
    ax[1].plot(levels, [runs[q][-steps // 5:].mean() for q in levels], "o-", color=BLUE, lw=2.2, ms=8, mec="white")
    clean(ax[1], "noise (what a drug or fatigue would add)", "turns left, average of 60 rings", "Averaged over many, it looks like dimming")
    ax[1].text(0.28, 4.6, "one ring steps;\na crowd of rings\nseems to fade", fontsize=9.5, color=MUTED)
    fig.suptitle("If a moment is a whole number of turns, awareness leaves in steps", fontsize=12)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
