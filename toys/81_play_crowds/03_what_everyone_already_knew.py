"""Level 3 - Say out loud what everyone already knows, and the whole island wakes.
Status: [Established] the public case is a known puzzle; the doze and the whisper are worked out here.

Five people each carry a mark on the forehead that they cannot see, and never speak of it. Whoever
becomes certain of having a mark leaves that night. Everyone sees four marks, so everyone knows
there is at least one. Then somebody says so: "at least one of you has a mark".

The toy keeps every possible state of the island in a list and strikes out the ones that what people
do rules out. It says the sentence three ways: out loud; out loud, when one listener might have
dozed off and not know anything was said; and whispered to each person alone.

Those people act only on certainty. A last block lets them act when they are 95 % sure, and asks how
sleepy the island may be before the wave stops coming.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from itertools import product  # noqa: E402

from _common import np, plt, quick_flag  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, blank, finish  # noqa: E402


def possible(people, way):
    """Every (marks, who heard) that could be so."""
    everyone = tuple([1] * people)
    nobody = tuple([0] * people)
    if way == "nothing said":
        heard = [nobody]
    elif way == "out loud":
        heard = [everyone]
    elif way == "one may have dozed":
        heard = [everyone, nobody] + [tuple(int(i != j) for i in range(people)) for j in range(people)]
    else:
        heard = list(product((0, 1), repeat=people))
    return [(m, h) for m in product((0, 1), repeat=people) for h in heard if any(m) or not any(h)]


def nights(people, way):
    """The night each person leaves (0 = never), when all have marks and all heard."""
    worlds = possible(people, way)
    truth = (tuple([1] * people), tuple([0 if way == "nothing said" else 1] * people))
    left = [0] * people
    for night in range(1, 3 * people + 1):
        sure = [{} for _ in range(people)]
        for marks, heard in worlds:
            for i in range(people):
                view = (marks[:i] + marks[i + 1:], heard[i])
                sure[i][view] = sure[i].get(view, True) and marks[i] == 1

        def goes(world, table=sure):
            marks, heard = world
            return tuple(table[i][(marks[:i] + marks[i + 1:], heard[i])] for i in range(people))
        tonight = goes(truth)
        for i in range(people):
            if tonight[i] and not left[i]:
                left[i] = night
        worlds = [w for w in worlds if goes(w) == tonight]
    return left


def nights_when_nearly_sure(people, doze, enough):
    """The night they leave if `enough` belief will do and each listener dozes with chance `doze`.

    Before anything is heard, each mark is as likely as not and so is the sentence being said.
    """
    weigh = {}
    for m in product((0, 1), repeat=people):
        weigh[(m, tuple([0] * people))] = 0.5
        for h in product((0, 1), repeat=people):
            if any(m):
                world = (m, h)
                chance = 0.5 * np.prod([1 - doze if x else doze for x in h])
                weigh[world] = weigh.get(world, 0) + chance
    truth = (tuple([1] * people), tuple([1] * people))
    for night in range(1, 3 * people + 1):
        belief = [{} for _ in range(people)]
        for (marks, heard), w in weigh.items():
            for i in range(people):
                pair = belief[i].setdefault((marks[:i] + marks[i + 1:], heard[i]), [0, 0])
                pair[0] += w
                pair[1] += w * marks[i]

        def goes(world, table=belief):
            marks, heard = world
            out = []
            for i in range(people):
                total, marked = table[i][(marks[:i] + marks[i + 1:], heard[i])]
                out.append(total > 0 and marked / total >= enough)
            return tuple(out)
        tonight = goes(truth)
        if all(tonight):
            return night
        weigh = {w: v for w, v in weigh.items() if goes(w) == tonight}
    return 0


def depth_shared(people, way):
    """How deep it goes: everyone knows that everyone knows ... that there is a mark (99 = no end)."""
    worlds = possible(people, way)
    fact = {w: any(w[0]) for w in worlds}
    truth = (tuple([1] * people), tuple([0 if way == "nothing said" else 1] * people))
    for depth in range(1, 100):
        known = [{} for _ in range(people)]
        for marks, heard in worlds:
            for i in range(people):
                view = (marks[:i] + marks[i + 1:], heard[i])
                known[i][view] = known[i].get(view, True) and fact[(marks, heard)]
        fact = {(m, h): all(known[i][(m[:i] + m[i + 1:], h[i])] for i in range(people)) for m, h in worlds}
        if not fact[truth]:
            return depth - 1
    return 99


def main(quick=False):
    people = 4 if quick else 5
    ways = ["nothing said", "out loud", "one may have dozed", "whispered to each"]
    print(f"{people} people, all marked, and all of them really did hear\n")
    print("  how it was said        night each person leaves     levels of 'everyone knows that...'")
    result = {}
    for way in ways:
        result[way] = nights(people, way), depth_shared(people, way)
        depth = "no end" if result[way][1] == 99 else str(result[way][1])
        print(f"  {way:22s} {str(result[way][0]):27s}  {depth}")
    print("\n  out loud, by size of island: " + ", ".join(
        f"{n} people leave on night {max(nights(n, 'out loud'))}" for n in range(1, people + 1)))

    print("\n  If being 95 % sure is enough, by how often a listener dozes")
    for doze in (0.0, 0.01, 0.02, 0.03, 0.05, 0.1, 0.2):
        night = nights_when_nearly_sure(people, doze, 0.95)
        print(f"  {doze:4.0%}: " + (f"all leave on night {night}" if night else "nobody ever leaves"))

    fig, axes = plt.subplots(4, 1, figsize=(7, 8.6))
    names = ["Nothing is said", "Said out loud", "Out loud, but someone might have dozed off",
             "Whispered to each person alone"]
    last = 2 * people
    for ax, way, name in zip(axes, ways, names):
        gone, _ = result[way]
        for i, night in enumerate(gone):
            end = night if night else last
            ax.plot(range(1, end + 1), [i] * end, "o", ms=15, color=ORANGE if night else BLUE, mec="white")
            if night:
                ax.plot(range(night + 1, last + 1), [i] * (last - night), "o", ms=15, mfc="none", mec="#d9d9d9")
        blank(ax)
        ax.set_ylim(-0.7, people - 0.3)
        ax.set_xlim(0.4, last + 0.6)
        ax.set_title(name + (f": all leave on night {gone[0]}" if gone[0] else ": nobody ever leaves"))
    axes[-1].set_xticks(range(1, last + 1))
    axes[-1].set_xlabel("Night")
    fig.text(0.98, 0.005, "one row per person", ha="right", color=SOFT, fontsize=11)
    finish(fig, __file__, "The same sentence, already known to all, wakes the island only if it is certain that everyone heard")


if __name__ == "__main__":
    main(quick=quick_flag())
