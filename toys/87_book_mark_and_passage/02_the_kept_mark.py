"""Level 2 - If what one person learns leaves a mark that others can draw on, puzzles get easier as more people solve them.

Status: [Proposed here] The scores are real and public. The idea is close to Sheldrake's morphic resonance (1981).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng  # noqa: E402
from _weird import BLUE, ORANGE, RED, SOFT, YELLOW, faint_grid, finish  # noqa: E402

DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "data", "section86_versions")


SD = 1.2                                                 # spread of one person's score, in guesses


def main(quick=False):
    rows = np.array([[float(x) for x in line.split("\t")] for line in open(os.path.join(DATA, "wordle_later.tsv")).readlines()[1:]])
    change, err = rows[:, 5], rows[:, 6]
    m, se = change.mean(), change.std(ddof=1) / len(change)**.5
    best = -(m - 1.645 * se)
    print(f"{len(rows)} puzzles: later solvers need {m:+.3f} guesses, give or take {1.96*se:.3f}; better in {np.sum(change < 0)}")
    lo, hi = np.log(1.3), np.log(3)                      # solvers grew somewhere between 1.3 and 3 times from the early to the late posts
    print(f"at most {best:.3f} guesses better in all, so at most {best/hi:.2f} to {best/lo:.2f} for each e-fold of solvers")
    print("test T3:", "LOSS" if best / lo < .01 else "NOT SUNK (and hints alone could do this)")
    folds = np.log(1e6)
    need = {}
    for k in (.03, .01, .003):
        gain = k * folds
        need[k] = 2 * (2.487 * SD / gain)**2
        print(f"two locked puzzles, a million solve one: a mark of {k} a fold makes it {gain:.2f} guesses easier, {need[k]:,.0f} fresh people for each puzzle")
    r = rng(8202)
    reps = 300 if quick else 3000
    n = int(np.ceil(need[.03]))
    a = r.normal(4.1, SD, (reps, n)).mean(1)
    b = r.normal(4.1 - .03 * folds, SD, (reps, n)).mean(1)
    print(f"check by dice: {n} people each, found {100*np.mean(a - b > 1.645*SD*(2/n)**.5):.0f} % of the time")
    fig, (x, y) = plt.subplots(1, 2, figsize=(11.8, 5.4))
    o = np.argsort(change, kind="stable")
    x.errorbar(change[o], range(len(o)), xerr=1.96 * err[o], fmt="o", color=BLUE, ecolor="#b9d3f3", ms=7)
    x.axvline(0, color=SOFT, lw=1)
    x.axvspan(m - 1.96 * se, m + 1.96 * se, color=ORANGE, alpha=.25)
    x.set_yticks([])
    x.set_xlabel("change from early to late solvers, guesses")
    x.set_title("19 puzzles: later people do a hair better")
    s = np.logspace(1, 7, 100)
    for c, k in ((RED, .03), (ORANGE, .01), (YELLOW, .003)):
        y.semilogx(s, 4.1 - k * np.log(s), color=c, lw=3)
        y.text(1.3e7, 4.1 - k * np.log(1e7), f"{2*need[k]:,.0f}\npeople" if need[k] < 1e4 else f"{2*need[k]/1000:,.0f},000\npeople", color=c, va="center", fontsize=12)
    y.set_xlim(10, 3e8)
    y.set_ylim(3.5, 4.15)
    y.set_xticks([1e1, 1e3, 1e5, 1e7], ["10", "1,000", "100,000", "10 million"])
    y.set_xlabel("people who have already solved it")
    y.set_ylabel("guesses a fresh person needs")
    y.set_title("Two locked puzzles would show it:\nfresh people needed, by size of mark")
    faint_grid(y)
    finish(fig, __file__, "A kept mark isn't ruled out, and it is the cheapest of the bold versions to test properly.", 64)


if __name__ == "__main__":
    main(quick=quick_flag())
