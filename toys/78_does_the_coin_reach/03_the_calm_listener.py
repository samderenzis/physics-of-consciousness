"""Level 2 - Which inner change makes a loud noise land softly?
Status: [Proposed here] The listener is a simple learner. The findings it is compared with are measured, in very few people.

A listener expects how much noise is coming; the jump is the part it did not expect. Between noises the
expectation partly drains away. One knob at a time is turned, and two things are read off:
  first jump   how big the first jump is
  fading       how much the jump shrinks over 36 noises

Measured: one monk with 40 years of practice jumped less while meditating, and still jumped (Levenson, Ekman
& Ricard 2012). Twelve intensive meditators had the usual first jump, but it faded less (Antonova, Chadwick
& Kumari 2015).

Control: the same listener twice.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng  # noqa: E402
from _weird import AQUA, BLUE, GREEN, INK, ORANGE, SOFT, VIOLET, faint_grid, finish  # noqa: E402

ORDINARY = dict(volume=1.0, learning=0.3, carry=0.85, ready=0.0)
KNOBS = {
    "Volume turned down": (dict(volume=0.6), ORANGE),
    "Each moment met as new": (dict(carry=0.5), BLUE),
    "Slower to learn": (dict(learning=0.12), GREEN),
    "Already there": (dict(ready=0.4), VIOLET),
}


def jumps(volume, learning, carry, ready, noises=36, on_top=False):
    """The jump at each noise. `ready` is how much is expected before the first one, and never drains.

    Being ready and having learned can work side by side, so that the stronger one counts, or `on_top` of each other.
    """
    learned, out = 0.0, []
    for _ in range(noises):
        expected = ready + (1 - ready) * learned if on_top else max(ready, learned)
        surprise = 1.0 - expected
        out.append(volume * surprise)
        learned = carry * (learned + learning * (1 - learned))
    return np.array(out)


def two_marks(row):
    """First jump, and the share of it lost by the last six noises."""
    return row[0], 1 - row[-6:].mean() / row[0]


def noticed(first, second, people, spread, generator):
    """How often groups of `people` differ at the usual 5 % mark, when people vary by `spread`."""
    from scipy.stats import ttest_ind
    tries = 2000
    one = first + spread * generator.standard_normal((tries, people))
    two = second + spread * generator.standard_normal((tries, people))
    return (ttest_ind(one, two, axis=1).pvalue < 0.05).mean()


def main(quick=False):
    g = rng(9703)
    base = jumps(**ORDINARY)
    first0, fade0 = two_marks(base)
    print("  listener                   first jump   fades by")
    print(f"  {'Ordinary':26s} {first0:8.2f} {fade0:10.0%}")
    rows = {}
    for name, (change, colour) in KNOBS.items():
        row = jumps(**{**ORDINARY, **change})
        rows[name] = (row, *two_marks(row), colour)
        print(f"  {name:26s} {rows[name][1]:8.2f} {rows[name][2]:10.0%}")

    stacked = two_marks(jumps(**{**ORDINARY, "ready": 0.4}, on_top=True))
    print(f"  {'(Already there, stacked)':26s} {stacked[0]:8.2f} {stacked[1]:10.0%}")

    softer = [n for n, r in rows.items() if r[1] < 0.95 * first0]
    slower = [n for n, r in rows.items() if r[2] < fade0 - 0.05]
    print(f"\n  lands softer the first time (the monk): {', '.join(softer)}")
    print(f"  fades less (the twelve): {', '.join(slower)}")
    print(f"  usual first jump and fades less (the twelve, both findings): "
          f"{', '.join(n for n in slower if n not in softer)}")
    print(f"  both softer and fades less: {', '.join(n for n in softer if n in slower) or 'none'}")

    tries = "Each moment met as new"
    print("\n  Can 12 people a group show it? People vary by a quarter of the usual jump")
    print(f"  first jump, volume down against ordinary: {noticed(first0, rows['Volume turned down'][1], 12, 0.25, g):.0%}")
    print(f"  fading, each moment new against ordinary: {noticed(fade0, rows[tries][2], 12, 0.25, g):.0%}")
    print(f"  control, ordinary against ordinary: {noticed(first0, first0, 12, 0.25, g):.0%}")
    if not quick:
        shares = np.array([[two_marks(jumps(1.0, a, c, 0.0))[1] for c in (0.3, 0.6, 0.9)] for a in (0.1, 0.3, 0.6)])
        print(f"  over other settings the fading of an ordinary-volume listener runs from "
              f"{shares.min():.0%} to {shares.max():.0%}, and draining faster always means less of it")

    fig, (a, b) = plt.subplots(2, 1, figsize=(7, 10), height_ratios=[1.1, 1])
    faint_grid(a)
    ticks = np.arange(1, 37)
    a.plot(ticks, base, color=SOFT, lw=4, label="Ordinary")
    for name, (row, _, _, colour) in rows.items():
        a.plot(ticks, row, color=colour, lw=2.5, label=name)
    a.set_ylim(0, 1.45)
    a.set_yticks([0, 0.5, 1])
    a.legend(loc="upper right", ncols=2, fontsize=11.5)
    a.set_xlabel("Noise number")
    a.set_title("Size of the jump")
    faint_grid(b, "both")
    b.plot(first0, 100 * fade0, "o", ms=16, color=SOFT)
    b.text(first0 - 0.03, 100 * fade0 + 4, "Ordinary", ha="right", fontsize=13)
    for name, (_, x, y, colour) in rows.items():
        b.plot(x, 100 * y, "o", ms=16, color=colour)
        b.text(x + (0.03 if x < 0.9 else -0.03), 100 * y - (7 if x < 0.9 else 1.5), name,
               ha="left" if x < 0.9 else "right", fontsize=13, color=INK)
    b.set_xlim(0.45, 1.08)
    b.set_ylim(0, 85)
    b.set_xlabel("Size of the first jump")
    b.set_title("How much the jump fades (%)")
    b.axhline(0, color=AQUA, lw=0)
    finish(fig, __file__, "Calm is not one thing: a jump can be softer, or it can stay fresh")


if __name__ == "__main__":
    main(quick=quick_flag())
