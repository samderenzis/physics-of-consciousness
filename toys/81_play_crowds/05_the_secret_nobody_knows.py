"""Level 5 - A crowd that remembers what nobody in it knows.
Status: [Proposed here] for reading it as a mind of many; the splitting trick is standard secret sharing.

Everyone holds a digit. The crowd's secret is the last digit of the sum of them all. Pairs keep meeting
and changing both their digits, one up and one down by the same amount, so every digit in the
crowd is always changing. People die and hand theirs to somebody new. The secret stays.

The toy asks how much a part of the crowd knows, and how long the secret lasts when one handover in
a thousand goes wrong, beside an ordinary fact that everyone knows and passes on just as badly.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng  # noqa: E402
from _weird import BLUE, ORANGE, blank, faint_grid, finish  # noqa: E402

SLIP = 0.001


def crowd_life(people, years, generator):
    """Digits of everyone, year by year, with everybody replaced many times and no slips."""
    digits = generator.integers(0, 10, people)
    rows, born = [digits.copy()], np.zeros(people, int)
    for year in range(1, years):
        order = generator.permutation(people)
        a, b = order[:people // 2], order[people // 2:2 * (people // 2)]
        r = generator.integers(0, 10, len(a))
        digits[a] = (digits[a] + r) % 10
        digits[b] = (digits[b] - r) % 10
        dies = generator.random(people) < 0.03
        born[dies] = year
        rows.append(digits.copy())
    return np.array(rows), born


def secret_lasts(people, generator):
    """Years until one handover goes wrong anywhere (a thirtieth of the crowd is replaced each year)."""
    return generator.geometric(SLIP) / (people * 0.03)


def fact_lasts(people, generator):
    """Years (middle of 200 crowds) until fewer than half still know an ordinary fact, each newcomer asking one person."""
    crowds = 200
    know = np.full(crowds, people)
    years = np.zeros(crowds)
    deaths = 0
    while np.any(years == 0):
        deaths += 1
        loses = generator.random(crowds) < know / people
        learns = generator.random(crowds) < (know / people) * (1 - SLIP)
        know = know + learns - loses
        years[(years == 0) & (know <= people / 2)] = deaths / (people * 0.03)
        if deaths > 40000 * people * 0.03:
            break
    return float(np.median(np.where(years == 0, 40000, years)))


def main(quick=False):
    g = rng(9305)
    rows, born = crowd_life(40, 200, g)
    sums = rows.sum(1) % 10
    changed = np.mean(rows[1:] != rows[:-1])
    print(f"40 people, 200 years: {np.mean(born > 0):.0%} of the first people are gone,")
    print(f"  a digit changes from one year to the next {changed:.0%} of the time,")
    print(f"  and the secret took {len(set(sums))} value: {sums[0]}\n")
    trials = 4000 if quick else 40000
    digits = g.integers(0, 10, (trials, 100))
    secret = digits.sum(1) % 10
    print("Asking part of a crowd of 100")
    for asked in (50, 90, 99, 100):
        right = np.mean(digits[:, :asked].sum(1) % 10 == secret)
        print(f"  {asked:3d} people put their digits together: right {right:.0%} of the time")
    sizes = [10, 30, 100, 300]
    repeats = 40 if quick else 200
    lasts = [np.mean([secret_lasts(n, g) for _ in range(repeats * 20)]) for n in sizes]
    facts = [fact_lasts(n, g) for n in sizes]
    print("\nHow long it lasts when one handover in 1,000 goes wrong (years)")
    print("  people   the secret   a fact everyone knows")
    for n, s, f in zip(sizes, lasts, facts):
        print(f"  {n:5d}   {s:9.0f}   {f:12.0f}")

    fig = plt.figure(figsize=(7, 9.4))
    grid = fig.add_gridspec(3, 1, height_ratios=[2, 0.32, 1.5])
    ax = fig.add_subplot(grid[0])
    ax.imshow(rows[:80].T, aspect="auto", cmap="Blues", interpolation="nearest")
    blank(ax)
    ax.set_title("40 people (rows) over 80 years: every digit churns")
    ax = fig.add_subplot(grid[1])
    ax.imshow(sums[None, :80], aspect="auto", cmap="Oranges", vmin=0, vmax=10)
    blank(ax)
    ax.set_title(f"The crowd's secret over the same years: always {sums[0]}")
    ax = fig.add_subplot(grid[2])
    faint_grid(ax)
    ax.plot(sizes, facts, "o-", color=BLUE, ms=8)
    ax.plot(sizes, lasts, "o-", color=ORANGE, ms=8)
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xticks(sizes, [str(s) for s in sizes])
    ax.minorticks_off()
    ax.text(sizes[-1], facts[-1] * 0.5, "a fact everyone knows", ha="right", va="top")
    ax.text(sizes[0] * 1.1, lasts[1] * 0.45, "the secret nobody knows", ha="left", va="top")
    ax.set_xlabel("People in the crowd")
    ax.set_title("Years it lasts, with one slip in 1,000 handovers")
    finish(fig, __file__, "A crowd can keep what nobody in it knows, and the bigger the crowd the sooner it is lost")


if __name__ == "__main__":
    main(quick=quick_flag())
