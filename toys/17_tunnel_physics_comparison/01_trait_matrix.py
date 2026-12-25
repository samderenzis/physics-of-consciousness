"""Level 1 - the match table: nine reported tunnel traits against nine structures.
Status: [Proposed here] (labels as in the README's label table).

ANALYSIS OF THIS STUDY. Each cell scores how well a structure reproduces a
trait that NDE reports describe (section 14):
    2 = the structure produces the trait by itself
    1 = partial, inverted, or only under extra assumptions
    0 = absent
The reasons for every cell are given in section 17's table. The toy sums
the scores, ranks the structures, finds the traits no structure matches
fully, and tests how sensitive the ranking is: every single-cell change of
one point is tried, and the toy reports how often the top structure changes.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig  # noqa: E402

TRAITS = ["tunnel shape", "dark, light at end", "light grows on approach", "speed or pull",
          "sounds", "time distortion", "life review", "point of no return", "place beyond"]
STRUCT = {
    "traversable wormhole":       [2, 1, 2, 0, 0, 1, 0, 0, 2],
    "BH, hovering":               [2, 2, 0, 2, 0, 2, 0, 2, 0],
    "BH, free fall":              [0, 1, 0, 1, 0, 1, 0, 2, 0],
    "Einstein-Rosen bridge":      [1, 0, 0, 1, 0, 1, 0, 2, 1],
    "inner (Cauchy) horizon":     [0, 1, 1, 1, 0, 2, 1, 2, 1],
    "aberration at high speed":   [2, 2, 0, 2, 0, 2, 0, 0, 0],
    "lensing and photon rings":   [1, 0, 1, 0, 0, 0, 0, 1, 1],
    "cortical log-polar map":     [2, 2, 2, 2, 1, 0, 0, 0, 0],
    "peripheral failure (G-LOC)": [2, 1, 0, 1, 0, 1, 0, 0, 1],
}


def main(quick=False):
    names = list(STRUCT)
    M = np.array([STRUCT[n] for n in names])
    tot = M.sum(1)
    order = np.argsort(-tot, kind="stable")
    print("ranking by total score (max 18):")
    for i in order:
        print(f"  {names[i]:28s} {tot[i]:2d}   full matches: {', '.join(t for t, v in zip(TRAITS, M[i]) if v == 2)}")
    best = M.max(0)
    print("traits no structure reproduces fully: " + ", ".join(t for t, b in zip(TRAITS, best) if b < 2))
    print("traits only spacetime structures reproduce: " + ", ".join(
        t for j, t in enumerate(TRAITS) if M[:7, j].max() == 2 and M[7:, j].max() < 2))
    print("traits only neural structures reproduce: " + ", ".join(
        t for j, t in enumerate(TRAITS) if M[7:, j].max() == 2 and M[:7, j].max() < 2))
    top = order[0]
    changes = flips = 0
    for i in range(M.shape[0]):
        for j in range(M.shape[1]):
            for d in (-1, 1):
                if 0 <= M[i, j] + d <= 2:
                    M2 = M.copy()
                    M2[i, j] += d
                    t2 = M2.sum(1)
                    changes += 1
                    flips += int(t2[top] < t2.max() or np.sum(t2 == t2.max()) > 1)
    print(f"robustness: {flips} of {changes} one-point changes unseat or tie the top structure ({names[top]})")
    pairs = [(names[a], names[b], int(np.minimum(M[a], M[b]).sum())) for a in range(len(names)) for b in range(a + 1, len(names))]
    a, b, s = max(pairs, key=lambda p: (np.maximum(M[names.index(p[0])], M[names.index(p[1])]).sum()))
    comb = np.maximum(M[names.index(a)], M[names.index(b)])
    print(f"best pair taken together: {a} + {b}, combined {comb.sum()} of 18")

    fig, ax = plt.subplots(figsize=(10, 5))
    im = ax.imshow(M[order], cmap="Greens", vmin=0, vmax=2)
    ax.set_xticks(range(len(TRAITS)), TRAITS, rotation=35, ha="right")
    ax.set_yticks(range(len(names)), [f"{names[i]} ({tot[i]})" for i in order])
    for r, i in enumerate(order):
        for j in range(len(TRAITS)):
            ax.text(j, r, M[i, j], ha="center", va="center", fontsize=8)
    ax.set_title("NDE tunnel traits versus candidate structures (0 absent, 1 partial, 2 full)")
    fig.colorbar(im, ax=ax, fraction=0.03)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick="--quick" in sys.argv)
