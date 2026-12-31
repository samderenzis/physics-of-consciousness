## 80. Play: who am I?

**Status: Speculative.** This is play, marked as such. The physics of curved space is **Established**. Every reading for minds is **Proposed here**.

### Plain summary

Five toys about being somebody.

- **Dream about your dreams for a thousand nights.** A blurry dreamer ends in grey fog. A sharp one ends with one scene for ever. Three glances at the real world in a hundred keep most of it.
- **Fade one person into another.** With few memories, the halfway person is both people. With many, they are neither.
- **A border with no wall.** In space of the right shape you can walk past a point of no return and never see a line. A cord home fails completely just below one exact strength, and works for everyone at it.
- **The half-second ghost.** Let your own touch reach you half a second late and the mind blames somebody else, for about 12 seconds. In a steady beat the ghost hardly appears.
- **Souls in a queue.** If souls are reused and their number is fixed, each has had 11 lives, and the wait between them has shrunk from 5,000 years in 8000 BC to 18 now.

### Core formula

**A border made of shape.** On a surface that curves away from itself everywhere, someone who wanders without aim and has gone a distance $r$ comes back near the start with a chance that falls about as

$$P(\text{home})\sim e^{-r},\qquad\text{until a steady pull home reaches}\quad p=\tfrac12$$

At $p=\tfrac12$ everybody comes home. $r$ is in units of the curving. $p$ is the speed of the pull, and one half is just the speed at which the extra room carries a wanderer outward. **[E]** Both are theorems about such a space. The toy gives 35 % home from two units out, 13 % from three and under 1 % from six.

### What they suggest

- **[P]** **A mind needs very little world, but it needs some (toy 80.1).** Ten glances in a hundred keep the dream well.
- **[P]** **Halfway is overload and not a blend (toy 80.2).** Faded, with 10 or 20 memories each, the middle person has all of both. With 40 each they have about one in eight of either. Swapping cells one by one is harsher: with 20 each, about half come back.
- **[S]** **A point of no return needs no barrier (toy 80.3).** People near death describe a border, being sent back, and sometimes a cord. One shape gives all three. Nothing shows that such a space is involved.
- **[P]** **The ghost can be tried on people (toy 80.4).** Creep the delay in slowly and the ghost stays faint and never leaves. Bring it on at once and it comes, fades, and comes back when the delay is taken away.
- **[P]** **What past-life claims would need (toy 80.5).** If nobody waits more than 16 months between lives, as in the middle case of one collection, at most 16 % of people alive today could have lived before 1850.

### Predictions and falsifiers

- **[P]** **Rhythm hides the ghost.** **Falsifier:** 30 people stroking twice a second, with a half-second delay, feel a presence as often as with uneven strokes.
- **[P]** **A few glances are enough.** **Falsifier:** in people kept from outside input for a day, a look at the world 10 minutes in every hundred doesn't slow the drift at all.
- **[S]** **The cord is all or nothing.** **Falsifier:** in 50 accounts with a cord, it holds some people halfway.

### Evidence for

- **Textbook.** **[E]** Wandering in a space of this kind has a point of no return with no wall.
- **Peer-reviewed.** **[E]** A small delay between a movement and the touch it causes makes one's own touch feel like another's (Blakemore et al. 1999; Blanke et al. 2014).
- **Derived here.** **[P]** The effect of rhythm is this toy's own, and nobody has tried it.

### Criticism

- **[P]** The dreamer is a pile of dots, the memories are random patterns, and a person is more than a store.
- **[P]** The number of souls was picked to fit the largest crowd expected, and early populations are guesses.

### Constraint ledger

| Keeps | Bends | Cost of the bend |
|---|---|---|
| F1 to F6 for toys 1, 2 and 4 | none in toy 3, which is a shape and not a place; F3 or F5 in toy 5, if a soul acts on a body | a trace of the action that nobody has seen |

### In light of the others

**What only this section says.** A border, a point of no return and a cord can all come from one shape, with no wall anywhere.

**What it shares.** Section 17 has the border in people's accounts, and [section 75](75-tunnels-made-of-links.md#75-tunnels-made-of-links) has a passage that closes. Section 38 has the felt presence. [Section 66](66-is-there-such-a-thing-as-death.md#66-is-there-such-a-thing-as-death) weighs the children who tell of another life. Section 55 has minds with little input.

**Where it conflicts.** With nothing, because it claims nothing.

### Toys

