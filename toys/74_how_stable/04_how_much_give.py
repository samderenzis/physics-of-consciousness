"""Level 1 - How much give?
Status: [Proposed here]. The two ends come from section 51, which rests on animal recordings.

A base that never changes is the same whether you are awake or asleep, so nothing that happens can
be news of it. For a base that does change, call its push on deciding brain cells p, where p = 1
is the smallest that sways one near tie in 100. Its share of the cells' shared wobble is q, and

    q = 0.000987 p^2 ,    near ties that go its way = 1/2 + arcsin(sqrt q) / pi .

Unexplained wobble allows q up to 0.69. We also ask how many looks at the wobble it would take to
tell "the push has stopped" from "the push is there and nobody reports it", if the ordinary wobble
were known exactly:

    looks = 2 (1.645 + 0.842)^2 / ln(1 - q)^2 .
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, toy_title  # noqa: E402

from _weird import BLUE, INK, ORANGE, faint_grid, finish  # noqa: E402

SMALLEST, ROOM = 0.000987, 0.69


def news(strength, change, samples, gen):
    """Bits that pass from the base to what the brain does: correlation turned into bits."""
    base = strength * (1 + change * gen.choice([-1.0, 1.0], samples))
    out = base + gen.normal(size=samples)
    if base.std() < 1e-12:
        return 0.0
    r = np.corrcoef(base, out)[0, 1]
    return float(-0.5 * np.log2(1 - r ** 2))


def main(quick=False):
    print(toy_title(__file__) + "\n")
    gen, samples = rng(1140), 2000 if quick else 200000
    print("   bits of news passed on, by how strong the base is and how much it changes")
    print("   strength     never changes     changes by 1 %     changes by 100 %")
    for strength in (1, 100, 10000):
        print(f"   {strength:>7,}      " + "           ".join(f"{news(strength, c, samples, gen):8.3f}" for c in (0.0, 0.01, 1.0)))
    top = np.sqrt(ROOM / SMALLEST)
    print(f"\n   room for a push that does something and hasn't been noticed: from 1 to {top:.0f} times the smallest that counts\n")
    print("   push     near ties it wins     looks needed to tell 'stopped' from 'hidden'")
    pushes = (0.0, 1.0, 3.0, 10.0, top)
    looks = []
    for p in pushes:
        q = SMALLEST * p ** 2
        wins = 0.5 + np.arcsin(np.sqrt(q)) / np.pi
        need = np.inf if p == 0 else 2 * (1.645 + 0.842) ** 2 / np.log(1 - q) ** 2
        looks.append(need)
        print(f"   {p:4.0f}      {100 * wins:8.1f} in 100         {'no number is enough' if p == 0 else f'{need:,.0f}'}")
    print("\n   These looks need the ordinary wobble to be known exactly, and it isn't. That is why the room exists.")
    print("   A lower end can be set only for a base that pushes. For one that only shapes, like a rail, there is no number.")
    print(f"\nIn one line: a base with no give passes on 0 bits however strong it is; one with some give has room from 1 to {top:.0f}.")
    fig, ax = plt.subplots(figsize=(10.5, 5))
    p = np.logspace(-1.3, 2, 300)
    q = np.clip(SMALLEST * p ** 2, 0, 1)
    ax.axvspan(1, top, color="#d9ecff")
    ax.plot(p, 100 * (0.5 + np.arcsin(np.sqrt(q)) / np.pi), color=BLUE, lw=2.5)
    ax.set_xscale("log")
    ax.set_xticks([0.1, 1, 10, 100], ["a tenth", "smallest that\ncounts", "10 times", "100 times"])
    ax.minorticks_off()
    ax.set_ylim(45, 105)
    ax.set_ylabel("near ties that go its way, in 100")
    ax.set_xlabel("how hard the base pushes on deciding cells")
    ax.text(np.sqrt(top), 98, "room that is left", ha="center", color=INK)
    ax.text(0.055, 60, "too weak\nto matter", color=INK)
    ax.text(top * 1.1, 60, "would have\nbeen noticed", color=INK)
    ax.axhline(50, color=ORANGE, lw=1.5)
    ax.text(0.055, 46.3, "chance", color=INK)
    faint_grid(ax)
    finish(fig, __file__, "If it pushes at all, there is a narrow band where it could matter and still be unseen.", 60)


if __name__ == "__main__":
    main(quick=quick_flag())
