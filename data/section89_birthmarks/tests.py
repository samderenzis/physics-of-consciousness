"""Tests T1, T2 and T3. Prints everything the section quotes.
Counts for T1 and T3: Charland-Verville et al. 2014, tables 2 and 3; Timmermann et al. 2018, table 1.
T2 reads the firsthand-accounts table (told marks only). Usage: python -I tests.py <accounts.csv>
"""
import csv, itertools, sys
import numpy as np
from scipy import stats
Z = 1.645
F = ["peace","body","light","time","world","joy","unity","border","senses","knowing","being","thoughts","dead","elsewhere","review","future"]
N = dict(safe=50, no_oxygen=45, injury=30, other_coma=65)
G = dict(safe=[45,37,42,41,35,37,39,31,34,25,29,20,17,14,9,9], no_oxygen=[40,36,32,35,33,32,33,22,25,26,20,23,12,10,11,8],
         injury=[28,24,20,24,21,18,21,20,16,20,12,15,9,9,11,5], other_coma=[59,51,54,46,47,48,42,44,43,30,39,24,33,28,15,13])
G = {k: np.array(v) for k, v in G.items()}
SOON = dict(peace=37,body=31,time=21,world=25,unity=21,joy=23,light=29,knowing=11,senses=12,thoughts=13,border=20,being=15,dead=24,elsewhere=5,review=9,future=3)
NDE = dict(time=1.54,thoughts=.69,review=.54,knowing=1.0,peace=1.38,joy=1.0,unity=1.08,light=1.0,senses=1.08,elsewhere=.38,future=.62,body=1.54,world=1.31,being=.92,dead=.92,border=1.0)
DMT = dict(time=1.15,thoughts=.46,review=.15,knowing=.38,peace=1.46,joy=1.08,unity=1.31,light=1.0,senses=1.38,elsewhere=.15,future=.23,body=1.08,world=1.69,being=1.08,dead=.46,border=.23)
def verdict(lo, hi): return "moves" if lo > 1 or hi < 1 else "flat" if lo > .5 and hi < 2 else "not known"
def pairs(rates): return [stats.spearmanr(rates[a], rates[b])[0] for a, b in itertools.combinations(rates, 2)]

def t1():
    print("T1. The same sign from different workshops")
    R = {k: G[k]/N[k] for k in G}
    names = list(itertools.combinations(R, 2)); got = pairs(R)
    for (a, b), r in zip(names, got): print(f"  {a:>10} / {b:<10} rank correlation {r:.2f}")
    print("  sign       lowest danger group over safe   p, all danger against safe")
    for i, f in enumerate(F):
        low = min(R[k][i]/R["safe"][i] for k in N if k != "safe"); t = sum(G[k][i] for k in N if k != "safe")
        print(f"  {f:10} {low:5.2f}   {stats.fisher_exact([[t,140-t],[G['safe'][i],50-G['safe'][i]]])[1]:.2f}")
    r = stats.spearmanr([NDE[f] for f in F], [DMT[f] for f in F])
    print(f"  DMT against near-death, 16 signs: rank correlation {r[0]:.2f}, p {r[1]:.4f}")
    # made-up worlds: one shared set of rates, or separate sets; people kept only with 7 or more points of 32
    g = np.random.default_rng(1); pool = sum(G.values())/sum(N.values())
    def group(p, n):
        out = []
        while len(out) < n:
            depth = g.normal(0, .8, 400)[:, None]; q = 1/(1+np.exp(-(np.log(p/(1-p)) + depth)))
            yes = g.random((400, 16)) < q; pts = (yes*g.choice([1, 2], (400, 16))).sum(1)
            out += list(yes[pts >= 7])
        return np.mean(out[:n], 0)
    one, sep = [], []
    for _ in range(300):
        one.append(min(pairs({k: group(pool, n) for k, n in N.items()})))
        sep.append(np.mean(pairs({k: group(g.permutation(pool), n) for k, n in N.items()})))
    print(f"  made-up world with ONE state: lowest of the six correlations is {np.median(one):.2f} (90 % range {np.quantile(one,.05):.2f} to {np.quantile(one,.95):.2f}); real {min(got):.2f}")
    print(f"  one-state worlds that pass 0.90 on all six: {np.mean(np.array(one)>=.90):.2f}; share as low as the real one: {np.mean(np.array(one)<=min(got)):.2f}")
    print(f"  made-up worlds with SEPARATE states, chosen by score the same way: mean correlation {np.mean(sep):.2f}\n")

