"""Level 2 - the one surprise that can't be predicted away is yourself.
Status: [Proposed here].

A learner predicts a stream of yes and no as well as it can. Most of the stream comes from a world with
a rule in it. A share k depends on the learner: in one run it does the opposite of whatever the learner
leans to, in the other it follows the lean. The toy measures the surprise that is left for ever.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, toy_title  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, faint_grid, finish  # noqa: E402


def leftover(share, contrary, steps, seed):
    """Mean surprise in bits over the last half. The learner knows which signals are its own, and learns their odds."""
    r = rng(seed)
    count = np.full((8, 2), 0.5)          # world: one table row per last three signals
    lean = np.array([0.5, 0.5])           # its own signals: counts that fade, so it can keep changing its mind
    last, loss = 0, np.empty(steps)
    for t in range(steps):
        if r.random() < share:
            p1 = lean[1] / lean.sum()
            says = p1 > 0.5 if abs(p1 - 0.5) > 1e-12 else r.random() < 0.5
            x = int(not says) if contrary else int(says)
            loss[t] = -np.log2(p1 if x else 1 - p1)
            lean *= 0.995
            lean[x] += 1
        else:
            x = (last & 1) ^ ((last >> 2) & 1) ^ 1     # a rule that can be learned in full
            p1 = count[last, 1] / count[last].sum()
            loss[t] = -np.log2(p1 if x else 1 - p1)
            count[last, x] += 1
            last = ((last << 1) | x) & 7
    return loss[steps // 2:].mean(), loss


def main(quick=False):
    print(toy_title(__file__))
    steps = 6000 if quick else 40000
    shares = np.array([0.0, 0.1, 0.25, 0.5, 0.75, 1.0])
    against = np.array([leftover(s, True, steps, 1)[0] for s in shares])
    along = np.array([leftover(s, False, steps, 1)[0] for s in shares])
    for s, a, b in zip(shares, against, along):
        print(f"  share {s:.2f} about itself: left over {a:.4f} bits if it goes against the lean, {b:.4f} if it goes along")
    print(f"  largest gap from the rule 'left over = share': {np.abs(against - shares).max():.4f} bits")
    _, path = leftover(0.25, True, steps, 1)
    fig, ax = plt.subplots(1, 2, figsize=(11, 5.4))
    w = 200
    smooth = np.convolve(path, np.ones(w) / w, "valid")
    ax[0].plot(np.arange(len(smooth)) + w, smooth, color=BLUE, lw=1.5)
    ax[0].axhline(0.25, color=SOFT, ls="--", lw=1)
    ax[0].set_xscale("log")
    ax[0].text(w, 0.02, "all of the world has been learned", color=SOFT)
    ax[0].set(xlabel="signals seen", ylabel="surprise, bits each", title="A quarter of the stream is about itself", ylim=(0, None))
    faint_grid(ax[0])
    ax[1].plot(shares, against, "o-", color=BLUE, ms=8)
    ax[1].plot(shares, along, "o-", color=ORANGE, ms=8)
    ax[1].text(0.52, 0.62, "it can surprise itself", color=BLUE, ha="right")
    ax[1].text(0.55, 0.05, "it does what it expects", color=ORANGE)
    ax[1].set(xlabel="share of the stream that is about itself", ylabel="surprise left for ever, bits", title="What no amount of learning removes")
    faint_grid(ax[1])
    finish(fig, __file__, "Learn everything about the world, and what is left to be surprised by is you", 74)


if __name__ == "__main__":
    main(quick=quick_flag())
