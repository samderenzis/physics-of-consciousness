"""Level 2 - Told or only admitted: do people leave out the tunnel, and what else do they leave out?

Status: [Proposed here]
Two ways round the same table. Of the people who tell no tunnel in their own story, how many say yes when
asked? And of the people who say yes when asked, how many had told it? The same is done for the other
features, and beside two published counts from Liège, one of free stories and one of answers to a
questionnaire. Then: how many could be hiding behind a culture where nobody told of a tunnel?
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig, toy_title  # noqa: E402
from _account_tools import BLUE, INK, MUTED, NAMES, NEAR_DEATH, ORANGE, accounts, clean, wilson  # noqa: E402

SIX = ("tunnel", "dead", "light", "outbody", "border", "peace")
CULTURES, CASES = 11, 274      # Kellehear's census, lower count of cases
ELEVEN = ("light", "outbody", "tunnel", "dead", "peace", "border", "review", "knowing", "one", "elsewhere", "time")
STORIES = {"peace": 80, "light": 69, "outbody": 53, "border": 40, "time": 35, "elsewhere": 19, "review": 16, "one": 14}
DANGER_NO = {"peace": 90, "light": 84, "outbody": 74, "border": 62, "time": 82, "elsewhere": 28, "review": 18, "one": 78}
COMA = {"peace": 91, "light": 76, "outbody": 79, "border": 61, "time": 75, "elsewhere": 34, "review": 26, "one": 69}
WEIGHT = (50, 140)             # people in the two asked groups


def asked_only(feature):
    """People who don't mention it: how many say yes when asked, and how many gave a clear answer."""
    rows = [r for r in accounts(NEAR_DEATH) if r[feature + "_T"] != "y" and r[feature + "_A"] in "yn"]
    return rows, [r for r in rows if r[feature + "_A"] == "y"]


def only_when_asked(quick, ax):
    """Of people who tell no tunnel (or light, or border), how many say yes when asked."""
    share = {}
    for f in SIX:
        rows, yes = asked_only(f)
        share[f] = (len(yes), len(rows))
        print(f"  {NAMES[f]:22s} said yes only when asked: {len(yes):2d} of {len(rows):2d}"
              f" = {100 * len(yes) / len(rows):.0f} %")
    others = np.median([share[f][0] / share[f][1] for f in SIX[1:]])
    print(f"  middle one of the other five: {100 * others:.0f} %")
    rows, yes = asked_only("tunnel")
    for code, word in (("y", "had heard of such experiences"), ("n", "had never heard of them")):
        k, n = sum(r["heard"] == code for r in yes), sum(r["heard"] == code for r in rows)
        print(f"  tunnel, {word}: {k} of {n} = {100 * k / n:.0f} %")
    untold = [r for r in accounts(NEAR_DEATH) if r["tunnel_T"] != "y"]
    like = sum(r["tunnel_like"] == "y" for r in untold)
    print(f"  no tunnel told: {len(untold)}; unsure when asked {sum(r['tunnel_unsure'] == 'u' for r in untold)};"
          f" clear movement through something dark or enclosed {like}, perhaps {sum(r['tunnel_like'] == '?' for r in untold)}")
    have = [r for r in accounts(NEAR_DEATH) if r["tunnel_A"] == "y"]
    spoken = sum(r["tunnel_T"] == "y" for r in have) / len(have)
    print(f"  of {len(have)} who say yes when asked, {100 * spoken:.0f} % had told it")
    each = CASES / CULTURES
    top = 1 - 0.05 ** (1 / each)
    print(f"  a culture with {each:.0f} accounts and no tunnel told: at most {100 * top:.0f} % tell of one,"
          f" so at most {100 * top / spoken:.0f} % could have had one (19 times in 20)")
    if quick:
        return
    order = sorted(SIX, key=lambda f: share[f][0] / share[f][1])
    for i, f in enumerate(order):
        k, n = share[f]
        lo, hi = wilson(k, n)
        ax.plot([100 * lo, 100 * hi], [i, i], color=MUTED, lw=1.5)
        ax.plot(100 * k / n, i, "o", ms=10, color=ORANGE if f == "tunnel" else BLUE)
        ax.text(100 * hi + 2, i, f"{k} of {n}", va="center", fontsize=9, color=INK)
    ax.set_yticks(range(len(order)), [NAMES[f] for f in order])
    ax.set_xlim(0, 105)
    clean(ax, "percent who say yes only when asked (line: 95 % range)", title="Left out of the story, then confirmed when asked")


