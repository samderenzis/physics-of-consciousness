"""Level 4 - Phi of random networks as connection density and noise change.
Status: [Contested] (labels as in the README's label table).

Builds many random 5-node networks: each node reads k random inputs through
a random Boolean function. Phi is near zero for sparse wiring (parts barely talk),
rises with density, and is eroded by noise eps. It is a toy view
of IIT's claim that consciousness needs a balance of differentiation and
integration.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402
from _phi import phi  # noqa: E402


def random_gate(gen, n, k):
    inputs = gen.choice(n, size=k, replace=False)
    table = gen.integers(0, 2, size=2**k)
    def g(b, inputs=inputs, table=table):
        idx = 0
        for pos, j in enumerate(inputs):
            idx |= int(b[j]) << pos
        return int(table[idx])
    return g


def main(quick=False):
    gen = rng(4)
    n, trials = 5, (8 if quick else 30)
    fig, ax = plt.subplots(figsize=(7, 4))
    for eps, col in [(0.01, "tab:blue"), (0.1, "tab:orange"), (0.25, "tab:red")]:
        means = []
        for k in range(1, n + 1):
            vals = [phi([random_gate(gen, n, k) for _ in range(n)], eps=eps)[0] for _ in range(trials)]
            means.append(np.mean(vals))
        print(f"eps = {eps:4.2f}: mean Phi by inputs per node k=1..{n}: " + ", ".join(f"{m:.3f}" for m in means))
        ax.plot(range(1, n + 1), means, "o-", color=col, label=f"noise eps = {eps}")
    ax.set(xlabel="inputs per node k", ylabel="mean Phi (bits)", title="Random 5-node networks")
    ax.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
