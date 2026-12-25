"""Level 5 - telling weak from strong emergence in a simulation.
Status: [Contested] (labels as in the README's label table).

Weak emergence: macro patterns (a Game of Life glider moving one cell
diagonally every 4 steps) follow entirely from the micro rules, though they
are easiest to describe at the macro level. Strong emergence: a macro-level
law changes micro states in a way the micro rules do not allow. The toy
runs Life twice, once pure and once with a "macro law" that, whenever the
live population exceeds a threshold, kills one live cell. A detector that
checks each step against the micro rule finds zero violations in the first
world and a measurable rate in the second. For brains the same logic says:
strong emergence of awareness would show up as violations of known physics
at the micro level; none has been found.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402


def life(G):
    nb = sum(np.roll(np.roll(G, i, 0), j, 1) for i in (-1, 0, 1) for j in (-1, 0, 1) if (i, j) != (0, 0))
    return ((nb == 3) | ((G == 1) & (nb == 2))).astype(int)


def run(strong, gen, steps, L=40):
    G = (gen.random((L, L)) < 0.3).astype(int)
    G[1:4, 1:4] = [[0, 1, 0], [0, 0, 1], [1, 1, 1]]
    violations, pops = 0, []
    for _ in range(steps):
        nxt = life(G)
        if strong and nxt.sum() > 0.12 * L * L:
            alive = np.argwhere(nxt == 1)
            r, c = alive[gen.integers(len(alive))]
            nxt[r, c] = 0
        violations += int(np.any(nxt != life(G)))
        pops.append(nxt.sum())
        G = nxt
    return violations, np.array(pops)


def glider_check():
    G = np.zeros((12, 12), int)
    G[0:3, 0:3] = [[0, 1, 0], [0, 0, 1], [1, 1, 1]]
    start = np.argwhere(G).mean(0)
    for _ in range(8):
        G = life(G)
    return np.argwhere(G).mean(0) - start


def main(quick=False):
    gen = rng(65)
    steps = 150 if quick else 600
    print(f"glider displacement after 8 steps: {glider_check()} (expected [2, 2])")
    vw, pw = run(False, gen, steps)
    vs, ps = run(True, rng(65), steps)
    print(f"weakly emergent world : {vw} micro-rule violations in {steps} steps")
    print(f"strongly emergent world: {vs} micro-rule violations in {steps} steps ({vs/steps*100:.0f}% of steps)")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.plot(pw, label=f"pure Life ({vw} violations)")
    ax.plot(ps, label=f"with macro law ({vs} violations)")
    ax.set(xlabel="step", ylabel="live cells", title="A detector for strong emergence")
    ax.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