| Level | File | What it shows |
|---|---|---|
| 1 | [`01_dreaming_about_dreams.py`](../toys/80_play_who_am_i/01_dreaming_about_dreams.py) | Dream, then dream about the dream, a thousand times. |
| 2 | [`02_fading_one_person_into_another.py`](../toys/80_play_who_am_i/02_fading_one_person_into_another.py) | Fade one person's memories into another's and ask who is halfway. |
| 3 | [`03_a_border_with_no_wall.py`](../toys/80_play_who_am_i/03_a_border_with_no_wall.py) | A point of no return with no wall anywhere, and the cord that beats it. |
| 4 | [`04_the_half_second_ghost.py`](../toys/80_play_who_am_i/04_the_half_second_ghost.py) | Your own touch, half a second late, feels like someone else. |
| 5 | [`05_souls_in_a_queue.py`](../toys/80_play_who_am_i/05_souls_in_a_queue.py) | If souls are reused, how long is the queue? |

<details>
<summary><b>Level 1: <code>01_dreaming_about_dreams.py</code></b> (code, output, figure)</summary>

```python
"""Level 1 - Dream, then dream about the dream, a thousand times.
Status: [Proposed here] for reading it as dreaming; the drift is textbook sampling.

A mind has seen a world, here a face made of dots. Asleep, it makes a new night of dots by
picking from what it remembers. The next night it remembers only the dream. One dreamer copies
sharply, the other a little blurred. A third is blurred too, but gets a few glances at the real
world each day. How much of the world is left, and how few glances are enough?
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, blank, faint_grid, finish  # noqa: E402

DOTS = 300


def world(count, generator):
    """Dots on a face: outline, two eyes, a mouth."""
    part = generator.random(count)
    a = generator.uniform(0, 2 * np.pi, count)
    x, y = np.cos(a), np.sin(a)
    eye = part > 0.5
    left = generator.random(count) < 0.5
    x = np.where(eye, np.where(left, -0.38, 0.38) + 0.13 * np.cos(a), x)
    y = np.where(eye, 0.3 + 0.13 * np.sin(a), y)
    mouth = part > 0.75
    m = generator.uniform(1.15 * np.pi, 1.85 * np.pi, count)
    x = np.where(mouth, 0.55 * np.cos(m), x)
    y = np.where(mouth, 0.05 + 0.6 * np.sin(m), y)
    return np.column_stack([x, y]) + generator.normal(0, 0.012, (count, 2))


def night(memory, blur, glances, generator):
    """One night: a new memory made from the old one, plus a few glances at the real world."""
    dream = memory[generator.integers(0, len(memory), len(memory))]
    dream = np.clip(dream + generator.normal(0, blur, dream.shape), -1.3, 1.3)
    if glances:
        dream[generator.integers(0, len(dream), glances)] = world(glances, generator)
    return dream


def likeness(dream, real):
    """How far the dream still covers the world and only the world, from 0 to 1."""
    d = np.sqrt(((dream[:, None] - real[None]) ** 2).sum(-1))
    covers, belongs = np.mean(d.min(0) < 0.07), np.mean(d.min(1) < 0.07)
    return 2 * covers * belongs / max(covers + belongs, 1e-9)


def main(quick=False):
    g = rng(9201)
    nights = 300 if quick else 1000
    real = world(DOTS, g)
    show = [0, 10, 100, nights]
    dreamers = {"Sharp dreamer": (0.0, 0), "Blurred dreamer": (0.02, 0),
                "Blurred, 9 glances a day": (0.02, 9)}
    kept, curve = {}, {}
    for name, (blur, glances) in dreamers.items():
        memory = real.copy()
        kept[name], curve[name] = [memory], [1.0]
        for n in range(1, nights + 1):
            memory = night(memory, blur, glances, g)
            if n in show:
                kept[name].append(memory)
                curve[name].append(likeness(memory, real))
    print("Likeness to the real world after so many nights\n")
    print("  dreamer                    " + "".join(f"{n:>8d}" for n in show) + "   different dots left")
    for name in dreamers:
        left = len(np.unique(np.round(kept[name][-1], 3), axis=0))
        print(f"  {name:26s} " + "".join(f"{v:8.2f}" for v in curve[name]) + f"   {left:8d}")

    print("\nBlurred dreamer: glances a day needed")
    scan, level = [0, 1, 3, 9, 30, 90], []
    base = np.mean([likeness(g.uniform(-1.3, 1.3, (DOTS, 2)), real) for _ in range(20)])
    for glances in scan:
        memory, late = real.copy(), []
        for n in range(nights):
            memory = night(memory, 0.02, glances, g)
            if n > nights // 2 and n % 10 == 0:
                late.append(likeness(memory, real))
        level.append(np.mean(late))
        print(f"  {glances:3d} of {DOTS} ({glances / DOTS:5.1%}): likeness {level[-1]:.2f}")
    print(f"  dots thrown anywhere: {base:.2f}")

    fig = plt.figure(figsize=(7, 9.4))
    grid = fig.add_gridspec(4, 4, height_ratios=[1, 1, 1, 1.5])
    for r, name in enumerate(dreamers):
        for c, dots in enumerate(kept[name]):
            ax = fig.add_subplot(grid[r, c])
            ax.scatter(*dots.T, s=5, color=[ORANGE, SOFT, BLUE][r], lw=0)
            ax.set_xlim(-1.4, 1.4)
            ax.set_ylim(-1.4, 1.4)
            ax.set_aspect("equal")
            blank(ax)
            if r == 0:
                ax.set_title(f"night {show[c]}", fontsize=12)
            if c == 0:
                ax.text(-1.4, -1.75, name, fontsize=12)
    ax = fig.add_subplot(grid[3, :])
    faint_grid(ax)
    ax.plot(range(len(scan)), level, "o-", color=BLUE, ms=8)
    ax.axhline(base, color=SOFT, ls="--", lw=1.2)
    ax.text(5, base - 0.09, "dots thrown anywhere", color=SOFT, ha="right")
    ax.set_xticks(range(len(scan)), [f"{100 * s / DOTS:.1f} %" for s in scan])
    ax.set_ylim(0, 1)
    ax.set_xlabel("Share of each day's memory taken from the real world")
    ax.set_title("How much of the world is kept (1 = all)")
    finish(fig, __file__, "A mind that only dreams of its dreams ends in fog, or in one scene for ever")


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 80/01 -v`:

