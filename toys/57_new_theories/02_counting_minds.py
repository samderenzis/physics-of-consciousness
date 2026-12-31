"""Level 2 - how many minds are in one head, by how long you look.
Status: [Proposed here].

Parts that settle towards agreement obey dx/dt = -L x. L always has a still pattern, the
same everywhere, with rate zero, and it has exactly one for each piece that hangs together.
Reading that count as a count of viewpoints gives N(T) = sum of exp(-rate * T).
The wiring is real (82 regions, group average). The exchange time of 25 ms is chosen.

The first block runs the section's one equation, dx/dt = -(pull) x + a (steer) x + input +
noise, on the same wiring: neither pull nor steer can move the average, the steer makes the
differences go round, and with no steer the running costs nothing.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scipy.linalg import solve_continuous_lyapunov  # noqa: E402
from _common import KB, np, plt, quick_flag, rng, savefig, toy_title  # noqa: E402
from _cross_tools import BLUE, GREEN, INK, LOOP, MUTED, ORANGE, clean, minds, rates, wiring  # noqa: E402


def pull_and_steer(w, scale):
    """The pull L and an equally strong one-way steer J (a ring of one-way links), both per second."""
    n = len(w)
    pull = (np.diag(w.sum(1)) - w) / scale / LOOP
    steer = np.zeros((n, n))
    for i in range(n):
        j = (i + 1) % n
        steer[i, j], steer[j, i] = 1.0, -1.0
    return pull, steer * np.linalg.norm(pull) / np.linalg.norm(steer)


def cost(pull, steer, a):
    """Entropy made a second (in k) in the patterns that are not the average, the fastest turning and the slowest settling."""
    n = len(pull)
    q = np.linalg.svd(np.ones((1, n)))[2][1:].T
    m = q.T @ (pull - a * steer) @ q
    spread = solve_continuous_lyapunov(m, 2 * np.eye(n - 1))
    v = np.linalg.inv(spread) - m
    e = np.linalg.eigvals(m)
    return np.trace(v @ spread @ v.T), np.abs(e.imag).max() / (2 * np.pi), 1 / e.real.min()


def one_equation(w, scale):
    """The five-part equation on the human wiring."""
    pull, steer = pull_and_steer(w, scale)
    one = np.ones(len(w))
    push = max(np.abs(one @ pull).max(), np.abs(one @ steer).max())
    print(f"  Largest push on the average, from the pull or the steer: {'none, to rounding' if push < 1e-10 else f'{push:.1e}'}.")
    print("  steer / pull   cost, kT a moment   watts at body heat   fastest turning   whole settles in")
    for a in (0.0, 0.1, 0.3, 1.0):
        s, turn, settle = cost(pull, steer, a)
        moment = 1 / rates(w, scale)[1]
        s = 0.0 if s < 1e-15 else s                 # with no steer the cost is nothing but rounding, which differs by machine
        print(f"  {a:12.1f} {s * moment:19.3g} {s * KB * 310:20.1e} {turn:12.1f} /s {settle:16.2f} s")
    print()


def cut(w, left, keep):
    """The same wiring with only a share `keep` of the left-right links."""
    v = w.copy()
    v[np.outer(left, ~left) | np.outer(~left, left)] *= keep
    return v


def main(quick=False):
    print(toy_title(__file__), "\n")
    w, left = wiring()
    scale = w.sum(1).mean()
    one_equation(w, scale)
    share = w[np.outer(left, ~left)].sum() * 2 / w.sum()
    print(f"  Links between the halves carry {share:.1%} of all the wiring.\n")
    t = np.logspace(-3, 3, 13)
    keeps = [1.0, 0.1, 0.01, 0.0]
    print("  share of bridge left   time to become one   N at 0.3 s   N at 1 s   N at 60 s")
    curves = {}
    for k in keeps:
        e = rates(cut(w, left, k), scale)
        one = 1 / e[1] if k > 0 else np.inf
        n = minds(e, np.array([0.3, 1.0, 60.0]))
        curves[k] = e
        print(f"  {k:18.0%} {one:18.2f} s {n[0]:12.2f} {n[1]:10.2f} {n[2]:11.2f}")
    vec = np.linalg.eigh(np.diag(w.sum(1)) - w)[1][:, 1]
    print(f"\n  The last pattern to settle is left against right (correlation {abs(np.corrcoef(vec, left)[0, 1]):.2f}).")
    halves = [1 / rates(w[np.ix_(s, s)], scale)[1] for s in (left, ~left)]
    print(f"  Alone, the left half settles in {halves[0]:.2f} s and the right in {halves[1]:.2f} s.")
    for loop in (0.015, 0.05):
        print(f"  With an exchange every {1000*loop:.0f} ms the whole takes {1/rates(w, scale, loop)[1]:.2f} s.")
    gen, iu = rng(911), np.triu_indices(len(w), 1)
    mix = []
    for _ in range(20 if quick else 300):
        v = np.zeros_like(w)
        v[iu] = gen.permutation(w[iu])
        mix.append(1 / rates(v + v.T, scale)[1])
    lo, mid, hi = np.percentile(mix, [5, 50, 95])
    print(f"  Control, the same links laid out at random: {mid:.2f} s (90 % range {lo:.2f} to {hi:.2f}).\n")
    if quick:
        return
    tt = np.logspace(-3, 4, 400)
    fig, ax = plt.subplots(figsize=(9.5, 5))
    for k, c, s, name, at in ((1.0, BLUE, "-", "whole bridge", 0.115), (0.1, GREEN, "--", "a tenth left", 0.7),
                              (0.01, ORANGE, "-.", "a hundredth left", 8), (0.0, INK, ":", "fully cut", 900)):
        ax.plot(tt, minds(curves[k], tt), color=c, ls=s, lw=2.2, label=name)
    ax.axvspan(0.1, 0.5, color=MUTED, alpha=0.12, lw=0)
    ax.text(0.22, 60, "0.1 to 0.5 s:\nwhen people\nbecome aware\nof a thing", ha="center", va="top", fontsize=9, color=INK)
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_yticks([1, 2, 5, 10, 20, 50, 82])
    ax.set_yticklabels(["1", "2", "5", "10", "20", "50", "82"])
    ax.minorticks_off()
    ax.set_xticks([1e-3, 1e-2, 0.1, 1, 10, 100, 1e3, 1e4])
    ax.set_xticklabels(["1 ms", "10 ms", "0.1 s", "1 s", "10 s", "100 s", "17 min", "3 h"])
    clean(ax, "how long you look", "separate wholes, N", "")
    ax.legend(title="bridge between the halves", frameon=False, loc="upper right")
    ax.annotate("one mind", (3000, 1), (3000, 0.83), fontsize=9.5, ha="center", color=MUTED)
    ax.annotate("two minds", (3000, 2), (3000, 2.15), fontsize=9.5, ha="center", color=MUTED)
    ax.set_ylim(0.75, 100)
    fig.suptitle("Real human wiring settles into one whole within about a second (the counting rule is speculative)", fontsize=12)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
