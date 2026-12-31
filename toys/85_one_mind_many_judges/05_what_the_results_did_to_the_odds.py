"""Level 5 - what twelve results did to the odds.
Status: [Proposed here].

Twelve results, rated for and against each theory before anything was run. Each point is taken as a
factor on the odds, and the size of that factor and the weight of every result are shaken many times.
The toy asks whether any theory stays on top.
"""
import os
import sys

TOP = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(TOP, "toys"))
sys.path.insert(0, os.path.join(TOP, "data", "section85_ratings"))
from _common import np, plt, quick_flag, rng, toy_title  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, faint_grid, finish  # noqa: E402
from ratings_fixed_before import EVIDENCE, THEORIES  # noqa: E402


def main(quick=False):
    print(toy_title(__file__))
    e = np.array(list(EVIDENCE.values()), float)
    r, n = rng(13), (1000 if quick else 10000)
    weight = r.dirichlet(np.ones(len(e)), n) * len(e)
    jitter = r.normal(0, 0.5, (n, *e.shape)) * (e != 0)       # half a point of doubt on every rating that isn't zero
    logodds = np.einsum("ij,ijk->ik", weight, e + jitter) * np.log(r.uniform(1.5, 3, n))[:, None]
    share = np.exp(logodds - logodds.max(1, keepdims=True))
    share /= share.sum(1, keepdims=True)
    top = np.bincount(share.argmax(1), minlength=len(THEORIES)) / n
    order = np.argsort(-np.median(share, 0), kind="stable")
    for i in order:
        lo, mid, hi = np.percentile(100 * share[:, i], (5, 50, 95))
        print(f"  {THEORIES[i]:20s} net {e[:, i].sum():+.0f} from {int((e[:, i] != 0).sum())} results; share {mid:.0f} % ({lo:.0f} to {hi:.0f}); on top in {100 * top[i]:.0f} %")
    print(f"  most often on top: {THEORIES[top.argmax()]}, {100 * top.max():.0f} % of the time")
    silent = (e == 0).mean(0)
    print(f"  results that say nothing about: panpsychism {100 * silent[THEORIES.index('Panpsychism')]:.0f} %, consciousness first {100 * silent[THEORIES.index('Consciousness first')]:.0f} %")
    print(f"  correlation of share with silence: {np.corrcoef(np.median(share, 0), silent)[0, 1]:+.2f}")
    fig, ax = plt.subplots(figsize=(11, 6.2))
    y = np.arange(len(THEORIES))[::-1]
    lo, mid, hi = np.percentile(100 * share, (5, 50, 95), 0)
    ax.hlines(y, lo[order], hi[order], color=BLUE, lw=5, alpha=0.35)
    ax.plot(mid[order], y, "o", color=BLUE, ms=9)
    ax.axvline(100 / len(THEORIES), color=ORANGE, ls="--", lw=1)
    ax.text(100 / len(THEORIES) + 0.6, -0.55, "where all started", color=ORANGE, va="center")
    ax.set_yticks(y, [THEORIES[i] for i in order])
    ax.set(xlabel="share of belief, %: middle, and 9 in 10 of the shaken weightings", ylim=(-0.9, len(THEORIES) - 0.4), xlim=(0, None))
    ax.axhline(-0.9, color=SOFT, lw=0.8)
    faint_grid(ax, "x")
    finish(fig, __file__, "Twelve results have hurt the theories that took risks, and crowned none", 74)


if __name__ == "__main__":
    main(quick=quick_flag())
