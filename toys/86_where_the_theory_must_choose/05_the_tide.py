"""Level 5 - One push felt by everyone at once: do strangers do better or worse together?

Status: [Proposed here] The puzzle scores are real and public. The planted tides are made up, to show what would have been seen.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, VIOLET, faint_grid, finish  # noqa: E402

DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "data", "section86_versions")


def smallest_push(answers, seconds, span):
    """Smallest common push on a yes/no choice that stands 3 errors clear, for answers spread evenly over the time."""
    bins = seconds / span
    n = answers / bins
    alike = 3 * np.sqrt(2 / bins) / n
    return np.sqrt(alike * .25)


def main(quick=False):
    t = dict(line.rstrip().split("\t") for line in open(os.path.join(DATA, "wordle_tide.tsv")).readlines()[1:])
    t = {k: float(v) for k, v in t.items()}
    print(f"{t['posts']:.0f} first posts; strangers under a minute apart against 10 to 20 minutes apart: {t['difference']:+.5f} (chance does as well {100*t['p']:.0f} % of the time)")
    print(f"odd puzzles {t['odd']:+.5f}, even {t['even']:+.5f}; 95 % ceiling {t['upper95']:.5f}, mark for a loss 0.001")
    print("test T2:", "LOSS" if t["upper95"] < .001 else "TIE")
    sizes = [.02, .03, .05, .1]
    seen = {s: [t[f"planted_{s}s_{x:g}"] for x in sizes] for s in (60, 300)}
    k = np.polyfit(np.array(sizes)**2, seen[60], 1)[0]
    print(f"so a common wave changing each minute is under {np.sqrt(t['upper95']/k):.3f} of a guess")
    for name, args in {"one second waves": (97_347_490, 12 * 3600, 1), "one minute waves": (97_347_490, 12 * 3600, 60)}.items():
        print(f"the day about 100,000 people typed 97,347,490 ones and noughts, {name}: at best a push on 1 choice in {1/smallest_push(*args):.0f}")
    lags = [(0, 5), (5, 15), (15, 60), (60, 120), (120, 300), (300, 600), (600, 1200)]
    fig, (a, b) = plt.subplots(1, 2, figsize=(11.8, 5.4))
    y = [1000 * (t[f"lag_{p}_{q}"] - t["lag_600_1200"]) for p, q in lags]
    a.axhline(0, color=SOFT, lw=1)
    a.fill_between([-.5, 6.5], -2 * 1000 * t["shuffled_sd"], 2 * 1000 * t["shuffled_sd"], color=BLUE, alpha=.12)
    a.plot(range(7), y, "o", color=BLUE, ms=10)
    a.plot([0, 1, 2], [1000 * seen[60][2]] * 3, color=ORANGE, lw=4)
    a.text(3, 1000 * seen[60][2], "a wave of 0.05\nof a guess", color=ORANGE, va="center")
    a.set_xticks(range(7), ["5 s", "15 s", "1 min", "2 min", "5 min", "10 min", "20 min"][:7], fontsize=11)
    a.set_xlabel("time between two strangers' posts, up to")
    a.set_ylabel("likeness of their scores, thousandths")
    a.set_ylim(-1, 2)
    a.set_title("Real scores (blue): no tide")
    faint_grid(a)
    b.plot(sizes, [1000 * v for v in seen[60]], "-o", color=ORANGE)
    b.plot(sizes, [1000 * v for v in seen[300]], "-o", color=VIOLET)
    b.axhline(1000 * t["upper95"], color=BLUE, lw=2)
    b.text(.099, 1000 * t["upper95"] + .15, "ceiling from the real scores", color=BLUE, ha="right")
    b.text(.062, 2.9, "waves of\n5 minutes", color=VIOLET, ha="right")
    b.text(.083, 2.0, "waves of\n1 minute", color=ORANGE, ha="left")
    b.set_xlabel("size of a planted wave, guesses")
    b.set_ylabel("likeness it makes, thousandths")
    b.set_title("What planted tides would look like")
    faint_grid(b)
    finish(fig, __file__, "232,000 puzzle scores: strangers playing in the same minute don't rise and fall together.", 62)
    if quick:
        print("  (quick mode changes nothing here: the test itself is in data/section86_versions/wordle_tests.py)")


if __name__ == "__main__":
    main(quick=quick_flag())
