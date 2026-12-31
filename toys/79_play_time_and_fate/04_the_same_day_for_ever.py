"""Level 4 - The same day for ever, forgetting every night.
Status: [Proposed here]

One day repeats until the right door is opened. There are 100 doors and one try a day. The
sleeper forgets everything each night, but the wall keeps chalk marks: a number that can take
M values. The best plan found is to give each number but the last a door of its own, add one
each night, and, once the last number is reached, try the remaining doors at random. (A search
over every possible plan for a house of six doors found nothing better.) The toy measures the
wait for M from 1 (no memory) to 100 (all of it).

In the second house the way out is a lock with three digits, and each day tells the
sleeper whether each digit was right. That is a house with clues.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, faint_grid, finish  # noqa: E402

DOORS = 100


def doors_wait(marks, sleepers, generator):
    """Average days to find the right door when the wall can hold `marks` different numbers."""
    right = generator.integers(1, DOORS + 1, sleepers)
    own_doors = marks - 1
    at_random = own_doors + generator.geometric(1 / (DOORS - own_doors), sleepers)
    return float(np.mean(np.where(right <= own_doors, right, at_random)))


def lock_wait(remembered, sleepers, generator):
    """Average days to open a three-digit lock when `remembered` digits can be written down."""
    days = np.zeros(sleepers)
    for s in range(sleepers):
        known, day = 0, 0
        while True:
            day += 1
            hits = generator.random(3 - known) < 0.1
            if hits.all():
                break
            known = min(remembered, known + int(hits.sum()))
        days[s] = day
    return float(days.mean())


def main(quick=False):
    g = rng(9104)
    sleepers = 20000 if quick else 400000
    marks = [1, 2, 3, 5, 10, 20, 50, 100]
    waits = [doors_wait(m, sleepers, g) for m in marks]
    print("House of 100 doors, no clues\n  chalk numbers   days to get out")
    for m, w in zip(marks, waits):
        print(f"  {m:9d}       {w:8.1f}")
    print("  forgets, and has fixed habits: tries the same door for ever\n")
    locks = [lock_wait(k, sleepers // 20 if k else sleepers // 200, g) for k in (0, 1, 2)]
    print("House with a three-digit lock that gives clues\n  digits written down   days to get out")
    for k, w in enumerate(locks):
        print(f"  {k:12d}          {w:8.1f}")
    print(f"\n  all of the memory helps {waits[0] / waits[-1]:.2f} times without clues, "
          f"{locks[0] / locks[-1]:.0f} times with them")

    fig, (a, b) = plt.subplots(2, 1, figsize=(7, 8.2))
    faint_grid(a)
    a.plot(marks, waits, "o-", color=BLUE, ms=8)
    a.set_ylim(0, 115)
    a.set_xlabel("How many different chalk marks survive the night")
    a.set_title("100 doors, no clues: days to get out")
    a.annotate(f"no memory: {waits[0]:.0f} days", (1, waits[0]), (6, 106), color=SOFT)
    a.annotate(f"perfect memory: {waits[-1]:.0f} days", (100, waits[-1]), (58, 24), color=SOFT)
    bars = b.bar(["none", "1 digit", "2 digits"], locks, color=ORANGE, width=0.6)
    for bar, w in zip(bars, locks):
        b.text(bar.get_x() + bar.get_width() / 2, w + 18, f"{w:.0f}", ha="center", fontsize=15)
    b.set_ylim(0, max(locks) * 1.15)
    b.set_yticks([])
    b.spines["left"].set_visible(False)
    b.set_xlabel("What can be written down each night")
    b.set_title("A lock that gives clues: days to get out")
    finish(fig, __file__, "Trapped in one day, perfect memory only halves the wait, unless the day gives you clues")


if __name__ == "__main__":
    main(quick=quick_flag())
