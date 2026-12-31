"""Level 4 - every kind of star, three kinds of group and twelve other things on 20 written tests.
Status: [Proposed here].

The tests were written before the scoring (data/section53_fixed_rules.md). Scores are one
judge's reading of published work (data/section53_star_kinds.tsv, data/section53_reasons.md),
except strong flow and room for a record, which are set by numbers. Q marks a score nobody can
give yet: it counts as 0, and as 1 at the upper end of the range. Every judged score is then
shifted at random, one step up or down one time in four, to see which differences survive.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, savefig  # noqa: E402

KINDS = ["Newborn star", "Brown dwarf", "Red dwarf", "Sun", "Hot magnetic star", "Pulsing star", "Red giant", "Red supergiant",
         "Feeding pair (dwarf nova)", "Exploding star", "White dwarf", "Young pulsar", "Old pulsar", "Magnetar", "Black hole",
         "Close pair", "Star cluster", "Galaxy",
         "Person awake", "Person in deep sleep", "Newborn baby", "Ant colony", "Jellyfish", "Tree", "Bacterium",
         "Computer", "Earth without life", "Flame", "Great Red Spot", "Magnetic rock"]
STARS, GROUPS, LIVING, OTHER = range(0, 15), range(15, 18), range(18, 25), range(25, 30)
DEAD, ALIVE = [10, 11, 12, 13], [2, 3, 4, 5, 6, 7]                    # shining by burning, against burnt out
Q, h = None, .5
T = [  # new bd rd sun hot pul gia sup dn sn wd yp op mag bh | pair clu gal | awake sleep baby ants jelly tree bact | comp earth flame spot rock
 ("Holds itself steady",            [h, h, 1, 1, 1, 1, 1, h, h, 0, h, h, h, h, h,  h, h, h,  1, 1, 1, 1, 1, 1, 1,  h, h, h, h, h]),
 ("Notices as a whole",             [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1,  1, h, 1,  1, 0, 1, 1, 1, h, 1,  1, 1, 1, h, 1]),
 ("Active without being poked",     [1, 1, 1, 1, h, 1, 1, 1, 1, 0, h, 1, 1, 1, 0,  h, h, 1,  1, 1, 1, 1, 1, 1, 1,  h, 1, h, 1, 0]),
 ("Finds its shape again",          [h, h, h, h, h, h, h, 1, 1, 0, h, h, h, h, 1,  h, 1, 1,  h, h, h, 1, 1, 1, h,  0, h, 1, h, 0]),
 ("Switches, with a lag",           [1, Q, 0, 0, 0, h, 0, 0, 1, 0, 0, 0, h, 0, 0,  h, h, h,  1, 1, h, h, Q, h, 1,  1, 1, 1, 0, 1]),
 ("Keeps a record",                 [h, h, h, h, 1, h, h, h, h, h, 1, 1, 1, h, h,  h, h, h,  1, 1, 1, 1, 1, 1, h,  1, 1, 0, 0, 1]),
 ("Keeps a message by rewriting it",[0, 0, Q, h, 0, 0, 0, 0, 0, 0, 0, 0, h, 0, 0,  0, 0, Q,  1, 1, 1, 1, 1, 1, 1,  1, h, 0, 0, 0]),
 ("One part lost, one ability lost",[0, 0, 0, 0, 0, 0, h, h, h, 0, 0, h, h, 0, 0,  h, h, 1,  1, 1, 1, 1, h, h, 1,  1, h, 0, 0, 0]),
 ("Lets some knocks in, not others",[1, 1, 1, 1, 1, 1, 1, 1, h, 0, 1, 1, 1, 1, 1,  1, h, 1,  1, h, 1, 1, 1, 1, 1,  1, 1, h, h, 1]),
 ("Its past changes its answer",    [1, 0, h, h, 0, h, 0, h, 1, 0, h, 1, 1, h, 0,  h, h, h,  1, h, 1, 1, 1, 1, 1,  1, h, 0, 0, 1]),
 ("Strong flow",                    [h, 0, 0, 0, h, h, h, h, 0, 1, 0, 1, 0, 0, 0,  0, 0, 0,  1, 1, 1, 1, h, h, 1,  1, 0, 1, 0, 0]),
 ("Room for a mind's worth of record",[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, Q,  0, 0, 0,  1, 1, 1, 1, h, 1, h,  1, 1, 0, 0, 1]),
 ("Stays itself as its matter changes",[h, 0, 0, 0, 0, 0, 0, 0, h, 0, 0, 0, 0, 0, 1,  0, 0, h,  1, 1, 1, 1, 1, 1, 1,  h, 0, 1, 1, 0]),
 ("Edge set by how far news returns",[1, 0, 1, 1, 1, h, 1, 1, h, 1, 0, 1, 1, 1, 1,  h, 0, 0,  0, 0, 0, h, 0, 0, 0,  0, h, h, h, 0]),
 ("News goes round, returns changed",[0, 0, h, 1, 0, h, 0, 0, h, 0, 0, 0, h, 0, 0,  h, 0, 1,  1, h, 1, 1, h, h, 1,  1, 1, 0, 0, 0]),
 ("Gets ready beforehand",          [0]*15 + [0]*3 + [1, h, h, 1, h, 1, h, 1, 0, 0, 0, 0]),
 ("Tells its own doing apart",      [0]*15 + [0]*3 + [1, 0, h, h, h, 0, 0, h, 0, 0, 0, 0]),
 ("Uses a picture of itself",       [0]*15 + [0]*3 + [1, 0, 0, 0, 0, 0, 0, h, 0, 0, 0, 0]),
 ("Passes on what it has",          [0, 0, 0, h, h, h, h, h, h, h, h, 0, 0, 0, 0,  0, h, h,  1, 1, 1, 1, 1, 1, 1,  1, 0, h, 0, 0]),
 ("Grows up",                       [1, 0, h, 1, 1, 1, 1, 1, 0, 0, h, 0, 0, 0, 0,  h, h, 1,  1, 1, 1, 1, 1, 1, 0,  0, 1, 0, 0, 0]),
]
FIXED = [10, 11]


def table():
    assert all(len(v) == len(KINDS) for _, v in T), [len(v) for _, v in T]
    lo = np.array([[0 if s is None else s for s in v] for _, v in T], float)
    hi = np.array([[1 if s is None else s for s in v] for _, v in T], float)
    return lo, hi


def shifted(lo, n=10000, seed=0):
    r = rng(seed)
    out = []
    for _ in range(n):
        d = r.choice([-.5, 0, .5], p=[.125, .75, .125], size=lo.shape)
        d[FIXED] = 0
        out.append(np.clip(lo + d, 0, 1).sum(0))
    return np.array(out)


def main(quick=False):
    lo, hi = table()
    S = shifted(lo, 500 if quick else 10000)
    tot = lo.sum(0)
    print("score out of 20 (range if the unknowns came true), and the middle 95 % when judged scores are shifted")
    for i in np.argsort(-tot, kind="stable"):
        a, b = np.percentile(S[:, i], [2.5, 97.5])
        g = "star" if i in STARS else "group" if i in GROUPS else "living" if i in LIVING else "neither"
        print(f"{KINDS[i]:28s} {g:8s} {tot[i]:5.1f}" + (f" to {hi.sum(0)[i]:.1f}" if hi.sum(0)[i] > tot[i] else " " * 8) + f"   {a:.1f} to {b:.1f}")
    best = lambda ix: max(ix, key=lambda i: tot[i])
    bs, bo, bg = best(STARS), best([i for i in OTHER if KINDS[i] != "Computer"]), best(GROUPS)
    beats = lambda a, b: float((S[:, a] > S[:, b]).mean())
    print("\nexpectation 1, no star passes the last three mind-like tests:", bool((lo[15:18, :15] == 0).all()))
    rr = lo[[5, 11]].sum(0)
    print("expectation 3, dead against burning stars: record + room %.2f v %.2f; flow %.2f v %.2f" %
          (rr[DEAD].mean(), rr[ALIVE].mean(), lo[10][DEAD].mean(), lo[10][ALIVE].mean()))
    print(f"expectation 4, best star {KINDS[bs]} {tot[bs]} against best thing neither alive nor made: {KINDS[bo]} {tot[bo]}, "
          f"star ahead in {beats(bs, bo):.0%}; against a computer {beats(bs, 25):.0%}")
    print(f"best group {KINDS[bg]} {tot[bg]} beats best star in {beats(bg, bs):.0%}; beats the average member (a red dwarf) in {beats(bg, 2):.0%}; "
          f"lowest living thing {KINDS[min(LIVING, key=lambda i: tot[i])]} beats the galaxy in {beats(min(LIVING, key=lambda i: tot[i]), 17):.0%}")
    away = [T[k][0] for k in range(20) if lo[k, :18].max() < 1]
    print("no star or group fully passes:", "; ".join(away))
    group = {T[k][0]: [KINDS[g] for g in GROUPS if lo[k, g] > max(lo[k, 1:8])] for k in range(20)}
    print("a group passes better than any ordinary shining star:", {k: v for k, v in group.items() if v})
    used = {T[k][0]: int((lo[k, :15] == 1).sum()) for k in range(20)}
    print("how many of 15 star kinds fully pass each:", used)
    one = lo[:, :15].max(1)
    print("if one star could have every part that some star has: %.1f of 20" % one.sum())
    if not quick:
        chart({n: v for n, v in T}, tot)


def chart(rows, total):
    """The alignment chart: a filled dot passes, a ring with a dot passes in part."""
    kinds = KINDS
    INK, SOFT, GRID = "#191919", "#666666", "#dddddd"
    order = [("PEOPLE", range(18, 21), "#257de0"), ("OTHER LIFE", range(21, 25), "#257de0"), ("SHINING STARS", range(0, 9), "#f47230"),
             ("DYING AND DEAD STARS", range(9, 15), "#00a583"), ("STARS TOGETHER", range(15, 18), "#7a5cc9"), ("NEITHER", range(25, 30), "#8a8a8a")]
    X, x = {}, 0
    for _, ix, _ in order:
        for i in ix:
            X[i] = x
            x += 1
        x += .55
    XM = x - .55
    SEC = [("NEARLY EVERY STAR HAS THESE", ["Notices as a whole", "Lets some knocks in, not others", "Active without being poked", "Edge set by how far news returns", "Holds itself steady"]),
           ("ONLY SOME STARS HAVE THESE", ["Grows up", "Its past changes its answer", "Keeps a record", "Finds its shape again", "Room for a mind's worth of record", "Switches, with a lag", "Strong flow", "News goes round, returns changed", "Stays itself as its matter changes"]),
           ("STARS HAVE HALF OF THESE AT BEST", ["Passes on what it has", "One part lost, one ability lost", "Keeps a message by rewriting it"]),
           ("NO STAR IS KNOWN TO HAVE THESE", ["Gets ready beforehand", "Tells its own doing apart", "Uses a picture of itself"])]
    fig, ax = plt.subplots(figsize=(19, 17))
    ax.axis("off")
    L = -9.3
    ax.text(L, 5.85, "Stars own most of the parts, but no star has them all at once, and no star is known to have the last three.\nThis counts parts, not experience: a tree scores above a person in deep sleep.", fontsize=14.5, color=SOFT, va="center", linespacing=1.45)
    for name, ix, c in order:
        a, b = X[ix[0]], X[ix[-1]]
        ax.text((a + b) / 2, 4.55, name.replace("DYING AND ", "DYING, "), ha="center", fontsize=10.5, weight="bold", color=SOFT)
        ax.plot([a - .4, b + .4], [4.3, 4.3], color=c, lw=3)
        for i in ix:
            ax.text(X[i] - .12, .45, kinds[i].replace(" (dwarf nova)", "").replace("Person in deep sleep", "Person, deep sleep").replace("Person awake", "Person, awake"), rotation=62, ha="left", va="bottom", fontsize=11.5, color=INK, rotation_mode="anchor")
    col = {i: c for _, ix, c in order for i in ix}
    y = -.2
    for sec, names in SEC:
        ax.text(L, y, sec, fontsize=11.5, weight="bold", color=INK, va="center")
        ax.plot([L, XM - .5], [y - .38, y - .38], color=INK, lw=1)
        y -= .98
        for n in names:
            ax.text(L, y, n, fontsize=13, color=INK, va="center")
            for i in range(30):
                v, c = rows[n][i], col[i]
                if v is None:
                    ax.text(X[i], y, "?", ha="center", va="center", fontsize=15, color=SOFT)
                    continue
                ax.scatter(X[i], y, s=190, facecolor=c if v == 1 else "white", edgecolor=c, lw=1.6, alpha=1 if v else .45, zorder=3)
                if v == .5:
                    ax.scatter(X[i], y, s=55, color=c, zorder=4)
            ax.plot([L, XM - .5], [y - .46, y - .46], color=GRID, lw=.8)
            y -= .92
        y -= .12
    ax.text(L, y, "Parts out of 20", fontsize=13, weight="bold", color=INK, va="center")
    for i in range(30):
        t = total[i]
        ax.text(X[i], y, f"{t:g}", ha="center", va="center", fontsize=12, weight="bold", color=INK)
    y -= 1.0
    for k, (s, t) in enumerate(((1, "passes the test"), (.5, "passes in part"), (0, "fails, or never seen"))):
        xx = L + .3 + k * 5.2
        ax.scatter(xx, y, s=190, facecolor="#444444" if s == 1 else "white", edgecolor="#444444", lw=1.6, alpha=1 if s else .5)
        if s == .5:
            ax.scatter(xx, y, s=55, color="#444444")
        ax.text(xx + .45, y, t, fontsize=12, va="center", color=INK)
    ax.text(L + 16, y, "?", fontsize=15, color=SOFT, va="center")
    ax.text(L + 16.45, y, "nobody knows yet", fontsize=12, va="center", color=INK)
    ax.text(L, y - .65, "The tests were written before the scoring. Most dots are judged from published work and could move by half a step; that shifts a total by 1 or 2.\nWhether any star is conscious stays unknown. Starting from the parts found in minds on Earth is an assumption.", fontsize=12, color=SOFT, va="top", linespacing=1.5)
    ax.set(xlim=(L - .2, XM + 1.6), ylim=(y - 1.8, 6.9))
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
