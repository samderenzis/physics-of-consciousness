"""Level 5 - A leak against luck, hearsay, suggestion and the searcher's own choice.
Status: [Proposed here] The cases are made up. The counts from hypnosis are published.

A child or an adult says 15 things about a life. Each thing fits a share of ordinary people by luck, and half of them are private, which means that
nobody could have told them. A person who died is found. The right answers can come from five places: luck, things heard, a searcher who takes the best
match of 21,000, words that drift toward the person afterwards, and a leak. Hearsay, drift and leak are set to be right equally often, so that none
wins by being stronger. A leak is put in here on purpose. The question is only what it would look like, and not whether there is one.
Last, how many cases a fair test needs, and what people under hypnosis did when they were told different things.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scipy.stats import binom, fisher_exact  # noqa: E402
from _common import np, plt, quick_flag, rng, toy_title  # noqa: E402
from _weird import BLUE, GREEN, INK, ORANGE, SOFT, VIOLET, faint_grid, finish  # noqa: E402

SAID, POOL, ALIKE, RIGHT = 15, 21000, 20, 0.60
SHAPE = (1.2, 2.5)                     # how ordinary the statements are: chosen, 32 % of people fit the average one
SOURCES = ("luck", "things heard", "searcher's choice", "suggestion", "a leak")
STEPS = ("as usually done", "words sealed first", "private ones only", "searched with other words")
TOLD = {"past lives are real and exciting": 17, "may work, may not": 12, "it is nonsense": 2}      # of 20 each (Baker 1982)


def cases(source, many, r):
    """Made-up cases. Returns how ordinary each statement is, which are private, and hits: sealed, afterwards, and with the person
    found by the public words only. Also the lead over the best of the rest."""
    fits = r.beta(*SHAPE, (many, SAID))
    private = r.random((many, SAID)) < 0.5
    base = fits.mean()
    lucky = r.random((many, SAID)) < fits
    sealed, after, split, lead = lucky.copy(), lucky.copy(), lucky.copy(), np.zeros(many)
    extra = (RIGHT - base) / (1 - base)
    if source == "things heard":
        sealed = lucky | (~private & (r.random((many, SAID)) < 2 * extra))
        after = split = sealed
    elif source == "suggestion":
        after = lucky | (r.random((many, SAID)) < extra)
    elif source == "a leak":
        sealed = lucky | (r.random((many, SAID)) < extra)
        after = split = sealed
    for i in range(many):
        crowd = r.random((POOL, SAID), dtype=np.float32) < fits[i]
        score = crowd.sum(1)
        if source == "searcher's choice":
            sealed[i] = after[i] = crowd[score.argmax()]
            split[i] = crowd[(crowd & ~private[i]).sum(1).argmax()]
            score[score.argmax()] = 0
        lead[i] = after[i].sum() - score.max()
    return fits, private, sealed, after, split, lead


def top(hits, fits, use, r, times=20):
    """Share of cases where the right person scores highest among 20, ties shared out."""
    won = np.zeros(len(fits))
    for _ in range(times):
        others = ((r.random((len(fits), ALIKE - 1, SAID)) < fits[:, None]) & use[:, None]).sum(2)
        mine = (hits & use).sum(1)[:, None]
        won += (others <= mine).all(1) / (1 + (others == mine).sum(1))
    return won / times


def signs(c, r):
    """The five signs fixed beforehand, one value for each case."""
    fits, private, sealed, after, _, lead = c
    gain = after - fits
    mean = lambda x, w: (x * w).sum(1) / np.maximum(w.sum(1), 1)  # noqa: E731
    rare = fits < np.median(fits)
    return [mean(gain, private) - mean(gain, ~private), mean(gain, rare) - mean(gain, ~rare), (sealed.mean(1) - after.mean(1)),
            top(after, fits, np.ones_like(private), r), lead]


def wanted(hit, luck=1 / ALIKE, power=0.9, alpha=0.001):
    """Fewest cases, and the pass mark, for a 90 % chance to see it at 1 in 1,000 for a false alarm."""
    n = np.arange(5, 200000)
    need = binom.isf(alpha, n, luck) + 1
    ok = binom.sf(need - 1, n, hit) >= power
    first = n[len(ok) - np.argmin(ok[::-1])] if not ok.all() else n[0]           # from here on it always holds
    return int(first), int(binom.isf(alpha, first, luck) + 1)


def main(quick=False):
    print(toy_title(__file__))
    r, many = rng(9950), (60 if quick else 200)
    made = {s: cases(s, many, r) for s in SOURCES}
    print("statements right afterwards: " + ", ".join(f"{s} {100 * c[3].mean():.0f} %" for s, c in made.items()))
    table = {s: signs(c, r) for s, c in made.items()}
    names = ("private less public", "rare less common", "sealed less afterwards", "right person top of 20", "lead over the next best")
    print(f"\n{'sign':26s}" + "".join(f"{s:>19s}" for s in SOURCES) + "   leak apart from")
    for k, name in enumerate(names):
        m = {s: (np.mean(v[k]), np.std(v[k], ddof=1) / np.sqrt(many)) for s, v in table.items()}
        leak = m["a leak"]
        z = {s: (leak[0] - m[s][0]) / max(np.hypot(leak[1], m[s][1]), 1e-9) for s in SOURCES[:-1]}
        apart = [s for s in z if abs(z[s]) >= 3]
        useful = len(apart) == 4 and len({np.sign(v) for v in z.values()}) == 1
        print(f"{name:26s}" + "".join(f"{m[s][0]:19.2f}" for s in SOURCES) + f"   {len(apart)} of 4{', useful alone' if useful else ''}")

    print(f"\nright person picked first among {ALIKE} who also died, as care is added (luck gives 5 %)")
    stair = {}
    for s, (fits, private, sealed, after, split, _) in made.items():
        every = np.ones_like(private)
        stair[s] = [100 * top(h, fits, u, r).mean() for h, u in ((after, every), (sealed, every), (sealed, private), (split, private))]
        print(f"  {s:18s}" + "".join(f"{n}: {v:3.0f} %   " for n, v in zip(STEPS, stair[s])))

    hit = stair["a leak"][-1] / 100
    print(f"\na fair test. One real case is picked right {100 * hit:.0f} % of the time, on about {SAID / 2:g} private things")
    for share in (0.30, 0.10, 0.03):
        n, mark = wanted(share * hit + (1 - share) / ALIKE)
        print(f"  a leak in {100 * share:.0f} % of cases: {n:,} cases, pass at {mark:,} right")
    print("  and it can't tell a leak from cheating or a hidden contact in the same share of cases")

    a, b = TOLD["past lives are real and exciting"], TOLD["it is nonsense"]
    print("\nhypnosis, 60 students, 20 told each thing: " + ", ".join(f"{k}: {v} past lives" for k, v in TOLD.items()))
    print(f"  first against last by luck: 1 in {1 / fisher_exact([[a, 20 - a], [b, 20 - b]])[1]:,.0f}. A leak shouldn't care what the hypnotist says")

    fig, ax = plt.subplots(1, 2, figsize=(13.5, 6.6), gridspec_kw={"width_ratios": [1.5, 1]})
    look = dict(zip(SOURCES, ((SOFT, ":"), (BLUE, "-"), (GREEN, "-"), (VIOLET, "-"), (ORANGE, "-"))))
    for s in SOURCES:
        col, ls = look[s]
        ax[0].plot(range(4), stair[s], "o", ls=ls, color=col, lw=4 if s == "a leak" else 2.5)
    for s, x, y, side in (("a leak", 3.06, stair["a leak"][3], "left"), ("searcher's choice", 2.06, stair["searcher's choice"][2] + 3, "left"), ("things heard", 0.3, stair["things heard"][1] - 6, "left"),
                          ("suggestion", 0.12, 22, "left"), ("luck", 0.0, stair["luck"][0] + 4, "left")):
        ax[0].text(x, y, s, color=look[s][0], ha=side, fontsize=13)
    ax[0].set_xticks(range(4), ["as usually\ndone", "words\nsealed first", "private\nones only", "searched with\nother words"])
    ax[0].set(ylim=(0, 105), xlim=(-0.2, 3.6), ylabel="right person picked out of 20 (%)", title="Each kind of care removes one ordinary cause")
    faint_grid(ax[0])
    ax[1].bar(range(3), [100 * v / 20 for v in TOLD.values()], color=[ORANGE, "#f7b48f", "#fbdcca"], width=0.65)
    for i, v in enumerate(TOLD.values()):
        ax[1].text(i, 100 * v / 20 + 2, f"{100 * v / 20:.0f} %", ha="center", color=INK)
    ax[1].set_xticks(range(3), ["told it is\nexciting", "told it may\nor may not work", "told it is\nnonsense"])
    ax[1].set(ylim=(0, 105), ylabel="found a past life (%)", title="Under hypnosis, people find\nwhat they were told to find")
    faint_grid(ax[1])
    finish(fig, __file__, "No single sign gives a leak away, but four kinds of care together would leave nothing else", 84)


if __name__ == "__main__":
    main(quick=quick_flag())