```text
Likeness to the real world after so many nights

  dreamer                           0      10     100    1000   different dots left
  Sharp dreamer                  1.00    0.83    0.20    0.02          1
  Blurred dreamer                1.00    0.72    0.17    0.14        300
  Blurred, 9 glances a day       1.00    0.73    0.69    0.69        300

Blurred dreamer: glances a day needed
    0 of 300 ( 0.0%): likeness 0.15
    1 of 300 ( 0.3%): likeness 0.28
    3 of 300 ( 1.0%): likeness 0.40
    9 of 300 ( 3.0%): likeness 0.61
   30 of 300 (10.0%): likeness 0.82
   90 of 300 (30.0%): likeness 0.93
  dots thrown anywhere: 0.28
```

![Dream, then dream about the dream, a thousand times](../figures/80_play_who_am_i/01_dreaming_about_dreams.png)

*Limits:* The dreamer is a pile of dots that copies itself, not a brain.

</details>

<details>
<summary><b>Level 2: <code>02_fading_one_person_into_another.py</code></b> (code, output, figure)</summary>

```python
"""Level 2 - Fade one person's memories into another's and ask who is halfway.
Status: [Proposed here] for reading it as a person; the memory is a standard Hopfield net.

Two people are two sets of memories, each held in the links between 400 cells. Mix the links:
80 % the first person and 20 % the second, then half and half, and so on. At each mix, hint at a
memory of each person and see whether it comes back whole.

A second way of getting there replaces whole cells, one after another, instead of fading. Then
each person is asked only about the cells that are still theirs.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng  # noqa: E402
from _weird import BLUE, ORANGE, faint_grid, finish  # noqa: E402


def person(memories, cells, generator):
    """A life: random memories, and the links that hold them."""
    life = generator.choice([-1.0, 1.0], (memories, cells))
    links = life.T @ life          # whole numbers, so a cell pulled equally both ways is exactly level
    np.fill_diagonal(links, 0)
    return life, links


def comes_back(links, life, own, hints, generator):
    """Share of hinted memories that return whole (95 % of one's own cells right), 10 % of the hint wrong."""
    if own.sum() < 0.05 * len(own):
        return 0.0
    pick = generator.integers(0, len(life), hints)
    state = life[pick] * np.where(generator.random((hints, life.shape[1])) < 0.10, -1, 1)
    for _ in range(25):
        pull = state @ links.T
        new = np.where(pull == 0, state, np.sign(pull))
        half = generator.random(state.shape) < 0.5
        state = np.where(half, new, state)
    same = (state == life[pick])[:, own].mean(1)
    return float(np.mean(same > 0.95))


def journey(memories, how, cells, trials, mixes, generator):
    """Recall of both people along the way from the first to the second."""
    out = np.zeros((len(mixes), 2))
    for _ in range(trials):
        a, wa = person(memories, cells, generator)
        b, wb = person(memories, cells, generator)
        order = generator.permutation(cells)
        for i, m in enumerate(mixes):
            mine = theirs = np.ones(cells, bool)
            if how == "fade":
                steps = len(mixes) - 1         # whole steps of the fade, to keep the links whole numbers
                links = (steps - i) * wa + i * wb
            else:
                swapped = np.zeros(cells, bool)
                swapped[order[:int(round(m * cells))]] = True
                links = np.where(swapped[:, None], wb, wa)
                mine, theirs = ~swapped, swapped
            out[i] += [comes_back(links, a, mine, 40, generator), comes_back(links, b, theirs, 40, generator)]
    return out / trials


def main(quick=False):
    g = rng(9202)
    cells = 200 if quick else 400
    trials = 3 if quick else 10
    mixes = np.linspace(0, 1, 21)
    lives = {"thin": cells // 40, "medium": int(cells * 0.05), "rich": int(cells * 0.10)}
    results = {}
    print(f"{cells} cells. Share of hinted memories that come back whole, at the halfway point\n")
    print("  life      memories each   way        first person   second person")
    for how in ("fade", "swap cells"):
        for name, count in lives.items():
            r = journey(count, how, cells, trials, mixes, g)
            results[(how, name)] = r
            print(f"  {name:8s}  {count:8d}        {how:10s} {r[10, 0]:10.0%}   {r[10, 1]:12.0%}")
    rich = results[("fade", "rich")]
    empty = mixes[(rich.max(1) < 0.5)]
    if len(empty):
        print(f"\n  rich lives, fading: neither person answers half their hints from "
              f"{empty.min():.0%} to {empty.max():.0%} of the way")

    fig, axes = plt.subplots(3, 1, figsize=(7, 9.2), sharex=True)
    titles = {"thin": "Few memories: halfway is both people",
              "medium": "More memories", "rich": "Many memories: halfway is nobody"}
    for ax, name in zip(axes, lives):
        r = 100 * results[("fade", name)]
        faint_grid(ax)
        ax.fill_between(100 * mixes, r.max(1), color="#f1f1f1", lw=0)
        ax.plot(100 * mixes, r[:, 0], color=BLUE, lw=3)
        ax.plot(100 * mixes, r[:, 1], color=ORANGE, lw=3)
        ax.set_ylim(-3, 108)
        ax.set_title(f"{titles[name]} ({lives[name]} each)")
        ax.set_ylabel("memories kept, %")
    axes[2].text(3, 70, "first person", color="#191919")
    axes[2].text(97, 70, "second person", color="#191919", ha="right")
    axes[2].set_xlabel("How far the first person has faded into the second, %")
    finish(fig, __file__, "Fade one person into another: with thin lives halfway is both, with rich lives it is nobody")


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 80/02 -v`:

