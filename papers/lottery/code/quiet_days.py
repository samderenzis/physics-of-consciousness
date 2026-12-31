"""Do more tickets match on magnetically quiet days?  Rules: record/quiet-days-before-running.md   (NumPy and SciPy)
    python3 quiet_days.py LOTO_TABLE EUROMILLIONS_TABLE AP_FILE
AP_FILE: one line a day, date (YYYY-MM-DD), a comma, the daily Ap."""
import sys
import numpy as np
from scipy.stats import t as T, rankdata
from first_analysis import odds, load, col, lean
AP = dict((l.split(",")[0], float(l.split(",")[1])) for l in open(sys.argv[3]).read().split() if l[:2] in ("19", "20"))
def one(name, path, n, base, top, low):
    R = load(path); P = odds(n); q = P[4] / sum(P[j] for j in base); have = [r["date"] in AP for r in R]
    R = [r for r, h in zip(R, have) if h]; a, b = col(R, top), col(R, low); ap = np.array([AP[r["date"]] for r in R]); g = np.arange(len(R)) // 10; G = g.max() + 1
    e = lambda m: 100 * lean(a[m].sum() / b[m].sum() / q, 4, base, P); se = lambda J: ((G-1) / G * ((J - J.mean()) ** 2).sum()) ** .5
    print(f"{name}: {len(R)} draws, {have.count(False)} without an Ap value; Ap from {ap.min():.0f} to {ap.max():.0f}, middle value {np.median(ap):.0f}")
    for cut in (5, 10):
        quiet = ap < cut; Q, O = [np.array([e(s & (g != i)) for i in range(G)]) for s in (quiet, ~quiet)]; k = T.ppf(.95, G-1)
        print(f"  Ap < {cut:2d}: {quiet.sum():4d} quiet, lean {e(quiet):+.2f} give or take {se(Q):.2f}, ceiling {e(quiet)+k*se(Q):.2f} | {(~quiet).sum():4d} others, {e(~quiet):+.2f} give or take {se(O):.2f}"
              f" | quiet minus others {e(quiet)-e(~quiet):+.2f} give or take {se(Q-O):.2f}, z {(e(quiet)-e(~quiet))/se(Q-O):+.2f}")
    x, y = rankdata(ap), rankdata(a / b); r = np.corrcoef(x, y)[0, 1]; rng = np.random.default_rng(1995); x0 = x - x.mean(); y0 = y - y.mean()
    S = np.array([(rng.permutation(x0) * y0).sum() for _ in range(10000)]) / (x0.std() * y0.std() * len(x))
    print(f"  no cut: rank correlation of Ap with the share of hits {r:+.3f} (the claim wants a minus), one-sided p = {(1 + (S <= r).sum()) / 10001:.3f}")
one("French Loto", sys.argv[1], 49, (0, 1), "b4", "base")
one("EuroMillions", sys.argv[2], 50, (1,), "s4", "s1")
