"""Would the test have seen a lean?  A made-up crowd that swings as much as the real one, with new balls drawn for it.
    python3 made_up_crowd.py LOTO_TABLE EUROMILLIONS_TABLE [RUNS]        (NumPy and SciPy)
Written after an outside review found that the first made-up crowd (stress.py) swung a third too little.

Half the tickets are picked by machine. A share d has only numbers up to 31. The rest follow the favourites that the
3-ball prizes show, sharpened by a power g. First g and d are fitted to the 2-, 3- and 4-ball prizes of the real draws,
set against the base prize. Then d is raised until the made-up lean moves from run to run as much as the real error says."""
import os, sys
import numpy as np
from scipy.optimize import minimize
from scipy.stats import t as STUDENT
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from first_analysis import odds, load, col
RUNS = int(sys.argv[3]) if len(sys.argv) > 3 else 2000
def elem(w):
    e = np.zeros((len(w), 6)); e[:, 0] = 1
    for j in range(w.shape[1]):
        for k in range(5, 0, -1): e[:, k] += e[:, k-1] * w[:, j]
    return e
def match(M, w): a, o = elem(M*w), elem((1-M)*w); t = np.stack([a[:, k] * o[:, 5-k] for k in range(6)], 1); return t / t.sum(1, keepdims=True)
def game(name, path, N, base, names):
    D = load(path); n = len(D); P = odds(N); base = list(base); q = P[base].sum(); low0, two, three, four = (col(D, c) for c in names); BLOCK = np.arange(n) // 10; G = BLOCK.max() + 1; k95 = STUDENT.ppf(.95, G-1)
    def lean(a, b):                                                            # the planned sum, for whole arrays at once
        r = a / b / (P[4] / q); lo, hi = np.full(np.shape(r), -.3), np.full(np.shape(r), .3)
        for _ in range(45):
            e = (lo + hi) / 2; up = (1+e)**4 * q / sum(P[j]*(1+e)**j for j in base) < r; lo, hi = np.where(up, e, lo), np.where(up, hi, e)
        return 100 * (lo + hi) / 2
    def judge(a, b):                                                           # lean and its error, leaving out blocks of ten draws
        A, B = np.bincount(BLOCK, a), np.bincount(BLOCK, b); J = lean(A.sum() - A, B.sum() - B); return float(lean(A.sum(), B.sum())), ((G-1)/G * ((J - J.mean())**2).sum())**.5
    def drawn(B): M = np.zeros((len(B), N)); M[np.arange(len(B))[:, None], B] = 1; return M
    real = drawn(np.array([[int(x) for x in d["balls"].split("-")] for d in D]) - 1); y = np.log(three / low0 / (P[3] / q))
    c = np.linalg.lstsq(np.c_[np.ones(n), real[:, :-1] - 5/N], y, rcond=None)[0]; pop = np.r_[c[1:], 0]; pop = np.exp(pop - pop.mean()); low = np.arange(1, N+1) <= 31
    def crowd(M, g, d): return .5*P + .5*((1-d)*match(M, pop**g) + d*match(M, np.where(low, pop**(g/2), 0)))
    def misfit(x): t = crowd(real, *x); return sum(np.mean(np.log(v / low0 / (t[:, k] / t[:, base].sum(1)))**2) for v, k in ((two, 2), (three, 3), (four, 4)))
    g, d0 = minimize(misfit, (1.5, .2), method="Nelder-Mead", bounds=((.1, 6), (0, 1))).x
    def new(rng): return drawn(np.argsort(rng.random((n, N)), 1)[:, :5])
    T = low0 / crowd(real, g, d0)[:, base].sum(1)                              # tickets with the bonus, worked back from the base prize
    def pure(t): return float(lean((T*t[:, 4]).sum(), (T*t[:, base].sum(1)).sum()))
    obs, err = judge(four, low0); print(f"{name}: real lean {obs:+.3f}, give or take {err:.3f}")
    rng = np.random.default_rng(311); sets = [new(rng) for _ in range(1000)]; w1, w2 = pop**g, np.where(low, pop**(g/2), 0)
    parts = [(match(M, w1), match(M, w2)) for M in sets]; spread = lambda d: np.std([pure(.5*P + .5*((1-d)*a + d*b)) for a, b in parts], ddof=1)
    print(f"  fitted crowd: sharpening {g:.2f}, birthday-only share {d0:.2f}, run-to-run spread {spread(d0):.3f}")
    lo, hi = d0, .9
    for _ in range(12): mid = (lo + hi) / 2; lo, hi = (mid, hi) if spread(mid) < err else (lo, mid)
    d = (lo + hi) / 2; t = crowd(real, g, d); print(f"  widened crowd: birthday-only share {d:.2f}, spread {spread(d):.3f}; its 4-ball prize over the base swings {100*np.std(np.log(t[:, 4]/t[:, base].sum(1))):.0f} % a draw, the real one {100*np.std(np.log(np.maximum(four, .5)/low0)):.0f} %")
    rng = np.random.default_rng(2026); out = {e: [] for e in (0, .5, 1, 2)}
    for _ in range(RUNS):
        t0 = crowd(new(rng), g, d)
        for e in out: t = t0 * (1 + e/100) ** np.arange(6); t /= t.sum(1, keepdims=True); out[e].append(judge(rng.poisson(T*t[:, 4]), rng.poisson(T*t[:, base].sum(1))))
    print(f"  {RUNS} runs each. Planted lean: average found, spread, average own error | at or below the real figure | seen at one-sided 5 %, at 2.5 errors | ceiling under 1 % | equivalence at 1 % holds")
    for e, v in out.items():
        v = np.array(v); m, s = v.T; print(f"    {e:3} %: {m.mean():+.3f}, {m.std(ddof=1):.3f}, {s.mean():.3f} | {100*(m <= obs).mean():5.1f} % | {100*(m > k95*s).mean():5.1f} %, {100*(m > 2.5*s).mean():5.1f} % | {100*(m + k95*s < 1).mean():5.1f} % | {100*((m + k95*s < 1) & (m - k95*s > -1)).mean():5.1f} %")
    v = np.array(out[0]); print(f"    nothing planted: as far from zero as the real figure in {100*(abs(v[:, 0]) >= abs(obs)).mean():.0f} % of runs")
game("French Loto", sys.argv[1], 49, (0, 1), ("base", "b2", "b3", "b4"))
game("EuroMillions", sys.argv[2], 50, (1,), ("s1", "s2", "s3", "s4"))
