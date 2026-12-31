"""Level 1 - One nudge, twelve kinds of thing.
Status: [Proposed here]. Each little model is textbook; lining them up as forms of the source is ours.

Twelve things get the same two nudges, a small one (0.02) and a large one (3). Every run has a twin
that is left alone, with the same luck. A nudge leaves a lasting change if, long afterwards, the
two differ by more than a half. We also ask whether the thing changes when nobody touches it.
Two rows need no sums: something outside time has no afterwards, and something undecided is, by
definition, settled by the first thing that asks. Two more, the kept amount and the thing with no
handle, can come out only one way, because what is asked about cancels in the sum.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, toy_title  # noqa: E402

from _weird import BLUE, INK, ORANGE, SOFT, blank, finish  # noqa: E402

DT, TIME = 0.02, 60.0
STEPS = int(TIME / DT)


def lowest(s, runs, gen):
    """A ball at the bottom of a dip of depth 1, with friction. s is the speed it is given."""
    x, v = np.zeros(runs), s * gen.choice([-1, 1], runs)
    for _ in range(STEPS):
        v = v + DT * (-x * np.exp(-x ** 2 / 2) - 0.1 * v)
        x = x + DT * v
    return np.abs(x) > 0.5


def kept(s, runs, gen):
    """Two tanks that share a fixed amount. The nudge moves water; the total is what is asked about."""
    a, b = np.full(runs, 5.0), np.full(runs, 5.0)
    move = s * gen.random(runs)
    a, b = a - move, b + move
    return np.abs(a + b - 10) > 0.5


def turns(phase):
    step = np.diff(np.concatenate([phase, phase[:1]]), axis=0)
    return np.round(((step + np.pi) % (2 * np.pi) - np.pi).sum(axis=0) / (2 * np.pi))


def knot(s, runs, gen):
    """A ring of 40 arrows that turns round once. The nudge shakes every arrow; the turn is counted."""
    phase = np.linspace(0, 2 * np.pi, 40, endpoint=False)[:, None] + s * gen.normal(size=(40, runs))
    for _ in range(600):
        phase = phase + 0.2 * (np.sin(np.roll(phase, 1, 0) - phase) + np.sin(np.roll(phase, -1, 0) - phase))
    return turns(phase) != 1


def no_handle(s, runs, gen):
    """Two bodies push each other apart. The middle of the pair can't be moved from inside."""
    kick = s * gen.normal(size=runs)
    middle = (kick * TIME + -kick * TIME) / 2
    return np.abs(middle) > 0.5


def restless(s, runs, gen):
    """A free wanderer: never still, and it never forgets a shove."""
    luck = np.sqrt(2 * 0.05 * TIME) * gen.normal(size=runs)
    return np.abs((s + luck) - luck) > 0.5


def on_edge(s, runs, gen):
    x = np.full(runs, s) * gen.choice([-1, 1], runs)
    for _ in range(STEPS):
        x = x + DT * (x - x ** 3)
    return np.abs(x) > 0.5


def moving(s, runs, gen):
    """A flame: burns steadily at 1, dies if it is pushed under 0.5."""
    r = np.maximum(1 - s * gen.random(runs), 0)
    for _ in range(STEPS):
        r = r + DT * (-r * (r - 0.5) * (r - 1) * 4)
    return np.abs(r - 1) > 0.5


def fading(s, runs, gen):
    gap = s * gen.random(runs) * np.exp(-0.05 * TIME)
    return gap > 0.5


def by_scale(s, runs, gen):
    """2,000 switches that keep flipping. The nudge sets many of them to one side; the average is asked about."""
    pushed = min(1.0, s)
    mean = pushed * np.exp(-2 * 0.2 * TIME) + gen.normal(size=runs) / np.sqrt(2000)
    twin = gen.normal(size=runs) / np.sqrt(2000)
    return np.abs(mean - twin) > 0.5


def repaired(s, runs, gen):
    """101 copies, checked against each other each round. The nudge spoils a share of them."""
    copies = gen.random((101, runs)) >= min(1.0, 0.2 * s)
    for _ in range(100):
        copies &= gen.random(copies.shape) >= 0.01
        copies = np.broadcast_to(copies.mean(axis=0) > 0.5, copies.shape).copy()
    return copies.mean(axis=0) < 0.5


ALONE = {"restless": 1.0, "slowly fading": 1.0}
THINGS = (
    ("at its lowest", "stable", lowest), ("a kept amount", "stable", kept), ("a knot", "stable", knot),
    ("no handle to push", "stable", no_handle),
    ("restless", "not stable", restless), ("on an edge", "not stable", on_edge),
    ("stable while moving", "not stable", moving), ("slowly fading", "not stable", fading),
    ("outside time", "beyond both", None), ("steady only on average", "beyond both", by_scale),
    ("undecided", "beyond both", None), ("keeps repairing itself", "beyond both", repaired),
)
FIXED = {"outside time": (0.0, 0.0), "undecided": (1.0, 1.0)}


def main(quick=False):
    print(toy_title(__file__) + "\n")
    runs, gen = 40 if quick else 400, rng(1110)
    print("   kind                     group          left alone    small nudge   large nudge    (share left changed)")
    rows = []
    for name, group, model in THINGS:
        small, large = FIXED[name] if model is None else (float(np.mean(model(0.02, runs, gen))), float(np.mean(model(3.0, runs, gen))))
        alone = ALONE.get(name, 0.0)
        rows.append((name, group, alone, small, large))
        note = "  by definition" if model is None else ""
        print(f"   {name:<24} {group:<13} {'changes' if alone else 'stays':>9}   {100 * small:>9.0f} %  {100 * large:>9.0f} %{note}")
    never = [r[0] for r in rows if r[2] == r[3] == r[4] == 0]
    tiny = [r[0] for r in rows if r[3] > 0.5]
    print(f"\n   nothing at all changes: {', '.join(never)}")
    print(f"   the smallest touch decides: {', '.join(tiny)}")
    print("   'A kept amount' keeps its total and not its place. 'Steady only on average' has parts that never rest.")
    print(f"\nIn one line: {len(never)} of 12 kinds can't be changed by either nudge, and {len(tiny)} are decided by the smallest.")
    fig, ax = plt.subplots(figsize=(11, 8.2))
    y = 0.0
    last = None
    for name, group, alone, small, large in rows:
        if group != last:
            y -= 0.75
            ax.text(-2.75, y + 0.95, group, color=SOFT, fontweight="bold", fontsize=13)
            last = group
        for c, v in enumerate((alone, small, large)):
            ax.add_patch(plt.Rectangle((c * 1.15, y), 1.1, 0.85, color=BLUE if v < 0.02 else ORANGE, alpha=1 if v < 0.02 or v > 0.6 else 0.6))
            ax.text(c * 1.15 + 0.55, y + 0.42, "same" if v < 0.02 else ("changed" if v > 0.98 else f"changed {100 * v:.0f} %"),
                    ha="center", va="center", color="white" if v < 0.02 else INK, fontsize=11)
        ax.text(-0.1, y + 0.42, name, ha="right", va="center", color=INK)
        y -= 0.92
    for c, word in enumerate(("left alone", "small nudge", "large nudge")):
        ax.text(c * 1.15 + 0.55, 0.55, word, ha="center", color=INK)
    ax.set_xlim(-2.8, 3.5)
    ax.set_ylim(y + 0.8, 0.9)
    blank(ax)
    finish(fig, __file__, "Twelve ways to be stable or not, given the same two nudges.", 60)


if __name__ == "__main__":
    main(quick=quick_flag())
