"""Level 4 - most of the hits came from a few people. Does that mean anything?
Status: [Proposed here] (labels as in the README's label table).

Two registries logged predictions BEFORE events:
  British Premonitions Bureau, London: 723 predictions, 18 hits, 12 of them
  from two people.
  Central Premonitions Registry, New York: about 5,000, 50 hits, half of them
  from five people (second-hand figure).
If every prediction has the same small chance of being scored a hit, then a
group that sent a share s of all predictions gets a binomial number of the
hits. The toy finds how large s must be for the reported concentration to be
unremarkable, allowing for the fact that the top people were picked AFTER the
hits were counted, by simulating registries whose members send unequal
numbers. It also asks what a generous scorer could do: hits for favourites
marked k times as readily.
The missing number is how many predictions those people sent. No source read
here gives it.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402
from scipy.stats import binom  # noqa: E402

REG = {"London": dict(total=723, hits=18, top=2, got=12),
       "New York": dict(total=5000, hits=50, top=5, got=25)}


def share_needed(hits, got, level):
    """Smallest share of all predictions at which `got` or more hits has chance `level`."""
    s = np.linspace(0.001, 0.999, 9981)
    return s[np.argmax(binom.sf(got - 1, hits, s) >= level)]


def registry(g, senders, zipf, spec, sims):
    """Unequal senders, equal skill: how often do the top hit-holders reach `got`?"""
    w = 1 / np.arange(1, senders + 1) ** zipf
    w /= w.sum()
    h = g.multinomial(spec["hits"], w, size=sims)
    top = np.sort(h, axis=1)[:, -spec["top"]:].sum(axis=1)
    return np.mean(top >= spec["got"]), w[:spec["top"]].sum()


def main(quick=False):
    g = rng(18)
    sims = 4000 if quick else 40000
    out = {}
    for name, r in REG.items():
        lo, mid = (share_needed(r["hits"], r["got"], p) for p in (0.05, 0.5))
        out[name] = (lo, mid)
        print(f"{name}: {r['got']} of {r['hits']} hits from {r['top']} people.")
        print(f"  Unremarkable (5 % or better) only if they sent at least {100*lo:.0f} % of everything, "
              f"about {lo*r['total']:,.0f} of {r['total']:,}; typical at {100*mid:.0f} %, about {mid*r['total']:,.0f}.")
        for k in (2, 5):
            s = lo / (lo + k * (1 - lo))
            print(f"  If their predictions were marked as hits {k} times as readily, "
                  f"{100*s:.0f} % is enough, about {s*r['total']:,.0f}.")
        for z in (0, 1.0, 1.5, 2.0):
            p, sh = registry(g, 300, z, r, sims)
            print(f"  300 senders of equal skill, unevenness {z}: top {r['top']} send {100*sh:.0f} %, "
                  f"chance of this concentration {p:.4f}")
    fig, ax = plt.subplots(figsize=(8.6, 4.2))
    s = np.linspace(0.01, 0.95, 300)
    for (name, r), c in zip(REG.items(), ("#c8553d", "#2f6690")):
        ax.plot(100 * s, 100 * binom.sf(r["got"] - 1, r["hits"], s), color=c, lw=2)
        lo = out[name][0]
        ax.plot([100 * lo], [5], "o", color=c)
    ax.text(47, 63, "New York\n5 people, 25 of 50 hits", color="#2f6690", fontsize=9, ha="right")
    ax.text(68, 45, "London\n2 people, 12 of 18 hits", color="#c8553d", fontsize=9)
    ax.axhline(5, ls="--", lw=1, color="#333")
    ax.text(1, 7, "below this line it would be surprising", fontsize=8, color="#333")
    ax.set_xlabel("share of ALL predictions those few people sent, % (number not found yet)")
    ax.set_ylabel("chance of so many hits by luck, %")
    ax.set_ylim(0, 102)
    ax.set_xlim(0, 95)
    ax.spines[["top", "right"]].set_visible(False)
    fig.suptitle("[Proposed here] A few people had most of the hits: the one number that would decide it")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
