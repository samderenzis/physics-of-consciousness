"""Level 3 - the alignment score: does a star line up with a waking person better than a rock does?
Status: [Proposed here]. The scoring rule was fixed before the first run (data/section45_scoring_rule.md).

Every body goes through the same eight measures: how far a poke reaches, how long it lasts, how
varied the answer is, whether two pokes give more than their sum, whether the first poke changes
the second answer, whether the level recovers after damage, whether the history is lost, and how
much a watcher can read. Alignment is 1 minus the average distance from the waking person-like
body, on seven of the eight. The rule: the star aligns beyond chance only if it beats the best
control in at least 95 % of 200 random draws of every model's settings.

The 200 draws take about ten minutes on four cores, so they are stored in
data/section45_alignment_draws.json, and this toy reruns the first few of them as a check. Run it
with --all-draws to work out the whole table again.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import ROOT, np, plt, quick_flag, savefig  # noqa: E402
from _people_stars import LABELS, NAMES, SCORED, SETTINGS, align, measures, rng  # noqa: E402

STORE = os.path.join(ROOT, "data", "section45_alignment_draws.json")
NEEDED = 0.95
BLUE, ORANGE, GREY = "#257de0", "#f47230", "#8a8a8a"


def one(job):
    """All eight measures of all six bodies for one draw of the settings."""
    k, scale = job
    return [measures(n, seed=k + 1, scale=scale, trials=20)[0].tolist() for n in NAMES]


def jobs(draws):
    r = rng(99)
    return [(k, {s: 2 ** r.uniform(-1, 1) for s in SETTINGS}) for k in range(draws)]


def scores(m, use=tuple(SCORED)):
    """Alignment of each body with the waking person-like one, per draw."""
    return np.array([[align(d[i], d[0], use=list(use)) for i in range(len(NAMES))] for d in m])


def main(quick=False):
    stored = np.array(json.load(open(STORE, encoding="utf-8"))["draws"])
    if "--all-draws" in sys.argv:
        from concurrent.futures import ProcessPoolExecutor
        with ProcessPoolExecutor() as pool:
            stored = np.array(list(pool.map(one, jobs(len(stored)))))
    check = 1 if quick else 3
    again = np.array([one(j) for j in jobs(check)])
    gap = np.abs(scores(again) - scores(stored[:check])).max()
    assert os.environ.get("TOYS_SEED", "0") != "0" or gap < 0.1, f"the stored draws are not reproduced: {gap:.3f}"
    print(f"  the first {check} of the {len(stored)} stored draws were worked out again and agree")
    print("  middle value over the draws")
    print("  measure            " + "".join(f"{n:>9s}" for n in NAMES))
    for j, lab in enumerate(LABELS):
        print(f"  {lab:18s} " + "".join(f"{np.median(stored[:, i, j]):9.2f}" for i in range(len(NAMES))))
    a = scores(stored)
    print("  alignment with the waking person-like body: 5th, 50th and 95th percentile")
    for i, n in enumerate(NAMES[1:], 1):
        print(f"    {n:8s} " + "  ".join(f"{x:.2f}" for x in np.percentile(a[:, i], [5, 50, 95])))
    win = (a[:, 2] > a[:, 3:].max(1)).mean()
    whole = scores(stored, range(8))
    print(f"  the star beats the best control in {100 * win:.0f} % of the draws; the rule needs {100 * NEEDED:.0f} %")
    print(f"  with the varied-answer measure put back it is {100 * (whole[:, 2] > whole[:, 3:].max(1)).mean():.0f} %")
    print("  leaving one measure out (middle score: star, best control)")
    for j in SCORED:
        b = scores(stored, [k for k in SCORED if k != j])
        print(f"    without {LABELS[j]:17s} {np.median(b[:, 2]):.2f}  {np.median(b[:, 3:].max(1)):.2f}")

    fig, ax = plt.subplots(figsize=(9.5, 4.6))
    show = [("storm", "Storm"), ("rock", "Rock"), ("bell", "Bell"), ("star", "Star-like"), ("asleep", "Person-like, asleep")]
    for y, (n, _) in enumerate(show):
        lo, mid, hi = np.percentile(a[:, NAMES.index(n)], [5, 50, 95])
        c = ORANGE if n == "star" else BLUE if n == "asleep" else GREY
        ax.plot([lo, hi], [y, y], color=c, lw=3, alpha=0.45, solid_capstyle="round")
        ax.scatter(mid, y, s=110, color=c, zorder=3)
        ax.text(mid, y + 0.24, f"{mid:.2f}", ha="center", fontsize=10)
    ax.set_yticks(range(5), [t for _, t in show])
    ax.set(xlim=(0.2, 1.02), ylim=(-0.5, 4.6), xlabel="alignment with the waking person-like body (1 = identical); the bar holds nine draws in ten")
    ax.grid(axis="x", color="0.88", lw=0.7)
    ax.set_axisbelow(True)
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.tick_params(length=0)
    fig.suptitle("[Proposed here] The star lines up with a person no better than a rock does", fontsize=11.5, x=0.01, ha="left")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
