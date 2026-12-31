"""Level 1 - A fortune that stays true after you have heard it.
Status: [Proposed here] for the question; the 63 % is a textbook fact about random maps.

A fortune names every choice in a life of N yes-or-no choices. Hearing it changes you, so
each possible fortune f leads to a life F(f). A fortune is true if F(f) = f. The toy makes
thousands of people, tries every fortune on each, and counts those with a true one.

Three twists: people whose choices hang on only a few of the things they hear; one contrary
habit (always do the opposite of what was said about one choice); and a vague fortune, which
leaves some choices unsaid.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, faint_grid, finish  # noqa: E402


def all_fortunes(choices):
    """Every fortune as a row of 0s and 1s."""
    codes = np.arange(2 ** choices)
    return ((codes[:, None] >> np.arange(choices)) & 1).astype(np.int64)


def life_after(fortunes, heard, generator):
    """The life lived after each fortune, when each choice hangs on `heard` items of it."""
    choices = fortunes.shape[1]
    life = np.empty_like(fortunes)
    for c in range(choices):
        items = generator.choice(choices, heard, replace=False)
        key = fortunes[:, items] @ (1 << np.arange(heard))
        life[:, c] = generator.integers(0, 2, 2 ** heard)[key]
    return life


def true_count(fortunes, life):
    """How many fortunes come true."""
    return int(np.all(fortunes == life, axis=1).sum())


def told_and_retold(life, generator):
    """Tell a fortune, see the life, tell that instead, and so on. True if it settles."""
    choices = life.shape[1]
    after = life @ (1 << np.arange(choices))
    now = int(generator.integers(len(after)))
    for _ in range(len(after)):
        if after[now] == now:
            return True
        now = int(after[now])
    return False


def vague_chance(choices, unsaid, people, generator):
    """Share of people with a true fortune when some choices are left unsaid.

    Each way of leaving things out is a different thing to hear, so it has its own reaction.
    """
    from itertools import combinations
    ways = len(list(combinations(range(choices), unsaid)))
    said = choices - unsaid
    found = 0
    for _ in range(people):
        for _ in range(ways):
            heard = np.arange(2 ** said)
            if np.any(generator.integers(0, 2 ** said, 2 ** said) == heard):
                found += 1
                break
    return found / people


def vague_with_pattern(choices, heard, people, generator):
    """The same with one choice unsaid, for people whose choices hang on only `heard` items.

    A silence is a third thing to hear, beside yes and no, so a choice that does not hang on
    the silent item reacts exactly as it would to the full fortune.
    """
    full = all_fortunes(choices)
    place = 3 ** np.arange(heard)
    found = 0
    for _ in range(people):
        items = [generator.choice(choices, heard, replace=False) for _ in range(choices)]
        rules = generator.integers(0, 2, (choices, 3 ** heard))
        for silent in range(choices):
            told = full[full[:, silent] == 0].copy()
            told[:, silent] = 2
            fits = np.ones(len(told), bool)
            for c in range(choices):
                if c != silent:
                    fits &= rules[c][told[:, items[c]] @ place] == told[:, c]
            if fits.any():
                found += 1
                break
    return found / people


def main(quick=False):
    g = rng(9101)
    choices = 10
    people = 150 if quick else 1500
    fortunes = all_fortunes(choices)
    print(f"A life of {choices} yes-or-no choices, {2 ** choices} possible fortunes, {people} people\n")
    print("  choice hangs on   have a true fortune   true ones each   settles when told and retold")
    depth, share, settles = [], [], []
    for heard in (1, 2, 3, 5, 10):
        counts, ok = [], 0
        for _ in range(people):
            life = life_after(fortunes, heard, g)
            counts.append(true_count(fortunes, life))
            ok += told_and_retold(life, g)
        depth.append(heard)
        share.append(np.mean(np.array(counts) > 0))
        settles.append(ok / people)
        print(f"  {heard:9d} items   {share[-1]:14.1%}   {np.mean(counts):18.2f}   {settles[-1]:18.1%}")
    print(f"\n  theory for a reaction with no pattern: 1 - 1/e = {1 - np.exp(-1):.1%}")

    contrary = 0
    for _ in range(people):
        life = life_after(fortunes, 10, g)
        life[:, 0] = 1 - fortunes[:, 0]
        contrary += true_count(fortunes, life) > 0
    print(f"  with one contrary habit: {contrary / people:.1%}")

    vague = [vague_chance(8, k, people, g) for k in (0, 1, 2)]
    print("\nA life of 8 choices, some left unsaid")
    for k, v in enumerate(vague):
        print(f"  {k} unsaid: {v:.1%} have a true fortune")

    patterned = {k: vague_with_pattern(8, k, people // 3, g) for k in (1, 2, 3)}
    print("\n  the same with one unsaid, when each choice hangs on only a few items")
    for k, v in patterned.items():
        print(f"  {k} items: {v:.1%}")

    fig, (a, b) = plt.subplots(2, 1, figsize=(7, 8.4), height_ratios=[1, 1.15])
    names = ["Full fortune", "One choice\nleft unsaid", "Two left\nunsaid"]
    bars = a.bar(names, [100 * v for v in vague], color=[ORANGE, BLUE, BLUE], width=0.6)
    for bar, v in zip(bars, vague):
        a.text(bar.get_x() + bar.get_width() / 2, 100 * v + 2, f"{v:.0%}", ha="center", fontsize=15)
    a.set_ylim(0, 115)
    a.set_yticks([])
    a.spines["left"].set_visible(False)
    a.set_title("People who have a fortune that stays true once told")
    faint_grid(b)
    b.plot(depth, [100 * s for s in share], "o-", color=ORANGE, ms=8)
    b.set_xscale("log")
    b.set_xticks(depth, [str(d) for d in depth])
    b.minorticks_off()
    b.set_ylim(0, 75)
    b.axhline(100 * (1 - np.exp(-1)), color=SOFT, ls="--", lw=1.2)
    b.text(10, 67, "63 % if there is no pattern", color=SOFT, ha="right")
    b.set_xlabel("How many parts of the fortune each choice hangs on")
    b.set_title("Full fortune: % of people who have a true one")
    finish(fig, __file__, "A true fortune exists for 6 in 10 people. Leave one choice unsaid and nearly everyone has one")


if __name__ == "__main__":
    main(quick=quick_flag())
