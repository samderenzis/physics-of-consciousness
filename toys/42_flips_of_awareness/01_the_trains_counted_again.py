"""Level 1 - the 1956 train study counted again, every day given a turn.
Status: [Established] (labels as in the README's label table).

Cox (1956) asked whether fewer people ride trains that are about to crash.
He scored a "hit" when the crash day had the fewest passengers of eight days
in a row, and again when it had the fewest of five same weekdays. His table
is typed in below and reproduces his own totals: 8.5 hits of 28 by days and
10 of 27 by weeks (ties shared).
The toy then asks three things he did not:
  * how many hits does each ORDINARY day score when it takes the crash day's place?
  * how large is the drop, as a ratio to the usual load, not just its rank?
  * what is left when two rows from one crash are added together, because
    one crash is one event?
Two pairings are judgement calls: train 99 on 2 February 1952 carries two railroad
labels, and one date (NYC5, berth) could not be read and is taken from its coach row.
Data read from the text of the paper by a page reader, not by eye; the match
to all four of Cox's own totals is the check on the typing.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402
from scipy.stats import binom  # noqa: E402

N = float("nan")
COLS = ["D-28", "D-21", "D-14", "D-7", "D-6", "D-5", "D-4", "D-3", "D-2", "D-1", "crash"]
# (kind, train, crash date, loads in COLS order)
ROWS = [
    ("coach", "BM60", "1953-05-07", 32, 33, 32, 36, 83, 53, 44, 34, 34, 32, 23),
    ("coach", "CP1115", "1951-12-18", 166, 179, 182, 182, 163, 173, 166, 173, 173, 151, 203),
    ("coach", "CV2960", "1953-02-21", N, N, 105, 123, 85, 62, 54, 46, 46, 80, 126),
    ("coach", "CEI332", "1951-07-15", 25, 40, 187, 173, 131, 94, 75, 124, 140, 187, 147),
    ("coach", "Georgian", "1952-06-15", 54, 53, 55, 35, 70, 62, 48, 53, 60, 68, 9),
    ("coach", "LN15", "1952-12-15", 66, 91, 69, 150, 136, 100, 120, 87, 118, 86, 55),
    ("coach", "99", "1952-02-02", 128, 107, 63, 77, 110, 33, 48, 51, 52, 133, 85),
    ("coach", "NYC5", "1953-03-27", 61, 119, 97, 109, 84, 161, 49, 84, 86, 81, 55),
    ("coach", "NYC12", "1953-03-27", 45, 91, 98, 86, 84, 185, 66, 65, 60, 82, 109),
    ("coach", "NYC27", "1950-10-04", 150, 94, 86, 57, 93, 87, 79, 90, 62, 59, 53),
    ("coach", "WM2", "1951-02-14", 3, 5, 5, 6, 7, 2, 10, 7, 7, 6, 9),
    ("berth", "ACL2", "1953-04-20", 49, 57, 58, 53, 50, 55, 52, 54, 41, 45, 52),
    ("berth", "SF2", "1954-09-22", 79, 86, 71, 73, 78, 50, 71, 77, 75, 66, 48),
    ("berth", "SF4", "1954-09-06", 14, 11, 14, 11, 11, 14, 6, 12, 6, 8, 3),
    ("berth", "SF15", "1953-11-13", 50, 54, 42, 55, 61, 50, 38, 49, 70, 49, 63),
    ("berth", "SF19", "1954-08-22", 36, 54, 45, 43, 55, 44, 51, 58, 42, 52, 35),
    ("berth", "SF20", "1954-11-24", 54, 47, 54, 32, 41, 82, 46, 36, 60, 37, 40),
    ("berth", "Georgian", "1952-06-15", 128, 49, 73, 106, 56, 49, 45, 55, 83, 89, 159),
    ("berth", "MIL15", "1952-12-15", 34, 45, 35, 69, 41, 35, 53, 63, 50, 29, 46),
    ("berth", "MIL16a", "1953-05-31", 20, 20, 15, 18, 25, 15, 13, 16, 24, 13, 19),
    ("berth", "MIL16b", "1954-09-05", 36, 45, 30, 28, 36, 53, 55, 32, 62, 56, 42),
    ("berth", "KCS1", "1951-08-10", 9, 13, 16, 30, 30, 13, 15, 12, 20, 16, 12),
    ("berth", "99", "1952-02-02", 33, 22, 47, 66, 37, 36, 33, 49, 62, 56, 25),
    ("berth", "NYC5", "1953-03-27", 45, 33, 54, 48, 23, 43, 35, 26, 31, 44, 31),
    ("berth", "NYC12", "1953-03-27", 65, 73, 88, 103, 40, 120, 100, 54, 69, 73, 96),
    ("berth", "NYC27", "1950-10-04", 140, 144, 111, 129, 159, 143, 135, 109, 95, 77, 96),
    ("berth", "PRR17", "1953-09-06", 8, 13, 15, 16, 9, 16, 13, 12, 20, 15, 11),
    ("berth", "PRR173", "1953-01-15", 169, 68, 57, 182, 132, 114, 56, 196, 176, 180, 161),
]
DAYS = list(range(3, 11))          # D-7 ... crash
WEEKS = [0, 1, 2, 3, 10]           # same weekday, four earlier weeks and the crash


def hits(loads, cols):
    """Times each day in cols is the emptiest, ties shared. Rows with gaps dropped."""
    x = loads[:, cols]
    x = x[~np.isnan(x).any(axis=1)]
    low = x == x.min(axis=1, keepdims=True)
    return (low / low.sum(axis=1, keepdims=True)).sum(axis=0), len(x)


def merge(rows):
    """Add rows that share a train and a date: one crash, one row."""
    out = {}
    for _, train, date, *v in rows:
        key = (train, date)
        out[key] = out.get(key, 0) + np.array(v, float)
    return out


def drop_test(loads, cols, draws, g):
    """Mean log(crash load / geometric mean of the ordinary days) and a permutation p."""
    x = np.log(loads[:, cols])
    x = x[~np.isnan(x).any(axis=1)]
    centred = x - x.mean(axis=1, keepdims=True)
    k = len(cols)
    seen = centred[:, -1].mean() * k / (k - 1)
    pick = g.integers(0, k, (draws, len(x)))
    fake = centred[np.arange(len(x)), pick].mean(axis=1) * k / (k - 1)
    return np.exp(seen), (np.sum(fake <= seen) + 1) / (draws + 1), len(x)


def spread(loads, cols, draws, g):
    """90 % range for the crash load as a share of usual, resampling trains."""
    x = np.log(loads[:, cols])
    x = x[~np.isnan(x).any(axis=1)]
    d = x[:, -1] - x[:, :-1].mean(axis=1)
    b = d[g.integers(0, len(d), (draws, len(d)))].mean(axis=1)
    return np.exp(np.percentile(b, [5, 95]))


def main(quick=False):
    g = rng(1956)
    draws = 20000 if quick else 400000
    loads = np.array([r[3:] for r in ROWS], float)
    d, nd = hits(loads, DAYS)
    w, nw = hits(loads, WEEKS)
    print("Hits when each day takes the crash day's place (Cox's method)")
    print("  by days :", {COLS[c]: float(h) for c, h in zip(DAYS, d)}, f"of {nd}, chance {nd/8:.2f}")
    print("  by weeks:", {COLS[c]: float(h) for c, h in zip(WEEKS, w)}, f"of {nw}, chance {nw/5:.1f}")
    print(f"  exact one-sided chance of 8 or more of {nd}: {binom.sf(7, nd, 1/8):.4f}, 9 or more: {binom.sf(8, nd, 1/8):.4f}")
    print(f"  exact one-sided chance of 10 or more of {nw}: {binom.sf(9, nw, 1/5):.4f}")
    one = merge(ROWS)
    m = np.array(list(one.values()))
    md, mnd = hits(m, DAYS)
    mw, mnw = hits(m, WEEKS)
    print(f"One crash, one row: {len(one)} trains; crash-day hits {md[-1]:.1f} of {mnd} by days "
          f"(chance {mnd/8:.1f}, p {binom.sf(np.ceil(md[-1])-1, mnd, 1/8):.3f}), {mw[-1]:.1f} of {mnw} by weeks "
          f"(chance {mnw/5:.1f}, p {binom.sf(np.ceil(mw[-1])-1, mnw, 1/5):.3f})")
    geo = one[("Georgian", "1952-06-15")]
    print("  the Georgian, coach and berth together, D-28 to crash:", [int(v) for v in geo],
          "-> crash-day rank from emptiest", int(np.sum(geo < geo[-1]) + 1), "of", len(geo))
    res = {}
    for name, x in (("rows as Cox had them", loads), ("one row per train", m)):
        for tag, cols in (("days", DAYS), ("weeks", WEEKS)):
            r, p, n = drop_test(x, cols, draws, g)
            res[(name, tag)] = (r, p, n)
            print(f"  size of the drop, {name}, {tag}: crash load is {100*r:.0f} % of usual, one-sided p {p:.3f} (n {n})")
    lo, hi = spread(m, DAYS, 20000, g)
    print(f"  one row per train, days: 90 % range {100*lo:.0f} to {100*hi:.0f} % of usual, "
          f"so between {100*(1-lo):.0f} % staying away and {100*(hi-1):.0f} % extra")
    tot = np.nansum(loads[~np.isnan(loads).any(axis=1)], axis=0)
    print("  all passengers added up, rows with no gaps:", {c: int(t) for c, t in zip(COLS, tot)})
    ordinary = np.mean(tot[DAYS[:-1]])
    print(f"  crash day {int(tot[-1])} against an ordinary-day mean of {ordinary:.0f}: {100*(tot[-1]/ordinary-1):+.1f} %")

    fig, ax = plt.subplots(1, 2, figsize=(10.5, 4.2))
    for a, h, cols, n, k, t in ((ax[0], w, WEEKS, nw, 5, "Same weekday, week by week"),
                                (ax[1], d, DAYS, nd, 8, "Eight days in a row")):
        col = ["#8a94a6"] * (len(cols) - 1) + ["#c8553d"]
        a.bar(range(len(cols)), h, color=col, width=0.7)
        a.axhline(n / k, color="#333", lw=1, ls="--")
        a.text(1.0 if k == 5 else 4.0, n / k + 0.15, "chance", ha="center", fontsize=8, color="#333")
        for i, v in enumerate(h):
            a.text(i, v + 0.12, f"{v:g}", ha="center", fontsize=9)
        a.set_xticks(range(len(cols)), [COLS[c].replace("crash", "crash\nday") for c in cols], fontsize=8)
        a.set_ylabel("times this day was the emptiest")
        a.set_title(t, fontsize=10)
        a.set_ylim(0, 11.5)
        a.spines[["top", "right"]].set_visible(False)
    fig.suptitle("[Established] Trains that crashed: was the crash day unusually empty?")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