```text
400 cells. Share of hinted memories that come back whole, at the halfway point

  life      memories each   way        first person   second person
  thin            10        fade             100%           100%
  medium          20        fade             100%           100%
  rich            40        fade              11%            14%
  thin            10        swap cells        99%           100%
  medium          20        swap cells        43%            48%
  rich            40        swap cells         0%             1%

  rich lives, fading: neither person answers half their hints from 50% to 50% of the way
```

![Fade one person's memories into another's and ask who is halfway](../figures/80_play_who_am_i/02_fading_one_person_into_another.png)

*Limits:* Memories here are random patterns in a simple network. A person is more than a store.

</details>

<details>
<summary><b>Level 3: <code>03_a_border_with_no_wall.py</code></b> (code, output, figure)</summary>

```python
"""Level 3 - A point of no return with no wall anywhere, and the cord that beats it.
Status: [Speculative] as a picture of the border some near-death reports describe; the
mathematics of wandering in curved space is textbook.

People who come back often say there was a border. Suppose it is not a wall but a shape. In flat
space a wanderer always comes home in the end. In space curved like a saddle everywhere, there is
so much more room further out that most who go far never find the way back, though nothing stops
them. Seen from outside the whole of that space fits in a disc, and its rim is never reached.

The toy then ties a cord to the wanderer, a steady pull towards home, and asks how strong
it has to be. Distances are in units of the curvature of the space.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scipy.integrate import quad  # noqa: E402

from _common import np, plt, quick_flag, rng  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, blank, faint_grid, finish  # noqa: E402

HOME = 1.0


def return_chance(depth, cord):
    """Exact chance of coming home from `depth` with a pull `cord` towards home."""
    if cord >= 0.5:
        return 1.0

    def weight(r):
        return 2 * np.exp((2 * cord - 1) * r) / (1 - np.exp(-2 * r))
    return quad(weight, depth, np.inf)[0] / quad(weight, HOME, np.inf)[0]


def wander(depth, cord, walkers, moments, generator, step=0.005, keep=0):
    """Random walks in the disc picture. Returns who came home, and some paths."""
    radius = np.tanh(depth / 2)
    a = generator.uniform(0, 2 * np.pi, walkers)
    z = radius * np.exp(1j * a)
    home = np.zeros(walkers, bool)
    paths = [z[:keep].copy()]
    edge = np.tanh(HOME / 2)
    for _ in range(moments):
        scale = (1 - np.abs(z) ** 2) / 2
        push = (generator.normal(size=walkers) + 1j * generator.normal(size=walkers)) * np.sqrt(step)
        move = scale * (push - cord * step * z / np.maximum(np.abs(z), 1e-9))
        z = np.where(home, z, z + move)
        far = np.abs(z)
        z = np.where(far > 1 - 1e-9, z / far * (1 - 1e-9), z)
        home |= np.abs(z) < edge
        if keep:
            paths.append(z[:keep].copy())
    return home, np.array(paths)


def main(quick=False):
    g = rng(9203)
    walkers = 800 if quick else 4000
    moments = 3000 if quick else 9000
    print("Chance of coming home, starting this far out\n")
    print("  depth   curved space (exact)   curved (walked)   flat space")
    for depth in (1.5, 2, 3, 4, 6):
        home, _ = wander(depth, 0.0, walkers, moments, g)
        print(f"  {depth:5.1f}   {return_chance(depth, 0):14.1%}   {home.mean():18.1%}         100 % in the end")
    cords = np.round(np.arange(0, 0.71, 0.05), 2)
    lines = {d: [return_chance(d, c) for c in cords] for d in (3, 6, 12)}
    print("\nWith a cord pulling home\n  pull    from 3 out   from 6 out   from 12 out")
    for i, c in enumerate(cords):
        print(f"  {c:.2f}   " + "".join(f"{lines[d][i]:10.1%}   " for d in lines))
    print("\n  the pull that matters is 0.50: exactly the outward drift that the extra room gives far from home")

    home, paths = wander(3, 0.0, 26, 2500, g, step=0.01, keep=26)
    fig = plt.figure(figsize=(7, 10))
    grid = fig.add_gridspec(2, 1, height_ratios=[1.6, 1])
    ax = fig.add_subplot(grid[0])
    ax.add_patch(plt.Circle((0, 0), 1, fc="#fafafa", ec=SOFT, lw=1.5))
    for k in np.argsort(home, kind="stable"):
        ax.plot(paths[:, k].real, paths[:, k].imag, lw=1.0, color=ORANGE if home[k] else BLUE,
                alpha=0.9 if home[k] else 0.55)
    ax.add_patch(plt.Circle((0, 0), np.tanh(HOME / 2), fc="white", ec=ORANGE, lw=2))
    ax.text(0, 0, "home", ha="center", va="center", fontsize=15)
    ax.set_xlim(-1.03, 1.03)
    ax.set_ylim(-1.03, 1.03)
    ax.set_aspect("equal")
    blank(ax)
    ax.set_title(f"26 wanderers with no cord: {int(home.sum())} came home (orange)")
    ax2 = fig.add_subplot(grid[1])
    faint_grid(ax2)
    for (d, line), colour in zip(lines.items(), ("#9dc8f7", "#519ced", "#1757ac")):
        ax2.plot(cords, [100 * v for v in line], "o-", color=colour, ms=6, label=f"from {d} out")
    ax2.axvline(0.5, color=SOFT, ls="--", lw=1.2)
    ax2.legend(loc="center left")
    ax2.set_ylim(-3, 108)
    ax2.set_xlabel("Strength of the cord pulling home")
    ax2.set_title("How many come home, %")
    finish(fig, __file__, "A point of no return with no wall: the space itself loses you, until the cord is strong enough")


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 80/03 -v`:

