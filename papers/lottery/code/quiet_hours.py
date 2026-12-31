"""Quiet days beside the draw, and quiet hours at the draw.  Rules: record/quiet-hours-before-running.md   (NumPy and SciPy)
    python3 quiet_hours.py LOTO_TABLE EUROMILLIONS_TABLE kp-daily.csv kp-3-hourly.csv      (both files from github.com/datasets/kp-index)"""
import csv, sys
from datetime import date, timedelta
import numpy as np
from scipy.stats import rankdata
from first_analysis import odds, load, col, lean
DAY = {r["date"]: float(r["ap_daily"]) for r in csv.DictReader(open(sys.argv[3]))}
HOURS = {r["time"][:10]: float(r["ap"]) for r in csv.DictReader(open(sys.argv[4])) if r["time"][11:13] == "18"}
def look(name, R, n, base, top, low, value):
    P = odds(n); q = P[4] / sum(P[j] for j in base); v = [value(date.fromisoformat(r["date"])) for r in R]; keep = [i for i, x in enumerate(v) if x is not None]
    ap = np.array([v[i] for i in keep]); a, b = col(R, top)[keep], col(R, low)[keep]; g = np.arange(len(keep)) // 10; G = g.max() + 1; quiet = ap < 5
    e = lambda m: 100 * lean(a[m].sum() / b[m].sum() / q, 4, base, P); gap = lambda k: e(quiet & k) - e(~quiet & k); J = np.array([gap(g != i) for i in range(G)]); s = ((G-1) / G * ((J - J.mean())**2).sum())**.5
    d = gap(np.ones(len(ap), bool)); x, y = rankdata(ap), rankdata(a / b); x = (x - x.mean()) / x.std(); y = (y - y.mean()) / y.std(); r = (x*y).mean(); rng = np.random.default_rng(1995)
    p = (1 + sum((rng.permutation(x)*y).mean() <= r for _ in range(10000))) / 10001
    print(f"  {name:34s} {len(ap)} draws, {quiet.sum():4d} quiet | quiet minus others {d:+.2f} give or take {s:.2f}, z {d/s:+.2f} | rank correlation {r:+.3f}, p = {p:.3f}")
for game, path, *k in (("French Loto", sys.argv[1], 49, (0, 1), "b4", "base"), ("EuroMillions", sys.argv[2], 50, (1,), "s4", "s1")):
    R = load(path); print(game)
    for lag, w in ((-1, "day before"), (0, "draw day"), (1, "day after")): look("daily Ap, " + w, R, *k, lambda d, lag=lag: DAY.get((d + timedelta(lag)).isoformat()))
    look("three-hour ap, 18 to 21 h UT", R, *k, lambda d: HOURS.get(d.isoformat()))
