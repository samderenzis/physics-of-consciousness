## 79. Play: time and fate

**Status: Speculative.** This is play, marked as such. The mathematics is **Established** where it is named. Every reading for minds is **Proposed here**. No toy in sections 79 to 82 is evidence about a real mind.

### Plain summary

Twenty strange ideas were built just to see what they would do. The guess for each was written down before anything ran: six were right, eleven partly, three wrong. This section and the next three hold them, five to each.

These five are about time.

- **Can you be told your whole future?** Hearing it changes you. Still, 64 % of made-up people have a fortune that stays true once told. Leave one choice unsaid and nearly everyone has one.
- **What if the end is already fixed?** Then a late poke changes the *past*. It moved 11.6 % of a crowd before it happened and 0.1 % after.
- **Shuffle a mind's moments like cards.** They can say what order they go in, 97 % right. They can say which way time ran only if the mind forgets slowly.
- **Live one day for ever.** A few chalk marks on the wall hardly help, unless the day answers back.
- **Everyone is one mind, going back and forth.** Cut across it and you see a crowd. Somebody inside could still count how many minds there really are.

### Core formula

**A fortune that stays true.** A fortune $f$ told to you leads to a life $F(f)$. It is true if telling it changes nothing:

$$F(f)=f$$

- $f$: everything that is said to you. $F$: what you then do.

For a reaction with no pattern at all, the chance that at least one such fortune exists is $1-1/e=0.632$, or 63.2 %. **[E]** That is a theorem, and the toy gives 64 %.

### What they suggest

- **[P]** **What is left unsaid matters (toy 79.1).** One contrary habit, always doing the opposite of what was said about one thing, ruins every full fortune. One gap in the telling saves nearly all of them. So a fair test of a fortune-teller asks first what was left out.
- **[S]** **A fixed end (toy 79.2)** is L. S. Schulman's idea. In an ordinary universe nothing ever changed before the poke. Ours shows no sign of a fixed end.
- **[P]** **Slow forgetting points the arrow (toy 79.3).** A mind that only churns gives a coin toss for the direction of time. One that fades slowly gives 99 %. One that forgets everything at once loses even the order.
- **[P]** **Memory is worth little in a silent world (toy 79.4).** Ten chalk marks cut a 100-day wait to 91, and a perfect memory to 50. When the day gives clues, room for two digits cuts 1,000 days to 18.
- **[S]** **You could count the one mind (toy 79.5).** People living forwards minus people living backwards is always the number of hidden minds. Nobody is seen living backwards, so by this count there are as many minds as people.

### Predictions and falsifiers

- **[P]** **The arrow comes from fading.** **Falsifier:** in 20 people with no fading trace of recent moments, the past is still put in the right order as well as before.
- **[P]** **Fortunes fail on contrary people.** **Falsifier:** of 100 people told one specific forecast about themselves, the contrary ones make it true as often as the rest.
- **[S]** **A fixed end.** **Falsifier:** not yet testable, because no sign of such an end is known.

### Evidence for

- **Textbook.** **[E]** The 63.2 % is a known result about random maps.
- **Derived here.** **[P]** The other figures come from the toys and hold for the toys.

### Criticism

- **[P]** The people here are tables of numbers. A true fortune exists for most of them, and nothing says that anyone could find it.
- **[P]** One simple rule was used to guess the direction of time. A cleverer reader might do better.

### Constraint ledger

| Keeps | Bends | Cost of the bend |
|---|---|---|
| F1 to F6 for toys 1, 3 and 4 | F1 and F2 in toy 2, and whatever makes people age one way in toy 5 | a cause that comes after its effect, and people who live backwards, neither of which has ever been seen |

### In light of the others

**What only this section says.** What was left unsaid decides whether a foretelling can come true.

