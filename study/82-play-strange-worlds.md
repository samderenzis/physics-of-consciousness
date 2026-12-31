## 82. Play: strange worlds

**Status: Speculative.** This is play, marked as such. That an ant of this kind can be run backwards is **Established**. Every reading for minds is **Proposed here**.

### Plain summary

Five worlds with one odd rule each.

- **A world made when you look.** Nothing exists until somebody looks, and the world checks only what is close by. One explorer never finds anything wrong. Where two meet, the ground is up to 3 times too rough.
- **How many moods?** Each mood takes over the next in a ring. Above about a dozen the mind locks and stays locked.
- **What if looking pulled?** Everybody drifts towards what they look at. Looking at the nearest gives 99 cliques. Looking at a random stranger brings 8 in 10 to one place.
- **Two ants that undo everything.** One ant with one simple rule built a road from every start tried, though nobody has proved that it always must. Two ants meet, and 37 % of the time each then walks the other's path backwards until the ground is just as it was.
- **The curious mind and the mirror.** A mind that goes wherever it is most surprised is held for ever by a mirror, until it learns that what it sees is itself.

### Core formula

**Why two ants can undo everything.** An ant's rule $T$ can be run exactly backwards. If two ants meet so that swapping them is the same as turning time round, $S\,T\,S^{-1}=T^{-1}$, then after a meeting at step $m$

$$\text{ground at step }(m+t)=\text{ground at step }(m-t)$$

- $S$: swapping the two ants. $T$: one step of the rule. $T^{-1}$: the same step undone. $t$: the steps since they met.

At step $2m$ it is as it was at the start. In the toy, 149 of 400 starts did this, and all 149 turned round exactly where the ants met.

### What they suggest

- **[S]** **A lone observer could never tell; two who meet could (toy 82.1).** If our world were made on demand, the place to look is where records from two sides that never touched are first compared. The tear was gone once the world checked about two hills away.
- **[P]** **A mind can be too rich to move (toy 82.2).** A locked sheet stays locked even when it is jolted.
- **[P]** **Attention to neighbours splits a world, and attention to strangers joins it (toy 82.3).** If 3 in 10 still look only at the nearest, the joining fails.
- **[P]** **A meeting can turn time round for the pair (toy 82.4).** One ant alone never did it, and nor did three.
- **[P]** **Recognising yourself sets you free of yourself (toy 82.5).** Once the mind could link the mirror to its own movements, the mirror's share of its life fell from all of it to 7 %. A mind that wants to get better, and not to be surprised, was never caught.

### Predictions and falsifiers

- **[S]** **A world made on demand.** **Falsifier:** records of the sky from two sides that never met agree as well at the seam as anywhere, to 1 part in 1,000.
- **[P]** **The mirror.** Infants and animals should look at their reflection less once they pass the mark test. **Falsifier:** in 30 infants, looking time doesn't fall within a month of passing.
- **[P]** **Two ants.** **Falsifier:** a count over 4,000 starts gives a share outside 30 to 45 %.

### Evidence for

- **Textbook.** **[E]** The ant's rule can be run backwards.
- **Preprint.** **[C]** Machines rewarded for surprise do get stuck in front of a screen of noise (Burda et al. 2018).
- **Derived here.** **[P]** The rest are counts from the toys. No evidence says that our world is made on demand.

### Criticism

- **[P]** Colours on a grid are not moods, and dots choose nothing. The rule is the whole story each time.
- **[P]** Minds are not known to run backwards.
- **[P]** The mind in front of the mirror was given the link to itself by hand. It didn't discover itself.

### Constraint ledger

| Keeps | Bends | Cost of the bend |
|---|---|---|
| F1 to F6 for toys 2, 3 as a rule for walkers, 4 and 5 | whatever keeps the world there when nobody looks, in toy 1 | seams where two sets of records meet, which nobody has found |

### In light of the others

**What only this section says.** Two minds that meet can undo together what neither could undo alone, and a mind that knows its own reflection is no longer held by it.

