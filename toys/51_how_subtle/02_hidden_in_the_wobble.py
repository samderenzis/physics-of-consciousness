"""Level 2 - a pretend push hidden in the cells' ordinary shared wobble.
Status: [Proposed here] (labels as in the README's label table).

A simulated pool of cells decides near ties: more spikes than usual means yes.
Part of the wobble the cells share is ordinary, part is a push from "elsewhere".
The total is held at the measured size, so a recording of the cells looks the same
at every share. The toy asks two things: how often the choice follows the push, and
whether the recorded correlation between cells gives the push away.
  prediction: follow = 1/2 + asin(sqrt(q)) / pi, with q the push's share
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, savefig, toy_title  # noqa: E402

BLUE, ORANGE, INK, MUTED, GRID = "#257de0", "#f47230", "#191919", "#666666", "#dddddd"
SHARED, CELLS, MEAN = 0.05, 400, 5.0


def session(q, trials, gen):
    """Poisson counts whose rate wobbles together; returns the match with the push and the mean correlation."""
    push = gen.normal(size=trials) * np.sqrt(q)
    other = gen.normal(size=trials) * np.sqrt(1 - q)
    gain = np.clip(1 + np.sqrt(SHARED / (1 - SHARED) / MEAN) * (push + other), 0, None)
    counts = gen.poisson(MEAN * gain[:, None], size=(trials, CELLS))
    total = counts.sum(1)
    yes = total > np.median(total)
    match = np.mean(yes == (push > 0))
    z = (counts - counts.mean(0)) / counts.std(0)
    corr = (np.mean(z.sum(1) ** 2) - CELLS) / (CELLS * (CELLS - 1))
    return match, corr


def main(quick=False):
    print(toy_title(__file__), "\n")
    gen = rng(361)
    trials = 2000 if quick else 20000
    shares = np.array([0.001, 0.01, 0.05, 0.1, 0.2, 0.4, 0.69, 1.0])
    got = np.array([session(q, trials, gen) for q in shares])
    print("  push's share   choice follows it   predicted   correlation a recording would show")
    for q, (m, c) in zip(shares, got):
        print(f"  {q:10.1%} {m:16.1%} {0.5+np.arcsin(np.sqrt(q))/np.pi:14.1%} {c:16.3f}")
    print(f"\n  The correlation stays at {got[:,1].min():.3f} to {got[:,1].max():.3f} throughout: it cannot tell whose wobble it is.\n")
    if quick:
        return
    x = np.linspace(0, 1, 400)
    fig, ax = plt.subplots(1, 2, figsize=(11, 4.6))
    ax[0].plot(100 * x, 100 * (0.5 + np.arcsin(np.sqrt(x)) / np.pi), color=BLUE, lw=2)
    ax[0].plot(100 * shares, 100 * got[:, 0], "o", ms=8, color=BLUE, mec="white", mew=1.5)
    ax[0].axvline(69, color=ORANGE, lw=2)
    ax[0].text(67, 53, "not explained by\nface movements: 69 %\nfollows 81 in 100", fontsize=9.5, color=INK, ha="right")
    ax[0].set_ylim(48, 102)
    ax[0].set_ylabel("near ties that go the push's way, in 100")
    ax[0].set_title("What the push can do", fontsize=10.5, loc="left", color=INK)
    ax[1].plot(100 * shares, got[:, 1], "o-", ms=8, lw=2, color=BLUE, mec="white", mew=1.5)
    ax[1].set_ylim(0, 0.1)
    ax[1].set_ylabel("correlation between cells")
    ax[1].set_title("What a recording shows", fontsize=10.5, loc="left", color=INK)
    ax[1].text(50, 0.062, "the same whatever the push does", ha="center", fontsize=9.5, color=MUTED)
    for a in ax:
        a.set_xlabel("push's share of the cells' shared wobble, %")
        a.grid(color=GRID, lw=0.6)
        for s in ("top", "right"):
            a.spines[s].set_visible(False)
    fig.suptitle("[Proposed here] A push can hide inside ordinary wobble (simulated cells)", fontsize=12)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
