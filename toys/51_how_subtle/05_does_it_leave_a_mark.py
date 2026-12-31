"""Level 5 - can something steer matter and leave no mark in the accounts?
Status: [Proposed here] for the comparison; the conservation arithmetic is [Established].

Four ways to steer a two-way event, each checked in three books:
  energy     does the average energy change?
  odds       do the overall chances change from p?
  match      do outcomes match what was wanted more often than chance?
  1 shift the odds between outcomes that differ by an energy E:  gain = d E
  2 shift the odds between outcomes of equal energy:             gain = 0
  3 leave the odds alone, pick WHICH trials come out which way
  4 wish and event agree because the event made the wish (ordinary cause)
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, savefig, toy_title  # noqa: E402

BLUE, ORANGE, INK, MUTED, GRID = "#257de0", "#f47230", "#191919", "#666666", "#dddddd"
AGREE = 0.55


def run(kind, n, gen):
    """Return energy change per event (units of E), overall odds, and match with the wish."""
    wish = gen.random(n) < 0.5
    gap = 1.0 if kind == 1 else 0.0
    if kind in (1, 2):
        wish[:] = True                                  # always wants the same side
        event = gen.random(n) < AGREE
    elif kind == 3:
        event = np.where(gen.random(n) < AGREE, wish, ~wish)
    else:
        event = gen.random(n) < 0.5
        wish = np.where(gen.random(n) < AGREE, event, ~event)
    return gap * (event.mean() - 0.5), event.mean(), np.mean(event == wish)


def main(quick=False):
    print(toy_title(__file__), "\n")
    gen = rng(364)
    n = 100_000 if quick else 1_000_000
    names = ("Shift odds, energies differ", "Shift odds, energies equal", "Pick which, odds kept", "Event makes the wish")
    noise = 0.5 / np.sqrt(n)
    marks = []
    print(f"  {n:,} events, one spread of chance = {noise:.4f}")
    print("  way                           energy    odds    match")
    for k, name in enumerate(names, 1):
        e, o, m = run(k, n, gen)
        marks.append([abs(e) > 5 * noise, abs(o - 0.5) > 5 * noise, abs(m - 0.5) > 5 * noise])
        print(f"  {name:28s} {e:+7.4f} {o:7.4f} {m:8.4f}")
    marks = np.array(marks)
    print("\n  Way 3 passes the energy book and the odds book. Only the match with a wish written down")
    print("  beforehand shows it, and way 4 gives the same match, so the wish has to come first.\n")
    if quick:
        return
    fig, ax = plt.subplots(figsize=(8.6, 3.9))
    books = ("Energy", "Overall odds", "Match with the wish")
    for i in range(4):
        for j in range(3):
            hit = marks[i, j]
            ax.add_patch(plt.Rectangle((j + 0.02, 3 - i + 0.05), 0.96, 0.9, color=BLUE if hit else "#eeeeee", lw=0))
            ax.text(j + 0.5, 3.5 - i, "shows" if hit else "no mark", ha="center", va="center", fontsize=11,
                    color="white" if hit else MUTED)
        ax.text(-0.05, 3.5 - i, names[i], ha="right", va="center", fontsize=10.5, color=INK)
    for j, b in enumerate(books):
        ax.text(j + 0.5, 4.12, b, ha="center", fontsize=10.5, color=INK)
    ax.set_xlim(-1.5, 3)
    ax.set_ylim(0, 4.5)
    ax.axis("off")
    fig.suptitle("[Proposed here] Where each way of steering would show", fontsize=12)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
