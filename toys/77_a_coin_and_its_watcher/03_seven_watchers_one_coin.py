"""Level 1 - The same coin seen by seven kinds of watcher.
Status: [Proposed here] The watchers are invented, so what each one can do was put in by hand.

Each watcher has a feeling (how stirred it is) and a knowing (what it holds about the coin). The coin lands
at time 0. The toy measures, over many flips: how much the watcher knows before, just after and long after
the landing, in bits, and how much it moves. Then it asks two outsiders to tell the watchers apart: one who
only watches for movement, and one who may ask a question before the coin lands.

Control: a watcher who is asleep.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, blank, finish  # noqa: E402

TIME = np.arange(-20, 61)
NOISE = 0.15


def waiting(until):
    """Tension that climbs while the answer is open, then stops."""
    return np.where(TIME < until, 0.3 + 0.7 * (TIME + 20) / (until + 20), 0.0)


def jolt(at):
    """A kick at the news that dies away."""
    return np.where(TIME >= at, 1.6 * np.exp(-(TIME - at) / 6), 0.0)


def after(at, fade=np.inf):
    """How much of the answer is held from time `at`, fading with time `fade`."""
    held = np.exp(-(TIME - at) / fade) if np.isfinite(fade) else np.ones(len(TIME))
    return np.where(TIME >= at, held, 0.0)


WATCHERS = {
    "Ordinary": (waiting(0) + jolt(0), after(0)),
    "No memory": (waiting(0) + jolt(0), after(0, 5)),
    "Sees all of time": (0 * TIME, 1.0 + 0 * TIME),
    "Doesn't care": (0 * TIME, after(0)),
    "Only waits, never told": (waiting(0), 0 * TIME),
    "Told 15 steps late": (waiting(15) + jolt(15), after(15)),
    "Asleep": (0 * TIME, 0 * TIME),
}


def bits(knowing, outcome):
    """Bits known about the coin, from how often a best guess is right."""
    right = np.mean((knowing > 0) == (outcome > 0))
    right = np.clip(right, 0.5, 1 - 1e-12)
    return 1 + right * np.log2(right) + (1 - right) * np.log2(1 - right)


def run(name, flips, generator):
    """Feeling and knowing over time for many flips."""
    feel, hold = WATCHERS[name]
    outcome = generator.choice([-1, 1], flips)
    feeling = feel + NOISE * generator.standard_normal((flips, len(TIME)))
    knowing = outcome[:, None] * hold + NOISE * generator.standard_normal((flips, len(TIME)))
    return outcome, feeling, knowing


def swing(feeling):
    """How far the feeling travels, highest to lowest, smoothed over five steps."""
    total = np.cumsum(np.pad(feeling, ((0, 0), (1, 0))), axis=1)
    smooth = (total[:, 5:] - total[:, :-5]) / 5
    return smooth.max(axis=1) - smooth.min(axis=1)


def told_apart(first, second):
    """How often a cut placed at the best point sorts two sets correctly."""
    cuts = np.quantile(np.r_[first, second], np.linspace(0.01, 0.99, 99))
    return max(max((first > c).mean() + (second <= c).mean(), (first <= c).mean() + (second > c).mean()) / 2
               for c in cuts)


def main(quick=False):
    g = rng(9603)
    flips = 2000 if quick else 20_000
    moments = {"before": -5, "just after": 2, "long after": 55}
    print(f"{flips} flips each. Bits known about the coin\n")
    print("  watcher                  before  just after  long after   how far it moves")
    moved, asked = {}, {}
    for name in WATCHERS:
        outcome, feeling, knowing = run(name, flips, g)
        row = [bits(knowing[:, np.where(TIME == m)[0][0]], outcome) for m in moments.values()]
        change = swing(feeling)
        moved[name] = change
        asked[name] = np.abs(knowing[:, 15])
        print(f"  {name:24s} {row[0]:6.2f} {row[1]:10.2f} {row[2]:11.2f} {change.mean():15.2f}")
    outside = told_apart(moved["Sees all of time"], moved["Asleep"])
    question = told_apart(asked["Sees all of time"], asked["Asleep"])
    print("\nTelling the one who sees all of time from the one asleep (50 % is a guess)")
    print(f"  by watching for movement: {outside:.0%}")
    print(f"  by asking before the landing: {question:.0%}")
    ordinary, _, knows = run("Ordinary", flips, g)
    late, _, waits = run("Told 15 steps late", flips, g)
    print(f"\nFive steps after the landing the ordinary watcher holds {bits(knows[:, 25], ordinary):.2f} bits and "
          f"the late one {bits(waits[:, 25], late):.2f}: one coin, two states of knowledge, both correct")

    fig, axes = plt.subplots(len(WATCHERS), 1, figsize=(7, 11), sharex=True)
    for ax, (name, (feel, hold)) in zip(axes, WATCHERS.items()):
        blank(ax)
        ax.fill_between(TIME, 0, feel, color=ORANGE, alpha=0.85, lw=0)
        ax.fill_between(TIME, -0.25, -0.25 - 0.75 * hold, color=BLUE, alpha=0.85, lw=0)
        ax.axvline(0, color=SOFT, lw=1.2, ls="--")
        ax.set_ylim(-1.15, 1.7)
        ax.text(60, 0.75, name, ha="right", fontsize=15, fontweight="bold")
    axes[0].text(1, 1.75, "coin lands", color=SOFT, fontsize=12, va="bottom")
    axes[-1].set_xlabel("time     (orange: how stirred.  blue: how much it knows)", fontsize=13)
    finish(fig, __file__, "The one who sees all of time and the one asleep look the same: neither moves")


if __name__ == "__main__":
    main(quick=quick_flag())
