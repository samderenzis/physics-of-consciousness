"""Level 3 - The whole sheet tried on made-up worlds: does it name the right one?

Status: [Proposed here] Every answer here is made up. The chances for each world are this study's reading of it.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng  # noqa: E402
from _weird import BLUE, INK, SOFT, blank, finish  # noqa: E402


QUESTIONS = ["things passed at the sides as the light grew", "passed the tunnel again coming back", "return was sudden", "light busiest at its edge",
             "the dark showed your own surroundings", "longer away, smaller first light", "the edge narrowed or closed", "felt yourself moving"]
WORLDS = {"closing passage": [.80, .05, .85, .20, .05, .75, .40, .90], "two-way passage": [.80, .70, .30, .20, .05, .50, .05, .90],
          "window": [.15, .10, .70, .65, .40, .50, .05, .55], "brain's own map": [.45, .05, .85, .15, .05, .50, .05, .80]}
HAVE = np.array([.25, .55, .55, .30, .40, .30, .45, .40])      # share of people each question applies to


def answers(r, world, people, nod, blur):
    p = np.array(WORLDS[world])
    p = np.clip(p + blur * r.normal(size=8), .02, .98)         # we can't know these chances exactly
    n = np.maximum(1, r.binomial(people, HAVE * .8))
    return r.binomial(n, nod + (1 - nod) * p), n


def name_it(yes, n, nod, skip=()):
    score = {}
    for w, p in WORLDS.items():
        q = nod + (1 - nod) * np.array(p)
        keep = [i for i in range(8) if i not in skip]
        s = 0
        for i in keep:                                         # a wide bell, since the chances are only roughly known
            f = yes[i] / n[i]
            s -= (f - q[i])**2 / (2 * (q[i] * (1 - q[i]) / n[i] + .10**2))
        score[w] = s
    return max(score, key=score.get)


def main(quick=False):
    r = rng(8303)
    reps = 150 if quick else 1500
    names = list(WORLDS)
    grid = None
    print("the sheet's eight questions: " + "; ".join(QUESTIONS))
    for people in (50, 100, 200):
        table = np.zeros((4, 4))
        for i, w in enumerate(names):
            for _ in range(reps):
                table[i, names.index(name_it(*answers(r, w, people, .12, .10), .12))] += 1 / reps
        print(f"{people} people: right world named " + ", ".join(f"{n} {100*table[i, i]:.0f} %" for i, n in enumerate(names)))
        grid = table
    bare = np.mean([name_it(*answers(r, w, 200, .12, .10), .12, skip=(0, 5, 6)) == w for w in ("closing passage", "brain's own map") for _ in range(reps)])
    print(f"without the three questions on sides, first size and closing, a closing passage and the brain's own map are told apart {100*bare:.0f} % of the time")
    rough = [np.mean([name_it(*answers(r, w, 200, .12, .25), .12) == w for _ in range(reps)]) for w in names]
    print("if our picture of each world is off by 25 points a question: " + ", ".join(f"{n} {100*v:.0f} %" for n, v in zip(names, rough)))
    fig, ax = plt.subplots(figsize=(10.5, 5.8))
    for i in range(4):
        for j in range(4):
            v = grid[i, j]
            ax.add_patch(plt.Rectangle((j, -i), .94, .9, color=BLUE, alpha=min(1, .08 + .92 * v)))
            ax.text(j + .47, -i + .45, f"{100*v:.0f} %", ha="center", va="center", color="white" if v > .5 else INK, fontsize=15)
        ax.text(-.08, -i + .45, names[i], ha="right", va="center", fontsize=13)
        ax.text(i + .47, 1.02, names[i].replace(" ", "\n", 1), ha="center", va="bottom", fontsize=12)
    ax.text(-.08, 1.12, "made-up truth", ha="right", color=SOFT)
    ax.text(2, 1.62, "what the sheet says", ha="center", color=SOFT)
    ax.set_xlim(-1.5, 4)
    ax.set_ylim(-3.1, 1.8)
    blank(ax)
    finish(fig, __file__, "Tried on made-up worlds with 200 people, the sheet names the right one, if our picture of each world is right.", 62)


if __name__ == "__main__":
    main(quick=quick_flag())
