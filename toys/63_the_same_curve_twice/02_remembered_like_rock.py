"""Level 2 - a remembered experience as a bent piece of metal.
Status: [Proposed here] (labels as in the README's label table).

Magnets, rocks and bent metal keep their highest load and their last one, and nothing of how long
either took. The textbook model (Preisach) is a crowd of tiny switches, each turning on at one level
and off at a lower one. People do the same with pain: the peak and the end count, the length hardly
does (Redelmeier and Kahneman 1996). Here the crowd of switches is fed made-up experiences.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig, toy_title  # noqa: E402
from _cross_tools import BLUE, INK, MUTED, ORANGE, clean  # noqa: E402


def mark(levels, n):
    """Share of switches left on when an experience stops, for a list of turning points between 0 and 1."""
    g = (np.arange(n) + 0.5) / n
    up, down = np.meshgrid(g, g, indexing="ij")
    real = down < up
    on = np.zeros_like(real)
    now = 0.0
    for x in levels:
        on = (on | (up <= x)) if x > now else (on & (down < x))
        now = x
    return (on & real).sum() / real.sum()


def stretch(levels, hold):
    """The same experience with every level held for longer."""
    return np.repeat(levels, hold)


def main(quick=False):
    print(toy_title(__file__), "\n")
    n = 300 if quick else 1200
    print(f"  Peak 0.8, end 0.3: mark {mark([0.8, 0.3], n):.3f}. Exact: {2 * 0.8 * 0.3 - 0.3**2:.3f}.")
    print(f"  The same, ten times as long: {mark(stretch([0.8, 0.3], 10), n):.3f}. Length leaves no trace.")
    early, late = [0.5, 0.1, 0.9, 0.4], [0.9, 0.1, 0.5, 0.4]
    a, b = mark(early, n), mark(late, n)
    print("\n  Two hours with the same moments, the same worst, the same end and the same length:")
    print(f"  the break comes before the worst: {a:.3f}")
    print(f"  the break comes after the worst:  {b:.3f}, which is {1 - b / a:.0%} less")
    print(f"  no break at all, worst 0.9 and end 0.4: {mark([0.9, 0.4], n):.3f}. A break before the worst changes nothing.")
    print("  How deep the break after the worst has to be:")
    for x in (0.35, 0.25, 0.1, 0.0):
        print(f"    down to {x:.2f}: mark {mark([0.9, x, 0.5, 0.4], n):.3f}")
    p, e = np.meshgrid(np.linspace(0.05, 1, 40), np.linspace(0, 1, 40))
    ok = e <= p
    f = 2 * p * e - e**2
    X = np.c_[np.ones(ok.sum()), p[ok], e[ok]]
    c = np.linalg.lstsq(X, f[ok], rcond=None)[0]
    r = np.corrcoef(X @ c, f[ok])[0, 1]
    print(f"\n  Fitting 'so much peak plus so much end' to the metal: {c[1]:.2f} of peak, {c[2]:.2f} of end, match {r:.2f}\n")
    if quick:
        return
    fig, ax = plt.subplots(1, 2, figsize=(11.5, 4.6), gridspec_kw={"width_ratios": [1.35, 1]})
    for lv, col, dy, name in ((early, ORANGE, 1.2, "break before\nthe worst"), (late, BLUE, 0, "break after\nthe worst")):
        t = np.linspace(0, 4, 400)
        ax[0].plot(t, np.interp(t, range(5), [0] + lv) + dy, color=col, lw=2.6)
        ax[0].axhline(dy, color=MUTED, lw=0.7)
        ax[0].text(4.1, dy + 0.42, name, fontsize=9.5, color=INK, va="center")
    ax[0].set_xlim(0, 5.1)
    ax[0].set_yticks([])
    ax[0].set_xticks([])
    clean(ax[0], "time", "how much it hurts", "Same moments, same peak, same end, same length")
    ax[1].bar([0, 1], [a, b], color=[ORANGE, BLUE], width=0.55)
    for i, v in enumerate((a, b)):
        ax[1].text(i, v + 0.012, f"{v:.2f}", ha="center", fontsize=10, color=INK)
    ax[1].set_xticks([0, 1])
    ax[1].set_xticklabels(["break before", "break after"])
    ax[1].set_ylim(0, 0.68)
    clean(ax[1], "", "mark left behind (remembered pain)", "Relief after the worst wipes some of it out")
    fig.suptitle("If pain is remembered the way metal is, a break after the worst moment helps most", fontsize=12)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
