"""Shared pieces of section 68's toys: colours, clean axes, the coded table and small statistics."""
import csv
import os

from _common import np, ROOT

BLUE, ORANGE, GREEN, INK, MUTED, GRID = "#257de0", "#f47230", "#1f9a78", "#191919", "#666666", "#dddddd"
TABLE = os.path.join(ROOT, "data", "section68_accounts", "accounts.csv")
NEAR_DEATH = ("NDE", "STE")

NAMES = {
    "time": "time stopped or all at once", "elsewhere": "aware of somewhere else", "border": "a border",
    "tunnel": "a tunnel", "one": "part of something larger", "knowing": "sudden knowing", "noself": "no sense of self",
    "outbody": "out of the body", "light": "an unusual light", "dark": "a darkness or void", "peace": "peace",
    "fear": "fear", "dead": "someone known, dead", "being": "a presence", "review": "life review",
    "sentback": "sent back or must go", "mindtalk": "words without speech", "allround": "seeing all round",
    "younger": "the dead looked younger", "partial": "an incomplete figure", "sound": "a hum or rushing",
    "cold": "sudden cold", "vanish": "gone at once", "realer": "realer than waking", "notknown": "death not yet known",
}


def clean(ax, xlabel="", ylabel="", title=""):
    """Recessive grid, no top or right frame, title at the left."""
    ax.grid(color=GRID, lw=0.6)
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.set_title(title, fontsize=10.5, loc="left", color=INK)


def accounts(kinds=None):
    """The coded table, one row per person (or dream), optionally only some kinds."""
    with open(TABLE, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    return [r for r in rows if kinds is None or r["kind"] in kinds]


def told(rows, feature):
    """How many mention a feature in their own story, and out of how many."""
    return sum(r[feature + "_T"] == "y" for r in rows), len(rows)


def wilson(k, n, z=1.96):
    """95 % range for a share k of n."""
    p = k / n
    mid = (p + z * z / 2 / n) / (1 + z * z / n)
    half = z * np.sqrt(p * (1 - p) / n + z * z / 4 / n / n) / (1 + z * z / n)
    return mid - half, mid + half


def fit_logit(x, y, steps=60):
    """Straight line on the log-odds scale (logistic regression by Newton steps). Returns intercept, slope, covariance."""
    X = np.column_stack([np.ones(len(x)), x]).astype(float)
    b = np.zeros(2)
    ridge = np.diag([1e-6, 1e-6])
    for _ in range(steps):
        p = 1 / (1 + np.exp(-X @ b))
        info = (X * (p * (1 - p))[:, None]).T @ X + ridge
        b = b + np.linalg.solve(info, X.T @ (np.asarray(y, float) - p) - ridge @ b)
    return b[0], b[1], np.linalg.inv(info)
