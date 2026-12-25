"""Level 4 - Tegmark's (2015) tension: a conscious system must be integrated
yet independent.
Status: [Speculative] (labels as in the README's label table).

Two linear-Gaussian units x_A, x_B evolve as x_{t+1} = W x_t + noise, with
W = [[a, c], [c, a]]. For each coupling c the toy computes, from the exact
stationary covariance:
  * integration  I(A; B), the mutual information between the parts (bits);
  * autonomy     I(A_{t+1}; A_t) / I(A_{t+1}; A_t, B_t), the share of A's
                 predictability that comes from A itself.
Coupling raises integration and lowers autonomy (near the stability edge
autonomy creeps back up only because A and B become nearly one variable,
so A's past already carries B's). Tegmark's "integration" and
"independence" principles pull in opposite directions; a conscious system
must sit at a compromise.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402


def stationary_cov(W, Q, iters=4000):
    S = Q.copy()
    for _ in range(iters):
        S = W @ S @ W.T + Q
    return S


def gauss_mi(S, ia, ib):
    def ld(idx):
        return np.linalg.slogdet(S[np.ix_(idx, idx)])[1]
    return 0.5 * (ld(ia) + ld(ib) - ld(ia + ib)) / np.log(2)


def measures(c, a=0.5):
    W = np.array([[a, c], [c, a]])
    Q = np.eye(2)
    S = stationary_cov(W, Q)
    # joint covariance of (A_{t+1}, A_t, B_t)
    C_next_now = W @ S                       # Cov(x_{t+1}, x_t)
    S_next = W @ S @ W.T + Q
    J = np.zeros((3, 3))
    J[0, 0] = S_next[0, 0]
    J[0, 1:] = C_next_now[0]
    J[1:, 0] = C_next_now[0]
    J[1:, 1:] = S
    integ = gauss_mi(S, [0], [1])
    own = gauss_mi(J, [0], [1])
    total = gauss_mi(J, [0], [1, 2])
    return integ, own / total


def main(quick=False):
    cs = np.linspace(0, 0.49, 10 if quick else 40)
    I, A = zip(*[measures(c) for c in cs])
    for c, i, a in list(zip(cs, I, A))[:: max(1, len(cs) // 8)]:
        print(f"coupling c = {c:.2f}: integration I(A;B) = {i:.3f} bits, autonomy = {a:.2f}")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.plot(I, A, "o-")
    ax.set(xlabel="integration I(A;B) (bits)", ylabel="autonomy of A", title="Integration versus independence")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
