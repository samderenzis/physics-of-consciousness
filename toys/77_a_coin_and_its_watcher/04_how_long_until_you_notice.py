"""Level 2 - How many flips before a rigged coin, or a real thumb, gives itself away.
Status: [Proposed here] for the watchers; the 50.8 % lean is measured (Bartos et al. 2023).

A careful watcher weighs "fair" against "leans by some unknown amount" and speaks up when the second is
20 times better supported. That rule wrongly accuses a fair coin at most one time in 20, however long it
watches. The second watcher has the common human idea that chance takes turns: it expects a change of side
60 % of the time (the 60 % is our stand-in for a well-known habit), and speaks up when the turns are wrong.

Control: a fair coin.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, faint_grid, finish  # noqa: E402

BAR = np.log(20)


def support(hits, flips, expected):
    """Log support for "some other rate, any rate" over the expected rate, after `hits` of `flips`."""
    from scipy.special import betaln
    return betaln(hits + 1, flips - hits + 1) - hits * np.log(expected) - (flips - hits) * np.log1p(-expected)


def first_alarm(events, expected):
    """The flip at which each watcher speaks up (0 if never). `events` is one row per watcher."""
    count = events.cumsum(axis=1)
    flips = np.arange(1, events.shape[1] + 1)
    over = support(count, flips, expected) > BAR
    return np.where(over.any(axis=1), over.argmax(axis=1) + 1, 0)


def middle(alarm):
    """Middle waiting time; never counts as longer than any wait."""
    return np.median(np.where(alarm > 0, alarm, np.inf))


def thumb_wait(people, longest, generator):
    """The same for the tiny same-side lean, counted in blocks of 500 flips to save memory."""
    block = 500
    count = generator.binomial(block, 0.508, (people, longest // block)).cumsum(axis=1)
    flips = block * np.arange(1, count.shape[1] + 1)
    over = support(count, flips, 0.5) > BAR
    return np.where(over.any(axis=1), flips[over.argmax(axis=1)], 0)


def main(quick=False):
    g = rng(9604)
    people = 300 if quick else 2000
    print("Careful watcher, middle number of flips before it speaks up\n")
    waits = {}
    for lean, longest in ((0.9, 400), (0.8, 800), (0.7, 2000), (0.6, 6000), (0.55, 20_000)):
        alarm = first_alarm((g.random((people, longest)) < lean).astype(np.int32), 0.5)
        waits[lean] = middle(alarm)
        print(f"  a {lean:.0%} coin: {waits[lean]:8.0f}")
    thumb = middle(thumb_wait(people, 400_000, g))
    print(f"  a real thumb, 50.8 %: {thumb:8,.0f}")

    span = 1000
    fair = g.integers(0, 2, (people, span))
    careful = first_alarm(fair, 0.5)
    turns = (np.diff(fair, axis=1) != 0).astype(np.int32)
    expects = first_alarm(turns, 0.6)
    print("\nA perfectly fair coin, wrongly accused")
    share = {}
    for n in (50, 100, 200, 500, 1000):
        share[n] = [np.mean((x > 0) & (x <= n)) for x in (careful, expects)]
        print(f"  within {n:5d} flips: careful {share[n][0]:6.1%}   expects turns {share[n][1]:6.1%}")

    fig, (a, b) = plt.subplots(2, 1, figsize=(7, 9), height_ratios=[1, 1.05])
    names = ["90 % coin", "80 % coin", "70 % coin", "60 % coin", "55 % coin", "Your own thumb"]
    values = [*waits.values(), thumb]
    a.barh(names, values, color=[BLUE] * 5 + [ORANGE], height=0.62)
    a.set_xscale("log")
    a.set_xlim(3, 9e5)
    for i, v in enumerate(values):
        a.text(v * 1.15, i, f"{v:,.0f}", va="center", fontsize=14)
    a.invert_yaxis()
    a.set_xticks([])
    a.minorticks_off()
    a.spines["bottom"].set_visible(False)
    a.set_title("Flips before a careful watcher notices")
    faint_grid(b)
    grid = np.arange(1, span + 1)
    for alarm, colour, label in ((expects, ORANGE, "expects heads and tails to take turns"),
                                 (careful, BLUE, "careful watcher")):
        curve = [100 * np.mean((alarm > 0) & (alarm <= n)) for n in grid]
        b.plot(grid, curve, color=colour, label=label)
    b.legend(loc="center right")
    b.set_ylim(0, 105)
    b.set_xlabel("Flips of a perfectly fair coin")
    b.set_title("% who have accused it of cheating")
    b.axhline(5, color=SOFT, lw=1, ls=":")
    finish(fig, __file__, f"Expect chance to take turns, and {share[1000][1]:.0%} accuse a fair coin within 1,000 flips")


if __name__ == "__main__":
    main(quick=quick_flag())
