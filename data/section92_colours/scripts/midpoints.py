"""How far apart would two routes to the middle of a four-sided figure end on each person's ground? (add names to do only those)
Ennis & Zaidi's figure, placed on the plane of Hong and others by share of the cone range."""
import sys, numpy as np
from scipy.optimize import minimize
from walk import Ruler
from formula import ruler
from eight import load
def middle(R, a, b, n=24):
    """point halfway along the shortest path from a to b, by the person's own steps"""
    a, b = np.array(a, float), np.array(b, float); t = np.linspace(0, 1, n + 1)[:, None]; p0 = a + t * (b - a)
    def f(v):
        p = p0.copy(); p[1:-1] = v.reshape(-1, 2); d = np.diff(p, axis=0); m = np.clip((p[1:] + p[:-1]) / 2, -.85, .85)
        g, dg = R.g(m), R.dg(m); gd = np.einsum('nij,nj->ni', g, d); q = np.einsum('ni,nlij,nj->nl', d, dg, d)
        G = np.zeros_like(p); G[1:] += 2 * gd + q / 2; G[:-1] += -2 * gd + q / 2
        return (gd * d).sum(), G[1:-1].ravel()
    best = None
    for k in (0, .15, -.15):                                   # start straight and bowed either way
        nrm = np.array([-(b - a)[1], (b - a)[0]]); s = p0 + k * np.sin(np.pi * t) * nrm
        r = minimize(f, s[1:-1].ravel(), jac=True, method='L-BFGS-B', options=dict(maxiter=500))
        if best is None or r.fun < best.fun: best = r
    p = p0.copy(); p[1:-1] = best.x.reshape(-1, 2); return p[n // 2]          # least energy = even steps
def misses(R, V):
    s = [middle(R, V[i], V[(i + 1) % 4]) for i in range(4)]
    m1, m2 = middle(R, s[0], s[2]), middle(R, s[1], s[3]); return np.array(s), m1, m2
SQ = .68 * np.array([(-1, 1), (1, 1), (1, -1), (-1, -1)]); DI = .85 * np.array([(0, 1), (1, 0), (0, -1), (-1, 0)])
if __name__ == '__main__':
    P = load(sys.argv[1]); P['1994 formula'] = Ruler.of(ruler('CIE 1994'), .85); P['2000 formula'] = Ruler.of(ruler('CIE 2000'), .85)
    for k, R in P.items():
        if len(sys.argv) > 2 and k not in sys.argv[2:]: continue
        o = [misses(R, V) for V in (SQ, DI)]; print(f'{k:13s} apart: square {np.hypot(*(o[0][1] - o[0][2])):.3f}  diamond {np.hypot(*(o[1][1] - o[1][2])):.3f}')
