"""Ways the French Loto result could be fooled, tried one at a time. All thought of after the result was known.
    python3 stress.py FOLDER_WITH_CSV [OLDER_SNAPSHOT.csv]
"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from recheck import load, P, lean_planned, lean_all, solve
rng = np.random.default_rng(20261231)
D = load(sys.argv[1]); n = len(D)
R = {k: np.array([d["right"][k] for d in D], float) for k in (5, 4, 3, 2, "low")}
W = {k: np.array([d["wrong"][k] for d in D], float) for k in (5, 4, 3, 2)}
T = sum(R.values()); B = np.array([d["balls"] for d in D]); year = np.array([d["day"].year for d in D]); wd = np.array([d["day"].weekday() for d in D])
def boot(m, k, f=lean_planned, den=None, reps=1500):
    a, b = R[k][m], (R["low"] if den is None else den)[m]; e = f(a.sum(), b.sum(), k); N = len(a)
    s = [f(a[i].sum(), b[i].sum(), k) for i in rng.integers(0, N, (reps, N))]; return e, np.std(s, ddof=1)
def say(name, e, s): print(f"  {name:58s} {100*e:+.2f} give or take {100*s:.2f}   z {e/s:+.1f}")
al = np.ones(n, bool)
print("Planned number, 4 balls, by slices of the record (lean, % a ball)")
say("all draws", *boot(al, 4))
for nm, m in (("March 2017 to February 2019 rules", np.arange(n) < 310), ("February to November 2019", (np.arange(n) >= 310) & (np.arange(n) < 417)), ("since November 2019", np.arange(n) >= 417),
              ("Mondays", wd == 0), ("Wednesdays", wd == 2), ("Saturdays", wd == 5),
              ("busiest third of draws (big jackpots)", T >= np.quantile(T, 2/3)), ("quietest third", T <= np.quantile(T, 1/3)),
              ("without 2022-07-04 to 2023-01-11 (counts later revised)", ~np.array([d["day"].isoformat() >= "2022-07-04" and d["day"].isoformat() <= "2023-01-11" for d in D]))):
    say(nm, *boot(m, 4))
if len(sys.argv) > 2:
    from recheck import csv, datetime
    old = {}
    for r in csv.DictReader(open(sys.argv[2], "rb").read().decode("latin-1").lstrip("\xef\xbb\xbf").splitlines(), delimiter=";"):
        s = r["date_de_tirage"].strip(); old[datetime.strptime(s, "%d/%m/%Y").date()] = (int(r["nombre_de_gagnant_au_rang3"]), int(r["nombre_de_gagnant_au_rang9"]))
    a = np.array([old.get(d["day"], (d["right"][4],))[0] for d in D], float); b = np.array([old[d["day"]][1] if d["day"] in old else d["right"]["low"] for d in D], float)
    print(f"  with the counts as first published (snapshot of January 2023) {100*lean_planned(a.sum(), b.sum(), 4):+.3f}  (now {100*lean_planned(R[4].sum(), R['low'].sum(), 4):+.3f})")
print("\nThe Chance number itself, 1 in 10")
for k in (2, 3):
    q = R[k].sum() / (R[k].sum() + W[k].sum()); e = 9*q/(1-q) - 1; s = []
    for i in rng.integers(0, n, (1500, n)): q = R[k][i].sum() / (R[k][i].sum() + W[k][i].sum()); s.append(9*q/(1-q) - 1)
    say(f"right Chance number among tickets with {k} balls", e, np.std(s))
print("\nTickets with the wrong Chance number: 4 balls against 2 (a separate nine tenths of the tickets)")
g = lambda i: (W[4][i].sum() / W[2][i].sum() / (P[4] / P[2])) ** .5 - 1
say("lean", g(al), np.std([g(i) for i in rng.integers(0, n, (1500, n))]))
# which numbers are drawn taken out: regress the share on what came up, each column centred on its exact fair average
I = np.zeros((n, 49)); I[np.arange(n)[:, None], B-1] = 1
low = (B <= 31).sum(1); X = np.c_[np.ones(n), I[:, :-1] - 5/49, low*(low-1)/2 - 10*31*30/49/48]
print("\nThe same with the pull of the numbers drawn taken out (every ticket with the right Chance number as the base)")
for k in (4, 3, 2):
    y = R[k] / T / P[k]; f = lambda r: solve(lambda e: (1+e)**k / sum(P[j]*(1+e)**j for j in range(6)), r)
    c = np.linalg.lstsq(X, y, rcond=None)[0]; s = [np.linalg.lstsq(X[i], y[i], rcond=None)[0][0] for i in rng.integers(0, n, (400, n))]
    e = f(c[0]); say(f"{k} balls", e, np.std(s) / (k - 5*5/49))
# popularity of each number, from the 2- to 4-ball prizes, then the crowd replayed against fresh fair draws
y = np.log(R[3] / T / P[3]); Z = np.c_[np.ones(n), I[:, :-1] - 5/49]; c = np.linalg.lstsq(Z, y, rcond=None)[0]
pop = np.r_[c[1:], 0]; pop = np.exp((pop - pop.mean()) * 1.0)
print("\nMost and least played numbers, as a pull on the 3-ball prize:", [int(x)+1 for x in np.argsort(-pop)[:6]], [int(x)+1 for x in np.argsort(pop)[:6]])
def elem(w, m):
    e = np.zeros((len(w), m+1)); e[:, 0] = 1
    for j in range(w.shape[1]):
        for q in range(m, 0, -1): e[:, q] += e[:, q-1] * w[:, j]
    return e
def crowd(B, w, share):                                                    # share choose by weight w, the rest by machine
    M = np.zeros((len(B), 49), bool); M[np.arange(len(B))[:, None], B-1] = True; A = np.where(M, w, 0); O = np.where(M, 0, w)
    a, o = elem(A, 5), elem(O, 5); t = np.stack([a[:, k] * o[:, 5-k] for k in range(6)], 1); return share * t / t.sum(1, keepdims=True) + (1-share) * np.array(P)
best = min(((np.corrcoef(crowd(B, pop**g_, .5)[:, 3], R[3]/T)[0, 1], np.std(np.log(crowd(B, pop**g_, .5)[:, 3])), g_) for g_ in np.arange(.4, 3.01, .1)), key=lambda t: abs(t[1] - y.std()))
w = pop ** best[2]; print(f"Made-up crowd: half by machine, half by these favourites. Its 3-ball share swings {100*best[1]:.0f} % a draw, the real one {100*y.std():.0f} %, and the two agree draw by draw with correlation {best[0]:.2f}")
def planted(e, reps=400):
    out = []
    for _ in range(reps):
        F = np.argsort(rng.random((n, 49)), 1)[:, :5] + 1; t = crowd(F, w, .5) * (1+e) ** np.arange(6); t /= t.sum(1, keepdims=True)
        out.append(lean_planned(rng.poisson(T*t[:, 4]).sum(), rng.poisson(T*(t[:, 0]+t[:, 1])).sum(), 4))
    return np.array(out)
obs = lean_planned(R[4].sum(), R["low"].sum(), 4); z = planted(0); o = planted(.01)
print(f"  no foresight planted: average {100*z.mean():+.3f}, spread {100*z.std():.3f}; as far from zero as the real {100*obs:+.2f} in {100*(abs(z) >= abs(obs)).mean():.0f} % of runs")
print(f"  a lean of 1 % planted: average {100*o.mean():+.3f}; it falls at or below the real figure in {100*(o <= obs).mean():.1f} % of runs")
