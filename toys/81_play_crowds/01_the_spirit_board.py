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