def telling(feature):
    """Of those who say yes when asked, how many had told it."""
    yes = [r for r in accounts(NEAR_DEATH) if r[feature + "_A"] == "y"]
    return sum(r[feature + "_T"] == "y" for r in yes), len(yes)


def ranks(v):
    """Rank of each value, smallest first."""
    return np.argsort(np.argsort(v, kind="stable"), kind="stable")


def told_at_all(quick, ax):
    """Of people who say yes when asked, how many had told it."""
    ours = {f: telling(f) for f in ELEVEN}
    liege = {f: STORIES[f] * sum(WEIGHT) / (DANGER_NO[f] * WEIGHT[0] + COMA[f] * WEIGHT[1]) for f in STORIES}
    for f in ELEVEN:
        k, n = ours[f]
        extra = f"   published {100 * liege[f]:.0f} %" if f in liege else ""
        print(f"  {NAMES[f]:28s} told by {k:2d} of {n:2d} who had it = {100 * k / n:.0f} %{extra}")
    a = [ours[f][0] / ours[f][1] for f in liege]
    b = [liege[f] for f in liege]
    r = np.corrcoef(ranks(a), ranks(b))[0, 1]
    shuffles = np.random.default_rng(3).permuted(np.tile(ranks(b), (20000, 1)), axis=1)
    chance = np.mean([np.corrcoef(ranks(a), s)[0, 1] >= r for s in shuffles[:2000 if quick else 20000]])
    print(f"  the two orders agree with rank correlation {r:.2f} over {len(a)} features; luck does as well {100 * chance:.1f} % of the time")
    if quick:
        return
    order = sorted(ELEVEN, key=lambda f: ours[f][0] / ours[f][1])
    for i, f in enumerate(order):
        k, n = ours[f]
        ax.plot(100 * k / n, i, "o", ms=10, color=BLUE, label="this count" if i == 0 else None)
        if f in liege:
            ax.plot(100 * liege[f], i, "D", ms=8, color=ORANGE, label="published, Liège" if i == 0 else None)
        ax.text(103, i, f"{k} of {n}", fontsize=8.5, va="center", color=INK)
    ax.set_yticks(range(len(order)), [NAMES[f] for f in order])
    ax.set_xlim(0, 101)
    ax.legend(frameon=False, loc="lower right", fontsize=9)
    clean(ax, "of those who say yes when asked, percent who had told it unasked", title="Light gets told. Timelessness and oneness mostly don't")


def told_then_denied():
    """Over all people asked: two more features, and how often a told feature is denied when asked."""
    rows = accounts()
    for f in ("realer", "being"):
        yes = [r for r in rows if r[f + "_A"] == "y"]
        k = sum(r[f + "_T"] == "y" for r in yes)
        print(f"  every kind of experience, {NAMES[f]}: told by {k} of {len(yes)} who say yes when asked = {100 * k / len(yes):.0f} %")
    fs = ("time", "elsewhere", "border", "tunnel", "one", "knowing", "review", "light", "peace", "outbody", "dead", "being", "realer")
    no = [r[f + "_T"] == "y" for r in rows for f in fs if r[f + "_A"] == "n"]
    print(f"  answered no when asked, though they had told it: {sum(no)} of {len(no)} = {100 * np.mean(no):.0f} %")


def main(quick=False):
    print(toy_title(__file__), "\n")
    fig = None if quick else plt.figure(figsize=(8.6, 9.6))
    g = None if quick else fig.add_gridspec(2, 1)
    only_when_asked(quick, None if quick else fig.add_subplot(g[0]))
    told_at_all(quick, None if quick else fig.add_subplot(g[1]))
    told_then_denied()
    if quick:
        return
    fig.suptitle("What people tell by themselves, and what they only say when asked", fontsize=12)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
