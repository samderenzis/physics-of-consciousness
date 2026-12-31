"""Level 2 - three kinds of day pull the possible routes apart.
Status: [Proposed here].

After the answer is sealed, chance decides the target and what the viewer will
be shown: the true picture, nothing, or a wrong picture. Each route then
predicts a different share of matches to the real target and to the shown
picture. The lift is an assumption (5 points above 50 %); only the pattern counts.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402

LIFT = 5.0
DAYS = ["shown the\ntrue picture", "shown\nnothing", "shown a\nwrong picture"]
# lift against (real target on the three days), (shown picture on wrong-picture days)
ROUTES = {"luck": ((0, 0, 0), 0), "the viewer's own\nfuture eyes": ((1, 0, 0), 1), "the author's level,\nno 'where' or 'when'": ((1, 1, 1), 0)}


def main(quick=False):
    print(f"WHAT EACH ROUTE PREDICTS (percent right, 50 is luck, assumed lift {LIFT:.0f} points)")
    fig, axes = plt.subplots(1, 3, figsize=(13.5, 4.9), sharey=True)
    for ax, (name, (real, shown)) in zip(axes, ROUTES.items()):
        r, s = 50 + LIFT * np.array(real), 50 + LIFT * shown
        print(f"  {name.replace(chr(10), ' '):42s} real target: " + ", ".join(f"{v:.0f}" for v in r) + f";  wrong picture shown: {s:.0f}")
        ax.bar(np.arange(3) - 0.0, r - 48, 0.62, bottom=48, color="#257de0")
        ax.bar(3.1, s - 48, 0.62, bottom=48, color="0.55")
        ax.axhline(50, color="0.3", lw=1, ls=":")
        ax.axvline(2.55, color="0.85", lw=1)
        ax.set_title(name, fontsize=13)
        ax.set_xticks([0, 1, 2, 3.1], [*DAYS, "the wrong\npicture itself"], fontsize=9.5)
        ax.set(ylim=(48, 56.5), xlim=(-0.5, 3.6))
        ax.text(1, 55.9, "matches to the real target", ha="center", fontsize=10, color="#257de0")
        ax.spines[["top", "right"]].set_visible(False)
    axes[0].set_ylabel("right (%)")
    savefig(fig, __file__)
    return ROUTES


if __name__ == "__main__":
    main(quick=quick_flag())
