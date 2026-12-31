## 81. Play: what crowds know

**Status: Speculative.** This is play, marked as such. Two of the five are known puzzles whose answers are **Established**. Every reading for minds is **Proposed here**.

### Plain summary

Five toys about things that a crowd does and nobody in it does.

- **The spirit board.** Several hands push one pointer, each with a word of its own in mind. With four hands, half of the messages were real words that nobody had in mind: PRAYER, from people thinking of october, listen, meadow and quick.
- **A hundred who look telepathic.** A hundred people look for their own number in half the boxes and never speak. All hundred succeed together 31 % of the time, where luck gives less than one in a million million million million million. Each alone is right half the time.
- **What everyone already knew.** Say out loud something that each person knows already, and it can wake everyone at once. Whispered to each alone, it does nothing.
- **A law made of belief.** If a coin lands heads as often as people expect, a crowd with a long memory settles on a law of its own.
- **The secret nobody knows.** A crowd can hold a number that no one in it knows, long after every member has been replaced.

### Core formula

**Succeeding together.** A hundred people follow one plan through 100 boxes, 50 looks each. They fail only if the boxes hide a loop longer than 50:

$$P(\text{all succeed})=1-\sum_{k=51}^{100}\frac1k=0.312,\qquad P(\text{one succeeds})=\tfrac12$$

- $P$: a chance, from 0 to 1. $k$: the length of a loop.

**[E]** This is a theorem (Gál & Miltersen 2003 is usually given as its origin). By luck alone it would be $2^{-100}$.

### What they suggest

- **[P]** **A message can be clear, real and written by nobody (toy 81.1).** With seven hands it was 60 % of messages. An honest circle could swear that none of them did it, and be right.
- **[P]** **Scoring people one by one can miss what a group does (toy 81.2).** There is no telepathy in this toy. A shared plan does it all. A test of telepathy that looks for people hitting *together* would need this ruled out first.
- **[P]** **Some knowing belongs only to the whole (toy 81.3).** All five act on night 5 after the words are spoken aloud. If one might have dozed off, nothing happens, though all of them heard.
- **[P]** **Forgetting hands a law to whoever won't budge (toy 81.4).** With long memories a stubborn 2 % change nothing. With short ones the same 2 % win every universe, after about 250 flips.
- **[P]** **A bigger crowd forgets sooner (toy 81.5).** The secret lasted 3,300 years with 10 people and 110 with 300, because every handover can slip.

### Predictions and falsifiers

- **[P]** **Words nobody meant.** Have 20 groups write down their word first, sealed, and then use a real board. **Falsifier:** fewer than 1 message in 10 is a real word that nobody wrote down.
- **[P]** **Aloud beats whispered.** In 20 groups of five, a thing told to each alone changes behaviour less than the same thing said in front of all. **Falsifier:** no difference.
- **[P]** **Laws don't bend to belief.** **Falsifier of the plain view:** a fair coin that follows what 1,000 people expect by even 1 point in 100.

### Evidence for

- **Textbook.** **[E]** The hundred boxes and the spoken word are known puzzles with exact answers.
- **Derived here.** **[P]** The rest are counts from the toys.
- **[P]** No evidence suggests that real laws bend to belief.

### Criticism

- **[P]** The board knows only 303 words, so it finds real words easily.
- **[P]** The islanders are perfect reasoners, and real people aren't.
- **[P]** The slip rate in the last toy was picked. Only the direction of the result is general.

### Constraint ledger

| Keeps | Bends | Cost of the bend |
|---|---|---|
| F1 to F6 for toys 1, 2, 3 and 5 | the steadiness of the laws, in toy 4 | experiments would give different answers in different crowds, and they don't |

### In light of the others

**What only this section says.** A crowd can write, know and succeed at things that no member of it can.

