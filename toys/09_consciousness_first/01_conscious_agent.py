"""Level 1 - one conscious agent as three Markov kernels (Hoffman & Prakash 2014).
Status: [Speculative] (labels as in the README's label table).

A conscious agent has experiences X, actions G and a world W, linked by
    perceive P: W -> X,   decide D: X -> G,   act A: G -> W,
each a Markov kernel (rows are probability distributions). Going once round
the loop gives a kernel on the world, K = A_after_D_after_P, and on the
agent's experiences, E = D A P. The toy builds a 2-state example, finds the
long-run experience distribution (stationary vector of E) and the entropy
rate of the experience stream, then checks both by direct simulation.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402

P = np.array([[0.9, 0.1], [0.2, 0.8]])    # world state -> experience
D = np.array([[0.7, 0.3], [0.1, 0.9]])    # experience -> action
A = np.array([[0.8, 0.2], [0.3, 0.7]])    # action -> world state


def stationary(M):
    w, v = np.linalg.eig(M.T)
    s = np.real(v[:, np.argmin(np.abs(w - 1))])
    return s / s.sum()


def entropy_rate(M):
    pi = stationary(M)
    return -np.sum(pi[:, None] * M * np.log2(np.where(M > 0, M, 1)))


def main(quick=False):
    gen = rng(51)
    E = D @ A @ P                           # experience -> next experience
    pi = stationary(E)
    h = entropy_rate(E)
    chains = 2000 if quick else 20000
    x = np.zeros(chains, int)

    def step(M, state):
        return (gen.random(len(state)) > M[state, 0]).astype(int)

    for _ in range(50):                      # many independent agents, 50 cycles each
        x = step(P, step(A, step(D, x)))
    counts = np.bincount(x, minlength=2)
    steps = chains
    print("experience kernel E = D A P:\n", np.round(E, 3))
    print(f"stationary experience distribution: {np.round(pi, 3)}; simulated: {np.round(counts / steps, 3)}")
    print(f"entropy rate of the experience stream: {h:.3f} bits per cycle")
    fig, ax = plt.subplots(figsize=(5, 4))
    ax.bar([0, 1], pi, width=0.4, label="theory")
    ax.bar([0.4, 1.4], counts / steps, width=0.4, label="simulation")
    ax.set(xticks=[0.2, 1.2], xticklabels=["x1", "x2"], ylabel="long-run probability", title="One conscious agent")
    ax.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
