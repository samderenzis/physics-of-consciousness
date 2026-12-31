"""Level 3 - does the universe charge for each choice?
Status: [Proposed here].

One idea made every bit chosen take time, by a constant of nature: tau = hbar/E (1 + b/b0). People new
to a task do take longer for each bit. The toy puts trained people beside them, from published
experiments, and works out how cheap a bit can get.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, toy_title  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, faint_grid, finish  # noqa: E402

# extra time in ms between two sets of choices, as given in the review by Proctor and Schneider (2018)
CASES = [("new to it, 2 against 8 choices\n(Hale 1968)", 500, 2, 8), ("fifth session\n(Hale 1968)", 300, 2, 8),
         ("4,000 practice tries\n(Wifall 2016)", 149, 2, 8), ("long practice, 31 against 1,023\n(Seibel 1963)", 25, 31, 1023),
         ("a buzz under the finger that answers\n(Leonard 1959)", 0, 2, 8)]


def main(quick=False):
    print(toy_title(__file__))
    cost = []
    for name, ms, few, many in CASES:
        bits = np.log2(many) - np.log2(few)
        cost.append(ms / bits)
        print(f"  {name.replace(chr(10), ' '):62s} {ms:3d} ms for {bits:.2f} more bits: {cost[-1]:5.1f} ms a bit")
    print(f"  From the first row to Seibel's the price falls {cost[0] / cost[3]:.0f}-fold, and in the last it is nothing.")
    print(f"  The idea used 150 ms a bit. At Seibel's price a 20-bit moment costs {20 * cost[3] / 1000:.2f} s and not {20 * 0.15:.0f}.")
    print("  A constant of nature can't get cheaper with practice. The idea is dead as worded.")
    if quick:
        return
    fig, ax = plt.subplots(figsize=(11.5, 5.8))
    y = np.arange(len(CASES))[::-1]
    ax.barh(y, cost, color=[SOFT, SOFT, SOFT, ORANGE, ORANGE], height=0.6)
    ax.axvline(150, color=BLUE, lw=2.5, ls="--")
    ax.text(154, 0.5, "what the idea said\nit costs everyone", color=BLUE, va="center")
    for k, c in zip(y, cost):
        ax.text(c + 3, k, f"{c:.0f}", va="center")
    ax.set_yticks(y, [c[0] for c in CASES])
    ax.set(xlabel="extra time for each bit chosen, thousandths of a second", xlim=(0, 275))
    faint_grid(ax, "x")
    finish(fig, __file__, "Practice makes choosing almost free, so nature isn't charging for it", 62)


if __name__ == "__main__":
    main(quick=quick_flag())
