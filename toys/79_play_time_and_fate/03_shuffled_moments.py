"""Level 3 - Shuffle a mind's moments like cards, and ask them what order they go in.
Status: [Proposed here] for reading it as felt time; the network is a standard random one.

A mind here is 120 linked cells. Its moments are snapshots, thrown into a random order. A
reader who has only the pile joins each snapshot to its nearest likeness, end to end, and
gets a chain. Did it find the true order?

A chain has two ends. To choose which end came first, the reader uses one rule: things arrive
at once and fade slowly. It is tried on three minds: one that only churns, one that is
struck by events and forgets them slowly, and one that is struck and forgets at once.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, blank, faint_grid, finish  # noqa: E402

CELLS = 120


def churning(moments, gap, generator):
    """A chaotic network with nothing coming in."""
    wires = generator.normal(0, 1.8 / np.sqrt(CELLS), (CELLS, CELLS))
    x = generator.normal(0, 1, CELLS)
    seen = []
    for step in range(400 + moments * gap):
        x = x + 0.05 * (-x + wires @ np.tanh(x))
        if step >= 400 and (step - 400) % gap == 0:
            seen.append(np.tanh(x))
    return np.array(seen)


def struck(moments, keep, generator):
    """Events arrive one at a time in random cells; each fades by a factor `keep` a moment."""
    x = np.zeros(CELLS)
    seen = []
    for step in range(100 + moments):
        x = keep * x
        hit = generator.choice(CELLS, 6, replace=False)
        x[hit] += generator.exponential(1.0, 6)
        if step >= 100:
            seen.append(x.copy())
    return np.array(seen)


def chain(pile):
    """Join snapshots by likeness: always link the closest pair of loose ends."""
    n = len(pile)
    d = ((pile[:, None] - pile[None]) ** 2).sum(-1)
    order = np.argsort(d[np.triu_indices(n, 1)], kind="stable")
    rows, cols = np.triu_indices(n, 1)
    links = [[] for _ in range(n)]
    group = list(range(n))

    def top(i):
        while group[i] != i:
            group[i] = group[group[i]]
            i = group[i]
        return i

    for k in order:
        i, j = int(rows[k]), int(cols[k])
        if len(links[i]) < 2 and len(links[j]) < 2 and top(i) != top(j):
            links[i].append(j)
            links[j].append(i)
            group[top(i)] = top(j)
    now = next(i for i in range(n) if len(links[i]) == 1)
    path, last = [now], None
    while len(path) < n:
        step = [j for j in links[now] if j != last][0]
        last, now = now, step
        path.append(now)
    return np.array(path)


def right_neighbours(path, true_time):
    """Share of neighbours in the chain that really were next to each other in time."""
    return float(np.mean(np.abs(np.diff(true_time[path])) == 1))


def guess_direction(pile, path):
    """+1 if the chain looks forward: rises should be fewer and sharper than falls."""
    change = np.diff(pile[path], axis=0)
    return 1 if (change ** 3).sum() > 0 else -1


def trial(kind, moments, generator):
    """One mind: share of the order found, and whether the direction was right."""
    if kind == "churning":
        life = churning(moments, 6, generator)
    else:
        life = struck(moments, 0.85 if kind == "slow" else 0.0, generator)
    shuffle = generator.permutation(moments)
    pile = life[shuffle]
    path = chain(pile)
    found = right_neighbours(path, shuffle)
    runs = np.diff(shuffle[path])
    truly_forward = np.sum(runs == 1) >= np.sum(runs == -1)
    return found, (guess_direction(pile, path) == 1) == truly_forward, life, pile


def main(quick=False):
    g = rng(9103)
    minds = 30 if quick else 200
    moments = 150
    kinds = {"churning": "Churns, nothing comes in", "slow": "Struck, forgets slowly",
             "at once": "Struck, forgets at once"}
    print(f"{minds} minds of each kind, {moments} shuffled moments each\n")
    print("  mind                          order found   direction right")
    table, example = {}, None
    for kind, name in kinds.items():
        rows = [trial(kind, moments, g) for _ in range(minds)]
        table[kind] = (np.mean([r[0] for r in rows]), np.mean([r[1] for r in rows]))
        if kind == "slow":
            example = rows[0]
        print(f"  {name:28s}  {table[kind][0]:10.1%}   {table[kind][1]:14.1%}")
    print(f"\n  by luck the order would be {2 / moments:.1%} right and the direction 50 %")

    fig = plt.figure(figsize=(7, 8.6))
    top = fig.add_gridspec(2, 2, height_ratios=[1, 1.35])
    _, _, life, pile = example
    for col, (data, name) in enumerate([(pile, "The pile, shuffled"), (life, "The life, in order")]):
        ax = fig.add_subplot(top[0, col])
        ax.imshow(data[:60, :50].T ** 0.5, aspect="auto", cmap="Blues")
        blank(ax)
        ax.set_title(name)
    ax = fig.add_subplot(top[1, :])
    faint_grid(ax, "x")
    y = np.arange(3)
    ax.barh(y - 0.19, [100 * table[k][0] for k in kinds], 0.34, color=BLUE, label="order found")
    ax.barh(y + 0.19, [100 * table[k][1] for k in kinds], 0.34, color=ORANGE, label="direction right")
    for i, k in enumerate(kinds):
        ax.text(100 * table[k][0] + 1.5, i - 0.19, f"{table[k][0]:.0%}", va="center")
        ax.text(100 * table[k][1] + 1.5, i + 0.19, f"{table[k][1]:.0%}", va="center")
    ax.axvline(50, color=SOFT, ls="--", lw=1.2)
    ax.set_yticks(y, [n.replace(", ", ",\n") for n in kinds.values()])
    ax.invert_yaxis()
    ax.set_xlim(0, 118)
    ax.legend(loc="upper center", bbox_to_anchor=(0.4, -0.1), ncol=2)
    finish(fig, __file__, "Shuffled moments can find their own order. Only a mind that forgets slowly can tell which end came first")


if __name__ == "__main__":
    main(quick=quick_flag())