**What it shares.** Section 38 has the board among its explanations. The hundred bear on how sections 13 and 62 score a test. Section 59's idea of levels asks for something that the level below can't do, and a kind of knowing that only the group has is a plain example. [Section 70](70-what-the-fundamental-would-be-like.md#70-what-a-fundamental-consciousness-would-be-like) has laws as habits, and clocks rule out the simple form.

**Where it conflicts.** With nothing, because it claims nothing.

### Toys

| Level | File | What it shows |
|---|---|---|
| 1 | [`01_the_spirit_board.py`](../toys/81_play_crowds/01_the_spirit_board.py) | Several hands on a spirit board, and the words nobody meant. |
| 2 | [`02_a_hundred_who_look_telepathic.py`](../toys/81_play_crowds/02_a_hundred_who_look_telepathic.py) | A hundred people who look telepathic and are not. |
| 3 | [`03_what_everyone_already_knew.py`](../toys/81_play_crowds/03_what_everyone_already_knew.py) | Say out loud what everyone already knows, and the whole island wakes. |
| 4 | [`04_a_law_made_of_belief.py`](../toys/81_play_crowds/04_a_law_made_of_belief.py) | A law of nature that is only what everyone expects. |
| 5 | [`05_the_secret_nobody_knows.py`](../toys/81_play_crowds/05_the_secret_nobody_knows.py) | A crowd that remembers what nobody in it knows. |

<details>
<summary><b>Level 1: <code>01_the_spirit_board.py</code></b> (code, output, figure)</summary>

```python
"""Level 1 - Several hands on a spirit board, and the words nobody meant.
Status: [Proposed here] a toy of shared small pushes; that the pushes are unconscious is standard.

Every hand has a private word in mind and pushes the pointer towards the letter it expects next. The pointer comes to rest where the pushes balance and the nearest letter is
read out. Then everybody guesses again, using the letters so far.

The toy sorts what comes out: a word somebody had in mind, a real word that nobody had in mind,
or nonsense. The dull control is a group that ignores the letters already spelled. A
second check gives the hands unequal strength, because no two people push exactly alike.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from functools import lru_cache  # noqa: E402

from _common import first_least, np, plt, quick_flag, rng  # noqa: E402
from _weird import AQUA, BLUE, INK, ORANGE, blank, finish  # noqa: E402

WORDS = """alone angel apple april arrow autumn baker beach bear bell bird bless blood blue boat bone book
bread bridge bring brother candle castle cat chain chair child church circle clock cloud coal coat cold
come corn cousin cradle crow crown dance danger dark daughter day dead dear deep desk dog doll door dream
dress drink drown dust earth east eight empty end enter evening ever eye face fall farm father fear
feather fever field fire fish five floor flower follow forest forget forgive found four friend frost
garden gate ghost gift girl glass gold gone good grave green hair hall hammer hand happy harbor hat heart
heaven help here hidden hill home honey horse hospital hour house hunger ice island journey joy july
june kettle key king kiss kitchen knife ladder lake lamp lantern late laugh leave letter light lily line
lion listen little lock lonely long lost love maple march mary mask meadow meet memory midnight milk
mirror money moon morning moth mother mountain music name nest never night nine north ocean october
old olive one open orange orchard owl paper parlor past peace pearl penny piano pillow please pocket poison
pond prayer queen quick quiet rain raven red remember rest return ribbon ring river road robin roof room
rope rose sad sailor salt school sea secret seven shadow shell ship shoe shore silence silver sing sister
sky sleep smoke snow soldier song sorrow soul south spring stair star station stay stone storm story
stranger stream summer sun swan sweet table tall tell ten thread three tiger time today together tomorrow
tower train tree truth two uncle under valley velvet village violet voice wait walk wall war warm water
wedding west wheel whisper white who wife wild willow wind window wing winter wish wolf woman wonder
wood word yellow yes yesterday young""".split()
PLACES = {}
for _i, _c in enumerate("abcdefghijklm"):
    _a = np.pi * (0.86 - 0.72 * _i / 12)
    PLACES[_c] = (3.2 * np.cos(_a), 2.2 * np.sin(_a) + 0.2)
for _i, _c in enumerate("nopqrstuvwxyz"):
    _a = np.pi * (0.86 - 0.72 * _i / 12)
    PLACES[_c] = (3.2 * np.cos(_a), 2.2 * np.sin(_a) - 0.7)
PLACES["."] = (0.0, -0.6)
MEANT = 20 * len(WORDS)   # a hand is about 95 % set on its own word at the start
SIGNS = list(PLACES)
SPOTS = np.array([PLACES[s] for s in SIGNS])


@lru_cache(maxsize=None)
def next_signs(so_far):
    """What could come next, from every word that starts this way, or else from the last letters."""
    fits = [w for w in WORDS if w.startswith(so_far)]
    if fits:
        return [w[len(so_far)] if len(w) > len(so_far) else "." for w in fits], fits
    for tail in (so_far[-2:], so_far[-1:]):
        found = [(w + ".")[i + len(tail)] for w in WORDS for i in range(len(w)) if w.startswith(tail, i)]
        if found:
            return found, None
    return ["."], None


def balance(targets, strength):
    """Where steady pulls towards the targets come to rest."""
    spot = (targets * strength[:, None]).sum(0) / strength.sum()
    for _ in range(60):
        gap = np.maximum(np.hypot(*(targets - spot).T), 1e-6) / strength
        spot = (targets / gap[:, None]).sum(0) / (1 / gap).sum()
    return spot


def sitting(private, belief, reads_letters, uneven, generator):
    """One message. `belief` is how many ordinary words one's own word counts for, and
    `uneven` how much the hands differ in strength (0 = all exactly alike)."""
    message, trail = "", []
    strength = np.exp(uneven * generator.normal(size=len(private)))
    for _ in range(12):
        seen = message if reads_letters else ""
        signs, fits = next_signs(seen)
        targets = []
        for word in private:
            if not reads_letters:
                place = len(message)
                sign = word[place] if place < len(word) else "."
            else:
                weight = np.ones(len(signs))
                if fits and word in fits:
                    weight[fits.index(word)] += belief
                sign = signs[generator.choice(len(signs), p=weight / weight.sum())]
            targets.append(PLACES[sign])
        spot = balance(np.array(targets), strength)
        landed = SIGNS[first_least(np.hypot(*(SPOTS - spot).T))]     # halfway between two letters, the first one
        trail.append(PLACES[landed])
        if landed == ".":
            break
        message += landed
    return message, trail


def tally(hands, belief, reads_letters, uneven, sittings, generator):
    """Shares of (somebody's word, a real word nobody had in mind, nonsense), and examples."""
    count, examples = np.zeros(3), []
    for seed in generator.integers(2 ** 63, size=sittings):
        own = np.random.default_rng(seed)       # a stream for each sitting, so one letter can't change the next sitting
        private = [WORDS[i] for i in own.choice(len(WORDS), hands, replace=False)]
        message, _ = sitting(private, belief, reads_letters, uneven, own)
        kind = 0 if message in private else 1 if message in WORDS else 2
        count[kind] += 1
        if kind == 1:
            examples.append((message, private))
    return count / sittings, examples


def main(quick=False):
    g = rng(9301)
    sittings = 150 if quick else 800
    print(f"{len(WORDS)} words known. What the board spells\n")
    everything, examples = {}, []
    for uneven in (0.0, 0.5):
        print("  All hands exactly as strong" if not uneven else "\n  Hands of unequal strength, as in life")
        print("  hands   somebody's word   a word nobody meant   nonsense")
        shares = {}
        for hands in (1, 2, 3, 4, 5, 6, 7):
            shares[hands], found = tally(hands, MEANT, True, uneven, sittings, g)
            print(f"  {hands:4d}   {shares[hands][0]:13.0%}   {shares[hands][1]:17.0%}   {shares[hands][2]:10.0%}")
            if hands == 4:
                examples = found
        everything[uneven] = shares
    control, _ = tally(4, MEANT, False, 0.5, sittings, g)
    print(f"\n  4, ignoring the letters so far: {control[0]:.0%}, {control[1]:.0%}, {control[2]:.0%}")
    nobody, _ = tally(4, 0, True, 0.5, sittings, g)
    print(f"  4, with nothing at all in mind: a real word {nobody[0] + nobody[1]:.0%} of the time")
    print("\n  Words nobody meant, with what the four had in mind:")
    for message, private in examples[:8]:
        print(f"    {message.upper():10s} from {', '.join(private)}")

    chosen = next((e for e in examples if 5 <= len(e[0]) <= 6), examples[0])
    while True:
        message, trail = sitting(chosen[1], MEANT, True, 0.5, g)
        if message == chosen[0]:
            break
    fig, (a, b) = plt.subplots(2, 1, figsize=(7, 9), height_ratios=[1.05, 1])
    for sign, (x, y) in PLACES.items():
        a.text(x, y, "END" if sign == "." else sign.upper(), ha="center", va="center", fontsize=17, color=INK)
    t = np.array(trail)
    a.plot(*t.T, color=ORANGE, lw=2, alpha=0.7)
    a.scatter(*t.T, s=560, color=ORANGE, alpha=0.3, lw=0)
    a.set_xlim(-3.5, 3.5)
    a.set_ylim(-1.0, 2.8)
    blank(a)
    a.set_title(f"In mind: {', '.join(chosen[1])}\nThe board says: {message.upper()}")
    names = [str(h) for h in shares]
    low = np.zeros(len(names))
    for k, (colour, label) in enumerate([(BLUE, "a word somebody meant"), (ORANGE, "a real word nobody meant"),
                                         (AQUA, "nonsense")]):
        v = np.array([100 * shares[h][k] for h in shares])
        b.bar(names, v, bottom=low, color=colour, width=0.66, label=label, edgecolor="white", lw=2)
        for i, value in enumerate(v):
            if value > 7:
                b.text(i, low[i] + value / 2, f"{value:.0f}%", ha="center", va="center", fontsize=12)
        low += v
    b.set_yticks([])
    b.spines["left"].set_visible(False)
    b.set_xlabel("Hands on the pointer (unequal strength)")
    b.legend(loc="upper center", bbox_to_anchor=(0.5, -0.24), ncol=1)
    finish(fig, __file__, "With four or more hands, the board mostly spells real words that nobody had in mind")


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 81/01 -v`:

```text
303 words known. What the board spells

  All hands exactly as strong
  hands   somebody's word   a word nobody meant   nonsense
     1             95%                  5%           0%
     2              3%                 29%          68%
     3             32%                 66%           2%
     4             10%                 41%          50%
     5             21%                 72%           7%
     6             10%                 47%          44%
     7             16%                 68%          16%

  Hands of unequal strength, as in life
  hands   somebody's word   a word nobody meant   nonsense
     1             94%                  6%           0%
     2             91%                  4%           4%
     3             50%                 42%           8%
     4             37%                 52%          12%
     5             26%                 57%          17%
     6             22%                 58%          20%
     7             20%                 60%          19%

  4, ignoring the letters so far: 12%, 0%, 88%
  4, with nothing at all in mind: a real word 88% of the time

  Words nobody meant, with what the four had in mind:
    DRESS      from wall, danger, crow, yellow
    RETURN     from hunger, valley, ribbon, april
    FLOOR      from pond, money, velvet, light
    PENNY      from quick, name, poison, nine
    HORSE      from peace, lamp, honey, key
    SEA        from autumn, yellow, love, forest
    PRAYER     from october, listen, meadow, quick
    SOUTH      from baker, journey, together, sorrow
```

![Several hands on a spirit board, and the words nobody meant](../figures/81_play_crowds/01_the_spirit_board.png)

*Limits:* It knows only 303 words, so it finds real words easily. It cannot show what a real board does.

</details>

<details>
<summary><b>Level 2: <code>02_a_hundred_who_look_telepathic.py</code></b> (code, output, figure)</summary>

```python
"""Level 2 - A hundred people who look telepathic and are not.
Status: [Established] the hundred prisoners puzzle (Gal and Miltersen 2003); the reading for tests is ours.

A hundred numbered people. A hundred boxes, each hiding one number. One at a time, each may open
fifty boxes to look for their own number, and may tell nobody anything. If all hundred succeed, all
win. With random picking the chance is one in two a hundred times over.

The plan: open the box with your own number, then the box whose number you found there, and so on.
Each person still succeeds only half the time. The toy looks at how they succeed together, adds
people who ignore the plan, and asks what a test that scores people one by one would see.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, finish  # noqa: E402

PEOPLE = 100


def round_of(doubters, generator):
    """One go: which of the hundred found their own number."""
    box = generator.permutation(PEOPLE)
    found = np.zeros(PEOPLE, bool)
    seen = np.zeros(PEOPLE, bool)
    for start in range(PEOPLE):
        if seen[start]:
            continue
        ring, now = [], start
        while not seen[now]:
            seen[now] = True
            ring.append(now)
            now = box[now]
        found[ring] = len(ring) <= PEOPLE // 2
    found[:doubters] = generator.random(doubters) < 0.5
    return found


def main(quick=False):
    g = rng(9302)
    rounds = 4000 if quick else 60000
    results = {d: np.array([round_of(d, g).sum() for _ in range(rounds if d == 0 else rounds // 2)])
               for d in (0, 1, 2, 3, 5)}
    print(f"Chance that all hundred find their own number\n  picking at random: {0.5 ** PEOPLE:.0e}")
    for d, wins in results.items():
        print(f"  the plan, with {d} who ignore it: {np.mean(wins == PEOPLE):.1%}")
    plan = results[0]
    luck = g.binomial(PEOPLE, 0.5, rounds)
    print(f"\n  each person succeeds, on average: {plan.mean() / PEOPLE:.1%} with the plan, "
          f"{luck.mean() / PEOPLE:.1%} by luck")
    print(f"  spread of the number who succeed: {plan.std():.1f} with the plan, {luck.std():.1f} by luck")
    print(f"  with the plan, 50 to 99 people succeeded in {np.mean((plan >= 50) & (plan < 100)):.1%} of rounds")

    fig, axes = plt.subplots(2, 1, figsize=(7, 8.4), sharex=True)
    for ax, data, colour, name in ((axes[0], luck, BLUE, "Picking at random"),
                                   (axes[1], plan, ORANGE, "Following the plan")):
        ax.hist(data, bins=np.arange(-0.5, 102, 2), weights=np.full(len(data), 100 / len(data)), color=colour,
                edgecolor="white", lw=0.6)
        ax.set_title(f"{name}: average {data.mean():.0f} of 100")
        ax.set_ylabel("% of rounds")
        ax.axvline(data.mean(), color=SOFT, ls="--", lw=1.2)
    axes[1].annotate(f"everybody\n{np.mean(plan == 100):.0%} of the time", (99, 28), (68, 22), color=SOFT)
    axes[1].set_xlabel("How many of the hundred succeed")
    finish(fig, __file__, "Each person is right half the time, yet all 100 are right together 1 time in 3. No signal at all")


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 81/02 -v`:

```text
Chance that all hundred find their own number
  picking at random: 8e-31
  the plan, with 0 who ignore it: 31.2%
  the plan, with 1 who ignore it: 15.5%
  the plan, with 2 who ignore it: 7.8%
  the plan, with 3 who ignore it: 3.9%
  the plan, with 5 who ignore it: 0.9%

  each person succeeds, on average: 50.0% with the plan, 50.0% by luck
  spread of the number who succeed: 35.7 with the plan, 5.0 by luck
  with the plan, 50 to 99 people succeeded in 0.0% of rounds
```

![A hundred people who look telepathic and are not](../figures/81_play_crowds/02_a_hundred_who_look_telepathic.png)

*Limits:* There is no telepathy in it. A shared plan does all the work.

</details>

<details>
<summary><b>Level 3: <code>03_what_everyone_already_knew.py</code></b> (code, output, figure)</summary>

```python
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
```

Output of `python run_toys.py 81/03 -v`:

```text
5 people, all marked, and all of them really did hear

  how it was said        night each person leaves     levels of 'everyone knows that...'
  nothing said           [0, 0, 0, 0, 0]              4
  out loud               [5, 5, 5, 5, 5]              no end
  one may have dozed     [0, 0, 0, 0, 0]              4
  whispered to each      [0, 0, 0, 0, 0]              4

  out loud, by size of island: 1 people leave on night 1, 2 people leave on night 2, 3 people leave on night 3, 4 people leave on night 4, 5 people leave on night 5

  If being 95 % sure is enough, by how often a listener dozes
    0%: all leave on night 5
    1%: all leave on night 5
    2%: all leave on night 5
    3%: all leave on night 5
    5%: all leave on night 5
   10%: nobody ever leaves
   20%: nobody ever leaves
```

![Say out loud what everyone already knows, and the whole island wakes](../figures/81_play_crowds/03_what_everyone_already_knew.png)

*Limits:* The people are perfect reasoners. Real ones are not.

</details>

<details>
<summary><b>Level 4: <code>04_a_law_made_of_belief.py</code></b> (code, output, figure)</summary>

```python
"""Level 4 - A law of nature that is only what everyone expects.
Status: [Speculative] after the idea that laws are habits (Peirce, Sheldrake); the sums are textbook.

A coin lands heads as often as people expect it to. People expect what they have seen. So the coin
obeys the crowd and the crowd obeys the coin. The toy starts forty such universes from nothing,
then makes a small share of people stubborn, so that they never learn, and then gives everyone a short memory.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng  # noqa: E402
from _weird import BLUE, ORANGE, faint_grid, finish  # noqa: E402


def long_memory(universes, flips, stubborn, generator, against=0.0):
    """Beliefs that remember everything. `stubborn` is the share of people sure of heads,
    `against` the share sure of tails. Returns times and the law at those times."""
    heads = np.ones(universes)
    marks = np.unique(np.logspace(0, np.log10(flips), 160).astype(int))
    kept, k = [], 0
    for n in range(1, flips + 1):
        law = (1 - stubborn - against) * heads / (n + 1) + stubborn
        heads += generator.random(universes) < law
        if n == marks[k]:
            kept.append(law.copy())
            k += 1
    return marks, np.array(kept)


def short_memory(universes, flips, remember, stubborn, generator):
    """Beliefs that remember only the last `remember` flips."""
    seen = (generator.random((remember, universes)) < 0.5).astype(float)
    total = seen.sum(0)
    history = np.empty((flips, universes))
    for n in range(flips):
        law = (1 - stubborn) * total / remember + stubborn
        new = (generator.random(universes) < law).astype(float)
        slot = n % remember
        total += new - seen[slot]
        seen[slot] = new
        history[n] = law
    return history


def main(quick=False):
    g = rng(9304)
    flips = 10000 if quick else 100000
    free_t, free = long_memory(40, flips, 0.0, g)
    print("Everyone remembers everything, nobody stubborn")
    print(f"  after {flips:,} flips the law differs from universe to universe: "
          f"{free[-1].min():.0%} heads to {free[-1].max():.0%} heads")
    tenth = np.argmin(np.abs(free_t - flips // 10))
    print(f"  over the last nine tenths of history it moved by {np.abs(free[-1] - free[tenth]).mean():.1%} on average")
    print("\nOne share of people is sure it is always heads: distance to their law, halved after")
    for share in (0.2, 0.1, 0.02):
        half = 2 ** (1 / share)
        t, law = long_memory(400, flips, share, g)
        gap = (1 - law).mean(1)
        begin, end = np.argmin(np.abs(t - 30)), len(t) - 1
        slope = np.log(gap[end] / gap[begin]) / np.log(t[end] / t[begin])
        print(f"  {share:4.0%} stubborn: every {half:.3g}-fold more flips   (sum says power {-share:.2f}, run gives {slope:.2f})")
    _, both = long_memory(40, flips, 0.1, g, against=0.1)
    print(f"  10 % sure of heads and 10 % sure of tails: every universe ends between "
          f"{both[-1].min():.0%} and {both[-1].max():.0%} heads")

    remember = 20
    span = 3000
    plain = short_memory(40, span, remember, 0.0, g)
    frozen = np.isin(plain[-1], (0.0, 1.0)).mean()
    ruled = short_memory(400, span, remember, 0.02, g)
    when = [int(np.argmax(ruled[:, u] >= 0.999)) for u in range(400) if (ruled[:, u] >= 0.999).any()]
    print(f"\nEveryone remembers only the last {remember} flips")
    print(f"  nobody stubborn: {frozen:.0%} of universes froze into always heads or always tails")
    print(f"  2 % stubborn: {len(when) / 400:.0%} of universes became always heads, after {np.median(when):.0f} flips (median)")

    fig, (a, b, c) = plt.subplots(3, 1, figsize=(7, 9.8))
    for ax in (a, b, c):
        faint_grid(ax)
        ax.set_ylim(-4, 104)
        ax.set_yticks([0, 50, 100])
    a.plot(free_t, 100 * free, color=BLUE, lw=1, alpha=0.75)
    a.set_xscale("log")
    a.set_title("Long memory: every universe settles on its own law\n(% heads)")
    b.plot(100 * plain[:600], color=BLUE, lw=1, alpha=0.6)
    b.set_title(f"Memory of {remember} flips: every law becomes all or nothing")
    c.plot(100 * ruled[:600, :40], color=ORANGE, lw=1, alpha=0.6)
    c.set_title("The same, with 2 % who are sure of heads")
    c.set_xlabel("Flips")
    finish(fig, __file__, "If laws were made of belief, a few stubborn people would rule any universe that forgets")


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 81/04 -v`:

```text
Everyone remembers everything, nobody stubborn
  after 100,000 flips the law differs from universe to universe: 2% heads to 97% heads
  over the last nine tenths of history it moved by 0.3% on average

One share of people is sure it is always heads: distance to their law, halved after
   20% stubborn: every 32-fold more flips   (sum says power -0.20, run gives -0.20)
   10% stubborn: every 1.02e+03-fold more flips   (sum says power -0.10, run gives -0.10)
    2% stubborn: every 1.13e+15-fold more flips   (sum says power -0.02, run gives -0.02)
  10 % sure of heads and 10 % sure of tails: every universe ends between 41% and 58% heads

Everyone remembers only the last 20 flips
  nobody stubborn: 100% of universes froze into always heads or always tails
  2 % stubborn: 100% of universes became always heads, after 256 flips (median)
```

![A law of nature that is only what everyone expects](../figures/81_play_crowds/04_a_law_made_of_belief.png)

*Limits:* Nothing suggests that real laws bend to belief.

</details>

<details>
<summary><b>Level 5: <code>05_the_secret_nobody_knows.py</code></b> (code, output, figure)</summary>

```python
"""Level 5 - A crowd that remembers what nobody in it knows.
Status: [Proposed here] for reading it as a mind of many; the splitting trick is standard secret sharing.

Everyone holds a digit. The crowd's secret is the last digit of the sum of them all. Pairs keep meeting
and changing both their digits, one up and one down by the same amount, so every digit in the
crowd is always changing. People die and hand theirs to somebody new. The secret stays.

The toy asks how much a part of the crowd knows, and how long the secret lasts when one handover in
a thousand goes wrong, beside an ordinary fact that everyone knows and passes on just as badly.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng  # noqa: E402
from _weird import BLUE, ORANGE, blank, faint_grid, finish  # noqa: E402

SLIP = 0.001


def crowd_life(people, years, generator):
    """Digits of everyone, year by year, with everybody replaced many times and no slips."""
    digits = generator.integers(0, 10, people)
    rows, born = [digits.copy()], np.zeros(people, int)
    for year in range(1, years):
        order = generator.permutation(people)
        a, b = order[:people // 2], order[people // 2:2 * (people // 2)]
        r = generator.integers(0, 10, len(a))
        digits[a] = (digits[a] + r) % 10
        digits[b] = (digits[b] - r) % 10
        dies = generator.random(people) < 0.03
        born[dies] = year
        rows.append(digits.copy())
    return np.array(rows), born


def secret_lasts(people, generator):
    """Years until one handover goes wrong anywhere (a thirtieth of the crowd is replaced each year)."""
    return generator.geometric(SLIP) / (people * 0.03)


def fact_lasts(people, generator):
    """Years (middle of 200 crowds) until fewer than half still know an ordinary fact, each newcomer asking one person."""
    crowds = 200
    know = np.full(crowds, people)
    years = np.zeros(crowds)
    deaths = 0
    while np.any(years == 0):
        deaths += 1
        loses = generator.random(crowds) < know / people
        learns = generator.random(crowds) < (know / people) * (1 - SLIP)
        know = know + learns - loses
        years[(years == 0) & (know <= people / 2)] = deaths / (people * 0.03)
        if deaths > 40000 * people * 0.03:
            break
    return float(np.median(np.where(years == 0, 40000, years)))


def main(quick=False):
    g = rng(9305)
    rows, born = crowd_life(40, 200, g)
    sums = rows.sum(1) % 10
    changed = np.mean(rows[1:] != rows[:-1])
    print(f"40 people, 200 years: {np.mean(born > 0):.0%} of the first people are gone,")
    print(f"  a digit changes from one year to the next {changed:.0%} of the time,")
    print(f"  and the secret took {len(set(sums))} value: {sums[0]}\n")
    trials = 4000 if quick else 40000
    digits = g.integers(0, 10, (trials, 100))
    secret = digits.sum(1) % 10
    print("Asking part of a crowd of 100")
    for asked in (50, 90, 99, 100):
        right = np.mean(digits[:, :asked].sum(1) % 10 == secret)
        print(f"  {asked:3d} people put their digits together: right {right:.0%} of the time")
    sizes = [10, 30, 100, 300]
    repeats = 40 if quick else 200
    lasts = [np.mean([secret_lasts(n, g) for _ in range(repeats * 20)]) for n in sizes]
    facts = [fact_lasts(n, g) for n in sizes]
    print("\nHow long it lasts when one handover in 1,000 goes wrong (years)")
    print("  people   the secret   a fact everyone knows")
    for n, s, f in zip(sizes, lasts, facts):
        print(f"  {n:5d}   {s:9.0f}   {f:12.0f}")

    fig = plt.figure(figsize=(7, 9.4))
    grid = fig.add_gridspec(3, 1, height_ratios=[2, 0.32, 1.5])
    ax = fig.add_subplot(grid[0])
    ax.imshow(rows[:80].T, aspect="auto", cmap="Blues", interpolation="nearest")
    blank(ax)
    ax.set_title("40 people (rows) over 80 years: every digit churns")
    ax = fig.add_subplot(grid[1])
    ax.imshow(sums[None, :80], aspect="auto", cmap="Oranges", vmin=0, vmax=10)
    blank(ax)
    ax.set_title(f"The crowd's secret over the same years: always {sums[0]}")
    ax = fig.add_subplot(grid[2])
    faint_grid(ax)
    ax.plot(sizes, facts, "o-", color=BLUE, ms=8)
    ax.plot(sizes, lasts, "o-", color=ORANGE, ms=8)
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xticks(sizes, [str(s) for s in sizes])
    ax.minorticks_off()
    ax.text(sizes[-1], facts[-1] * 0.5, "a fact everyone knows", ha="right", va="top")
    ax.text(sizes[0] * 1.1, lasts[1] * 0.45, "the secret nobody knows", ha="left", va="top")
    ax.set_xlabel("People in the crowd")
    ax.set_title("Years it lasts, with one slip in 1,000 handovers")
    finish(fig, __file__, "A crowd can keep what nobody in it knows, and the bigger the crowd the sooner it is lost")


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 81/05 -v`:

```text
40 people, 200 years: 100% of the first people are gone,
  a digit changes from one year to the next 91% of the time,
  and the secret took 1 value: 7

Asking part of a crowd of 100
   50 people put their digits together: right 10% of the time
   90 people put their digits together: right 10% of the time
   99 people put their digits together: right 10% of the time
  100 people put their digits together: right 100% of the time

How long it lasts when one handover in 1,000 goes wrong (years)
  people   the secret   a fact everyone knows
     10        3327          11730
     30        1106          12268
    100         335          12021
    300         111          13593
```

![A crowd that remembers what nobody in it knows](../figures/81_play_crowds/05_the_secret_nobody_knows.png)

*Limits:* The slip rate was picked. Only the direction of the result is general.

</details>
