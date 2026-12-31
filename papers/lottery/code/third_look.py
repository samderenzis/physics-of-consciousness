"""Sums added after the third review: both ends of the ranges, the quiet-day gap of both games together, EuroMillions
since its last change.   (NumPy and SciPy)      python3 third_look.py LOTO_TABLE EUROMILLIONS_TABLE"""
import sys
from scipy.stats import t as T
from first_analysis import odds, load, col, way2
L, E = load(sys.argv[1]), load(sys.argv[2])
def one(name, R, n, base, top, low):
    P = odds(n); e, s, G, _ = way2(col(R, top), col(R, low), P[4]/sum(P[j] for j in base), 4, base, P); t = T.ppf(.95, G-1)
    print(f"{name}: {len(R)} draws, {R[0]['date']} to {R[-1]['date']}: {100*e:+.3f} give or take {100*s:.3f}, from {100*(e-t*s):+.2f} to {100*(e+t*s):+.2f}")
one("French Loto", L, 49, (0, 1), "b4", "base"); one("EuroMillions", E, 50, (1,), "s4", "s1")
one("EuroMillions, up to January 2020", [r for r in E if r["date"] < "2020-02-01"], 50, (1,), "s4", "s1")
one("EuroMillions, since February 2020", [r for r in E if r["date"] >= "2020-02-01"], 50, (1,), "s4", "s1")
print("Quiet minus other, both games weighed by precision (from quiet_days.txt and quiet_hours.txt)")
for name, a, sa, b, sb in (("Ap under 5, day of the draw", -.45, .64, .20, .85), ("Ap under 10, day of the draw", -.17, .70, 1.15, .69), ("Ap under 5, day before", -.93, .70, .72, .76), ("Ap under 5, day after", -.56, .65, .04, .79), ("ap under 5, 18 to 21 h", -.42, .67, 1.03, .75)):
    w, v = sa**-2, sb**-2; print(f"  {name}: {(w*a+v*b)/(w+v):+.2f} give or take {(w+v)**-.5:.2f}")