```text
Chance of coming home, starting this far out

  depth   curved space (exact)   curved (walked)   flat space
    1.5            58.8%                56.2%         100 % in the end
    2.0            35.3%                34.1%         100 % in the end
    3.0            12.9%                12.8%         100 % in the end
    4.0             4.7%                 4.3%         100 % in the end
    6.0             0.6%                 0.4%         100 % in the end

With a cord pulling home
  pull    from 3 out   from 6 out   from 12 out
  0.00        12.9%         0.6%         0.0%   
  0.05        15.8%         1.1%         0.0%   
  0.10        19.4%         1.8%         0.0%   
  0.15        23.8%         2.9%         0.0%   
  0.20        29.1%         4.8%         0.1%   
  0.25        35.8%         8.0%         0.4%   
  0.30        43.9%        13.2%         1.2%   
  0.35        53.9%        21.9%         3.6%   
  0.40        66.2%        36.3%        10.9%   
  0.45        81.3%        60.2%        33.1%   
  0.50       100.0%       100.0%       100.0%   
  0.55       100.0%       100.0%       100.0%   
  0.60       100.0%       100.0%       100.0%   
  0.65       100.0%       100.0%       100.0%   
  0.70       100.0%       100.0%       100.0%   

  the pull that matters is 0.50: exactly the outward drift that the extra room gives far from home
```

