"""Level 4 - The brain test: does something extra come back from a round trip when people are awake?
Status: [Proposed here] Real recordings (Bajwa and others 2025), rule written down before they were opened.
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from _common import np, plt, savefig, quick_flag, rng, toy_title  # noqa: E402

BLUE, ORANGE, GREY = "#2a6f97", "#d1662b", "#8a8a8a"
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data")


def table(name):
    rows = [ln.rstrip("\n").split("\t") for ln in open(os.path.join(DATA, name), encoding="utf-8")]
    rows = [rows[0]] + [r for r in rows[1:] if int(r[1]) > 0]
    return lambda k: np.array([float(r[rows[0].index(k)]) for r in rows[1:]])


def main(quick=False):
    from scipy.stats import wilcoxon
    print(toy_title(__file__) + (" (quick changes nothing here)" if quick else ""))
    fig, ax = plt.subplots(1, 2, figsize=(11, 4.8), sharey=True)
    tests = [("section52_round_trip_first.tsv", "all", "Test 1: three rhythms averaged"),
             ("section52_round_trip_second.tsv", "alpha", "Test 2: alpha rhythm, new recordings")]
    for q, (f, band, title) in zip(ax, tests):
        g = table(f)
        for b in ("all", "theta", "alpha", "beta"):
            a, s = g(f"R_{b}_awake"), g(f"R_{b}_sed")
            p = wilcoxon(a, s, alternative="greater").pvalue
            print(f"  {title.split(':')[0]}, {b}: awake {np.median(a):.3f}, sedated {np.median(s):.3f}, higher awake in {(a > s).sum()} of {len(a)}, p = {p:.3f}"
                  + ("  <- the planned test" if b == band else ""))
        a, s = g(f"R_{band}_awake"), g(f"R_{band}_sed")
        p = wilcoxon(a, s, alternative="greater").pvalue
        for u, w in zip(a, s):
            q.plot([0, 1], [u, w], color=BLUE if u > w else ORANGE, lw=1.2, alpha=0.75, marker="o", ms=4)
        q.plot([0, 1], [np.median(a), np.median(s)], color="black", lw=3.5)
        q.axhline(0, color=GREY, lw=0.8)
        q.set_xticks([0, 1], ["awake", "sedated"])
        q.set(xlim=(-0.3, 1.3), title=f"{title}\nhigher awake in {(a > s).sum()} of {len(a)}, p = {p:.2f} (needed 0.05)")
        q.spines[["top", "right"]].set_visible(False)
    ax[0].set_ylabel("left over from a round trip")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
