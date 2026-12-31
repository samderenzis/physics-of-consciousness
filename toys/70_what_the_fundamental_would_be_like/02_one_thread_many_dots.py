"""Level 2 - One thread, many dots.
Status: [Proposed here]. The counting of loops is textbook; the use for minds is ours.

Threads run up through a tall room and join up again, top to bottom, out of sight. People who
live on one floor see only a flat slice: many dots moving about. If the joining makes ONE long
loop, every dot is the same thread, met again and again. If it makes many loops, the dots
really are many. The threads wander in the same way in both cases.

    average number of loops when N ends are joined at random = 1 + 1/2 + ... + 1/N
    chance that it is all one thread = 1/N

We let a judge guess "one or many" from the slice, then from watching part of the way up.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, toy_title  # noqa: E402

from _weird import BLUE, EIGHT, INK, ORANGE, faint_grid, finish  # noqa: E402


def joining(n, one, gen):
    """top end -> bottom end. One long loop, or pairs and singles (many loops)."""
    order = gen.permutation(n)
    perm = np.empty(n, int)
    if one:
        perm[order] = np.roll(order, -1)
    else:
        perm[order[0::2]], perm[order[1::2]] = order[1::2], order[0::2]
    return perm


def threads(n, floors, perm, gen, wander=0.25):
    """Wandering threads that end where the next one starts."""
    start = gen.random((n, 2))
    end = start[perm]
    steps = gen.normal(0, wander / np.sqrt(floors), (floors, n, 2))
    walk = np.cumsum(steps, axis=0)
    s = (np.arange(1, floors + 1) / floors)[:, None, None]
    return start + (end - start) * s + walk - s * walk[-1]


def signs(path):
    """What a floor dweller can measure: closeness, spread and how the dots move."""
    last = path[-1]
    d = np.linalg.norm(last[:, None] - last[None], axis=2) + 9 * np.eye(len(last))
    move = path[-1] - path[0]
    return np.array([d.min(axis=1).mean(), last.std(), np.linalg.norm(move, axis=1).mean(), move.mean()])


def judge(n, floors, watched, tries, gen):
    """Learn from half the rooms, guess the other half (nearest average, scaled)."""
    data, truth = [], []
    for k in range(tries):
        one = k % 2 == 0
        path = threads(n, floors, joining(n, one, gen), gen)
        upto = max(2, int(watched * floors))
        data.append(signs(path[:upto]))
        truth.append(one)
    data, truth = np.array(data), np.array(truth)
    half = tries // 2
    scale = data[:half].std(axis=0) + 1e-12
    a, b = (data[:half][truth[:half] == v].mean(axis=0) for v in (True, False))
    test = data[half:]
    guess = (((test - a) / scale) ** 2).sum(axis=1) < (((test - b) / scale) ** 2).sum(axis=1)
    return float((guess == truth[half:]).mean())


def loops_in(perm):
    seen, count = set(), 0
    for i in range(len(perm)):
        if i not in seen:
            count += 1
            while i not in seen:
                seen.add(i)
                i = perm[i]
    return count


def main(quick=False):
    print(toy_title(__file__) + "\n")
    gen = rng(710)
    n, floors, tries = 24, 60, 400 if quick else 6000
    print(f"{n} dots on each floor. Guessing gets 50 %.\n")
    looks = (0.05, 0.25, 0.5, 0.75, 0.95)
    score = [judge(n, floors, w, tries, gen) for w in looks]
    for w, s in zip(looks, score):
        print(f"   watching {100 * w:3.0f} % of the way round: right {100 * s:4.1f} % of the time")
    print("   (the small lead half way round is real: two threads that swap places must pass each other.)")
    counts = np.array([loops_in(gen.permutation(n)) for _ in range(tries)])
    expected = sum(1 / k for k in range(1, n + 1))
    print(f"\n   joined at random: {counts.mean():.2f} loops on average (theory {expected:.2f}), "
          f"all one thread in {100 * (counts == 1).mean():.1f} % (theory {100 / n:.1f} %)")
    print("   going all the way round settles it: a dot that comes back as someone else is the same thread.")
    trips = n
    print(f"   if it is one thread, it takes {trips} trips round to have been every dot.")
    print(f"\nIn one line: short of a full trip the judge is right {100 * min(score):.0f} to {100 * max(score):.0f} % of the time.")
    fig = plt.figure(figsize=(11, 5.4))
    left = fig.add_subplot(1, 2, 1, projection="3d")
    show = 8
    small = np.random.default_rng(5)
    path = threads(show, 80, joining(show, True, small), small)
    for i in range(show):
        left.plot(path[:, i, 0], path[:, i, 1], np.linspace(0, 1, 80), color=BLUE, lw=1.6)
        left.scatter(*path[40, i], 0.5, color=EIGHT[1], s=60, depthshade=False)
    left.set_axis_off()
    left.set_box_aspect((1, 1, 1.15), zoom=1.5)
    left.set_title("One thread. Eight dots on the floor.")
    ax = fig.add_subplot(1, 2, 2)
    ax.plot([100 * w for w in looks], [100 * s for s in score], "o-", color=BLUE)
    ax.axhline(50, color=ORANGE)
    ax.text(5, 45, "pure guessing", color=INK)
    ax.set_ylim(40, 100)
    ax.set_xlabel("how much of the way round you watch, %")
    ax.set_ylabel("right about one or many, %")
    ax.set_title("From inside, it can hardly be told")
    faint_grid(ax)
    finish(fig, __file__, "One thread can look like a crowd, and no dot can find out by looking.")


if __name__ == "__main__":
    main(quick=quick_flag())