![A point of no return with no wall anywhere, and the cord that beats it](../figures/80_play_who_am_i/03_a_border_with_no_wall.png)

*Limits:* Nothing shows that near-death experiences happen in a curved space.

</details>

<details>
<summary><b>Level 4: <code>04_the_half_second_ghost.py</code></b> (code, output, figure)</summary>

```python
"""Level 4 - Your own touch, half a second late, feels like someone else.
Status: [Contested] that this is how a felt presence arises; the delay effects are measured.

A hand strokes; a moment later the touch arrives. The mind learns to expect the touch from the
stroke and takes it away. What it cannot explain is felt as somebody else. The toy delays the
touch by half a second: all at once, creeping in slowly, or by a different random amount every
second. Then it takes the delay away again.

Real people find their own touch more ticklish when it is delayed (Blakemore, Frith and Wolpert
1999), can feel a presence behind them in a similar set-up (Blanke and others 2014), and after getting
used to a delay may feel the effect came before the act (Stetson and others 2006).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng  # noqa: E402
from _weird import AQUA, BLUE, ORANGE, SOFT, faint_grid, finish  # noqa: E402

TICK = 0.05          # seconds
LAGS = 24            # the mind looks back 1.2 seconds
LEARN = 0.004


def run(stroke, delay, generator):
    """Learn to expect the touch. Returns the unexplained share and the delay the mind expects."""
    n = len(stroke)
    expect = np.zeros(LAGS)
    expect[0] = 1.0
    late = np.arange(n) - delay
    low = np.clip(np.floor(late).astype(int), 0, n - 1)
    high = np.clip(low + 1, 0, n - 1)
    part = late - np.floor(late)
    touch = (1 - part) * stroke[low] + part * stroke[high] + generator.normal(0, 0.1, n)
    odd, believed = np.zeros(n), np.zeros(n)
    for t in range(LAGS, n):
        recent = stroke[t - LAGS + 1:t + 1][::-1]
        error = touch[t] - expect @ recent
        expect += LEARN * error * recent
        odd[t] = error ** 2
        believed[t] = np.argmax(np.abs(expect))
    window = np.ones(100) / 100
    share = np.convolve(odd, window, "same") / np.maximum(np.convolve(touch ** 2, window, "same"), 1e-9)
    return share, believed * TICK


def main(quick=False):
    g = rng(9204)
    phase = 2400 if quick else 4800
    n = 3 * phase
    minutes = np.arange(n) * TICK / 60
    on, off = phase, 2 * phase
    half = 0.5 / TICK
    free = g.normal(0, 1, n)
    beat = np.sqrt(2) * np.sin(2 * np.pi * np.arange(n) * TICK / 0.5 + np.repeat(g.uniform(0, 6.28, n // 1200 + 1), 1200)[:n])

    sudden = np.where((np.arange(n) >= on) & (np.arange(n) < off), half, 0.0)
    creep = np.interp(np.arange(n), [on, off], [0, half])
    jitter = np.where((np.arange(n) >= on) & (np.arange(n) < off),
                      np.repeat(g.uniform(0, 1.0 / TICK, n // 20 + 1), 20)[:n], 0.0)
    cases = {"All at once": (free, sudden), "Creeping in": (free, creep),
             "Random every second": (free, jitter), "All at once, but stroking twice a second": (beat, sudden)}
    out = {}
    print("Share of the touch the mind cannot explain (0 = all mine, 1 or more = someone else)\n")
    print("  delay                                      before   worst   end of the delay   worst after it is removed")
    for name, (stroke, delay) in cases.items():
        share, believed = run(stroke, delay, g)
        out[name] = share, believed
        print(f"  {name:41s}  {share[on - 600:on - 200].mean():5.2f}   {share[on:off - 60].max():5.2f}   "
              f"{share[off - 600:off - 200].mean():10.2f}   {share[off + 60:off + 900].max():16.2f}")
    share, believed = out["All at once"]
    print(f"\n  just after the delay is removed the mind still expects the touch {believed[off + 20]:.2f} s after")
    print(f"  the stroke, so a touch that is on time feels {believed[off + 20]:.2f} s too early")
    lonely = share[on:off] > 0.5
    print(f"  the sudden ghost lasts about {lonely.sum() * TICK:.0f} seconds")

    print("\nA steady rhythm and a sudden half-second delay: worst share, by the time between strokes")
    for period in (0.25, 0.4, 0.5, 0.6, 0.75, 1.0):
        wave = np.sqrt(2) * np.sin(2 * np.pi * np.arange(n) * TICK / period + 0.4)
        s, _ = run(wave, sudden, g)
        print(f"  {period:.2f} s: {s[on:off - 60].max():.2f}")

    fig, axes = plt.subplots(4, 1, figsize=(7, 10), sharex=True, sharey=True)
    for ax, (name, (share, _)), colour in zip(axes, out.items(), (ORANGE, BLUE, ORANGE, AQUA)):
        faint_grid(ax)
        ax.axvspan(minutes[on], minutes[off], color="#f3f3f3", lw=0)
        ax.fill_between(minutes[60:-60], share[60:-60], color=colour, lw=0, alpha=0.9)
        ax.set_ylim(0, 2.2)
        ax.set_yticks([0, 1, 2])
        ax.set_title(name)
    axes[0].text((minutes[on] + minutes[off]) / 2, 1.8, "touch arrives late", ha="center", color=SOFT)
    axes[0].text(minutes[off] + 0.1, 1.8, "on time again", color=SOFT)
    axes[-1].set_xlabel("Minutes")
    fig.supylabel("How much feels like someone else", fontsize=13)
    finish(fig, __file__, "Delay your own touch and a ghost appears. It comes back when the delay is taken away")


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 80/04 -v`:

