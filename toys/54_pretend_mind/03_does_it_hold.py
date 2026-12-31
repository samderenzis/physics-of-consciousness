"""Level 3 - 100 random settings: does the verdict survive when every setting is moved by up to a factor of two?
Status: [Proposed here].

The rule was fixed beforehand: the verdict stands only if it holds in at least 90 of 100 draws,
and only if every comparison star fails. The draws take most of an hour, so they are stored in
data/section54_draws.json, and the toy works one of them out again as a check.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import ROOT, np, plt, quick_flag, savefig, toy_title  # noqa: E402
from _star_mind import DEFAULT, Star, rng  # noqa: E402
from _star_mind_tests import build, changed, mine_or_not, ringing, verdict  # noqa: E402

WHO = ["2", "4", "5", "busy", "borrowed", "timer", "habit", "dull"]
SAY = ["remembers", "uses its picture", "checks its picture", "rich, no picture", "a twin's picture", "timer trick", "practised habit", "extra friction"]


def again(k, stored):
    """One draw worked out from its number: the three pass marks of the star that uses its picture."""
    r = rng(31, 100 + k)
    s = {n: float(2 ** r.uniform(-1, 1)) for n in DEFAULT}
    star = Star(100 + k, s)
    b, m = build(star, 4)
    new = dict(mine=mine_or_not(b, m, k, 90)[0], ratio=ringing(b, m, k, 12, 1000)[0], notices=changed(b, m, star.body, k, "soften", 12, 4500, pats=1)[0])
    print(f"\ndraw {k} worked out again: " + ", ".join(f"{a} {v:.3f} (stored {stored['4'][a]:.3f})" for a, v in new.items()))


def report(rows):
    print(f"{len(rows)} random settings. Share of draws passing each test:")
    print(f"{'':10s}" + "".join(f"{x:>16s}" for x in ("A mine/not", "B uses it", "C notices", "D knows picture", "A+B+C", "all four")))
    for w in WHO:
        P = np.array([verdict(x[w]) for x in rows], float)
        a = P[:, :3].all(1).mean()
        print(f"{w:10s}" + "".join(f"{100 * x:15.0f}%" for x in [*P.mean(0), a, P.all(1).mean()]))

    def med(w, k):
        return np.median([x[w][k] for x in rows])

    for w in WHO:
        print(f"{w:10s} medians: " + ", ".join(f"{k} {med(w, k):.2f}" for k in ("mine", "ratio", "steady", "notices", "steady_soft", "steady_garble", "doubt")))
    g = [x["2"]["faintest"] / x["4"]["faintest"] for x in rows if np.isfinite(x["2"]["faintest"])]
    print(f"star 4 notices a hit this many times fainter than star 2: median {np.median(g):.1f}, 5 to 95 % {np.quantile(g, .05):.1f} to {np.quantile(g, .95):.1f}")
    share = lambda n, a: np.mean([x[n]["steady_" + a] < 0 for x in rows])                     # noqa: E731
    print("shakes harder than a star with no mind: after the body changes, "
          f"{share('4', 'soft'):.0%} of draws for star 4 and {share('5', 'soft'):.0%} for star 5; after false readings, "
          f"{share('4', 'garble'):.0%} and {share('5', 'garble'):.0%}")
    return {w: np.mean([all(verdict(x[w])[:3]) for x in rows]) for w in WHO}


def main(quick=False):
    print(toy_title(__file__), "\n")
    rows = json.load(open(os.path.join(ROOT, "data", "section54_draws.json")))
    passed = report(rows)
    again(0, rows[0])
    if quick:
        return
    fig, ax = plt.subplots(figsize=(9.5, 4.6))
    y = np.arange(len(WHO))[::-1]
    ax.barh(y, [100 * passed[w] for w in WHO], color=["#2a78d6" if w in ("4", "5") else "#9a9a94" for w in WHO], height=0.62)
    for yy, w in zip(y, WHO):
        ax.text(100 * passed[w] + 1, yy, f"{100 * passed[w]:.0f}", va="center")
    ax.axvline(90, color="#d9622b", ls="--")
    ax.set_yticks(y, SAY)
    ax.set_xlim(0, 108)
    ax.set_xlabel("settings out of 100 in which it acts as if it knows itself (dashed: the bar)")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    fig.suptitle("The verdict holds, but a near twin's picture passes too often", fontsize=12)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
