"""Level 1 - Made-up features on the sheet show how much is politeness, and let it be taken off.

Status: [Proposed here] Made-up people. How strongly people say yes to be polite is a guess, tried over a range.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng  # noqa: E402
from _weird import BLUE, ORANGE, RED, SOFT, blank, faint_grid, finish  # noqa: E402


def ask(r, people, decoys, uneven, true=.30, polite=.35):
    """Answers to one real question and to the decoys. A share of people nods along; each has their own strength.
    uneven: how much features differ in how tempting they are to nod to."""
    nod = np.where(r.random(people) < polite, r.beta(2, 2, people), .02)
    has = r.random(people) < true
    pull = np.exp(uneven * r.normal(size=decoys + 1))
    says = has & (r.random(people) > .05) | (r.random(people) < nod * pull[0])
    return says.mean(), (r.random((people, decoys)) < nod[:, None] * pull[1:]).mean() if decoys else 0.0


def main(quick=False):
    r = rng(8301)
    reps = 400 if quick else 4000
    people = 200
    truth = .30 * .95
    miss = {}
    for uneven in (0, .5):
        for m in (0, 1, 2, 3, 6, 10):
            est = []
            for _ in range(reps):
                says, nods = ask(r, people, m, uneven)
                est.append((says - nods) / (1 - nods))
            est = np.array(est)
            miss[m] = 100 * np.sqrt(np.mean((est - truth)**2)), 100 * (est.mean() - truth)
            print(f"{'features equally tempting' if not uneven else 'features unequally tempting'}, {m:2d} made up: answer off by {miss[m][0]:.1f} points as a rule, {miss[m][1]:+.1f} on average")
    print(f"luck alone, with nobody nodding along: {100*np.sqrt(truth*(1-truth)/people):.1f} points")
    fig, (a, b) = plt.subplots(1, 2, figsize=(11.5, 5.2))
    ms = list(miss)
    a.bar(range(len(ms)), [miss[m][0] for m in ms], color=[RED] + [BLUE] * 5, width=.65)
    a.axhline(100 * np.sqrt(truth * (1 - truth) / people), color=SOFT, ls="--")
    a.text(5.9, 100 * np.sqrt(truth * (1 - truth) / people) + .3, "luck\nalone", color=SOFT, ha="left", fontsize=12)
    a.set_xlim(-.6, 7)
    a.set_xticks(range(len(ms)), ms)
    a.set_xlabel("made-up features on the sheet")
    a.set_ylabel("answer off by, points")
    faint_grid(a)
    yes, nod = .42, .17
    b.barh([1], [100 * yes], color=ORANGE, height=.5)
    b.barh([0], [100 * nod], color=SOFT, height=.5)
    b.barh([-1], [100 * (yes - nod) / (1 - nod)], color=BLUE, height=.5)
    for y, v, n in ((1, yes, "yes to a real feature"), (0, nod, "yes to a made-up one"), (-1, (yes - nod) / (1 - nod), "left after taking it off")):
        b.text(100 * v + 1, y, f"{100*v:.0f} %  {n}", va="center")
    b.set_xlim(0, 88)
    b.set_ylim(-1.6, 1.6)
    blank(b)
    b.set_title("How the sum works")
    print(f"worked example: 42 % and 17 % leave {100*(yes-nod)/(1-nod):.0f} %")
    finish(fig, __file__, "Without made-up features the answers run 14 points too high. Six of them take that away.", 60)


if __name__ == "__main__":
    main(quick=quick_flag())
