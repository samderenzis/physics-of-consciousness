"""Level 3 - A mind whose every step is decided by weighted coin flips: does it stay someone?
Status: [Proposed here] The mind is a small network with memories stored in its links (Hopfield 1982), made restless.

Each of 200 cells switches on or off by a flip, weighted by what the other cells say. Cells that have been on
too long tire, so the mind wanders from memory to memory. Two copies start exactly alike and get different
flips. The life is what each is thinking at the same moment; the character is where it spends its time.

Controls: a sibling with the same memories held in a different order of strength, which is what somebody else
looks like here, and the same mind with its links scrambled, so that it has no memories to be.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng  # noqa: E402
from _weird import AQUA, BLUE, ORANGE, SOFT, blank, faint_grid, finish  # noqa: E402

CELLS, MEMORIES = 200, 6


def make_mind(patterns, generator, sibling=False, scramble=False):
    """Links that hold the patterns, some more strongly than others. A sibling holds them the other way round."""
    weight = np.linspace(1.06, 0.94, MEMORIES)
    if sibling:
        weight = weight[::-1]
    links = (patterns * weight[:, None]).T @ patterns / CELLS
    np.fill_diagonal(links, 0)
    if scramble:
        upper = np.triu_indices(CELLS, 1)
        values = generator.permutation(links[upper])
        links = np.zeros_like(links)
        links[upper] = values
        links += links.T
    return links


def run(patterns, links, luck, steps, copies, generator, start):
    """Thoughts over time: how close each copy is to each memory at each step."""
    state = np.tile(start, (copies, 1))
    tired = np.zeros_like(state)
    near = np.empty((steps, copies, MEMORIES))
    for t in range(steps):
        push = state @ links - tired
        state = np.where(generator.random(state.shape) < 1 / (1 + np.exp(-2 * push / luck)), 1.0, -1.0)
        tired += 0.03 * (1.1 * state - tired)
        near[t] = state @ patterns.T / CELLS
    return near


def character(near):
    """Where a mind spends its time: the share of steps nearest each memory, times how firmly it holds it."""
    firm = np.abs(near[len(near) // 5:])
    best = firm.argmax(axis=-1)
    return np.array([[np.where(best[:, c] == m, firm[:, c, m], 0).mean() for m in range(MEMORIES)]
                     for c in range(near.shape[1])])


def alike(one, two):
    """The part of where they spend their time that two minds share, averaged over pairs: 1 is the same person."""
    pairs = [(a, b) for i, a in enumerate(one) for j, b in enumerate(two) if i != j]
    return np.mean([1 - np.abs(a - b).sum() / (a.sum() + b.sum()) for a, b in pairs])


def main(quick=False):
    g = rng(9705)
    steps, copies = (600, 6) if quick else (3000, 10)
    patterns = g.choice([-1.0, 1.0], (MEMORIES, CELLS))
    links = make_mind(patterns, g)
    other = make_mind(patterns, g, sibling=True)
    noise_links = make_mind(patterns, g, scramble=True)
    print(f"{CELLS} cells, {MEMORIES} memories, {copies} copies from the same start, {steps} steps\n")
    print("  strength of   same thought   if they never    how firmly it     character shared")
    print("  the flips     at one time    met, by chance   holds a memory    copies   sibling")
    lucks = [0.15, 0.3, 0.45, 0.6, 0.75, 0.9, 1.05, 1.2]
    together, firm, same, kin = [], [], [], []
    for luck in lucks:
        near = run(patterns, links, luck, steps, copies, g, patterns[0])
        half = near[steps // 2:]
        best = np.abs(half).argmax(axis=-1)
        together.append(np.mean([(best[:, i] == best[:, j]).mean() for i in range(copies) for j in range(i)]))
        chance = np.sum((np.bincount(best.ravel(), minlength=MEMORIES) / best.size) ** 2)
        mine = character(near)
        theirs = character(run(patterns, other, luck, steps, copies, g, patterns[0]))
        firm.append(mine.sum(axis=1).mean())
        same.append(alike(mine, mine))
        kin.append(alike(mine, theirs))
        print(f"  {luck:7.2f} {together[-1]:14.0%} {chance:14.0%} {firm[-1]:17.2f} {same[-1]:15.0%} {kin[-1]:9.0%}")
    plain = character(run(patterns, noise_links, 0.45, steps, copies, g, patterns[0]))
    print(f"  scrambled links, 0.45: holds a memory {plain.sum(axis=1).mean():.2f}")

    many = run(patterns, links, 0.45, 400, 60, g, patterns[0])
    best = np.abs(many).argmax(axis=-1)
    agree = np.array([np.mean(best[t][:, None] == best[t][None, :]) for t in range(400)])
    level = agree[250:].mean()
    parted = np.argmax(agree < (1 + level) / 2)
    print(f"\n  copies half parted after {parted} steps, and then agree {level:.0%} of the time "
          f"(1 in {MEMORIES} would be {1 / MEMORIES:.0%})")

    fig = plt.figure(figsize=(7, 10.8))
    spec = fig.add_gridspec(3, 1, height_ratios=[0.45, 0.45, 1.3], hspace=0.55, top=0.86, bottom=0.07)
    shades = plt.matplotlib.colors.ListedColormap(["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#6a4ce2"])
    for k in range(2):
        ax = fig.add_subplot(spec[k])
        blank(ax)
        ax.imshow(best[:400, k][None, :], aspect="auto", cmap=shades, vmin=-0.5, vmax=5.5, interpolation="nearest")
        ax.set_title(f"Copy {k + 1}: which memory it is in" + (" (time runs right)" if k == 0 else ""))
    low = fig.add_subplot(spec[2])
    faint_grid(low)
    low.plot(lucks, 100 * np.array(together), "o-", color=ORANGE, ms=8, label="same thought at the same time")
    low.plot(lucks, 100 * np.array(same), "o-", color=BLUE, ms=8, label="character, copy and copy")
    low.plot(lucks, 100 * np.array(kin), "o-", color=AQUA, ms=8, label="character, copy and sibling")
    low.plot(lucks, 100 * np.array(firm), "o--", color=SOFT, ms=6, label="how firmly it is anyone at all")
    low.set_ylim(0, 150)
    low.set_yticks([0, 50, 100])
    low.legend(loc="upper left", fontsize=11.5, ncols=2)
    low.set_xlabel("Strength of the flips")
    low.set_title("Two copies compared, %")
    finish(fig, __file__, "The flips write the life. The links write the character")


if __name__ == "__main__":
    main(quick=quick_flag())
