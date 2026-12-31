"""Level 2 - When a crowd of witnesses says nothing about where a sign was born.

Status: [Proposed here] Sums from the odds rule. The shares are made up.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng  # noqa: E402
from _weird import BLUE, GREEN, INK, SOFT, VIOLET, faint_grid, finish  # noqa: E402


def weight(p, q):
    """News per witness: how far one report, on average, tips the odds if the sign's true share is p and the rival says q."""
    return p * np.log(p / q) + (1 - p) * np.log((1 - p) / (1 - q))


def with_doubt(p, q, doubt, n, draws):
    """Log-odds after n witnesses when the rival's share is only known to within `doubt`."""
    k = np.outer(n, [p])[:, 0]
    qs = np.clip(q + doubt * draws, .01, .99)
    rival = k[:, None] * np.log(qs) + (n - k)[:, None] * np.log(1 - qs)
    top = rival.max(1)
    own = k * np.log(p) + (n - k) * np.log(1 - p)
    return own - (top + np.log(np.mean(np.exp(rival - top[:, None]), 1)))


def main(quick=False):
    target = np.log(100)
    pairs = ((.40, .40, INK), (.40, .38, VIOLET), (.40, .30, BLUE), (.40, .10, GREEN))
    n = np.unique(np.logspace(0, 6, 60 if quick else 300).astype(int))
    fig, ax = plt.subplots(figsize=(10.5, 5.6))
    need = {}
    for p, q, c in pairs:
        w = weight(p, q)
        need[q] = np.inf if w == 0 else target / w
        up = n * w / np.log(10)
        ax.plot(n[up < 6.6], up[up < 6.6], color=c, lw=3)
        print(f"origin gives it in {100*p:.0f} %, the ordinary route in {100*q:.0f} %: "
              + ("never, however many" if w == 0 else f"{np.ceil(need[q]):.0f} witnesses for 100 to 1"))
    draws = rng(2).normal(size=400 if quick else 4000)
    doubt = with_doubt(.40, .30, .05, n, draws) / np.log(10)
    ax.plot(n, doubt, color=BLUE, lw=2, ls="--")
    print(f"40 against 30 %, but the ordinary share known only to within 5 points: {10**doubt[-1]:.0f} to 1 after a million")
    ax.axhline(2, color=SOFT, lw=1)
    ax.text(1.2, 2.12, "100 to 1", color=SOFT)
    ax.set_title("Each label: how often the ordinary route gives the sign", fontsize=13, color=SOFT)
    ax.set_xscale("log")
    ax.set_ylim(-.4, 6.5)
    ax.set_yticks([0, 1, 2, 3, 4, 5, 6], ["even", "10", "100", "1,000", "10,000", "100,000", "1 million"])
    ax.set_xticks([1, 10, 100, 1000, 10000, 100000, 1000000], ["1", "10", "100", "1,000", "10,000", "100,000", "1 million"])
    ax.minorticks_off()
    ax.set_xlabel("witnesses")
    ax.set_ylabel("odds for an origin, to 1")
    for x, y, s in ((9000, .14, "the ordinary route gives it just as often"), (17500, 5.4, "38 %"), (640, 5.4, "30 %"), (47, 5.4, "10 %"),
                    (22000, 1.45, "30 %, give or take 5")):
        ax.text(x, y, s, color=INK)
    faint_grid(ax)
    finish(fig, __file__, "Origin gives a sign to 40 in 100. If another route does too, a million witnesses move nothing.", 74)
    return need


if __name__ == "__main__":
    main(quick=quick_flag())
