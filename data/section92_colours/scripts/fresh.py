"""The fresh test (W6): the middle field of eight other people, Koenderink and others 2026, 35 colours in the RGB cube.
Usage: fresh.py koenderink canonical.csv"""
import sys, csv, numpy as np
from walk import Ruler, turn, circle, _fun
M = np.array([[.4124, .3576, .1805], [.2126, .7152, .0722], [.0193, .1192, .9505]])       # linear sRGB to XYZ
dec = lambda c: np.where(c <= .04045, c / 12.92, ((np.maximum(c, 0) + .055) / 1.055)**2.4)
enc = lambda c: np.where(c <= .0031308, c * 12.92, 1.055 * np.maximum(c, 0)**(1 / 2.4) - .055)
rows = [[float(v) for v in list(r.values())] for r in csv.DictReader(open(sys.argv[1]))]
hd = csv.DictReader(open(sys.argv[1])).fieldnames; R = {h: np.array([r[i] for r in rows]) for i, h in enumerate(hd)}
p = np.stack([R[k] for k in ('R_x1000', 'G_x1000', 'B_x1000')], 1) / 1000
S = np.stack([np.stack([R[f'Sigma_{min(i,j)}{max(i,j)}_x1e7'] for j in (1, 2, 3)], -1) for i in (1, 2, 3)], -2) / 1e7
G = np.linalg.inv(S); L = _fun(G, np.log); iu = np.triu_indices(3); l6 = L[:, iu[0], iu[1]]
def basis(q, k):
    q = q - .5; B = [np.ones(len(q))] + [q[:, i] for i in range(3)]
    if k == 2: B += [q[:, i] * q[:, j] for i in range(3) for j in range(i, 3)]
    return np.stack(B, 1)
def field(l6, k):
    if k in (1, 2): W = np.linalg.lstsq(basis(p, k), l6, rcond=None)[0]; f = lambda q: basis(q, k) @ W
    else:
        def f(q):
            d = p[None] - q[:, None]; w = np.exp(-(d**2).sum(-1) / 2 / k**2) + 1e-12; X = np.concatenate([np.ones(d.shape[:2] + (1,)), d], -1)
            return np.linalg.solve(np.einsum('nmi,nm,nmj->nij', X, w, X) + 1e-9 * np.eye(4), np.einsum('nmi,nm,mk->nik', X, w, l6))[:, 0]
    def g(q):
        v = f(q); A = np.empty((len(q), 3, 3)); A[:, iu[0], iu[1]] = v; A[:, iu[1], iu[0]] = v; return _fun(A, np.exp)
    return g
# the plane of equal brightness through mid grey (encoded .5), axes as in Hong and others: R and B of linear light
g0 = dec(np.array(.5)); Y = M[1]
def plane(q): lin = np.stack([g0 * (1 + q[:, 0]), g0 * (1 - (Y[0] * q[:, 0] + Y[2] * q[:, 1]) / Y[1]), g0 * (1 + q[:, 1])], 1); return enc(lin)
def cut(g):
    def f(q):
        e = 1e-4; J = np.stack([(plane(q + e * u) - plane(q - e * u)) / (2 * e) for u in np.eye(2)], -1); return np.einsum('nki,nkl,nlj->nij', J, g(plane(q)), J)
    return Ruler.of(f, .85, 41)
RS = (.2, .4, .6); K = (2, 1, .25)
from formula import lab as _lab
if __name__ == '__main__':
    print('places near the plane:', int((np.abs(dec(p) @ Y - g0) < .1).sum()), 'of 35')
    for k in K: print('smoothing', k, [round(turn(cut(field(l6, k)), circle(r)), 1) for r in RS])
    # flat ground: no curving at all means one fixed ruler in linear light or in encoded light; take encoded, keep the scatter
    B = basis(p, 2); res = l6 - B @ np.linalg.lstsq(B, l6, rcond=None)[0]; rng = np.random.default_rng(0); N, O = [], []
    fit = l6 - res; sc = np.sqrt(35 / 25)
    for _ in range(80):
        e = res[rng.integers(0, 35, 35)] * sc
        N.append([turn(cut(field(l6.mean(0) + e, 2)), circle(r, 180)) for r in RS]); O.append([turn(cut(field(fit + e, 2)), circle(r, 180)) for r in RS])
    print('flat ground, 95 % of sizes under', np.percentile(np.abs(N), 95, 0).round(1)); print('spread of the measured turn', np.std(O, 0).round(1))