**What it shares.** Section 54 has a model star that starts to act as if self-aware once it uses a picture of itself. Section 3 asks whether looking makes the world. [Section 66](66-is-there-such-a-thing-as-death.md#66-is-there-such-a-thing-as-death) runs a picture backwards by a rule of the same kind.

**Where it conflicts.** With nothing, because it claims nothing.

### Toys

| Level | File | What it shows |
|---|---|---|
| 1 | [`01_a_world_made_when_you_look.py`](../toys/82_play_strange_worlds/01_a_world_made_when_you_look.py) | A world that is only made where somebody looks. |
| 2 | [`02_how_many_moods.py`](../toys/82_play_strange_worlds/02_how_many_moods.py) | Moods that eat each other: how many before the mind locks solid? |
| 3 | [`03_what_if_looking_pulled.py`](../toys/82_play_strange_worlds/03_what_if_looking_pulled.py) | What if looking at something pulled you towards it? |
| 4 | [`04_two_ants_that_undo_everything.py`](../toys/82_play_strange_worlds/04_two_ants_that_undo_everything.py) | Two ants that meet, and live each other's lives backwards. |
| 5 | [`05_the_curious_mind_and_the_mirror.py`](../toys/82_play_strange_worlds/05_the_curious_mind_and_the_mirror.py) | A mind that goes where it is most surprised, in a house with a television and a mirror. |

<details>
<summary><b>Level 1: <code>01_a_world_made_when_you_look.py</code></b> (code, output, figure)</summary>

```python
"""Level 1 - A world that is only made where somebody looks.
Status: [Speculative] a world drawn on demand; the drawing rule is the standard one for smooth random land.

Nothing exists until it is seen. Each time an explorer looks at a new spot, the world makes up its
height so that it fits what has already been seen nearby. Two explorers start on opposite sides,
each sees a strip at a time, and at last they meet in the middle.

If the world checks everything seen so far, the land is as good as real. If it only checks close by,
to save effort, does anything give it away?
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, blank, faint_grid, finish  # noqa: E402

HILL = 5.0           # how far apart two spots have to be before their heights have little in common


def alike(d):
    """How alike two heights are at distance d."""
    return (1 + d / HILL) * np.exp(-d / HILL)


def explore(size, reach, two, generator):
    """Heights, drawn in the order they are seen, checking seen spots up to `reach` away."""
    left_to_right = list(range(size))
    if two:
        half = size // 2
        columns = [c for pair in zip(range(half), range(size - 1, half - 1, -1)) for c in pair]
    else:
        columns = left_to_right
    land = np.full((size, size), np.nan)
    ys, xs = np.mgrid[0:size, 0:size]
    for x in columns:
        for y in range(size):
            y0, y1 = max(0, y - reach), y + reach + 1
            x0, x1 = max(0, x - reach), x + reach + 1
            patch = land[y0:y1, x0:x1]
            ok = ~np.isnan(patch)
            if not ok.any():
                land[y, x] = generator.normal()
                continue
            py, px, h = ys[y0:y1, x0:x1][ok], xs[y0:y1, x0:x1][ok], patch[ok]
            between = alike(np.hypot(py[:, None] - py[None], px[:, None] - px[None]))
            here = alike(np.hypot(py - y, px - x))
            weights = np.linalg.solve(between + 1e-8 * np.eye(len(h)), here)
            land[y, x] = weights @ h + np.sqrt(max(1 - weights @ here, 0)) * generator.normal()
    return land


def tear(land):
    """How rough the meeting line is beside the rest of the land (1 = no different)."""
    jump = np.sqrt((np.diff(land, axis=1) ** 2).mean(0))
    middle = land.shape[1] // 2 - 1
    others = np.delete(jump, middle)
    return jump[middle] / others.mean()


def main(quick=False):
    g = rng(9401)
    size = 24 if quick else 32
    many = 3 if quick else 24
    print("How rough the line where two explorers meet is, beside the rest (1 = no different)\n")
    print("  looks this far   beside one hill (5)   two explorers   one explorer")
    reaches, both, single, sample = [1, 2, 3, 5, 8, 12, 16], [], [], {}
    for reach in reaches:
        worlds = many if reach < 8 else max(2, many // 4)
        lands = [explore(size, reach, True, g) for _ in range(worlds)]
        both.append(np.mean([tear(w) for w in lands]))
        single.append(np.mean([tear(explore(size, reach, False, g)) for _ in range(worlds)]))
        sample[reach] = lands[0]
        print(f"  {reach:8d}         {reach / HILL:8.1f}              {both[-1]:8.2f}       {single[-1]:8.2f}")

    fig = plt.figure(figsize=(7, 9.2))
    grid = fig.add_gridspec(2, 2, height_ratios=[1, 1.05])
    for c, reach in enumerate((2, 12)):
        ax = fig.add_subplot(grid[0, c])
        ax.imshow(sample[reach], cmap="YlGnBu_r", interpolation="nearest")
        blank(ax)
        ax.set_title("Checks 2 steps away" if reach == 2 else "Checks 12 steps away")
        ax.set_xlabel("they meet down the middle", color=SOFT, fontsize=12)
    ax = fig.add_subplot(grid[1, :])
    faint_grid(ax)
    ax.plot(reaches, both, "o-", color=ORANGE, ms=8, label="two explorers who meet")
    ax.plot(reaches, single, "o-", color=BLUE, ms=8, label="one explorer")
    ax.axhline(1, color=SOFT, ls="--", lw=1.2)
    ax.set_ylim(0, max(both) * 1.12)
    ax.set_xlabel("How far around the world checks (a hill is about 5 wide)")
    ax.set_title("Roughness of the middle line (1 = like anywhere else)")
    ax.legend()
    finish(fig, __file__, "A world made only when you look tears where two explorers meet, unless it checks two hills away")


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 82/01 -v`:

```text
How rough the line where two explorers meet is, beside the rest (1 = no different)

  looks this far   beside one hill (5)   two explorers   one explorer
         1              0.2                  3.21           0.99
         2              0.4                  2.94           0.89
         3              0.6                  2.56           1.04
         5              1.0                  1.72           0.95
         8              1.6                  1.23           0.86
        12              2.4                  0.98           0.83
        16              3.2                  1.09           1.06
```

![A world that is only made where somebody looks](../figures/82_play_strange_worlds/01_a_world_made_when_you_look.png)

*Limits:* It does not say that our world is made this way. It says where to look if it were.

</details>

<details>
<summary><b>Level 2: <code>02_how_many_moods.py</code></b> (code, output, figure)</summary>

```python
"""Level 2 - Moods that eat each other: how many before the mind locks solid?
Status: [Proposed here] for reading it as moods; the model is a known one (Frachebourg and Krapivsky 1998).

Every spot of a sheet is in one mood. Mood 1 takes over mood 2, 2 takes 3, and so on round to the last,
which takes 1. Moods that are not next to each other in the ring leave each other alone. The toy
starts from a jumble and waits, with 3 to 20 moods, and asks whether anything is still changing.

Then it repeats this on a line, and lets a locked sheet have a few random mood changes.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng  # noqa: E402
from _weird import BLUE, EIGHT, ORANGE, blank, faint_grid, finish  # noqa: E402


def sweep(sheet, moods, generator, restless=0.0):
    """Every spot, in random halves, meets one random neighbour and is taken over if it can be."""
    spots = generator.random(sheet.shape) < 0.5
    line = sheet.shape[0] == 1
    way = generator.integers(0, 2 if line else 4)
    axis, step = (1, 1 - 2 * (way % 2)) if line or way < 2 else (0, 1 - 2 * (way % 2))
    neighbour = np.roll(sheet, step, axis)
    eaten = spots & ((neighbour + 1) % moods == sheet)
    new = np.where(eaten, neighbour, sheet)
    if restless:
        jump = generator.random(sheet.shape) < restless
        new = np.where(jump, generator.integers(0, moods, sheet.shape), new)
    return new


def borders_alive(sheet, moods):
    """Share of neighbouring pairs in which one can take the other."""
    live = []
    for axis in ((1,) if sheet.shape[0] == 1 else (0, 1)):
        gap = (np.roll(sheet, 1, axis) - sheet) % moods
        live.append(np.mean((gap == 1) | (gap == moods - 1)))
    return float(np.mean(live))


def settle(shape, moods, sweeps, generator, restless=0.0, start=None):
    """Run it and report how alive it still is."""
    sheet = generator.integers(0, moods, shape) if start is None else start
    for _ in range(sweeps):
        sheet = sweep(sheet, moods, generator, restless)
    return sheet, borders_alive(sheet, moods)


def main(quick=False):
    g = rng(9402)
    size = 64 if quick else 100
    sweeps = 1500 if quick else 10000
    counts = [3, 4, 5, 6, 7, 8, 10, 12, 13, 14, 15, 16, 18, 20]
    print(f"Share of borders still moving after {sweeps:,} rounds\n\n  moods   on a sheet   on a line")
    sheet_life, line_life, kept = [], [], {}
    for m in counts:
        kept[m], alive = settle((size, size), m, sweeps, g)
        sheet_life.append(alive)
        line_life.append(settle((1, 4000), m, sweeps, g)[1])
        print(f"  {m:5d}   {alive:9.1%}   {line_life[-1]:9.1%}")
    big = 100 if quick else 220
    print(f"\nIs it the size? A sheet {big} wide, two tries, share of borders moving")
    for m in (10, 11, 12, 13):
        tries = [settle((big, big), m, sweeps // 2, g)[1] for _ in range(2)]
        print(f"  {m} moods: {tries[0]:.1%} and {tries[1]:.1%}")
    print("\nA locked sheet of 20 moods, given random mood changes")
    for restless in (1e-4, 1e-3, 1e-2):
        _, alive = settle((size, size), 20, sweeps // 2, g, restless, kept[20].copy())
        print(f"  one spot in {1 / restless:,.0f} each round: {alive:.1%} of borders moving")

    from matplotlib.colors import ListedColormap
    fig = plt.figure(figsize=(7, 8.8))
    grid = fig.add_gridspec(2, 2, height_ratios=[1, 1.1])
    for c, m in enumerate((5, 20)):
        ax = fig.add_subplot(grid[0, c])
        colours = ListedColormap(EIGHT[:5]) if m == 5 else "twilight"
        ax.imshow(kept[m], cmap=colours, interpolation="nearest", vmin=0, vmax=m - 1 if m == 5 else m)
        blank(ax)
        ax.set_title(f"{m} moods: " + ("never rests" if m == 5 else "locked solid"))
    ax = fig.add_subplot(grid[1, :])
    faint_grid(ax)
    ax.plot(counts, [100 * v for v in sheet_life], "o-", color=ORANGE, ms=8, label="on a sheet")
    ax.plot(counts, [100 * v for v in line_life], "o-", color=BLUE, ms=8, label="on a line")
    ax.set_xticks([3, 5, 8, 10, 12, 14, 16, 18, 20])
    ax.set_ylim(bottom=-1)
    ax.set_xlabel("Number of moods")
    ax.set_title("Borders still moving at the end, %")
    ax.legend()
    finish(fig, __file__, "Up to ten moods can chase each other for ever. With a dozen the whole mind locks solid")


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 82/02 -v`:

```text
Share of borders still moving after 10,000 rounds

  moods   on a sheet   on a line
      3       27.7%        0.0%
      4       20.9%        0.1%
      5       18.5%        0.0%
      6       13.9%        0.0%
      7       13.7%        0.0%
      8       14.4%        0.0%
     10        4.1%        0.0%
     12        0.0%        0.0%
     13        0.0%        0.0%
     14        0.0%        0.0%
     15        0.0%        0.0%
     16        0.0%        0.0%
     18        0.0%        0.0%
     20        0.0%        0.0%

Is it the size? A sheet 220 wide, two tries, share of borders moving
  10 moods: 9.9% and 10.4%
  11 moods: 2.7% and 3.2%
  12 moods: 0.2% and 0.4%
  13 moods: 0.0% and 0.0%

A locked sheet of 20 moods, given random mood changes
  one spot in 10,000 each round: 0.0% of borders moving
  one spot in 1,000 each round: 0.3% of borders moving
  one spot in 100 each round: 2.2% of borders moving
```

![Moods that eat each other: how many before the mind locks solid?](../figures/82_play_strange_worlds/02_how_many_moods.png)

*Limits:* The moods are colours on a grid. An older paper worked out 14 for a flat sheet.

</details>

<details>
<summary><b>Level 3: <code>03_what_if_looking_pulled.py</code></b> (code, output, figure)</summary>

```python
"""Level 3 - What if looking at something pulled you towards it?
Status: [Proposed here] a world whose only force is attention.

Three hundred dots, no gravity, one rule: you drift towards whatever you are looking at. What the world
turns into depends only on where dots like to look: at the nearest other, at whoever is most
looked at nearby, only back at someone who looks at them, or at the nearest while backing away
from those who stare. The dull control looks at a stranger picked by lot. It turned out not to be
dull, so the last block mixes the two and asks how many need to look at strangers.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scipy.spatial import cKDTree  # noqa: E402

from _common import np, plt, quick_flag, rng  # noqa: E402
from _weird import BLUE, ORANGE, blank, faint_grid, finish  # noqa: E402

DOTS = 300
STEP = 0.004


def look(spots, habit, before, strangers, open_minded):
    """Whom each dot looks at now. `open_minded` dots look at their stranger whatever the habit."""
    if habit == "stranger":
        return strangers
    _, near = cKDTree(spots).query(spots, k=13)
    if habit == "famous":
        stared = np.bincount(before, minlength=DOTS)
        near = near[:, 1:]
        return near[np.arange(DOTS), np.argmax(stared[near] - 1e-3 * np.arange(12), axis=1)]
    return np.where(open_minded, strangers, near[:, 1])


def live(habit, moments, generator, open_share=0.0):
    """Run one world. Returns where everyone ends and how far they still move."""
    spots = generator.random((DOTS, 2))
    open_minded = generator.random(DOTS) < open_share
    strangers = (np.arange(DOTS) + generator.integers(1, DOTS, DOTS)) % DOTS
    seen = look(spots, "nearest", None, strangers, open_minded)
    for t in range(moments):
        if t == moments - 100:
            late = spots.copy()
        seen = look(spots, habit, seen, strangers, open_minded)
        toward = spots[seen] - spots
        gap = np.hypot(*toward.T)
        move = toward / np.maximum(gap, 1e-9)[:, None] * np.minimum(gap / 2, STEP)[:, None]
        if habit == "both":
            move[seen[seen] != np.arange(DOTS)] = 0
        if habit == "shy":
            push = np.zeros_like(spots)
            np.add.at(push, seen, move)
            move = move + 1.2 * push
        spots = np.clip(spots + move, 0, 1)
    return spots, float(np.hypot(*(spots - late).T).mean())


def clumps(spots, reach=0.01):
    """Groups of dots that touch: how many dots in each, and where they are."""
    parent = list(range(DOTS))

    def top(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    for i, j in cKDTree(spots).query_pairs(reach):
        parent[top(i)] = top(j)
    group = [top(i) for i in range(DOTS)]
    sizes = np.bincount(group, minlength=DOTS)
    there = np.flatnonzero(sizes)
    return sizes[there], spots[there]


def main(quick=False):
    g = rng(9403)
    moments = 800 if quick else 2000
    worlds = 4 if quick else 12
    habits = {"nearest": "At the nearest", "famous": "At the most looked at",
              "both": "Only if they look back", "shy": "At the nearest, shy of stares",
              "stranger": "At a stranger, by lot"}
    print(f"{DOTS} dots, {worlds} worlds of each kind\n")
    print("  looks                            groups   biggest   alone   still moving")
    ends, facts = {}, {}
    for habit, name in habits.items():
        rows = []
        for w in range(worlds):
            spots, moving = live(habit, moments, g)
            sizes, places = clumps(spots)
            rows.append([len(sizes), sizes.max(), np.sum(sizes == 1) / DOTS, moving])
            if w == 0:
                ends[habit] = places, sizes
        facts[habit] = np.mean(rows, axis=0)
        f = facts[habit]
        print(f"  {name:31s} {f[0]:6.0f}   {f[1]:7.0f}   {f[2]:5.0%}   {f[3]:8.4f}")
    print("\n  known share of random dots whose nearest neighbour's nearest is them: 62.2 % on a flat sheet")

    shares = [0, 0.02, 0.05, 0.1, 0.2, 0.4, 0.7, 1.0]
    biggest = []
    print("\nThe rest look at the nearest, some at a stranger\n  look at strangers   groups   biggest group")
    for share in shares:
        sizes = [clumps(live("nearest", moments, g, share)[0])[0] for _ in range(worlds)]
        biggest.append(np.mean([s.max() for s in sizes]) / DOTS)
        print(f"  {share:12.0%}        {np.mean([len(s) for s in sizes]):6.0f}   {biggest[-1]:10.0%}")

    fig, axes = plt.subplots(3, 2, figsize=(7, 10.6))
    words = {"nearest": "At the nearest:\n{0:.0f} small clumps", "famous": "At the most looked at:\n{0:.0f} clumps",
             "both": "Only if they look back:\ncouples, {2:.0%} left alone", "shy": "Nearest, but shy of stares:\n{0:.0f} clumps",
             "stranger": "At a stranger, by lot:\n{0:.0f} clumps"}
    for ax, (habit, (places, sizes)) in zip(axes.ravel(), ends.items()):
        ax.scatter(*places.T, s=8 * sizes, color=ORANGE if habit == "both" else BLUE, alpha=0.65, lw=0)
        ax.set_title(words[habit].format(*facts[habit]))
        ax.set_xlim(-0.03, 1.03)
        ax.set_ylim(-0.03, 1.03)
        ax.set_aspect("equal")
        blank(ax)
    last = axes[2, 1]
    faint_grid(last)
    last.plot([100 * s for s in shares], [100 * b for b in biggest], "o-", color=ORANGE, ms=7)
    last.set_ylim(0, 100)
    last.set_xlabel("% who look at a stranger")
    last.set_title("% of dots in the\nbiggest group")
    finish(fig, __file__, "Look at the nearest and the world splits into a hundred cliques. It comes together only if everyone looks at strangers")


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 82/03 -v`:

```text
300 dots, 12 worlds of each kind

  looks                            groups   biggest   alone   still moving
  At the nearest                      99         7      0%     0.0000
  At the most looked at               19        28      0%     0.0000
  Only if they look back             200         2     34%     0.0000
  At the nearest, shy of stares       39        15      0%     0.0000
  At a stranger, by lot                3       227      0%     0.0000

  known share of random dots whose nearest neighbour's nearest is them: 62.2 % on a flat sheet

The rest look at the nearest, some at a stranger
  look at strangers   groups   biggest group
            0%            99           2%
            2%            96           2%
            5%            92           3%
           10%            87           3%
           20%            78           4%
           40%            62           6%
           70%            38          11%
          100%             2          83%
```

![What if looking at something pulled you towards it?](../figures/82_play_strange_worlds/03_what_if_looking_pulled.png)

*Limits:* The dots choose nothing. The rule is the whole story.

</details>

<details>
<summary><b>Level 4: <code>04_two_ants_that_undo_everything.py</code></b> (code, output, figure)</summary>

```python
"""Level 4 - Two ants that meet, and live each other's lives backwards.
Status: [Established] Langton's ant and its reversibility; the counts and the reading are ours.

On white ground an ant turns right, on black it turns left; it flips the colour of the ground and
steps on. Alone it makes a mess for ten thousand steps and then, with no plan, builds a straight
road for ever. The toy checks that on messy ground and with a heap of mess in the road's way.

Then it sets two ants loose on a random mess. The rule can be run backwards as well as forwards, and
one kind of meeting turns the pair round: each then walks the other's path back to its beginning,
undoing every change, until the ground is just as it was. One ant alone, and three together, are the
controls.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, blank, faint_grid, finish  # noqa: E402

DX, DY = (0, 1, 0, -1), (-1, 0, 1, 0)


def road_start(black, x, y, way, limit):
    """Steps until the ant is on a road: from then on every 104 steps repeat, one place further on."""
    black = set(black)
    turns, where = [], []
    for step in range(limit):
        spot = (x, y)
        if spot in black:
            black.remove(spot)
            way = (way - 1) % 4
        else:
            black.add(spot)
            way = (way + 1) % 4
        x, y = x + DX[way], y + DY[way]
        turns.append(way)
        where.append((x, y))
        if step % 520 == 519 and step >= 1560:
            if turns[-1040:-520] == turns[-520:] and turns[-1040:-936] == turns[-936:-832]:
                back = len(turns) - 1
                while back >= 104 and turns[back] == turns[back - 104]:
                    back -= 1
                return back, black, (x, y, way), where
    return None, black, (x, y, way), where


def messy(share, half, generator):
    """Ground with a share of black spots in a square."""
    grid = generator.random((2 * half + 1, 2 * half + 1)) < share
    return {(int(i) - half, int(j) - half) for i, j in np.argwhere(grid)}


def together(ants, ground, limit):
    """Ants moving in turn. Returns the step at which the ground is as it began (or 0), how many
    spots are changed at each step, and the ground and ants half way and at the end."""
    black, begun = set(ground), set(ground)
    ants = [list(a) for a in ants]
    changed, states = [], []
    for step in range(1, limit + 1):
        for ant in ants:
            spot = (ant[0], ant[1])
            if spot in black:
                black.remove(spot)
                ant[2] = (ant[2] - 1) % 4
            else:
                black.add(spot)
                ant[2] = (ant[2] + 1) % 4
            ant[0] += DX[ant[2]]
            ant[1] += DY[ant[2]]
        changed.append(len(black ^ begun))
        states.append([tuple(a) for a in ants])
        if black == begun:
            return step, changed, states
    return 0, changed, states


def beginnings(count, generator):
    """The first ant at the origin and the rest scattered within seven spots."""
    return [(0, 0, 0)] + [(int(generator.integers(1, 7)) * (-1) ** k, int(generator.integers(-7, 7)),
                           int(generator.integers(4))) for k in range(count - 1)]


def main(quick=False):
    g = rng(9404)
    tries = 12 if quick else 80
    limit = 40000 if quick else 150000
    clean, _, _, trail = road_start(set(), 0, 0, 0, limit)
    print(f"Clean ground: the road begins at step {clean:,}\n")
    print("  black at the start   found a road   steps (median)   fastest   slowest")
    for share in (0.02, 0.1, 0.3, 0.5):
        found = [road_start(messy(share, 20, g), 0, 0, 0, limit)[0] for _ in range(tries)]
        done = [f for f in found if f is not None]
        print(f"  {share:12.0%}         {len(done):4d} of {tries}   {np.median(done):12,.0f}   {min(done):8,}   {max(done):8,}")

    lost = []
    for _ in range(tries):
        _, black, (x, y, way), where = road_start(set(), 0, 0, 0, limit)
        ahead = (where[-1][0] - where[-1041][0], where[-1][1] - where[-1041][1])
        cx, cy = x + int(np.sign(ahead[0])) * 14, y + int(np.sign(ahead[1])) * 14
        black |= {(cx + i, cy + j) for i, j in messy(0.3, 8, g)}
        lost.append(road_start(black, x, y, way, limit)[0])
    again = [v for v in lost if v is not None]
    print(f"\nA heap of mess in the way: {len(again)} of {tries} found a road again, "
          f"after {np.median(again):,.0f} steps (median)")

    checked = 60 if quick else 400
    longest = 6000
    print(f"\nAnts on a random mess: how often it is put back exactly, within {longest:,} steps")
    example = None
    for count in (1, 2, 3):
        undone, met, swapped = [], 0, 0
        for _ in range(checked):
            ground, ants = messy(0.3, 6, g), beginnings(count, g)
            end, changed, states = together(ants, ground, longest)
            if end > 100:
                undone.append(end)
                if count == 2:
                    (ax_, ay_, _), (bx_, by_, _) = states[end // 2 - 1]
                    met += abs(ax_ - bx_) + abs(ay_ - by_) <= 1
                    (ax_, ay_, _), (bx_, by_, _) = states[end - 1]
                    swapped += (abs(ax_ - ants[1][0]) + abs(ay_ - ants[1][1]) <= 1
                                and abs(bx_) + abs(by_) <= 1)
                    if example is None and 1200 < end < 2400:
                        example = ground, ants, end, changed, states
        tail = f", after {np.median(undone):,.0f} steps (median)" if undone else ""
        print(f"  {count} ant{'s' if count > 1 else ''}: {len(undone)} of {checked} ({len(undone) / checked:.0%}){tail}")
        if count == 2:
            print(f"    side by side or on one spot exactly half way: {met} of {len(undone)}")
            print(f"    each ends beside the other's starting place: {swapped} of {len(undone)}")

    ground, ants, end, changed, _ = example
    mirror = all(changed[k] == changed[end - 2 - k] for k in range(end - 1))
    print(f"  the one drawn: {end:,} steps, most spots changed {max(changed)}, "
          f"second half an exact mirror of the first: {mirror}")

    def ground_at(step):
        black = set(ground)
        walkers = [list(a) for a in ants]
        for _ in range(step):
            for ant in walkers:
                spot = (ant[0], ant[1])
                ant[2] = (ant[2] + (-1 if spot in black else 1)) % 4
                black ^= {spot}
                ant[0] += DX[ant[2]]
                ant[1] += DY[ant[2]]
        return black, walkers

    fig = plt.figure(figsize=(7, 9.4))
    grid = fig.add_gridspec(3, 3, height_ratios=[1, 0.95, 1.05])
    views = [(0, "The start"), (end // 2, "They meet"), (end, "The end")]
    spots = np.array([p for step, _ in views for p in ground_at(step)[0]])
    low, high = spots.min(0) - 2, spots.max(0) + 2
    wide = max(high - low) + 1
    for c, (step, name) in enumerate(views):
        black, walkers = ground_at(step)
        board = np.zeros((wide, wide))
        for x, y in black:
            board[y - low[1], x - low[0]] = 1
        ax = fig.add_subplot(grid[0, c])
        ax.imshow(board, cmap="Greys", vmax=1.7, interpolation="nearest")
        for (x, y, _), colour in zip(walkers, (BLUE, ORANGE)):
            ax.plot(x - low[0], y - low[1], "o", color=colour, ms=9, mec="white")
        blank(ax)
        ax.set_title(f"{name}\n(step {step:,})", fontsize=13)
    ax = fig.add_subplot(grid[1, :])
    faint_grid(ax)
    ax.fill_between(range(1, end + 1), changed, color=ORANGE, lw=0)
    ax.axvline(end / 2, color=SOFT, ls="--", lw=1.2)
    ax.set_title("Spots of ground changed since the start")
    ax.set_xlabel("Step")
    ax = fig.add_subplot(grid[2, :])
    pts = np.array(trail[:clean + 2600])
    if np.ptp(pts[:, 1]) > np.ptp(pts[:, 0]):
        pts = pts[:, ::-1]
    ax.plot(*pts[:clean].T, color=BLUE, lw=0.5, alpha=0.8)
    ax.plot(*pts[clean:].T, color=ORANGE, lw=0.9)
    ax.set_aspect("equal")
    blank(ax)
    ax.set_title(f"One ant alone: {clean:,} steps of mess, then a road")
    finish(fig, __file__, "Two ants meet, and each walks the other's path backwards until all they did is undone")


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 82/04 -v`:

```text
Clean ground: the road begins at step 10,079

  black at the start   found a road   steps (median)   fastest   slowest
            2%           80 of 80          8,850        869     42,414
           10%           80 of 80          9,340      1,004     46,115
           30%           80 of 80          9,764        928     37,067
           50%           80 of 80          9,622        569     51,911

A heap of mess in the way: 80 of 80 found a road again, after 5,828 steps (median)

Ants on a random mess: how often it is put back exactly, within 6,000 steps
  1 ant: 0 of 400 (0%)
  2 ants: 149 of 400 (37%), after 838 steps (median)
    side by side or on one spot exactly half way: 149 of 149
    each ends beside the other's starting place: 149 of 149
  3 ants: 0 of 400 (0%)
  the one drawn: 2,076 steps, most spots changed 214, second half an exact mirror of the first: True
```

![Two ants that meet, and live each other's lives backwards](../figures/82_play_strange_worlds/04_two_ants_that_undo_everything.png)

*Limits:* The ants' rule can be run backwards, which is known, and that is why it can happen. Minds are not known to work this way.

</details>

<details>
<summary><b>Level 5: <code>05_the_curious_mind_and_the_mirror.py</code></b> (code, output, figure)</summary>

```python
"""Level 5 - A mind that goes where it is most surprised, in a house with a television and a mirror.
Status: [Proposed here] for the mirror; that static traps curiosity is known from machine learning (Burda and others 2018).

A house of 100 spots. Each spot always shows the same picture, except one. The mind guesses what it will
see, notes how wrong it was, and walks to wherever it expects the best surprise for the walk. The odd
spot is a television showing static, or a television with a few programmes on a loop it cannot follow,
or a mirror, which shows the last fidget the mind made. The mirror is tried on a mind that does not
connect the picture with its own fidget, and on one that can.

The dull control has no odd spot. A last mind is drawn to getting better at guessing, not to being wrong.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, blank, faint_grid, finish  # noqa: E402

SIDE = 10
ODD = (7, 7)


def live(odd, wants, moments, generator, shows=8, knows_self=False):
    """Visits to every spot. `wants` is 'surprise' or 'progress'."""
    ys, xs = np.mgrid[0:SIDE, 0:SIDE]
    surprise = np.ones((SIDE, SIDE))
    earlier = np.ones((SIDE, SIDE)) * 1.5
    memory = {}
    visits = np.zeros((SIDE, SIDE), int)
    when = []
    y = x = 0
    fidget = 0
    for _ in range(moments):
        pull = surprise if wants == "surprise" else np.abs(earlier - surprise)
        worth = pull * 0.93 ** (np.abs(ys - y) + np.abs(xs - x)) + 1e-9 * generator.random((SIDE, SIDE))
        ty, tx = np.unravel_index(np.argmax(worth), worth.shape)
        if (ty, tx) != (y, x):
            if ty != y and (tx == x or generator.random() < 0.5):
                y += int(np.sign(ty - y))
            else:
                x += int(np.sign(tx - x))
        shown = 0
        here = (y, x)
        if here == ODD and odd != "none":
            shown = int(generator.integers(shows)) if odd == "television" else fidget
        fidget_before = fidget if knows_self and odd == "mirror" and here == ODD else None
        fidget = int(generator.integers(shows))
        key = (here, fidget_before)
        seen = memory.setdefault(key, np.full(shows, 0.5))
        wrong = 1 - seen[shown] / seen.sum()
        seen[shown] += 1
        earlier[here] += 0.05 * (surprise[here] - earlier[here])
        surprise[here] += 0.3 * (wrong - surprise[here])
        visits[here] += 1
        when.append(here == ODD)
    return visits, np.array(when)


def main(quick=False):
    g = rng(9405)
    moments = 1500 if quick else 6000
    minds = 4 if quick else 20
    cases = {
        "No odd spot": ("none", "surprise", 8, False),
        "Television, static": ("television", "surprise", 8, False),
        "Mirror, not recognised": ("mirror", "surprise", 8, False),
        "Mirror, recognised": ("mirror", "surprise", 8, True),
        "Static, but wants to improve": ("television", "progress", 8, False),
    }
    print(f"Share of the last third of a life spent at one spot out of {SIDE * SIDE}\n")
    share, maps, whole = {}, {}, {}
    for name, (odd, wants, shows, knows) in cases.items():
        runs = [live(odd, wants, moments, g, shows, knows) for _ in range(minds)]
        share[name] = np.mean([r[1][-moments // 3:].mean() for r in runs])
        whole[name] = np.mean([r[1].mean() for r in runs])
        maps[name] = runs[0][0]
        print(f"  {name:30s} {share[name]:6.1%}   (whole life {whole[name]:.1%})")
    print("\nTelevision with only a few pictures, in random order")
    for shows in (1, 2, 3, 8):
        s = np.mean([live("television", "surprise", moments, g, shows)[1][-moments // 3:].mean() for _ in range(minds)])
        print(f"  {shows} picture{'s' if shows > 1 else ''}: {s:.1%} of its time")

    fig = plt.figure(figsize=(7, 8.8))
    grid = fig.add_gridspec(2, 3, height_ratios=[1, 1.5])
    for c, name in enumerate(["No odd spot", "Mirror, not recognised", "Mirror, recognised"]):
        ax = fig.add_subplot(grid[0, c])
        ax.imshow(np.sqrt(maps[name]), cmap="Blues", vmin=0, vmax=np.sqrt(moments * 0.4))
        ax.add_patch(plt.Rectangle((ODD[1] - 0.5, ODD[0] - 0.5), 1, 1, fill=False, ec=ORANGE, lw=2.5))
        blank(ax)
        ax.set_title(name.replace(", ", ",\n"), fontsize=13)
    ax = fig.add_subplot(grid[1, :])
    faint_grid(ax, "x")
    y = np.arange(len(cases))
    ax.barh(y, [100 * v for v in share.values()], color=[SOFT, ORANGE, ORANGE, BLUE, BLUE], height=0.6)
    for i, v in enumerate(share.values()):
        ax.text(100 * v + 1.5, i, f"{v:.0%}", va="center")
    ax.set_yticks(y, [n.replace(", ", ",\n") for n in cases])
    ax.invert_yaxis()
    ax.set_xlim(0, 112)
    ax.set_xlabel("% of the last third of life spent at the odd spot")
    finish(fig, __file__, "Curiosity is trapped by static, and by a mirror, until the mind sees that the mirror is itself")


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 82/05 -v`:

```text
Share of the last third of a life spent at one spot out of 100

  No odd spot                      1.0%   (whole life 1.0%)
  Television, static             100.0%   (whole life 94.8%)
  Mirror, not recognised         100.0%   (whole life 95.1%)
  Mirror, recognised               7.3%   (whole life 6.7%)
  Static, but wants to improve     0.8%   (whole life 0.6%)

Television with only a few pictures, in random order
  1 picture: 1.0% of its time
  2 pictures: 100.0% of its time
  3 pictures: 100.0% of its time
  8 pictures: 100.0% of its time
```

![A mind that goes where it is most surprised, in a house with a television and a mirror](../figures/82_play_strange_worlds/05_the_curious_mind_and_the_mirror.png)

*Limits:* The link to itself was built in or left out by hand. It did not discover itself.

</details>
