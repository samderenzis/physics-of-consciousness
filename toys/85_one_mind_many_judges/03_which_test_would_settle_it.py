"""Level 3 - an empty, quiet mind would settle more than any picture.
Status: [Proposed here].

A test is worth most where the theories disagree. The toy works out how many bits each state of the
made-up mind would give, if some sign of feeling could be read there with one error in ten, and sets that
beside whether the person could tell you anything.
"""
import itertools
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, toy_title  # noqa: E402
from _one_mind import JUDGES, STATES, verdicts  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, faint_grid, finish  # noqa: E402


def spread(p):
    p = np.clip(p, 1e-12, 1 - 1e-12)
    return -(p * np.log2(p) + (1 - p) * np.log2(1 - p))


def worth(yes, wrong=0.1):
    """Expected bits about which theory is right, from one yes-or-no reading. Rows: theories."""
    p = wrong + (1 - 2 * wrong) * yes
    return spread(p.mean()) - spread(p).mean()


def together(yes, wrong=0.1):
    """The same for several states read at once. yes: theories x states."""
    p = wrong + (1 - 2 * wrong) * yes
    total, own = 0.0, spread(p).sum(1).mean()
    for out in itertools.product((0, 1), repeat=yes.shape[1]):
        q = np.prod(np.where(np.array(out) == 1, p, 1 - p), 1).mean()
        total -= q * np.log2(q)
    return total - own


def main(quick=False):
    print(toy_title(__file__))
    names = list(STATES)
    yes, says = [], []
    for n in names:
        v, s = verdicts(n)
        yes.append([v[j] for j in JUDGES])
        says.append(s)
    yes, says = np.array(yes).T, np.array(says)
    bits = np.array([worth(yes[:, i]) for i in range(len(names))])
    order = np.argsort(-bits, kind="stable")
    for i in order:
        print(f"  {names[i]:20s} {bits[i]:.3f} bits, {'can' if says[i] else 'cannot'} tell you")
    print(f"  correlation of worth with being able to tell: {np.corrcoef(bits, says)[0, 1]:+.2f}")
    print(f"  mean worth: {bits[~says].mean():.3f} bits where nobody can answer, {bits[says].mean():.3f} where they can")
    best = max(itertools.combinations(range(len(names)), 3), key=lambda c: together(yes[:, c]))
    print(f"  best three together: {', '.join(names[i] for i in best)}, {together(yes[:, best]):.2f} bits of the {np.log2(len(JUDGES)):.2f} needed")
    fig, ax = plt.subplots(figsize=(11, 6.4))
    y = np.arange(len(names))[::-1]
    ax.barh(y, bits[order], color=[BLUE if says[i] else ORANGE for i in order], height=0.65)
    ax.set_yticks(y, [names[i] for i in order])
    ax.text(0.98, 0.16, "nobody can tell you", color=ORANGE, transform=ax.transAxes, ha="right")
    ax.text(0.98, 0.08, "the person can tell you", color=BLUE, transform=ax.transAxes, ha="right")
    ax.axvline(0, color=SOFT, lw=0.8)
    ax.set(xlabel="how much one reading would tell us about which theory is right, bits")
    faint_grid(ax, "x")
    finish(fig, __file__, "A quiet, empty mind would tell the theories apart better than anything seen", 74)


if __name__ == "__main__":
    main(quick=quick_flag())
