"""Level 2 - What a thousand fair flips do to belief, mood and the feeling of luck.
Status: [Proposed here] The watchers are invented. The mood rule has the form of Rutledge et al. (2014): recent
surprises, fading.

You call every flip, so each one is a win or a loss at even chances. Three watchers:
  steady     believes there is one fixed level of luck and learns it
  luck       believes luck comes and goes, about once every 25 flips
  ritual     has four ways of holding the coin and always uses whichever has done best so far
The first two "feel lucky" or "cursed" when they are 95 % sure their chance is above or below a half.

Control: wins and losses that take strict turns.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, faint_grid, finish  # noqa: E402

LEVELS = np.linspace(0.01, 0.99, 99)


def sure_of_luck(wins, change):
    """Chance given to "my luck is above a half" after each flip, if luck is redrawn with chance `change`."""
    people, flips = wins.shape
    belief = np.full((people, len(LEVELS)), 1 / len(LEVELS))
    sure = np.empty((people, flips))
    above = (LEVELS > 0.5) + 0.5 * (np.abs(LEVELS - 0.5) < 1e-9)
    for t in range(flips):
        belief *= np.where(wins[:, t, None] == 1, LEVELS, 1 - LEVELS)
        belief /= belief.sum(axis=1, keepdims=True)
        sure[:, t] = belief @ above
        belief = (1 - change) * belief + change / len(LEVELS)
    return sure


def moods(wins, memory=0.8):
    """Mood as recent surprises, each fading by `memory` a flip."""
    mood = np.zeros(len(wins))
    out = np.empty(wins.shape)
    for t in range(wins.shape[1]):
        mood = memory * mood + (wins[:, t] - 0.5)
        out[:, t] = mood
    return out


def longest_run(row):
    """The longest string of the same result."""
    edges = np.flatnonzero(np.diff(np.r_[-1, row, -1]))
    return np.diff(edges).max()


def longest_true(row):
    """The longest unbroken spell of True."""
    edges = np.flatnonzero(np.diff(np.r_[0, row.astype(int), 0]))
    return int((edges[1::2] - edges[::2]).max()) if len(edges) else 0


def ritual(people, flips, ways, generator):
    """Always use the way that has done best so far. Returns what each person ends up believing."""
    won, used = np.ones((people, ways)), np.full((people, ways), 2.0)
    rows = np.arange(people)
    for _ in range(flips):
        pick = np.argmax(won / used + 1e-6 * generator.random((people, ways)), axis=1)
        won[rows, pick] += generator.integers(0, 2, people)
        used[rows, pick] += 1
    return won / used, used - 2


def main(quick=False):
    g = rng(9605)
    people, flips = (200, 1000) if quick else (2000, 1000)
    wins = g.integers(0, 2, (people, flips))
    turns = np.tile(np.arange(flips) % 2, (4, 1))
    print(f"{people} watchers, {flips} fair flips each\n")
    print("  share of the time spent feeling lucky or cursed")
    for name, change in (("steady", 0.0), ("luck comes and goes", 1 / 25)):
        sure = sure_of_luck(wins, change)
        strong = (sure > 0.95) | (sure < 0.05)
        dull = sure_of_luck(turns, change)
        ever = strong.any(axis=1).mean()
        spell = np.median([longest_true(row) for row in strong])
        print(f"  {name:20s} first 200: {strong[:, :200].mean():5.1%}   last 200: {strong[:, -200:].mean():5.1%}"
              f"   ever: {ever:6.1%}   longest spell: {spell:4.0f} flips"
              f"   control: {((dull > 0.95) | (dull < 0.05)).mean():.1%}")
        if change:
            example = sure[np.argmin(np.abs(strong.mean(axis=1) - strong.mean()))]

    runs = [longest_run(row) for row in wins]
    print(f"\n  longest run of one result in {flips} flips: usually {np.median(runs):.0f}, "
          f"{np.quantile(runs, 0.05):.0f} to {np.quantile(runs, 0.95):.0f}")
    mood = moods(wins)
    top = moods(np.ones((1, 200)))[0, -1]
    print(f"  mood after {flips} flips: average {mood[:, -1].mean():+.3f}, against {top:.1f} for endless wins")
    print(f"  time within a tenth of neutral: {np.mean(np.abs(mood) < 0.1 * top):.0%}")

    ways = 4
    believed, used = ritual(people, flips, ways, g)
    best = believed.max(axis=1)
    others = (believed.sum(axis=1) - best) / (ways - 1)
    gap = best - others
    print(f"\n  ritual: {np.mean(gap > 0.1):.0%} end up sure their way wins at least 10 points more than the others")
    print(f"  middle gap believed: {100 * np.median(gap):.0f} points. True gap: 0")
    print(f"  the favourite was used in {np.median(used.max(axis=1)) / flips:.0%} of flips")

    fig, (a, b) = plt.subplots(2, 1, figsize=(7, 9), height_ratios=[1, 1])
    a.axhspan(95, 100, color=ORANGE, alpha=0.3, lw=0)
    a.axhspan(0, 5, color=BLUE, alpha=0.3, lw=0)
    a.plot(np.arange(1, flips + 1), 100 * example, color="#191919", lw=0.9)
    a.text(flips, 102, "sure of being lucky", ha="right", fontsize=12)
    a.text(flips, -11, "sure of being cursed", ha="right", fontsize=12)
    a.set_ylim(-14, 112)
    a.set_yticks([0, 50, 100])
    a.set_xticks([])
    a.spines["bottom"].set_visible(False)
    a.set_title("One person who thinks luck comes and goes: how sure they are, %")
    faint_grid(b)
    b.hist(100 * gap, bins=np.arange(0, 51, 2.5), color=ORANGE, edgecolor="white")
    b.axvline(0, color=BLUE, lw=4)
    b.text(1, b.get_ylim()[1] * 0.93, "the truth", color=BLUE, fontweight="bold")
    b.set_yticks([])
    b.spines["left"].set_visible(False)
    b.set_xlim(-1, 50)
    b.set_xlabel("How much better they think their favourite way is (points)")
    b.set_title("People who keep to the way of holding the coin that seems to work")
    b.axhline(0, color=SOFT, lw=0.5)
    finish(fig, __file__, f"{np.mean(gap > 0.1):.0%} end up sure that their lucky way of holding the coin works. None does")


if __name__ == "__main__":
    main(quick=quick_flag())
