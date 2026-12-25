"""Level 2 - two conscious agents as each other's world, and their join.
Status: [Speculative] (labels as in the README's label table).

In Hoffman's network picture there is no separate physical world: agent 1's
actions are agent 2's perceptual input and vice versa. The pair forms a
Markov chain on X1 x X2. The toy sweeps how sharp the kernels are (noise e)
and reports the mutual information between one agent's experience and the
experience it causes in the other, and the entropy rate of the loop. Strongly coupled agents share
information and can be treated as one combined agent (a "join"), the
consciousness-first version of the combination problem.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402


def noisy_copy(e, d=3):
    return (1 - e) * np.eye(d) + e * np.ones((d, d)) / d


def stationary(M):
    w, v = np.linalg.eig(M.T)
    s = np.real(v[:, np.argmin(np.abs(w - 1))])
    return s / s.sum()


def kernels(e, d=3):
    shift = np.roll(np.eye(d), 1, axis=1)      # agent 1 acts to push agent 2 one step on
    K12 = noisy_copy(e, d) @ shift             # X1 -> X2: 1 decides and acts, 2 perceives
    K21 = noisy_copy(e, d)                     # X2 -> X1: 2 decides and acts, 1 perceives
    return K12, K21


def stats(e, d=3):
    K12, K21 = kernels(e, d)
    C = K12 @ K21                              # agent 1's experience, one full round
    pi1 = stationary(C)
    J = pi1[:, None] * K12                     # joint of (x1, the x2 it causes)
    p2 = J.sum(0)
    with np.errstate(divide="ignore", invalid="ignore"):
        mi = np.nansum(J * np.log2(J / np.outer(pi1, p2)))
    h = -np.sum(pi1[:, None] * C * np.log2(np.where(C > 0, C, 1)))
    return mi, abs(h)


def main(quick=False):
    es = np.linspace(0.0, 1.0, 6 if quick else 21)
    out = [stats(e) for e in es]
    for e, (mi, h) in zip(es, out):
        print(f"kernel noise e = {e:.2f}: I(X1; X2) = {mi:.3f} bits, entropy rate of agent 1's stream = {h:.3f} bits/round")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.plot(es, [o[0] for o in out], "o-", label="I(X1; X2)")
    ax.plot(es, [o[1] for o in out], "s-", label="entropy rate of the loop")
    ax.set(xlabel="kernel noise e", ylabel="bits", title="Two agents as each other's world")
    ax.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
