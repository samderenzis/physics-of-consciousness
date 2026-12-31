"""Level 5 - how many sessions it takes to say which route is at work.
Status: [Proposed here].

Every session is simulated: a real card, a wrong card, a kind of day, and four
answers that lean by eps toward the card the route points at. The route with the
highest likelihood is named the winner. The leaning is known to the scorer here,
which is kinder than life, so read the numbers as the fewest sessions possible.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402

NAMES = ["luck", "own future eyes", "the author's level"]
PER = 4


def record(route, sessions, eps, g):
    """Answers' agreement with the real and the shown card; day 0 true, 1 nothing, 2 wrong."""
    real, wrong = g.integers(0, 2, (2, sessions, PER))
    day = g.integers(0, 3, sessions)[:, None]
    aim = {0: None, 1: np.where(day == 2, wrong, real), 2: real}[route]
    coin = g.integers(0, 2, (sessions, PER))
    if aim is None:
        ans = coin
    else:
        lean = g.random((sessions, PER)) < 2 * eps
        ans = np.where(lean & ~((route == 1) & (day == 1)), aim, coin)
    return ans == real, ans == wrong, day


def likelihoods(rec, eps):
    real, wrong, day = rec
    win = lambda m: np.log(np.where(m, 1 + 2 * eps, 1 - 2 * eps))  # noqa: E731
    eyes = np.where(day == 0, win(real), np.where(day == 2, win(wrong), 0.0)).sum()
    return np.array([0.0, eyes, win(real).sum()])


def main(quick=False):
    g, runs = rng(5), 60 if quick else 1500
    sizes = np.array([60, 125, 250, 500, 1000, 2000])
    print(f"NAMING THE RIGHT ROUTE ({runs:,} pretend tests each)")
    fig, axes = plt.subplots(1, 2, figsize=(13, 5.2), sharey=True)
    result = {}
    for ax, eps in zip(axes, (0.05, 0.10)):
        acc = np.zeros((3, len(sizes)))
        for r in range(3):
            for j, n in enumerate(sizes):
                acc[r, j] = np.mean([likelihoods(record(r, int(n), eps, g), eps).argmax() == r for _ in range(runs)])
        result[eps] = acc
        worst = acc.min(0)
        n90 = next((int(n) for n, a in zip(sizes, worst) if a >= 0.9), None)
        print(f"  {50 + 100 * eps:.0f} % right: at 250 sessions the true route is named {worst[2]:.0%} of the time at worst; 90 % needs about {n90} sessions")
        for r, c in enumerate(("0.55", "#8bb9ee", "#257de0")):
            ax.plot(sizes, 100 * acc[r], "o-", color=c, lw=2, label=f"truth: {NAMES[r]}")
        ax.axhline(90, color="0.4", ls=":", lw=1)
        ax.set_xscale("log")
        ax.set_xticks(sizes, sizes)
        ax.minorticks_off()
        ax.set(xlabel="sessions", ylim=(30, 102))
        ax.set_title(f"answers {50 + 100 * eps:.0f} % right", fontsize=12, loc="left")
        ax.spines[["top", "right"]].set_visible(False)
    axes[0].set_ylabel("true route named (%)")
    axes[1].legend(frameon=False, loc="lower right", fontsize=11)
    savefig(fig, __file__)
    return result


if __name__ == "__main__":
    main(quick=quick_flag())