**What it shares.** Section 32 asks what it would take to witness the future. Section 50 traces things backwards, and slow forgetting is what makes that possible. [Section 77](77-a-coin-and-its-watcher.md#77-one-coin-flip-followed-all-the-way) is a fortune one bit long.

**Where it conflicts.** With nothing, because it claims nothing.

### Toys

| Level | File | What it shows |
|---|---|---|
| 1 | [`01_a_fortune_you_can_be_told.py`](../toys/79_play_time_and_fate/01_a_fortune_you_can_be_told.py) | A fortune that stays true after you have heard it. |
| 2 | [`02_a_universe_with_an_end.py`](../toys/79_play_time_and_fate/02_a_universe_with_an_end.py) | Poke a universe whose end is already fixed. |
| 3 | [`03_shuffled_moments.py`](../toys/79_play_time_and_fate/03_shuffled_moments.py) | Shuffle a mind's moments like cards, and ask them what order they go in. |
| 4 | [`04_the_same_day_for_ever.py`](../toys/79_play_time_and_fate/04_the_same_day_for_ever.py) | The same day for ever, forgetting every night. |
| 5 | [`05_one_mind_going_back_and_forth.py`](../toys/79_play_time_and_fate/05_one_mind_going_back_and_forth.py) | Everyone is one mind, going back and forth in time. |

<details>
<summary><b>Level 1: <code>01_a_fortune_you_can_be_told.py</code></b> (code, output, figure)</summary>

```python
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
```

Output of `python run_toys.py 79/01 -v`:

```text
A life of 10 yes-or-no choices, 1024 possible fortunes, 1500 people

  choice hangs on   have a true fortune   true ones each   settles when told and retold
          1 items            70.8%                 0.96                67.7%
          2 items            56.6%                 1.05                36.8%
          3 items            55.3%                 1.04                16.6%
          5 items            57.5%                 1.00                 5.4%
         10 items            63.5%                 1.02                 3.9%

  theory for a reaction with no pattern: 1 - 1/e = 63.2%
  with one contrary habit: 0.0%

A life of 8 choices, some left unsaid
  0 unsaid: 64.4% have a true fortune
  1 unsaid: 100.0% have a true fortune
  2 unsaid: 100.0% have a true fortune

  the same with one unsaid, when each choice hangs on only a few items
  1 items: 96.2%
  2 items: 94.4%
  3 items: 98.8%
```

![A fortune that stays true after you have heard it](../figures/79_play_time_and_fate/01_a_fortune_you_can_be_told.png)

*Limits:* It says a true fortune exists. It says nothing about anyone being able to find it.

</details>

<details>
<summary><b>Level 2: <code>02_a_universe_with_an_end.py</code></b> (code, output, figure)</summary>

```python
"""Level 2 - Poke a universe whose end is already fixed.
Status: [Speculative] a universe tidy at both ends; after an idea of L. S. Schulman (1999).

Walkers wander at random round a ring. All start in one place. In the second universe all of
them must also finish in one place, so only the histories that do so count. The sums are
exact: p(t, x) is proportional to [what the start allows] times [what the end allows].

A poke is one extra shuffle at a chosen moment. The toy compares the whole history with and
without the poke, and asks at which times the two differ.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, finish  # noqa: E402

RING = 60


def stepper(spread):
    """One moment of wandering: a smooth random step round the ring."""
    d = np.arange(RING)
    d = np.minimum(d, RING - d)
    kernel = np.exp(-d ** 2 / (2 * spread ** 2))
    kernel /= kernel.sum()
    return np.array([np.roll(kernel, i) for i in range(RING)])


def history(moments, poke_at, fixed_end, wander, poke):
    """Where the crowd is at every moment, exactly."""
    steps = [wander] * moments
    if poke_at is not None:
        steps[poke_at] = wander @ poke
    ahead = np.zeros((moments + 1, RING))
    ahead[0, RING // 2] = 1
    for t in range(moments):
        ahead[t + 1] = ahead[t] @ steps[t]
    back = np.ones((moments + 1, RING))
    if fixed_end:
        back[moments] = 0
        back[moments, RING // 2] = 1
        for t in range(moments - 1, -1, -1):
            back[t] = steps[t] @ back[t + 1]
            back[t] /= back[t].max()
    p = ahead * back
    return p / p.sum(axis=1, keepdims=True)


def change(before, after):
    """Share of the crowd that is somewhere else, at each moment."""
    return 0.5 * np.abs(before - after).sum(axis=1)


def main(quick=False):
    moments = 200 if quick else 400
    wander = stepper(1.6)
    poke = stepper(9.0)
    pokes = {"early": moments // 8, "middle": moments // 2, "late": moments - moments // 8}
    results = {}
    for fixed_end in (False, True):
        plain = history(moments, None, fixed_end, wander, poke)
        print("Universe with a fixed end" if fixed_end else "\nOrdinary universe, tidy start only")
        print("  poke      changed before the poke   changed after the poke   (most of the crowd moved, %)")
        for name, at in pokes.items():
            d = change(plain, history(moments, at, fixed_end, wander, poke))
            results[(fixed_end, name)] = d
            print(f"  {name:7s}  {100 * d[:at + 1].max():16.2f}   {100 * d[at + 1:].max():22.2f}")
        results[(fixed_end, "plain")] = plain

    fig, axes = plt.subplots(4, 1, figsize=(7, 10), height_ratios=[1.5, 1, 1, 1], sharex=True)
    axes[0].imshow(results[(True, "plain")].T ** 0.5, aspect="auto", cmap="Blues", origin="lower",
                   extent=(0, 100, 0, 1))
    axes[0].set_yticks([])
    axes[0].set_title("A crowd that starts together and must end together")
    for ax, (name, at) in zip(axes[1:], pokes.items()):
        x = 100 * np.arange(moments + 1) / moments
        two = 100 * results[(True, name)]
        one = 100 * results[(False, name)]
        ax.fill_between(x, two, color=ORANGE, alpha=0.9, lw=0, label="end fixed")
        ax.plot(x, one, color=BLUE, label="ordinary universe")
        ax.axvline(100 * at / moments, color=SOFT, ls="--")
        ax.set_ylim(0, 48)
        ax.text(100 * at / moments + (1.5 if name != "late" else -1.5), 40, "poke",
                ha="left" if name != "late" else "right", color=SOFT)
        ax.set_title(f"{name.capitalize()} poke: % of the crowd moved")
    axes[1].legend(loc="center right")
    axes[-1].set_xlabel("Time, % of the universe's life")
    finish(fig, __file__, "If the end of the universe is fixed, a late poke changes the past instead of the future")


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 79/02 -v`:

```text

Ordinary universe, tidy start only
  poke      changed before the poke   changed after the poke   (most of the crowd moved, %)
  early                0.00                    11.47
  middle               0.00                     1.35
  late                 0.00                     0.16
Universe with a fixed end
  poke      changed before the poke   changed after the poke   (most of the crowd moved, %)
  early                0.11                    11.38
  middle               1.35                     1.33
  late                11.57                     0.11
```

![Poke a universe whose end is already fixed](../figures/79_play_time_and_fate/02_a_universe_with_an_end.png)

*Limits:* Our universe shows no sign of a fixed end. The idea is L. S. Schulman's; the toy only redraws it.

</details>

<details>
<summary><b>Level 3: <code>03_shuffled_moments.py</code></b> (code, output, figure)</summary>

```python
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
```

Output of `python run_toys.py 79/03 -v`:

```text
200 minds of each kind, 150 shuffled moments each

  mind                          order found   direction right
  Churns, nothing comes in           97.1%            50.0%
  Struck, forgets slowly             96.7%            99.0%
  Struck, forgets at once             1.3%            50.0%

  by luck the order would be 1.3% right and the direction 50 %
```

![Shuffle a mind's moments like cards, and ask them what order they go in](../figures/79_play_time_and_fate/03_shuffled_moments.png)

*Limits:* One simple rule was used to guess the direction. A cleverer reader might do better on the churning mind.

</details>

<details>
<summary><b>Level 4: <code>04_the_same_day_for_ever.py</code></b> (code, output, figure)</summary>

```python
"""Level 4 - The same day for ever, forgetting every night.
Status: [Proposed here]

One day repeats until the right door is opened. There are 100 doors and one try a day. The
sleeper forgets everything each night, but the wall keeps chalk marks: a number that can take
M values. The best plan found is to give each number but the last a door of its own, add one
each night, and, once the last number is reached, try the remaining doors at random. (A search
over every possible plan for a house of six doors found nothing better.) The toy measures the
wait for M from 1 (no memory) to 100 (all of it).

In the second house the way out is a lock with three digits, and each day tells the
sleeper whether each digit was right. That is a house with clues.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, faint_grid, finish  # noqa: E402

DOORS = 100


def doors_wait(marks, sleepers, generator):
    """Average days to find the right door when the wall can hold `marks` different numbers."""
    right = generator.integers(1, DOORS + 1, sleepers)
    own_doors = marks - 1
    at_random = own_doors + generator.geometric(1 / (DOORS - own_doors), sleepers)
    return float(np.mean(np.where(right <= own_doors, right, at_random)))


def lock_wait(remembered, sleepers, generator):
    """Average days to open a three-digit lock when `remembered` digits can be written down."""
    days = np.zeros(sleepers)
    for s in range(sleepers):
        known, day = 0, 0
        while True:
            day += 1
            hits = generator.random(3 - known) < 0.1
            if hits.all():
                break
            known = min(remembered, known + int(hits.sum()))
        days[s] = day
    return float(days.mean())


def main(quick=False):
    g = rng(9104)
    sleepers = 20000 if quick else 400000
    marks = [1, 2, 3, 5, 10, 20, 50, 100]
    waits = [doors_wait(m, sleepers, g) for m in marks]
    print("House of 100 doors, no clues\n  chalk numbers   days to get out")
    for m, w in zip(marks, waits):
        print(f"  {m:9d}       {w:8.1f}")
    print("  forgets, and has fixed habits: tries the same door for ever\n")
    locks = [lock_wait(k, sleepers // 20 if k else sleepers // 200, g) for k in (0, 1, 2)]
    print("House with a three-digit lock that gives clues\n  digits written down   days to get out")
    for k, w in enumerate(locks):
        print(f"  {k:12d}          {w:8.1f}")
    print(f"\n  all of the memory helps {waits[0] / waits[-1]:.2f} times without clues, "
          f"{locks[0] / locks[-1]:.0f} times with them")

    fig, (a, b) = plt.subplots(2, 1, figsize=(7, 8.2))
    faint_grid(a)
    a.plot(marks, waits, "o-", color=BLUE, ms=8)
    a.set_ylim(0, 115)
    a.set_xlabel("How many different chalk marks survive the night")
    a.set_title("100 doors, no clues: days to get out")
    a.annotate(f"no memory: {waits[0]:.0f} days", (1, waits[0]), (6, 106), color=SOFT)
    a.annotate(f"perfect memory: {waits[-1]:.0f} days", (100, waits[-1]), (58, 24), color=SOFT)
    bars = b.bar(["none", "1 digit", "2 digits"], locks, color=ORANGE, width=0.6)
    for bar, w in zip(bars, locks):
        b.text(bar.get_x() + bar.get_width() / 2, w + 18, f"{w:.0f}", ha="center", fontsize=15)
    b.set_ylim(0, max(locks) * 1.15)
    b.set_yticks([])
    b.spines["left"].set_visible(False)
    b.set_xlabel("What can be written down each night")
    b.set_title("A lock that gives clues: days to get out")
    finish(fig, __file__, "Trapped in one day, perfect memory only halves the wait, unless the day gives you clues")


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 79/04 -v`:

```text
House of 100 doors, no clues
  chalk numbers   days to get out
          1           99.9
          2           99.0
          3           98.2
          5           96.0
         10           91.4
         20           82.7
         50           63.3
        100           50.5
  forgets, and has fixed habits: tries the same door for ever

House with a three-digit lock that gives clues
  digits written down   days to get out
             0             998.4
             1             103.1
             2              17.9

  all of the memory helps 1.98 times without clues, 56 times with them
```

![The same day for ever, forgetting every night](../figures/79_play_time_and_fate/04_the_same_day_for_ever.png)

*Limits:* The plan used is the best found by searching a small house, not a proven best for a large one.

</details>

<details>
<summary><b>Level 5: <code>05_one_mind_going_back_and_forth.py</code></b> (code, output, figure)</summary>

```python
"""Level 5 - Everyone is one mind, going back and forth in time.
Status: [Speculative] after a remark of Wheeler's about electrons, told by Feynman (1965).

One line runs from the far past to the far future, but doubles back on the way. Cut across it at
one moment and it looks like a crowd. Where the line turns, two people are born together or
die together, one living forwards and one backwards.

The toy cuts such lines at many moments, counts the crowd, and then asks whether someone inside
could find out how many minds there really are.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, blank, faint_grid, finish  # noqa: E402


def one_line(steps, generator, start=-12.0):
    """A path in (time, place): drifts to the future, but often turns back."""
    way = np.empty(steps)
    v = 1.0
    for i in range(steps):
        v += 0.02 * (0.16 - v) + 0.2 * generator.normal()
        way[i] = v
    t = start + np.cumsum(way) * 0.05
    x = np.cumsum(np.convolve(generator.normal(0, 1, steps), np.ones(60) / 60, "same")) * 0.35
    return t, x


def cut(t, moment):
    """Crossings of one moment: (forward people, backward people)."""
    side = t > moment
    up = int(np.sum(~side[:-1] & side[1:]))
    down = int(np.sum(side[:-1] & ~side[1:]))
    return up, down


def k_near(t):
    """The part of the line near the cut that is drawn."""
    return (t > 8) & (t < 16)


def main(quick=False):
    g = rng(9105)
    trials = 60 if quick else 400
    steps = 9000
    print("Cut a crowd made of a few hidden minds at one moment\n")
    print("  hidden minds   crowd size (average, largest)   forwards minus backwards")
    rows = {}
    for minds in (1, 2, 3):
        crowd, gap = [], []
        for _ in range(trials):
            f = b = 0
            for _ in range(minds):
                while True:      # a line must run from the far past to the far future
                    t, _ = one_line(steps, g)
                    if t[0] < -5 and t[-1] > 5:
                        break
                u, d = cut(t, 0.0)
                f, b = f + u, b + d
            if f + b:
                crowd.append(f + b)
                gap.append(f - b)
        rows[minds] = (np.array(crowd), np.array(gap))
        values = sorted(set(gap))
        print(f"  {minds:7d}        {np.mean(crowd):8.1f}, {max(crowd):4d}              always {values}")
    odd = np.mean(rows[1][0] % 2 == 1)
    print(f"\n  one mind: the crowd was an odd number {odd:.0%} of the time")

    while True:
        t, x = one_line(steps, g)
        u, d = cut(t, 12.0)
        if 9 <= u + d <= 15 and t[-1] > 26 and 7 <= np.ptp(x[k_near(t)]):
            break
    fig = plt.figure(figsize=(7, 9))
    grid = fig.add_gridspec(2, 1, height_ratios=[1.7, 1])
    ax = fig.add_subplot(grid[0])
    keep = t < 26
    ahead = np.gradient(t) > 0
    for flag, colour, name in ((True, BLUE, "living forwards"), (False, ORANGE, "living backwards")):
        ax.plot(np.where(keep & (ahead == flag), x, np.nan), np.where(keep & (ahead == flag), t, np.nan),
                color=colour, lw=2.2, label=name)
    side = t > 12.0
    k = np.where(side[:-1] != side[1:])[0]
    ax.axhline(12.0, color=SOFT, ls="--", lw=1.2)
    for i in k:
        ax.plot(x[i], 12.0, "o", ms=10, mec="white", mfc=BLUE if ahead[i] else ORANGE)
    blank(ax)
    ax.set_ylabel("time")
    ax.set_title(f"One line, cut at one moment: a crowd of {len(k)}")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, 0.0), ncol=2)
    ax2 = fig.add_subplot(grid[1])
    faint_grid(ax2)
    for minds, colour in zip((1, 2, 3), (BLUE, "#519ced", "#9dc8f7")):
        crowd, gap = rows[minds]
        ax2.scatter(crowd, gap, s=60, color=colour, edgecolor="white")
        ax2.text(max(crowd) + 1.2, minds, f"{minds} hidden mind{'s' if minds > 1 else ''}", va="center")
    ax2.set_yticks([1, 2, 3])
    ax2.set_ylim(0.4, 3.6)
    ax2.set_xlim(0, max(rows[3][0]) * 1.45)
    ax2.set_xlabel("People in the crowd")
    ax2.set_title("Forwards people minus backwards people")
    finish(fig, __file__, "One mind looping through time looks like a crowd, and a simple count gives it away")


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 79/05 -v`:

```text
Cut a crowd made of a few hidden minds at one moment

  hidden minds   crowd size (average, largest)   forwards minus backwards
        1             4.1,   23              always [1]
        2             7.7,   34              always [2]
        3            12.3,   43              always [3]

  one mind: the crowd was an odd number 100% of the time
```

![Everyone is one mind, going back and forth in time](../figures/79_play_time_and_fate/05_one_mind_going_back_and_forth.png)

*Limits:* We see nobody living backwards, so by this count there are as many minds as people.

</details>
