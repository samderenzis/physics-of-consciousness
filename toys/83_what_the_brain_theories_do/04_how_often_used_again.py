"""Level 4 - the same cells, used again: a measure that a laptop wins.
Status: [Proposed here].

Any looped network can be unrolled into a one-way copy that gives the same answers. The loop's advantage
is that it uses the same cells again. The toy builds both, checks the answers, counts the cells, and then
puts the count to brains and machines.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, toy_title  # noqa: E402
from _weird import BLUE, GREEN, ORANGE, SOFT, faint_grid, finish  # noqa: E402

# laps in the time a person takes for one moment (0.3 s): seconds per lap are round figures from general knowledge
LAP = {"one-way copy": np.inf, "a person's cortex": 0.010, "a mouse's cortex": 0.004, "a chatbot writing": 0.020, "a laptop chip": 1 / 3e9}


def loop(w, x0, laps):
    x = x0
    for _ in range(laps):
        x = np.tanh(w @ x)
    return x


def unrolled(layers, x0):
    x = x0
    for w in layers:
        x = np.tanh(w @ x)
    return x


def main(quick=False):
    print(toy_title(__file__))
    r = rng(4)
    cells, laps = 6, 30
    w = r.normal(size=(cells, cells)) * 0.6
    tries = 200 if quick else 5000
    x0 = r.normal(size=(cells, tries))
    gap = np.abs(loop(w, x0, laps) - unrolled([w.copy() for _ in range(laps)], x0)).max()
    print(f"  {tries} starts: largest difference between loop and one-way copy {gap:.1e}")
    print(f"  cells: loop {cells}, copy {cells * laps}. Reuse {laps}, which is {np.log2(laps):.1f} doublings")
    fig, ax = plt.subplots(figsize=(11, 5.4))
    names, val = list(LAP), []
    for k in names:
        reuse = max(1.0, 0.3 / LAP[k])
        val.append(np.log2(reuse))
        print(f"  {k}: each cell used {reuse:.3g} times in 0.3 s, {np.log2(reuse):.1f} doublings")
    ratio = LAP["a person's cortex"] / LAP["a laptop chip"]
    print(f"  the laptop beats the person by a factor of {ratio:.1e}")
    y = np.arange(len(names))[::-1]
    ax.barh(y, val, color=[SOFT, GREEN, GREEN, BLUE, ORANGE], height=0.6)
    for yy, v in zip(y, val):
        ax.text(v + 0.3, yy, "never" if v == 0 else f"{2 ** v:,.0f} times", va="center")
    ax.set_yticks(y, names)
    ax.set(xlabel="how often each cell is used again in one human moment (each step is a doubling)", xlim=(0, 36))
    faint_grid(ax, "x")
    finish(fig, __file__, "Reuse tells a loop from its one-way copy. It also makes a laptop the most conscious thing in the room", 74)


if __name__ == "__main__":
    main(quick=quick_flag())
