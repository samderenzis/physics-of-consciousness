"""Level 1 - Everyone is one mind, going back and forth in time.
Status: [Speculative] after a remark of Wheeler's about electrons, told by Feynman (1965).

One line runs from the far past to the far future, but doubles back on the way. Cut across it at
one moment and it looks like a crowd. Where the line turns, two people are born together or
die together, one living forwards and one backwards.

The toy cuts such lines at many moments, counts the crowd, and then asks whether someone inside
could find out how many minds there really are.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, blank, faint_grid, finish  # noqa: E402


def one_line(steps, generator, start=-12.0):
    """A path in (time, place): drifts to the future, but often turns back."""
    way = np.empty(steps)
    v = 1.0
    for i in range(steps):
        v += 0.02 * (0.16 - v) + 0.2 * generator.normal()
        way[i] = v
    t = start + np.cumsum(way) * 0.05
    x = np.cumsum(np.convolve(generator.normal(0, 1, steps), np.ones(60) / 60, "same")) * 0.35
    return t, x


def cut(t, moment):
    """Crossings of one moment: (forward people, backward people)."""
    side = t > moment
    up = int(np.sum(~side[:-1] & side[1:]))
    down = int(np.sum(side[:-1] & ~side[1:]))
    return up, down


def k_near(t):
    """The part of the line near the cut that is drawn."""
    return (t > 8) & (t < 16)


def main(quick=False):
    g = rng(9105)
    trials = 60 if quick else 400
    steps = 9000
    print("Cut a crowd made of a few hidden minds at one moment\n")
    print("  hidden minds   crowd size (average, largest)   forwards minus backwards")
    rows = {}
    for minds in (1, 2, 3):
        crowd, gap = [], []
        for _ in range(trials):
            f = b = 0
            for _ in range(minds):
                while True:      # a line must run from the far past to the far future
                    t, _ = one_line(steps, g)
                    if t[0] < -5 and t[-1] > 5:
                        break
                u, d = cut(t, 0.0)
                f, b = f + u, b + d
            if f + b:
                crowd.append(f + b)
                gap.append(f - b)
        rows[minds] = (np.array(crowd), np.array(gap))
        values = sorted(set(gap))
        print(f"  {minds:7d}        {np.mean(crowd):8.1f}, {max(crowd):4d}              always {values}")
    odd = np.mean(rows[1][0] % 2 == 1)
    print(f"\n  one mind: the crowd was an odd number {odd:.0%} of the time")

    while True:
        t, x = one_line(steps, g)
        u, d = cut(t, 12.0)
        if 9 <= u + d <= 15 and t[-1] > 26 and 7 <= np.ptp(x[k_near(t)]):
            break
    fig = plt.figure(figsize=(7, 9))
    grid = fig.add_gridspec(2, 1, height_ratios=[1.7, 1])
    ax = fig.add_subplot(grid[0])
    keep = t < 26
    ahead = np.gradient(t) > 0
    for flag, colour, name in ((True, BLUE, "living forwards"), (False, ORANGE, "living backwards")):
        ax.plot(np.where(keep & (ahead == flag), x, np.nan), np.where(keep & (ahead == flag), t, np.nan),
                color=colour, lw=2.2, label=name)
    side = t > 12.0
    k = np.where(side[:-1] != side[1:])[0]
    ax.axhline(12.0, color=SOFT, ls="--", lw=1.2)
    for i in k:
        ax.plot(x[i], 12.0, "o", ms=10, mec="white", mfc=BLUE if ahead[i] else ORANGE)
    blank(ax)
    ax.set_ylabel("time")
    ax.set_title(f"One line, cut at one moment: a crowd of {len(k)}")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, 0.0), ncol=2)
    ax2 = fig.add_subplot(grid[1])
    faint_grid(ax2)
    for minds, colour in zip((1, 2, 3), (BLUE, "#519ced", "#9dc8f7")):
        crowd, gap = rows[minds]
        ax2.scatter(crowd, gap, s=60, color=colour, edgecolor="white")
        ax2.text(max(crowd) + 1.2, minds, f"{minds} hidden mind{'s' if minds > 1 else ''}", va="center")
    ax2.set_yticks([1, 2, 3])
    ax2.set_ylim(0.4, 3.6)
    ax2.set_xlim(0, max(rows[3][0]) * 1.45)
    ax2.set_xlabel("People in the crowd")
    ax2.set_title("Forwards people minus backwards people")
    finish(fig, __file__, "One mind looping through time looks like a crowd, and a simple count gives it away")


if __name__ == "__main__":
    main(quick=quick_flag())
