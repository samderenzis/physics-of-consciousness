"""Level 3 - If the sliver runs through everything and pushes, what else would it push?

Status: [Proposed here] The limits are published. Counting superconducting pairs as 'joined parts' is this study's reading of joined.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag  # noqa: E402
from _weird import BLUE, ORANGE, RED, SOFT, VIOLET, YELLOW, faint_grid, finish  # noqa: E402


NEED = 1.0e-3                                  # smallest change of odds that sways one close call in 100 (section 51)
THINGS = [("one electron", 1, 1e-12), ("junction in a voltage standard", 1e9, 2e-16), ("magnet of a scanner", 1e26, 1e-8)]
BRAINS = [("1,000 deciding cells", 1e3), ("all cells of the cortex", 1.6e10), ("every molecule in a brain", 5e25)]


def main(quick=False):
    powers = np.linspace(0, 14, 200 if quick else 2801)
    alive = {}
    for name, n in BRAINS:
        left = []
        for a in powers:
            logpush = [np.log10(NEED) + a * (np.log10(m) - np.log10(n)) for _, m, _ in THINGS]
            if all(p < np.log10(lim) for p, (_, _, lim) in zip(logpush, THINGS)):
                left.append(a)
        alive[name] = left
        two = [a for a in powers if np.log10(NEED) + a * (9 - np.log10(n)) < np.log10(2e-16)]
        print(f"{name:26s} growth powers that survive all three limits: {len(left)}; without the magnet: "
              + (f"from {min(two):.1f}" if two else "none"))
    print("test T6: growth laws left if a superconductor counts as joined:", sum(len(v) for v in alive.values()))
    like = {"two strangers, parts 90 % alike": .9, "the same person a year on, 99 %": .99, "you a second ago, 99.99 %": .9999}
    parts = 100
    print("spots, if sharing goes as likeness multiplied over 100 parts:")
    for k, v in like.items():
        print(f"  {k:34s} {v**parts:.2g}")
    fig, (a, b) = plt.subplots(1, 2, figsize=(11.8, 5.4), width_ratios=[1.2, 1])
    x = np.linspace(0, 27, 50)
    for c, (name, n) in zip((ORANGE, YELLOW, RED), BRAINS):
        a.plot(x, np.log10(NEED) + .8 * (x - np.log10(n)), color=c, lw=2.5)
        a.plot(np.log10(n), np.log10(NEED), "o", color=c, ms=9)
    a.text(27, -21.5, "each line: enough to sway\na brain, counted three ways", color=SOFT, fontsize=12, ha="right")
    for name, m, lim in THINGS:
        a.plot(np.log10(m), np.log10(lim), "v", color=BLUE, ms=13)
        a.text(np.log10(m) + (.8 if m < 1e20 else .4), np.log10(lim) - (1.4 if m < 1e20 else 3.0), name, color=BLUE, ha="left" if m < 1e20 else "right", fontsize=12)
    a.set_ylim(-24, 5)
    a.set_xlabel("parts joined in step, powers of ten")
    a.set_ylabel("push, powers of ten")
    a.set_title("Blue marks are ceilings.\nEvery line breaks at least one")
    faint_grid(a)
    s = np.linspace(.9, 1, 200)
    b.plot(100 * s, s**parts, color=VIOLET, lw=3)
    b.set_xlabel("how alike each of 100 parts is, %")
    b.set_ylabel("share in common")
    b.set_title("If it sits in spots:\nonly near twins of a mind overlap")
    faint_grid(b)
    finish(fig, __file__, "A thread that pushes on brains would push on magnets and voltage standards too. They don't budge.", 64)


if __name__ == "__main__":
    main(quick=quick_flag())
