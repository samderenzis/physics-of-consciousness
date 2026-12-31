"""Level 3 - trance takes control, meditation can take the viewpoint.
Status: [Contested].

Left: 17 people rated an ordinary meal and a trance they had put themselves into
(De Oliveira et al. 2026), on scales from 0 to 100. Control over the body falls
almost to nothing; being at the centre of the scene and being this body hardly
move. The toy recovers the paired effect size from each published F value and
asks how large a drop the two flat items could still be hiding in 17 people.
Right: measures on which meditation and trance or hypnosis have been read in
the same way, by the same or a neighbouring group, with the direction of each.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402
from scipy.stats import nct  # noqa: E402
from scipy.optimize import brentq  # noqa: E402

BLUE, ORANGE, GREY = "#257de0", "#f47230", "0.6"
# item: (ordinary, trance, F, error degrees of freedom)
ITEMS = {"control over the body": (83.8, 10.4, 201.0, 16), "sense of time": (64.3, 7.0, 47.96, 16), "author of my thoughts": (67.4, 12.1, 70.33, 16),
         "edges of the body": (83.8, 36.5, 36.3, 16), "located at one point": (85.7, 50.4, 8.48, 13),
         "being this body": (73.1, 64.1, 0.67, 16), "at the centre of the scene": (79.3, 73.3, 0.22, 14)}
# measure: (meditation, trance or hypnosis), +1 up, -1 down, 0 no clear change
PAIRS = [("notices own intention to move", 1, -1, "Lush 2016"), ("brain areas adding\ninformation jointly (delta)", 1, -1, "Kumar 2024"),
         ("variety of the brain signal", 1, -1, "Pascarella 2025;\nAbdelhedi, preprint"), ("steepness of the\nbackground spectrum", -1, -1, "same two papers"),
         ("alpha and theta rhythms", 1, 1, "reviewed in Kawai 2017")]


def largest_hidden(F, df, conf=0.95):
    """Upper end of the confidence interval of the paired effect size d, from F with (1, df) degrees of freedom."""
    t, n = np.sqrt(F), df + 1
    ncp = brentq(lambda d: nct.cdf(t, df, d) - (1 - conf) / 2, 0, 60)
    return t / np.sqrt(n), ncp / np.sqrt(n)


def main(quick=False):
    print("ORDINARY MEAL AGAINST TRANCE, 0 to 100 (De Oliveira et al. 2026)")
    for k, (o, t, F, df) in ITEMS.items():
        d, hi = largest_hidden(F, df)
        print(f"  {k:28s} {o:5.1f} -> {t:5.1f}   keeps {100 * t / o:3.0f} %   effect d = {d:.2f}, could be as large as {hi:.2f}")
    keep = {k: v[1] / v[0] for k, v in ITEMS.items()}
    print(f"  control keeps {100 * keep['control over the body']:.0f} %, the centre of the scene keeps {100 * keep['at the centre of the scene']:.0f} %")
    print("  so 17 people show a collapse of control, but cannot show that the viewpoint is untouched")
    opp = [p[0].replace("\n", " ") for p in PAIRS if p[1] * p[2] < 0]
    same = [p[0].replace("\n", " ") for p in PAIRS if p[1] * p[2] > 0]
    print(f"MEDITATION AGAINST TRANCE OR HYPNOSIS: opposite on {len(opp)} ({'; '.join(opp)}), the same on {len(same)} ({'; '.join(same)})")

    fig, ax = plt.subplots(1, 2, figsize=(14, 6), gridspec_kw={"width_ratios": [1.1, 1]})
    a = ax[0]
    for i, (k, (o, t, F, df)) in enumerate(ITEMS.items()):
        flat = F < 4
        col = BLUE if flat else ORANGE
        a.plot([t, o], [i, i], color=col, lw=3, alpha=0.45, zorder=1)
        a.plot(o, i, "o", ms=11, mfc="white", mec="0.35", mew=1.8, zorder=2)
        a.plot(t, i, "o", ms=12, color=col, zorder=3)
        if flat:
            a.text(o + 4, i, "hardly moves", va="center", fontsize=10, color=BLUE)
    a.set_yticks(range(len(ITEMS)), list(ITEMS), fontsize=11.5)
    a.invert_yaxis()
    a.set(xlim=(0, 112), xticks=range(0, 101, 20), xlabel="rating, 0 to 100 (open: ordinary meal, filled: trance)")
    a.set_title("In trance the driver goes, the view stays", fontsize=12.5, loc="left")
    b = ax[1]
    sym = {1: "\u25b2", -1: "\u25bc"}
    for i, (name, m, t, src) in enumerate(PAIRS):
        agree = m * t > 0
        for x, v in ((0, m), (1, t)):
            b.text(x, i, sym[v], ha="center", va="center", fontsize=24, color=GREY if agree else (BLUE if v > 0 else ORANGE))
        b.text(1.45, i, src, va="center", fontsize=9.5, color="0.4")
    b.set_yticks(range(len(PAIRS)), [p[0] for p in PAIRS], fontsize=11)
    b.set_xticks([0, 1], ["meditation", "trance or\nhypnosis"], fontsize=11.5)
    b.xaxis.tick_top()
    b.tick_params(length=0)
    b.set(xlim=(-0.5, 2.5), ylim=(len(PAIRS) - 0.4, -0.6))
    b.text(-0.45, len(PAIRS) - 0.5, "grey: both go the same way", fontsize=10, color="0.45")
    b.spines[:].set_visible(False)
    a.spines[["top", "right"]].set_visible(False)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
