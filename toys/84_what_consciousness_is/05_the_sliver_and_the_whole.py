"""Level 5 - a small sliver can live faster than the whole it belongs to.
Status: [Proposed here].

In Hoffman's theory a mind is a chain of experiences, and a smaller mind watches part of a bigger one: it
sees a step only when the big one passes through its own few states. Hoffman, Prakash and Chattopadhyay
(2024) guess that the part's rate of news is never above the whole's. The toy looks for exceptions, tests
the law that holds instead, and measures the gaps that the part never notices.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, toy_title  # noqa: E402
from _weird import BLUE, ORANGE, PINK, SOFT, faint_grid, finish  # noqa: E402


def settled(p):
    """Long-run share of time in each state."""
    n = len(p)
    a = np.vstack([p.T - np.eye(n), np.ones(n)])
    return np.clip(np.linalg.lstsq(a, np.r_[np.zeros(n), 1], rcond=None)[0], 0, None)


def news(p):
    """Entropy rate, bits per step of the chain itself (their equation)."""
    pi = settled(p)
    q = np.where(p > 0, p, 1)
    return float(-(pi[:, None] * p * np.log2(q)).sum())


def part(p, keep):
    """The chain seen only when it is in the states `keep` (their trace chain)."""
    out = [i for i in range(len(p)) if i not in keep]
    a, b = p[np.ix_(keep, keep)], p[np.ix_(keep, out)]
    c, d = p[np.ix_(out, out)], p[np.ix_(out, keep)]
    return a + b @ np.linalg.solve(np.eye(len(out)) - c, d)


def main(quick=False):
    print(toy_title(__file__))
    p = np.array([[0, 0, 1.0], [0, 0, 1.0], [0.5, 0.5, 0]])
    print(f"  three states, 1 and 2 always lead to 3, and 3 tosses a coin between 1 and 2: whole {news(p):.3f} bits a step")
    print(f"  the part that lives in 1 and 2 only: {news(part(p, [0, 1])):.3f} bits a step. The guess fails")
    lazy = 0.98 * p + 0.02 * np.eye(3)
    print(f"  with a little waiting added, so that it never locks in step: whole {news(lazy):.3f}, part {news(part(lazy, [0, 1])):.3f}")
    r, tries = rng(9), (2000 if quick else 20000)
    share, ratio = np.empty(tries), np.empty(tries)
    for i in range(tries):
        n = int(r.integers(3, 13))
        q = r.dirichlet(np.full(n, 10 ** r.uniform(-1.3, 0.5)), n) * 0.999 + 0.001 / n
        keep = sorted(r.choice(n, int(r.integers(2, n)), replace=False).tolist())
        share[i] = settled(q)[keep].sum()
        ratio[i] = news(part(q, keep)) / news(q)
    print(f"  {tries:,} random chains: the part has more news per step than the whole in {100 * (ratio > 1 + 1e-9).mean():.0f} %")
    print(f"  share times part, over whole: never above {(share * ratio).max():.6f} (the law says 1)")
    print(f"  largest found: a part with a share of {100 * share[ratio.argmax()]:.1f} % and {ratio.max():.1f} times the news of the whole")
    # gaps: a share s is away for 1/s steps on average, and has no step in which to notice
    q = r.dirichlet(np.full(40, 0.5), 40)
    pi = settled(q)
    keep = np.argsort(pi)[:3]
    steps, s, last, gaps = (50000 if quick else 400000), 0, None, []
    cum = q.cumsum(1)
    for t in range(steps):
        s = min(int(np.searchsorted(cum[s], r.random())), 39)
        if s in keep:
            if last is not None:
                gaps.append(t - last)
            last = t
    print(f"  a sliver with a share of {100 * pi[keep].sum():.2f} %: away {np.mean(gaps):.0f} steps on average, 1/share is {1 / pi[keep].sum():.0f}, longest {max(gaps):,}")
    fig, ax = plt.subplots(figsize=(11, 5.6))
    x = np.linspace(share.min(), 1, 300)
    up = ratio > 1
    ax.scatter(100 * share[up], ratio[up], s=5, color=ORANGE, alpha=0.35, lw=0)
    ax.scatter(100 * share[~up], ratio[~up], s=5, color=BLUE, alpha=0.35, lw=0)
    ax.plot(100 * x, 1 / x, color=PINK)
    ax.axhline(1, color=SOFT, ls="--", lw=1)
    ax.set_yscale("log")
    ax.set_yticks([0.1, 0.3, 1, 3, 10, 30], ["1/10", "1/3", "same", "3 times", "10 times", "30 times"])
    ax.minorticks_off()
    ax.set_ylim(0.08, 40)
    ax.text(32, 4.3, "nothing can pass this line", color=PINK)
    ax.text(99, 1.75, "the part has more", color=ORANGE, ha="right")
    ax.text(99, 0.12, "the part has less", color=BLUE, ha="right")
    ax.set(xlabel="the part's share of the whole, %", ylabel="news per moment of its own")
    faint_grid(ax)
    finish(fig, __file__, "A small sliver can have a richer life, moment for moment, than the vast thing it is part of", 74)


if __name__ == "__main__":
    main(quick=quick_flag())
