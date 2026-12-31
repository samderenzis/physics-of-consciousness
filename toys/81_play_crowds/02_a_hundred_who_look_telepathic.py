"""Level 1 - A hundred people who look telepathic and are not.
Status: [Established] the hundred prisoners puzzle (Gal and Miltersen 2003); the reading for tests is ours.

A hundred numbered people. A hundred boxes, each hiding one number. One at a time, each may open
fifty boxes to look for their own number, and may tell nobody anything. If all hundred succeed, all
win. With random picking the chance is one in two a hundred times over.

The plan: open the box with your own number, then the box whose number you found there, and so on.
Each person still succeeds only half the time. The toy looks at how they succeed together, adds
people who ignore the plan, and asks what a test that scores people one by one would see.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, finish  # noqa: E402

PEOPLE = 100


def round_of(doubters, generator):
    """One go: which of the hundred found their own number."""
    box = generator.permutation(PEOPLE)
    found = np.zeros(PEOPLE, bool)
    seen = np.zeros(PEOPLE, bool)
    for start in range(PEOPLE):
        if seen[start]:
            continue
        ring, now = [], start
        while not seen[now]:
            seen[now] = True
            ring.append(now)
            now = box[now]
        found[ring] = len(ring) <= PEOPLE // 2
    found[:doubters] = generator.random(doubters) < 0.5
    return found


def main(quick=False):
    g = rng(9302)
    rounds = 4000 if quick else 60000
    results = {d: np.array([round_of(d, g).sum() for _ in range(rounds if d == 0 else rounds // 2)])
               for d in (0, 1, 2, 3, 5)}
    print(f"Chance that all hundred find their own number\n  picking at random: {0.5 ** PEOPLE:.0e}")
    for d, wins in results.items():
        print(f"  the plan, with {d} who ignore it: {np.mean(wins == PEOPLE):.1%}")
    plan = results[0]
    luck = g.binomial(PEOPLE, 0.5, rounds)
    print(f"\n  each person succeeds, on average: {plan.mean() / PEOPLE:.1%} with the plan, "
          f"{luck.mean() / PEOPLE:.1%} by luck")
    print(f"  spread of the number who succeed: {plan.std():.1f} with the plan, {luck.std():.1f} by luck")
    print(f"  with the plan, 50 to 99 people succeeded in {np.mean((plan >= 50) & (plan < 100)):.1%} of rounds")

    fig, axes = plt.subplots(2, 1, figsize=(7, 8.4), sharex=True)
    for ax, data, colour, name in ((axes[0], luck, BLUE, "Picking at random"),
                                   (axes[1], plan, ORANGE, "Following the plan")):
        ax.hist(data, bins=np.arange(-0.5, 102, 2), weights=np.full(len(data), 100 / len(data)), color=colour,
                edgecolor="white", lw=0.6)
        ax.set_title(f"{name}: average {data.mean():.0f} of 100")
        ax.set_ylabel("% of rounds")
        ax.axvline(data.mean(), color=SOFT, ls="--", lw=1.2)
    axes[1].annotate(f"everybody\n{np.mean(plan == 100):.0%} of the time", (99, 28), (68, 22), color=SOFT)
    axes[1].set_xlabel("How many of the hundred succeed")
    finish(fig, __file__, "Each person is right half the time, yet all 100 are right together 1 time in 3. No signal at all")


if __name__ == "__main__":
    main(quick=quick_flag())
