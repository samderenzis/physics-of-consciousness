"""Level 3 - realer than real, when the watcher has turned itself up.
Status: [Proposed here].

In reality monitoring a signal counts as real when it is stronger than a bar. Here the bar moves: when
little counts as real it sinks, when much does it rises. The toy turns the senses off and on again, and
adds one surge of imagination while they are off. Realness is how far a signal clears the bar.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, toy_title  # noqa: E402
from _weird import BLUE, ORANGE, PINK, SOFT, faint_grid, finish  # noqa: E402

TARGET, SPREAD = 0.70, 0.8     # share of moments that should count as real; spread of strengths as in toy 25.4
SLOW = 400                     # moments the bar takes to move


def run(steps, off, on, surge, seed):
    r = rng(seed)
    bar = np.empty(steps)
    real = np.empty(steps)
    c = 1.0 - 0.5244 * SPREAD   # the bar that lets 70 % of ordinary seeing through
    for t in range(steps):
        inside = off <= t < on
        mean = (1.0 if surge[0] <= t < surge[1] else 0.0) if inside else 1.0
        f = mean + SPREAD * r.standard_normal()
        bar[t], real[t] = c, f - c
        c += ((f > c) - TARGET) / SLOW * 1.5
    return bar, real


def main(quick=False):
    print(toy_title(__file__))
    n = 40 if quick else 400
    steps, off, on, surge = 9000, 2000, 7000, (5000, 5300)
    runs = [run(steps, off, on, surge, s) for s in range(n)]
    bar = np.mean([b for b, _ in runs], 0)
    real = np.mean([x for _, x in runs], 0)
    ordinary, quiet = real[1000:2000].mean(), real[4300:5000].mean()
    burst, back = real[surge[0]:surge[0] + 100].mean(), real[on:on + 100].mean()
    print(f"  ordinary seeing clears the bar by {ordinary:.2f}")
    print(f"  just after the senses stop, imagination clears it by {real[off:off + 100].mean():.2f}")
    print(f"  once the bar has sunk, plain imagination clears it by {quiet:.2f}, the same as seeing did")
    print(f"  a surge of imagination while the bar is low clears it by {burst:.2f}, {burst / ordinary:.1f} times ordinary seeing")
    print(f"  the first moments after the senses return clear it by {back:.2f}, {back / ordinary:.1f} times")
    fig, ax = plt.subplots(figsize=(11, 5.6))
    w = 60
    s = np.convolve(real, np.ones(w) / w, "same")[w:-w]
    ax.axvspan(off, on, color="#f1f1f1")
    ax.plot(np.arange(w, steps - w), s, color=BLUE, lw=1.6)
    ax.axhline(ordinary, color=SOFT, ls="--", lw=1)
    ax.plot(bar, color=ORANGE, lw=2)
    ax.text(200, bar[0] + 0.07, "the bar", color=ORANGE)
    ax.text(200, ordinary - 0.2, "how real things feel", color=BLUE)
    ax.text((off + on) / 2 - 1500, 1.62, "senses quiet", color=SOFT, ha="center")
    ax.annotate("a surge of\nimagination", (surge[0] + 60, burst), (surge[0] - 1050, 1.25), color=PINK, arrowprops=dict(arrowstyle="-", color=PINK))
    ax.annotate("the world\ncomes back", (on + 60, back), (on + 420, 1.25), color=PINK, arrowprops=dict(arrowstyle="-", color=PINK))
    ax.set(xlabel="moments", ylabel="how far it clears the bar", ylim=(-0.75, 1.8), xlim=(0, steps))
    faint_grid(ax)
    finish(fig, __file__, "Silence alone makes imagination feel real. A surge into that silence feels more real than life", 74)


if __name__ == "__main__":
    main(quick=quick_flag())
