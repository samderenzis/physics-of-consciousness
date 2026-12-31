"""Level 5 - if anything comes back up from the fundamental, how wide can the door still be?
Status: [Proposed here].

The author hasn't decided whether anything comes back up from consciousness into what people know or
do. This toy doesn't decide it either. It asks what public tests leave open if something does: the
widest lean each one allows, as points above an even chance, and the news it could carry a try.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, toy_title  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, faint_grid, finish  # noqa: E402

Z = 1.645 + 0.842


def news(d):
    """Bits a try about a hidden even choice, when it leans the outcome by d above one half."""
    p = 0.5 + d
    return 1 + p * np.log2(p) + (1 - p) * np.log2(1 - p) if p < 1 else 1.0


def main(quick=False):
    print(toy_title(__file__))
    trials, rate = 420472, 0.4987
    guess = rate + 1.645 * np.sqrt(0.25 / trials) - 0.5
    strangers = np.sqrt(0.00033 * 0.25)
    ball = 0.0073 / 4
    close = np.arcsin(np.sqrt(0.69)) / np.pi
    doors = [("willing a random machine\n(three laboratories)", 0.00015 / 4, "section 51: 0.015 % of the odds"),
             ("one push on everybody at once\n(231,938 puzzle scores)", strangers, "section 86: likeness under 0.00033"),
             ("numbers not yet drawn\n(6.5 billion tickets)", ball, "toy 90.5: under 0.73 % a ball, as if on an even choice"),
             ("a close decision in one brain\n(shared wobble of its cells)", close, "section 51: 81 of 100 near ties")]
    print(f"  Guessing a future picture, {trials:,} tries at {100 * rate:.2f} %: the ceiling is {100 * guess:+.3f} points, so no door shows at all.")
    for name, d, src in doors:
        n = (Z / (2 * d)) ** 2
        print(f"  {name.replace(chr(10), ' '):62s} up to {100 * d:7.4f} points, {news(d):.1e} bits a try, seen in {np.ceil(n):,.0f} marked tries  ({src})")
    print(f"  The last door is {doors[-1][1] / doors[1][1]:.0f} times wider than the next widest, because nobody has looked there closely.")
    print("  If nothing comes back up, every bar is zero and no test of any size can tell.")
    if quick:
        return
    fig, ax = plt.subplots(figsize=(11.5, 5.8))
    y = np.arange(len(doors))[::-1]
    ax.barh(y, [100 * d[1] for d in doors], color=[BLUE, BLUE, BLUE, ORANGE], height=0.55, left=1e-4)
    ax.set_xscale("log")
    for k, d in zip(y, doors):
        ax.text(100 * d[1] * 1.25, k, f"{100 * d[1]:.2g}", va="center")
    ax.set_yticks(y, [d[0] for d in doors])
    ax.set_xticks([1e-3, 1e-2, 1e-1, 1, 10], ["0.001", "0.01", "0.1", "1", "10"])
    ax.set(xlabel="widest lean still allowed, points above an even chance", xlim=(1e-3, 150))
    ax.set_ylim(-0.85, 3.5)
    ax.minorticks_off()
    ax.text(1.05e-3, -0.62, "if nothing comes back up, every bar is zero", color=SOFT, fontsize=12)
    faint_grid(ax, "x")
    finish(fig, __file__, "One door is still wide open: a close decision inside a single brain", 62)


if __name__ == "__main__":
    main(quick=quick_flag())