def t3():
    print("T3. Told 20 years later by volunteers, or asked within days (same cause, lack of oxygen). NOT PLANNED: seen first, then the T2 rule applied")
    for i, f in enumerate(F):
        a, c = G["no_oxygen"][i], SOON[f]; b, d = 45-a, 42-c
        o, s = np.log(a*d/b/c), np.sqrt(1/a+1/b+1/c+1/d); lo, hi = np.exp(o-Z*s), np.exp(o+Z*s)
        print(f"  {f:10} later {a/45:.2f}  within days {c/42:.2f}  odds {np.exp(o):.2f} ({lo:.2f} to {hi:.2f})  {verdict(lo,hi)}")
    print()

def logit(X, y):
    b = np.zeros(X.shape[1])
    for _ in range(60):
        p = 1/(1+np.exp(-np.clip(X@b, -30, 30))); H = (X*(p*(1-p))[:, None]).T@X + 1e-3*np.eye(len(b)); b = b + np.linalg.solve(H, X.T@(y-p) - 1e-3*b)
    return b, np.linalg.inv(H)

def t2(path):
    rows = [r for r in csv.DictReader(open(path)) if r["kind"] in ("NDE", "STE")]
    S = ["light","tunnel","time","one","border","knowing","outbody","peace","sentback","mindtalk","realer","dead","being"]
    yr = [r for r in rows if r["years"] not in ("", "-")]; hd = [r for r in rows if r["heard"] in "yn" and r["heard"]]
    x = np.log(1+np.array([float(r["years"]) for r in yr])); span = np.log(31)-np.log(2)
    h = np.array([r["heard"] == "y" for r in hd], float); count = {}
    print(f"T2. Two agreed clocks on told marks: years since ({len(yr)} people), having heard of such things ({len(hd)}, {int(h.sum())} had)")
    for s in S:
        y = np.array([r[s+"_T"] == "y" for r in yr], float); b, C = logit(np.column_stack([np.ones(len(x)), x]), y)
        o, e = b[1]*span, np.sqrt(C[1,1])*span; A = verdict(np.exp(o-Z*e), np.exp(o+Z*e))
        p0 = b[0]+b[1]*np.log(1.02); v = np.array([1, np.log(1.02)]); e0 = np.sqrt(v@C@v); q = lambda t: 1/(1+np.exp(-t))
        yh = np.array([r[s+"_T"] == "y" for r in hd]); a, bb, c, d = (yh&(h==1)).sum()+.5, (~yh&(h==1)).sum()+.5, (yh&(h==0)).sum()+.5, (~yh&(h==0)).sum()+.5
        oh, eh = np.log(a*d/bb/c), np.sqrt(1/a+1/bb+1/c+1/d); H = verdict(np.exp(oh-Z*eh), np.exp(oh+Z*eh))
        for k in (A, H): count[k] = count.get(k, 0)+1
        print(f"  {s:9} told by {y.mean():.2f} | 30 years / 1 year odds {np.exp(o):5.2f} ({np.exp(o-Z*e):.2f} to {np.exp(o+Z*e):.2f}) {A:9} | heard / not {np.exp(oh):5.2f} ({np.exp(oh-Z*eh):.2f} to {np.exp(oh+Z*eh):.2f}) {H:9} | on the day itself {q(p0):.2f} ({q(p0-Z*e0):.2f} to {q(p0+Z*e0):.2f})")
    print("  verdicts:", count)
t1(); t2(sys.argv[1]); t3()
