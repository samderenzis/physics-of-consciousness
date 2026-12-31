"""Level 1 - The open score: what each test gave, beside what made-up data said it should give.
Status: [Proposed here] the tests and marks are this study's; the data are public.

Reads the results saved by the locked tests in data/section67_test/ and draws them against the bands
worked out beforehand. Prints the score. Nothing is fitted here.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from _common import quick_flag, plt, savefig  # noqa: E402

D = os.path.join(HERE, "..", "..", "data", "section67_test", "data")
S, N, P = (json.load(open(os.path.join(D, f))) for f in ("sleep_result.json", "neardeath_result.json", "presence_result.json"))
INK, SOFT, BLUE, GREY = "#0b0b0b", "#52514e", "#2a78d6", "#d9d8d4"


def main(quick=False):
    t2, t3, t4, t5 = S["test2"], N["test3"], N["test4"], P
    rows = [
        ("Aware, nothing to tell: spread\nbeside dreams and blanks", t2["ratio"], None, (0.80, 0.95), 1.0, (0.78, 1.12), "LOSS"),
        ("Time items with space items:\nplace among 288 blocks", t3["whole"][0], (t3["even"][0], t3["odd"][0]), (0.95, 1.0), 0.5, (0, 1.03), "TIE"),
        ("Stopped at the border:\nshortfall in oneness and knowing", t4["shortfall"], t4["range95"], (-0.18, -0.07), 0.0, (-0.2, 0.14), "LOSS"),
        ("Sensing a presence with no leaning:\nshare of the average", t5["ratio"], t5["range95"], (0.55, 0.90), 0.35, (0, 1), "LOSS"),
    ]
    fig, ax = plt.subplots(4, 1, figsize=(8.4, 5.6))
    for a, (name, v, r, band, rival, lim, verdict) in zip(ax, rows):
        a.axvspan(*band, ymin=.2, ymax=.8, color=GREY, lw=0)
        a.text(sum(band) / 2, .86, "theory expects", ha="center", fontsize=8, color=SOFT)
        a.plot([rival] * 2, [.2, .8], color=SOFT, lw=1, ls=(0, (3, 2)))
        a.text(rival, .86, "rival", ha="center", fontsize=8, color=SOFT)
        if r:
            a.plot(r, [.5, .5], color=BLUE, lw=2)
        a.plot(v, .5, "o", ms=9, color=BLUE, mec="white", mew=2)
        a.set(xlim=lim, ylim=(0, 1), yticks=[])
        a.tick_params(labelsize=8, colors=SOFT, length=2)
        for s in ("top", "left", "right"):
            a.spines[s].set_visible(False)
        a.spines["bottom"].set_color(GREY)
        a.text(-0.02, .5, name, transform=a.transAxes, ha="right", va="center", fontsize=9, color=INK)
        a.text(1.02, .5, verdict, transform=a.transAxes, ha="left", va="center", fontsize=10, color=INK, weight="bold")
        print(f"{name.replace(chr(10), ' '):70s} found {v:+.3f}  {verdict}")
    print("Not used: a floor under sleep (too weak a test). No data: clear minds and damage.")
    print("Score for the theory: 0 wins, 3 losses, 1 tie")
    fig.suptitle("What was found (blue) beside what each side expected")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
