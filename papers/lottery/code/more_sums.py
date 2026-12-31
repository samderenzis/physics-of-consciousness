"""Sums added after the outside reviews: equivalence test, both games together, Bayes factors, hand-picked tickets.   (NumPy and SciPy)
    python3 more_sums.py LOTO_TABLE EUROMILLIONS_TABLE"""
import sys
import numpy as np
from scipy.optimize import brentq
from scipy.stats import t as T, norm
from first_analysis import odds, load, col, lean, way2
games = []
for name, path, n, base, top, low in (("French Loto", sys.argv[1], 49, (0, 1), "b4", "base"), ("EuroMillions", sys.argv[2], 50, (1,), "s4", "s1")):
    R = load(path); P = odds(n); q = sum(P[j] for j in base); a, b = col(R, top), col(R, low); e, s, G, _ = way2(a, b, P[4]/q, 4, base, P)
    games.append(dict(name=name, P=P, q=q, base=base, a=a, b=b, quarter=np.array([r["date"][:4] + str((int(r["date"][5:7])-1)//3) for r in R]), e=100*e, s=100*s, df=G-1))
def equal(e, s, df, m): return max(T.sf((m-e)/s, df), T.sf((m+e)/s, df))              # the worse of the two one-sided tests
def bf(e, s, tau): return norm.pdf(e, 0, s) / norm.pdf(e, 0, (s*s + tau*tau)**.5)       # for zero, against a normal prior centred on zero
def bf_up(e, s, tau):                                                                   # the same, if a lean can only be toward the numbers
    v = s*s*tau*tau/(s*s+tau*tau); return bf(e, s, tau) / (2*norm.cdf(e*tau*tau/(s*s+tau*tau)/v**.5))
def lean_of(g, m): return 100*lean(g["a"][m].sum()/g["b"][m].sum()/(g["P"][4]/g["q"]), 4, g["base"], g["P"])
w = np.array([1/g["s"]**2 for g in games]); w /= w.sum(); pooled = sum(x*g["e"] for x, g in zip(w, games)); se = sum((x*g["s"])**2 for x, g in zip(w, games))**.5
Q = sorted(set(games[0]["quarter"]) | set(games[1]["quarter"])); J = np.array([[lean_of(g, g["quarter"] != k) for g in games] for k in Q]); D = J - J.mean(0); C = (len(Q)-1)/len(Q)*D.T@D; both = (w@C@w)**.5
df = sum(g["df"] for g in games); print(f"Both games, one shared lean: {pooled:+.3f} give or take {se:.3f}, ceiling {pooled+T.ppf(.95, df)*se:.3f}; weights {w[0]:.2f} and {w[1]:.2f}")
print(f"  leaving out one calendar quarter at a time from both at once ({len(Q)} quarters): errors {C[0,0]**.5:.3f} and {C[1,1]**.5:.3f}, correlation between games {C[0,1]/(C[0,0]*C[1,1])**.5:+.2f}, error of the shared lean {both:.3f}, ceiling {pooled+T.ppf(.95, len(Q)-1)*both:.3f}; the games differ by {(games[0]['e']-games[1]['e'])/(games[0]['s']**2+games[1]['s']**2)**.5:.2f} errors")
for nm, e, s, d in [(g["name"], g["e"], g["s"], g["df"]) for g in games] + [("Both", pooled, se, df)]:
    print(f"{nm}: equivalence p at 1 %: {equal(e, s, d, 1):.3f}, at 0.5 %: {equal(e, s, d, .5):.3f} | Bayes factor for zero, prior SD 1 %: {bf(e, s, 1):.1f}, 2 %: {bf(e, s, 2):.1f} | leans toward the numbers only: {bf_up(e, s, 1):.1f}, {bf_up(e, s, 2):.1f}")
print("Ceiling for hand-picked tickets, exact sums, if machines pick 0, 30, 50 or 70 % and machine tickets can't lean")
for g in games:
    top = (g["e"] + T.ppf(.95, g["df"])*g["s"])/100; val = lambda x, h: (h*(1+x)**4 + 1-h)*g["q"] / (h*sum(g["P"][j]*(1+x)**j for j in g["base"]) + (1-h)*g["q"])
    print(f"  {g['name']}: " + ", ".join(f"{100*brentq(lambda x: val(x, h) - val(top, 1), 0, .2):.2f}" for h in (1, .7, .5, .3)))
