"""Level 3 - Past the red.
Status: [Proposed here]. The statistics are textbook; the test is ours.

In 1800 Herschel spread sunlight into colours and moved a thermometer past the red end. It rose
where there was nothing to see. Visible light turned out to be about one octave of light out of
more than eighty.

What would be the same sign for a source that is neither matter nor mind? It would have to touch
both. Predict a body as well as you can from physics, and predict what the person feels as well
as you can from the body. Something is left over each time. If a hidden third thing makes up a
share s of both leftovers, the leftovers match:

    correlation r = s ,   trials needed N = (1.645 + 0.842)^2 / arctanh(r)^2 + 3

for a 5 % test that finds it 80 % of the time.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, toy_title  # noqa: E402

from _weird import BLUE, INK, ORANGE, SOFT, blank, faint_grid, finish  # noqa: E402

LOW, HIGH = 3.0e3, 1.4e15 * 1.602e-19 / 6.626e-34     # Hz: long radio waves, and LHAASO's 1.4 PeV
RED, VIOLET = 2.998e8 / 750e-9, 2.998e8 / 380e-9


def trials_for(s):
    return (1.645 + 0.842) ** 2 / np.arctanh(s) ** 2 + 3


def found(s, n, tries, gen):
    """Make two leftovers that share a hidden part; how often does the test see it?"""
    hits = 0
    for _ in range(tries):
        hidden = gen.normal(size=n) * np.sqrt(s)
        body = hidden + gen.normal(size=n) * np.sqrt(1 - s)
        mind = hidden + gen.normal(size=n) * np.sqrt(1 - s)
        r = np.corrcoef(body, mind)[0, 1]
        hits += np.arctanh(r) * np.sqrt(n - 3) > 1.645
    return hits / tries


def main(quick=False):
    print(toy_title(__file__) + "\n")
    seen, known = np.log2(VIOLET / RED), np.log2(HIGH / LOW)
    print(f"   visible light: {seen:.2f} octaves out of {known:.0f} we have now measured, {100 * seen / known:.1f} %\n")
    gen, tries = rng(830), 300 if quick else 3000
    print("   hidden share of each leftover   trials needed   found in a trial run")
    shares = (0.3, 0.1, 0.03, 0.01)
    need = [trials_for(s) for s in shares]
    for s, n in zip(shares, need):
        ok = f"{100 * found(s, int(n), tries if n < 1e4 else tries // 10, gen):.0f} %"
        print(f"   {100 * s:>18.0f} %   {n:>19,.0f}   {ok:>14}")
    false = found(0.0, 600, tries, gen)
    print(f"\n   with nothing hidden, the test still says yes {100 * false:.0f} % of the time, as it should")
    print("   Anything ordinary that touches both sides, such as a warm room, does the same. It has to be ruled out first.")
    print(f"\nIn one line: a hidden thing behind 1 % of both leftovers would take about {need[-1]:,.0f} careful trials to see.")
    fig, ax = plt.subplots(2, 1, figsize=(10.5, 6.4), gridspec_kw={"height_ratios": [1, 2.4]})
    ax[0].barh(0, known, color="#d9d9d9", height=0.5)
    start = np.log2(RED / LOW)
    ax[0].barh(0, seen, left=start, color=ORANGE, height=0.5)
    ax[0].annotate("all we can see", (start + seen / 2, 0.25), (start + seen / 2, 0.62), ha="center", color=INK,
                   arrowprops={"arrowstyle": "-", "color": SOFT})
    ax[0].text(0, -0.55, "long radio waves", color=SOFT)
    ax[0].text(known, -0.55, "hardest gamma rays", ha="right", color=SOFT)
    ax[0].set_ylim(-0.7, 0.9)
    ax[0].set_title("All the light we have measured")
    blank(ax[0])
    ax[1].plot([100 * s for s in shares], need, "o-", color=BLUE)
    for s, n in zip(shares, need):
        ax[1].text(100 * s * 1.08, n * 1.25, f"{n:,.0f}", color=INK)
    ax[1].set_xscale("log")
    ax[1].set_yscale("log")
    ax[1].set_xlim(0.8, 45)
    ax[1].set_ylim(30, 3e5)
    ax[1].set_xticks([1, 3, 10, 30], ["1 %", "3 %", "10 %", "30 %"])
    ax[1].minorticks_off()
    ax[1].set_xlabel("hidden share in both leftovers")
    ax[1].set_ylabel("trials needed")
    ax[1].set_title("Finding a third thing by two leftovers that match")
    faint_grid(ax[1])
    finish(fig, __file__, "We see one octave of light in eighty. The rest was found by its effects.", 60)


if __name__ == "__main__":
    main(quick=quick_flag())
