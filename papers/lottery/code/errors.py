"""Where the errors in the paper come from, and what they'd be if tickets were independent.   (NumPy and SciPy)
    python3 errors.py LOTO_TABLE EUROMILLIONS_TABLE"""
import sys
import numpy as np
from scipy.optimize import brentq
from scipy.stats import t as T, norm
from first_analysis import odds, load, col, lean, way2
for name, path, n, base, top, low, five, per, one in (("French Loto", sys.argv[1], 49, (0, 1), "b4", "base", ("b5", "n5"), 10, None), ("EuroMillions", sys.argv[2], 50, (1,), "s4", "s1", ("s5", "m5", "z5"), 66, 3)):
    R = load(path); P = odds(n); q = sum(P[j] for j in base); a, b = col(R, top), col(R, low); e, se, G, _ = way2(a, b, P[4]/q, 4, base, P); t = T.ppf(.95, G-1)
    slope = one or 4 - P[1]/q; alone = a.sum()**-.5 / slope; top95 = e + t*se
    print(f"{name}: {len(R)} draws, {G} blocks, t = {t:.3f}, lean {100*e:+.3f}, jackknife error {100*se:.3f}, ceiling {100*top95:.3f}; error if tickets were independent {100*alone:.3f}, variance {(se/alone)**2:.1f} times that")
    r = (1+top95)**4 * q / sum(P[j]*(1+top95)**j for j in base)
    half = brentq(lambda x: (.5*(1+x)**4 + .5) * q / (.5*sum(P[j]*(1+x)**j for j in base) + .5*q) - r, 0, .1); print(f"  if only half the tickets can lean, their ceiling is {100*half:.2f}")
    hit = sum(col(R, c) for c in five); fair = b/q*per*P[5]; d = hit - fair; s = d.std(ddof=1)*len(d)**.5; po = fair.sum()**.5
    print(f"  all five balls: {hit.sum():,.0f}, by luck {fair.sum():,.0f}, apart by {d.sum():+.0f}; error if independent {po:.0f} ({d.sum()/po:+.1f} errors), from the spread between draws {s:.0f} ({d.sum()/s:+.1f} errors), variance {(s/po)**2:.1f} times; most that fits {d.sum():+.0f} + 1.645 x {s:.0f} = {d.sum()+1.645*s:.0f}")
p = 2*norm.sf(1.23/.60); print(f"Mondays, +1.23 give or take 0.60: p = {p:.2f} two-sided, {min(1, 9*p):.2f} after nine tries (Holm)")
