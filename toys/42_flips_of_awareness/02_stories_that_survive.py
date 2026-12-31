"""Level 2 - how a pile of true stories can point the wrong way.
Status: [Established] (labels as in the README's label table).

A town of people make trips. On some trips a person gets a sudden feeling
and turns back. Some trips would have ended badly. Three things then decide
what a collector of stories ever hears:
  * turned back, danger was real  -> told widely
  * turned back, nothing happened -> mostly forgotten
  * no feeling, came to harm      -> not told as a story about feelings
World A: the feeling knows nothing (same rate with danger or without).
World B: the feeling is real and comes R times as often before danger.
The toy prints what the collector sees and what a full count sees. The
collector's pile looks striking even in world A, so its share of true hits
cannot tell the worlds apart without knowing who tells; the full count can.
All rates are chosen for clarity, not measured, except the recall ratio,
which is Watt et al. (2014): 2.09 matching dream pairs recalled of 4 against
0.86 mismatching.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402

TRIPS = 1_000_000_000
FEEL = 1e-3        # chance of a strong turn-back feeling on an ordinary trip
DANGER = 1e-3      # chance a trip would have ended badly
TELL_HIT = 0.5     # a feeling that came true is told
RECALL = 2.09 / 0.86   # measured memory advantage of a match (Watt et al. 2014)
TELL_MISS = 0.001  # a feeling that came to nothing reaches a collector


def world(g, trips, ratio):
    danger = g.binomial(trips, DANGER)
    safe = trips - danger
    hit = g.binomial(danger, min(1, FEEL * ratio))
    miss = g.binomial(safe, FEEL)
    return dict(hit=hit, miss=miss, unwarned=danger - hit, quiet=safe - miss,
                told_hit=g.binomial(hit, TELL_HIT), told_miss=g.binomial(miss, TELL_MISS))


def seen(w):
    pile = w["told_hit"] / max(1, w["told_hit"] + w["told_miss"])
    danger = w["hit"] + w["unwarned"]
    safe = w["miss"] + w["quiet"]
    ratio = (w["hit"] / danger) / (w["miss"] / safe)
    return pile, ratio


def main(quick=False):
    g = rng(7)
    trips = TRIPS // 50 if quick else TRIPS
    ratios = [1, 2, 5, 10, 30]
    print(f"{trips:,} trips, feeling on 1 in {1/FEEL:,.0f}, danger on 1 in {1/DANGER:,.0f}")
    print(f"told: {TELL_HIT:.0%} of feelings that came true, {TELL_MISS:.1%} of those that did not")
    rows = []
    for r in ratios:
        w = world(g, trips, r)
        pile, ratio = seen(w)
        rows.append((pile, ratio, w))
        print(f"  feeling {r:>2} times likelier before danger: hits {w['hit']:>4}, false alarms {w['miss']:>6}, "
              f"unwarned {w['unwarned']:>6}; share of told stories that came true {pile:.0%}; "
              f"full count finds x{ratio:.1f}")
    base = FEEL * DANGER * TELL_HIT / (FEEL * DANGER * TELL_HIT + FEEL * (1 - DANGER) * TELL_MISS)
    mem = FEEL * DANGER * RECALL / (FEEL * DANGER * RECALL + FEEL * (1 - DANGER))
    print(f"Expected share of told stories that came true when the feeling knows nothing: {base:.0%}")
    print(f"Memory alone, at the measured advantage of x{RECALL:.2f}, would lift 1 in 1,000 only to 1 in {1/mem:,.0f}:")
    print("  so most of the sorting is done by who bothers to tell, not by forgetting.")
    w = rows[0][2]
    fig, ax = plt.subplots(1, 2, figsize=(10.5, 4.3))
    a = ax[0]
    vals = [w["hit"], w["miss"], w["unwarned"]]
    told = [w["told_hit"], w["told_miss"], 0]
    y = np.arange(3)
    a.barh(y, vals, color="#c9d1dc", height=0.6, label="happened")
    a.barh(y, [max(t, 0.8) if t else 0 for t in told], color="#c8553d", height=0.6, label="reaches a collector")
    a.set_xscale("log")
    a.set_xlim(0.8, 6e8)
    a.set_yticks(y, ["felt it,\nturned back,\ndanger was real", "felt it,\nturned back,\nnothing happened", "felt nothing,\ncame to harm"], fontsize=8)
    for i, (v, t) in enumerate(zip(vals, told)):
        a.text(v * 1.2, i, f"{v:,} happened, {t} told", va="center", fontsize=8)
    a.invert_yaxis()
    a.set_xlabel("number of trips (log scale)")
    a.set_title("A feeling that knows nothing", fontsize=10)
    a.legend(fontsize=8, frameon=False, loc="upper right", bbox_to_anchor=(1.0, 1.02))
    b = ax[1]
    b.plot(ratios, [100 * r[0] for r in rows], "o-", color="#c8553d", label="collected stories: % that came true")
    b.plot(ratios, [r[1] for r in rows], "s-", color="#2f6690", label="full count: times likelier before danger")
    b.plot(ratios, ratios, ":", color="#2f6690", lw=1)
    b.set_xscale("log")
    b.set_yscale("log")
    b.set_xticks(ratios, [str(r) for r in ratios])
    b.set_yticks([1, 3, 10, 30, 100], ["1", "3", "10", "30", "100"])
    b.set_xlabel("how much likelier the feeling really is before danger")
    b.set_title("Stories look good either way. Count everyone.", fontsize=10)
    b.legend(fontsize=8, frameon=False, loc="lower right")
    for s in ax:
        s.spines[["top", "right"]].set_visible(False)
    fig.suptitle("[Established] Why lucky stories alone cannot answer the question")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
