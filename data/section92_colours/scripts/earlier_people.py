"""Six earlier people, few measured places each: MacAdam 1942 (PGN), Brown & MacAdam 1949 (WRJB, DLM),
Wyszecki & Fielder 1971 (GF, AR, GW). Usage: earlier_people.py datasets_folder"""
import sys, csv, numpy as np
from walk import Ruler, turn, circle, pack, unpack
from formula import xyz, W2RGB, RGB2XYZ, ruler
def load(D):
    P = {}
    for r in csv.DictReader(open(D + '/brown_macadam_1949_ellipsoids/canonical.csv')):
        if not r['g11_x1e4']: continue
        P.setdefault(r['observer'], []).append([float(r[k]) for k in ('x_0', 'y_0', 'g11_x1e4', 'g12_x1e4', 'g22_x1e4')])
    for r in csv.DictReader(open(D + '/wyszecki_fielder_1971_ellipsoids/canonical.csv')):
        P.setdefault(r['observer'], []).append([float(r[k]) for k in ('x_0', 'y_0', 'g11_x1e2', 'g12_x1e2', 'g22_x1e2')])
    out = {}
    for s, v in P.items():
        v = np.array(v); G = np.stack([v[:, [2, 3]], v[:, [3, 4]]], 1); ok = np.linalg.eigvalsh(G)[:, 0] > 0
        v, G = v[ok], G[ok]; _, i = np.unique(v[:, :2], axis=0, return_index=True); out[s] = (v[i, :2], G[i])
    return out
def ring(r):
    X = xyz(circle(r)); return X[:, :2] / X.sum(1)[:, None]
C = np.array([.3127, .3190])
def basis(q, k):
    x, y = ((q - C) / .1).T; B = [np.ones_like(x), x, y]
    if k > 1: B += [x * x, x * y, y * y]
    if k > 2: B += [x**3, x * x * y, x * y * y, y**3]
    return np.stack(B, -1)
def fitted(p, G, k):
    L = pack(G)
    if k >= 1:
        k = int(k); W = np.linalg.lstsq(basis(p, k), L, rcond=None)[0]; f = lambda q: basis(q, k) @ W
    else:
        def f(q):
            o = np.empty((len(q), 3))
            for a in range(0, len(q), 500):
                d = p[None] - q[a:a + 500, None]; w = np.exp(-(d**2).sum(-1) / 2 / k**2) + 1e-9; X = np.concatenate([np.ones(d.shape[:2] + (1,)), d], -1)
                A = np.einsum('nmi,nm,nmj->nij', X, w, X); b = np.einsum('nmi,nm,mk->nik', X, w, L); o[a:a + 500] = np.linalg.solve(A + 1e-10 * np.eye(3), b)[:, 0]
            return o
    class R:
        g = staticmethod(lambda q: unpack(f(q)))
        dg = Ruler.dg
    return R()
KIND = (2, 1, 3, .08)
# On this plane the ring runs clockwise when drawn in x,y (more blue is down), so the angle read there is turned over.
turn_ = turn
def turn(R, q): return turn_(R, q) * np.sign((np.diff(q[:, 1]) * (q[1:, 0] + q[:-1, 0]) / 2).sum())
if __name__ == '__main__':
    P = load(sys.argv[1]); paths = {r: ring(r) for r in (.4, .6)}
    print('ring 0.4 in x,y spans', np.ptp(paths[.4], 0).round(3), ' order: quadratic, straight, cubic, moving average')
    rng = np.random.default_rng(0)
    for s, (p, G) in P.items():
        T = {r: [turn(fitted(p, G, k), q) for k in KIND] for r, q in paths.items()}
        # nearest level ground with the scatter this person shows round the quadratic fit
        L = pack(G); B = basis(p, 2); res = L - B @ np.linalg.lstsq(B, L, rcond=None)[0]; dof = len(p) - 6
        null = []
        for _ in range(60):
            e = res[rng.integers(0, len(p), len(p))] * np.sqrt(len(p) / dof); null.append([turn(fitted(p, unpack(L.mean(0) + e), k), paths[.4][::6]) for k in KIND])
        boot = []
        for _ in range(60):
            i = rng.integers(0, len(p), len(p)); boot.append(turn(fitted(p[i], G[i], 2), paths[.4][::6]))
        print(f'{s:5s} {len(p):3d} places  0.4: {np.round(T[.4])}  0.6: {np.round(T[.6])}  level ground 95% +-{np.percentile(np.abs(null), 95, 0).round()}  spread {np.std(boot):.0f}')
