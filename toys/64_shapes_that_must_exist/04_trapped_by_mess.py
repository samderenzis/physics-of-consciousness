"""Level 3 - here and not everywhere: a mind held in place by untidiness.
Status: [Proposed here] (labels as in the README's label table).

A wave in a perfect crystal is everywhere at once. Make the crystal untidy and the wave stops
spreading and sits in one place, with nothing pushing it (Anderson 1958). On a flat sheet any
untidiness is enough, if the sheet is big enough. Here the same sheet is made tidier or messier.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scipy.sparse import diags, eye, kron  # noqa: E402
from scipy.sparse.linalg import eigsh  # noqa: E402

from _common import np, plt, quick_flag, rng, savefig, toy_title  # noqa: E402
from _cross_tools import BLUE, INK, ORANGE, clean  # noqa: E402


def waves(m, mess, seed, count=12):
    """Natural waves near the middle of the band of an m by m sheet with untidiness mess."""
    line = diags([1.0, 1.0], [-1, 1], shape=(m, m))
    h = kron(line, eye(m)) + kron(eye(m), line) + diags(mess * rng(seed).uniform(-0.5, 0.5, m * m))
    return eigsh(h.tocsc(), k=count, sigma=0.31, which="LM")[1].T ** 2


def cover(p):
    """Share of the sheet a wave really covers."""
    return 1 / (p**2).sum(1) / p.shape[1]


def reach(kl):
    """How far a wave reaches on a flat sheet, in units of its free path, for tidiness kl."""
    return np.exp(np.pi * kl / 2)


def main(quick=False):
    print(toy_title(__file__), "\n")
    m = 40 if quick else 90
    messes = (2.0, 8.0) if quick else (1.0, 3.0, 5.0, 7.0, 9.0, 12.0, 16.0)
    got, keep = [], {}
    for w in messes:
        p = np.vstack([waves(m, w, 941 + s) for s in range(1 if quick else 4)])
        got.append(np.median(cover(p)))
        keep[w] = p[0]
        print(f"  untidiness {w:4.0f}: a wave covers {got[-1]:.2%} of the sheet")
    print("\n  Textbook estimate on a flat sheet, reach over free path:")
    for k in (1, 2, 3, 4):
        print(f"  tidiness {k}: {reach(k):6.0f}")
    print(f"  From 2 to 4, twice as tidy, the reach grows {reach(4) / reach(2):.0f} times.\n")
    if quick:
        return
    fig, ax = plt.subplots(1, 4, figsize=(12.5, 3.6), gridspec_kw={"width_ratios": [1, 1, 1, 1.4]})
    for q, w, name in zip(ax, (1.0, 7.0, 16.0), ("tidy: everywhere", "untidy: a region", "messy: one spot")):
        q.imshow(np.sqrt(keep[w].reshape(m, m)), cmap="magma")
        q.set_xticks([])
        q.set_yticks([])
        q.set_title(name, fontsize=10.5, color=INK)
    ax[3].semilogy(messes, 100 * np.array(got), "o-", color=BLUE, lw=2.4, ms=7, mec="white")
    ax[3].axhline(100 / 3, color=ORANGE, lw=1.2)
    ax[3].text(16, 38, "spread over all of it", ha="right", fontsize=9, color=INK)
    clean(ax[3], "untidiness", "% of the sheet covered", "Mess decides how big it is")
    fig.suptitle("A wave can be held in one place by nothing but disorder", fontsize=12)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
