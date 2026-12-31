"""Level 1 - The same person all along.
Status: [Proposed here]. A made-up self, set to fade at a rate that suits published personality scores.

Most people feel that they are the same person at 80 as at 8. Does that need a part that never
changes? Here a self is 2,000 traits that each drift a little every day, so likeness falls as

    likeness after t years = c + (1 - c) exp( -t / 40 ) ,

with c the share that never changes. We compare c = 0 with c = 0.1 and ask what a person could tell.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, toy_title  # noqa: E402

from _weird import BLUE, INK, ORANGE, faint_grid, finish  # noqa: E402

FADE = 40.0        # years
TRAITS = 2000


def life(core, gen, years=72):
    """Yearly pictures of a self from age 8 to 80. The first share `core` of the traits never moves."""
    x = gen.normal(size=TRAITS)
    fixed = int(core * TRAITS)
    keep = np.exp(-1 / FADE)
    out = [x.copy()]
    for _ in range(years):
        new = keep * x + np.sqrt(1 - keep ** 2) * gen.normal(size=TRAITS)
        new[:fixed] = x[:fixed]
        x = new
        out.append(x.copy())
    return np.array(out)


def like(a, b):
    return float(np.corrcoef(a, b)[0, 1])


def main(quick=False):
    print(toy_title(__file__) + "\n")
    gen, people = rng(1150), 5 if quick else 60
    day = np.exp(-1 / FADE / 365.25)
    curves = {}
    for core in (0.0, 0.1):
        c = np.mean([[like(p[0], p[t]) for t in range(73)] for p in (life(core, gen) for _ in range(people))], axis=0)
        curves[core] = c
        near = core + (1 - core) * day
        print(f"   never-changing share {100 * core:3.0f} %:   today like yesterday {100 * near:.3f} %   80 like 8: {100 * c[72]:.0f} %   77 like 14: {100 * c[63]:.0f} %")
    print("\n   From one morning to the next the two lives can't be told apart. A chain of mornings is enough to feel the same.")
    print("   An unchanging part would show another way: likeness would level off and never reach nothing.")
    gap = 0.1 * (1 - np.exp(-63 / FADE))
    need = ((1.645 + 0.842) / gap) ** 2
    print(f"   To see a 10 % core in people followed for 63 years would take about {need:,.0f} of them. The study that did it kept 174.")
    print(f"\nIn one line: a self with nothing fixed matches yesterday to {100 * day:.3f} % and the child to {100 * curves[0.0][72]:.0f} %, and still feels the same.")
    fig, ax = plt.subplots(figsize=(10.5, 5.2))
    ages = np.arange(8, 81)
    ax.plot(ages, 100 * curves[0.1], color=ORANGE)
    ax.plot(ages, 100 * curves[0.0], color=BLUE)
    ax.plot(ages, np.full(73, 100 * day), color="#8a8a8a", lw=2)
    ax.text(44, 93, "today compared with yesterday", ha="center", color=INK)
    ax.text(80, 100 * curves[0.1][-1] + 15, "with a part that never changes", ha="right", color=INK)
    ax.text(68, 100 * curves[0.0][-1] - 6, "with nothing that never changes", ha="right", color=INK)
    ax.set_ylim(0, 105)
    ax.set_xlabel("age")
    ax.set_ylabel("likeness, %")
    faint_grid(ax)
    finish(fig, __file__, "Nothing has to stay the same for every morning to feel like the same you.", 60)


if __name__ == "__main__":
    main(quick=quick_flag())