```text
Share of the touch the mind cannot explain (0 = all mine, 1 or more = someone else)

  delay                                      before   worst   end of the delay   worst after it is removed
  All at once                                 0.01    1.37         0.01               1.29
  Creeping in                                 0.01    0.57         0.29               0.23
  Random every second                         0.01    1.72         0.95               0.63
  All at once, but stroking twice a second    0.01    0.25         0.01               0.02

  just after the delay is removed the mind still expects the touch 0.50 s after
  the stroke, so a touch that is on time feels 0.50 s too early
  the sudden ghost lasts about 12 seconds

A steady rhythm and a sudden half-second delay: worst share, by the time between strokes
  0.25 s: 0.02
  0.40 s: 0.23
  0.50 s: 0.01
  0.60 s: 0.12
  0.75 s: 0.33
  1.00 s: 0.43
```

![Your own touch, half a second late, feels like someone else](../figures/80_play_who_am_i/04_the_half_second_ghost.png)

*Limits:* The mind here is a simple learner. The delay effects in people are real; the rhythm result is only this toy's.

</details>

<details>
<summary><b>Level 5: <code>05_souls_in_a_queue.py</code></b> (code, output, figure)</summary>

```python
"""Level 5 - If souls are reused, how long is the queue?
Status: [Speculative] arithmetic on an idea found in many traditions, not support for it.

Births and populations are the Population Reference Bureau's estimates (2022), which put about 117
billion people ever born. The far past in that table is mostly guesswork.

First case: a fixed number of souls, made at the start, just enough for the largest crowd the
United Nations expects (10.3 billion, in the 2080s). Everyone not alive is waiting. Second case:
nobody waits longer than the 16 months that is the middle value in collected cases of children
who say they remember a life (Haraldsson and others 2000, as reported by the Psi Encyclopedia). Then new souls have
to be made as the crowd grows.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, faint_grid, finish  # noqa: E402

# year, people alive, births per 1,000 a year (Population Reference Bureau, 2022)
TABLE = [(-50000, 2.0e6, 80), (-8000, 5.0e6, 80), (1, 3.0e8, 80), (1200, 4.5e8, 60),
         (1650, 5.0e8, 60), (1750, 7.95e8, 50), (1850, 1.265e9, 40), (1900, 1.656e9, 40),
         (1950, 2.499e9, 34.5), (2000, 6.149e9, 22), (2022, 7.9635e9, 17), (2050, 9.752e9, 14)]
EVER_BORN = 117.02e9
PEAK = 10.3e9
GAP_YEARS = 16 / 12


def births_line(rows):
    """Births a year for every year from the table, growing smoothly between its rows, and their sum."""
    years = np.arange(rows[0][0], 2101)
    rate = np.exp(np.interp(years, [r[0] for r in rows], [np.log(r[1] * r[2] / 1000) for r in rows]))
    return years, rate, np.cumsum(rate)


def queue_wait(year, alive, lines):
    """Years until everyone ahead in the queue has been born, first come first served."""
    years, rate, total = lines
    start = np.searchsorted(years, year)
    ahead = PEAK - alive
    end = np.searchsorted(total, total[start] + ahead)
    if end >= len(years):
        return ahead / rate[-1]
    return float(years[end] - year)


def main(quick=False):
    rows = [r for r in TABLE if r[0] in (-50000, 1, 1850, 2022)] if quick else TABLE
    lines = births_line(TABLE)
    print(f"Fixed stock of {PEAK / 1e9:.1f} billion souls: {EVER_BORN / PEAK:.1f} lives each so far, on average\n")
    print("  year      alive (millions)   births a year (millions)   wait for the next life (years)")
    years, waits = [], []
    for year, alive, rate in rows:
        births = alive * rate / 1000
        wait = queue_wait(year, alive, lines)
        years.append(year)
        waits.append(wait)
        print(f"  {year:7d}   {alive / 1e6:12.0f}   {births / 1e6:18.1f}   {wait:22.0f}")

    now = next(r for r in TABLE if r[0] == 2022)
    stock_now = now[1] * (1 + now[2] / 1000 * GAP_YEARS)
    print(f"\nIf nobody waits longer than {GAP_YEARS * 12:.0f} months instead")
    print("  a life before    people alive today who could have had one, at most")
    share = {}
    for year, alive, rate in TABLE:
        if year in (1, 1200, 1750, 1850, 1900, 1950, 2000):
            share[year] = alive * (1 + rate / 1000 * GAP_YEARS) / stock_now
            print(f"  {year:8d}        {share[year]:8.0%}")

    fig, (a, b) = plt.subplots(2, 1, figsize=(7, 8.8))
    faint_grid(a)
    x = np.arange(len(years))
    a.plot(x, waits, "o-", color=ORANGE, ms=8)
    a.set_yscale("log")
    names = [f"{-y:,} BC" if y < 0 else str(y) for y in years]
    a.set_xticks(x, names, rotation=45, ha="right")
    a.set_yticks([10, 100, 1000, 10000], ["10", "100", "1,000", "10,000"])
    for i in (0, years.index(1), years.index(2022)):
        a.annotate(f"{waits[i]:,.0f} years", (x[i], waits[i]), (8, 6), textcoords="offset points")
    a.set_ylim(2, max(waits) * 4)
    a.set_title("Fixed number of souls: years to the next life")
    b.bar(range(len(share)), [100 * v for v in share.values()], color=BLUE, width=0.62)
    for i, v in enumerate(share.values()):
        b.text(i, 100 * v + 2, f"{v:.0%}", ha="center")
    b.set_xticks(range(len(share)), [str(y) for y in share])
    b.set_yticks([])
    b.spines["left"].set_visible(False)
    b.set_ylim(0, 92)
    b.set_title("Short waits: people today who could have lived before...")
    fig.text(0.02, 0.005, "Populations: Population Reference Bureau 2022. Early figures are guesses.",
             fontsize=10, color=SOFT)
    finish(fig, __file__, "Reused souls would once have waited thousands of years. The queue is now 18 years and shrinking")


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 80/05 -v`:

```text
Fixed stock of 10.3 billion souls: 11.4 lives each so far, on average

  year      alive (millions)   births a year (millions)   wait for the next life (years)
   -50000              2                  0.2                    40208
    -8000              5                  0.4                     5181
        1            300                 24.0                      409
     1200            450                 27.0                      351
     1650            500                 30.0                      233
     1750            795                 39.8                      180
     1850           1265                 50.6                      125
     1900           1656                 66.2                       96
     1950           2499                 86.2                       68
     2000           6149                135.3                       31
     2022           7964                135.4                       18
     2050           9752                136.5                        5

If nobody waits longer than 16 months instead
  a life before    people alive today who could have had one, at most
         1              4%
      1200              6%
      1750             10%
      1850             16%
      1900             21%
      1950             32%
      2000             78%
```

![If souls are reused, how long is the queue?](../figures/80_play_who_am_i/05_souls_in_a_queue.png)

*Limits:* Early populations are guesses, and the number of souls was simply picked to fit the largest crowd expected.

</details>
