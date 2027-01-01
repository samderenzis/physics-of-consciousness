"""Level 3 - one mind or two, when the largest need not win outright.
Status: [Proposed here].

Integrated information theory lets only the largest whole count, so a mind flips from one to
two at a sharp point. The new term lets wholes share, with weight phi ** beta. The known
rule returns as beta grows without limit. The values for the two halves come from section 2's
toy measure (0.46 bits each, 1.38 together); the bridge between them is then weakened.

The rule needs values that are not below zero, and at least one above it: with all of them at zero it
says nothing (0 / 0), and here that means no subject. The last lines show what a crowd of lesser wholes does to it.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig, toy_title  # noqa: E402
from _cross_tools import BLUE, INK, MUTED, ORANGE, clean  # noqa: E402

HALF, WHOLE = 0.46, 1.38


def weights(bridge, beta):
    """Share of 'being the subject' held by the whole and by each half, for a bridge of strength 0 to 1."""
    return shares(np.array([WHOLE * bridge, HALF, HALF]), beta)


def shares(phi, beta):
    """The soft rule for any list of wholes. Nothing integrated means no subject, so every share is zero."""
    phi = np.asarray(phi, float)
    if (phi < 0).any():
        raise ValueError("the soft rule is not defined for a whole that integrates less than nothing")
    if phi.max() == 0:
        return np.zeros(len(phi))
    p = (phi / phi.max()) ** beta
    return p / p.sum()


def count(p):
    """Effective number of subjects."""
    p = p[p > 1e-300]
    return np.exp(-(p * np.log(p)).sum())


def main(quick=False):
    print(toy_title(__file__), "\n")
    print("  bridge left   strict rule   beta 6   beta 2   share held by the whole at beta 2")
    for b in (1.0, 0.6, 0.4, 0.3333, 0.2, 0.0):
        print(f"  {b:11.0%} {count(weights(b, 2000)):13.2f} {count(weights(b, 6)):8.2f} {count(weights(b, 2)):8.2f} {weights(b, 2)[0]:20.0%}")
    print("\n  share left to the largest whole when others, each a third as integrated, overlap it")
    for others in (2, 100, 10000):
        phi = np.r_[1.0, np.full(others, 1 / 3)]
        print(f"  {others:10,} others: beta 6 {shares(phi, 6)[0]:5.0%}, beta 2 {shares(phi, 2)[0]:6.2%}")
    print(f"\n  The strict rule flips at {HALF/WHOLE:.0%} of the bridge. The soft one has a middle ground of shared minds.\n")
    if quick:
        return
    x = np.linspace(0, 1, 500)
    fig, ax = plt.subplots(figsize=(8.8, 4.6))
    ax.plot(100 * x, [1 if v > HALF / WHOLE else 2 for v in x], color=MUTED, lw=1.8, ls="--", label="strict rule (known)")
    ax.plot(100 * x, [count(weights(v, 6)) for v in x], color=BLUE, lw=2.3, label="soft rule, beta 6")
    ax.plot(100 * x, [count(weights(v, 2)) for v in x], color=ORANGE, lw=2.3, ls="-.", label="softer rule, beta 2")
    ax.set_ylim(0.9, 3.35)
    ax.text(33.5, 3.14, "middle ground: two halves and a whole at once", ha="center", fontsize=9.5, color=INK)
    ax.legend(frameon=False, loc="upper right")
    clean(ax, "strength of the bridge between two halves, %", "effective number of subjects", "")
    fig.suptitle("With a soft rule, a partly cut brain could be one and two at the same time", fontsize=12)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
