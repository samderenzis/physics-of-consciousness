"""Level 3 - "fitness beats truth" (Mark, Marion & Hoffman 2010; Hoffman et al. 2015).
Status: [Contested] (labels as in the README's label table).

Resources have a quantity q in [0, 100]; their payoff is non-monotonic,
f(q) = exp(-(q - 50)^2 / (2 * 15^2)) (too little or too much is bad). Two
perceptual strategies see only two colours:
  * Truth: colour = "more" if q > 50 else "less" (it tracks the quantity);
  * Fitness: colour = "good" if f(q) > 0.5 else "bad" (it tracks payoff).
Each round an agent sees two resources and takes the one whose colour it
prefers (ties broken at random). Expected payoffs are estimated, then
replicator dynamics run. The fitness-tuned interface drives the truthful one
extinct. Hoffman reads this as evidence that perception is an interface, not
a window on reality; critics reply that it depends on the payoff chosen.
Here the truth strategy scores exactly what blind choice scores, because its
one colour boundary sits at the payoff's peak, so "more" tells it nothing
about payoff. That is built into the set-up and is the worst case for truth.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402


def f(q):
    return np.exp(-(q - 50)**2 / (2 * 15**2))


def payoff(strategy, gen, n):
    q = gen.uniform(0, 100, size=(n, 2))
    if strategy == "truth":
        colour = (q > 50).astype(int)          # truth agent prefers "more"
    else:
        colour = (f(q) > 0.5).astype(int)
    tie = colour[:, 0] == colour[:, 1]
    pick = np.where(tie, gen.integers(0, 2, size=n), np.argmax(colour, axis=1))
    return f(q[np.arange(n), pick]).mean()


def main(quick=False):
    gen = rng(53)
    n = 20000 if quick else 200000
    pt, pf = payoff("truth", gen, n), payoff("fitness", gen, n)
    print(f"mean payoff: truth interface {pt:.3f}, fitness interface {pf:.3f}")
    x, xs = 0.99, []                     # start with 99 % truth agents
    for _ in range(300):
        mean = x * pt + (1 - x) * pf
        x = x * pt / mean
        xs.append(x)
    gen_extinct = int(np.argmax(np.array(xs) < 0.01)) + 1      # xs[0] is generation 1
    print(f"replicator dynamics from 99 % truth: truth share falls below 1 % after {gen_extinct} generations")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.plot(xs, label="truth")
    ax.plot(1 - np.array(xs), label="fitness")
    ax.set(xlabel="generation", ylabel="population share", title="Fitness beats truth")
    ax.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
