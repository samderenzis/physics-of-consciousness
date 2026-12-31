"""Level 3 - Reading a sign back to the day it was born.

Status: [Proposed here] The method is a geologist's. The made-up accounts copy how late the real ones were told.
"""
import csv
import os
import sys

from scipy.optimize import brentq

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng  # noqa: E402
from _weird import BLUE, INK, ORANGE, SOFT, faint_grid, finish  # noqa: E402

DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "data", "section89_birthmarks", "told_by_years.tsv")
BIRTH, OVERALL = .20, .30


def real_accounts():
    """Years since, and the signs told, for each dated account."""
    with open(DATA, newline="") as f:
        rows = [r for r in csv.DictReader(f, delimiter="\t") if r["years"] != "-"]
    return np.array([float(r["years"]) for r in rows]), {k: np.array([int(r[k]) for r in rows]) for k in rows[0] if k not in ("years", "heard")}


def grown(years, birth, rate):
    """Share who tell of a sign: some had it from the start, others pick it up as the years pass."""
    return birth + (1 - birth) * (1 - np.exp(-rate * np.log1p(years)))


def rate_for(years, birth):
    return brentq(lambda r: grown(years, birth, r).mean() - OVERALL, 0, 20)


def gain(counts, told, bins):
    """How much better the accounts fit if the sign may be there from the first day. Also the best birth share."""
    top = {}
    births = np.linspace(0, .8, 41)
    table = np.full((len(births), len(told)), -np.inf)
    for i, b in enumerate(births):
        for rate in np.concatenate([[0], np.geomspace(.002, 1, 40)]):
            p = np.clip(grown(bins, b, rate), 1e-9, 1 - 1e-9)
            table[i] = np.maximum(table[i], told @ np.log(p) + (counts - told) @ np.log(1 - p))
    top = table.max(0)
    return 2 * (top - table[0]), births[table.argmax(0)]


def shown(n, years, fresh, birth, g, tries):
    """How often n accounts show that the sign was there at birth, when neither its start nor its growth is known."""
    r = rate_for(years, birth)
    late, chance = np.unique(years, return_counts=True)
    bins = np.concatenate([[1 / 24], late])
    first = int(round(fresh * n))
    counts = np.column_stack([np.full(tries, first), g.multinomial(n - first, chance / chance.sum(), tries)])
    told = g.binomial(counts, grown(bins, birth, r))
    return np.mean(gain(counts, told, bins)[0] > 2.706)   # 1 in 20, one-sided


def main(quick=False):
    years, signs = real_accounts()
    g = rng(3)
    tries = 200 if quick else 2000
    print(f"{len(years)} dated accounts, half of them told {np.median(years):.0f} years or more afterwards; {np.sum(years < 1)} within a year")
    sizes = np.array([10, 20, 40, 80, 160, 320, 640, 1280])
    lines = {}
    for name, fresh in (("told as late as the real ones", 0), ("half of them told within a month", .5)):
        lines[name] = np.array([shown(n, years, fresh, BIRTH, g, tries) for n in sizes])
        n80 = np.exp(np.interp(.8, np.maximum.accumulate(lines[name]), np.log(sizes)))
        print(f"{name}: a sign present at birth in 1 of 5 is shown 8 times in 10 with about {n80:.0f} accounts")
    here, false = (shown(len(years), years, 0, b, g, tries) for b in (BIRTH, 0))
    print(f"with the {len(years)} we have: shown {100*here:.0f} times in 100; wrongly shown when it was all made later {100*false:.0f} times in 100")
    fig, (left, rght) = plt.subplots(1, 2, figsize=(12, 5.4))
    t = np.linspace(0, 40, 200)
    for birth, c, s in ((BIRTH, BLUE, "born with it"), (0, ORANGE, "made on the way")):
        left.plot(t, 100 * grown(t, birth, rate_for(years, birth)), color=c, lw=3, label=s)
    left.set_xlabel("years between the event and the telling")
    left.set_ylabel("tell of the sign, %")
    left.set_ylim(0, 50)
    left.set_title("Alike late, apart on the first day")
    left.legend(loc="lower right")
    faint_grid(left)
    for (name, y), c, m in zip(lines.items(), (INK, BLUE), ("s", "o")):
        rght.plot(sizes, 100 * y, color=c, marker=m, lw=2.5, label=name)
    rght.axhline(80, color=SOFT, lw=1, ls="--")
    rght.set_xscale("log")
    rght.set_xticks(sizes, [f"{s:,}" for s in sizes])
    rght.minorticks_off()
    rght.set_ylim(0, 104)
    rght.set_xlabel("accounts")
    rght.set_ylabel("birth shown, %")
    rght.set_title("Fresh accounts do most of the work")
    rght.legend(loc="lower right")
    faint_grid(rght)
    finish(fig, __file__, "If half the accounts are taken within a month, 15 do the work of 67.", 74)
    print("the real signs, read back to the first telling (not planned):")
    for k, v in signs.items():
        up, best = gain(np.ones((1, len(years))), v[None, :], years)
        print(f"  {k:9} told by {100*v.mean():.0f} %, best share at the first telling {100*best[0]:.0f} %, "
              + ("there from the start" if up[0] > 2.706 else "can't tell from grown later"))
    return lines


if __name__ == "__main__":
    main(quick=quick_flag())
