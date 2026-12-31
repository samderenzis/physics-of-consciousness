"""Shared pieces of the toys of sections 56 to 58, 63, 64 and 66: colours, clean axes, the human wiring map and its spectrum."""
import os

from _common import np

BLUE, ORANGE, GREEN, INK, MUTED, GRID = "#257de0", "#f47230", "#1f9a78", "#191919", "#666666", "#dddddd"
DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
LOOP = 0.025  # s, one exchange per region: middle of the 15 to 50 ms section 5 gives


def clean(ax, xlabel="", ylabel="", title=""):
    """Recessive grid, no top or right frame, title at the left."""
    ax.grid(color=GRID, lw=0.6)
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.set_title(title, fontsize=10.5, loc="left", color=INK)


def wiring():
    """Group-average human wiring, 82 regions (ENIGMA Toolbox, from the Human Connectome Project).

    The file stores log fibre density, so it is turned back into density here.
    Returns the matrix and a mask that is True for regions of the left half.
    """
    v = np.loadtxt(os.path.join(DATA, "section57_human_wiring.csv"), delimiter=",")
    lab = open(os.path.join(DATA, "section57_human_wiring_labels.csv")).read().strip().split(",")
    w = np.where(v > 0, np.exp(v) - 1, 0)
    return (w + w.T) / 2, np.array([s.startswith("L") for s in lab])


def rates(w, scale, loop=LOOP):
    """Eigenvalues (1/s) of the agreement matrix L = D - W, with an average region exchanging once per loop."""
    return np.linalg.eigvalsh((np.diag(w.sum(1)) - w) / scale / loop)


def minds(eig, t):
    """How many separate wholes there are when you look for a time t: the sum of exp(-rate * t)."""
    return np.exp(-np.outer(t, np.clip(eig, 0, None))).sum(1)
