"""For each person: the nearest flat ruler, and what 6,000 trials would show on it and on their own ground.
Usage: flat.py canonical.csv out.npz reps first_seed"""
import sys, numpy as np, jax, jax.numpy as jnp
from scipy.optimize import least_squares
from walk import Ruler, turn, circle, pack, unpack
from people import trials, fit, as_ruler
from eight import load
RS = (.2, .3, .4, .5, .6)
def terms(q, deg):
    x, y = q[:, 0], q[:, 1]; E = [(i, j) for i in range(deg + 1) for j in range(deg + 1 - i) if i + j]
    dx = np.stack([i * x**max(i - 1, 0) * y**j if i else 0 * x for i, j in E], 1); dy = np.stack([j * x**i * y**max(j - 1, 0) if j else 0 * x for i, j in E], 1)
    return dx, dy
def flat_map(g, deg=7, lim=.8, n=25, starts=6):
    """best map F of the plane onto a level floor: ruler J'J has no turn anywhere. Best of several starts."""
    return min((_flat(g, deg, lim, n, k) for k in range(starts)), key=lambda t: t[1])
def _flat(g, deg, lim, n, seed):
    x = np.linspace(-lim, lim, n); X, Y = np.meshgrid(x, x); q = np.c_[X.ravel(), Y.ravel()]
    dx, dy = terms(q, deg); m = dx.shape[1]; goal = jnp.array(pack(g(q))); dx, dy = jnp.array(dx), jnp.array(dy)
    def logm(a, b, c):                         # log of [[a,b],[b,c]] in closed form
        t, d = (a + c) / 2, jnp.sqrt(((a - c) / 2)**2 + b * b + 1e-9); l1, l2 = jnp.log(t + d), jnp.log(jnp.maximum(t - d, 1e-6))
        k = (l1 - l2) / 2 / d; s = (l1 + l2) / 2; return jnp.stack([s + k * (a - c) / 2, k * b, s - k * (a - c) / 2], -1)
    def res(p):
        a, b = p[:m], p[m:]; ux, uy, vx, vy = dx @ a, dy @ a, dx @ b, dy @ b
        return ((logm(ux**2 + vx**2, ux * uy + vx * vy, uy**2 + vy**2) - goal) * jnp.array([1, 2**.5, 1])).ravel()
    rj, jj = jax.jit(res), jax.jit(jax.jacfwd(res)); g0 = unpack(np.asarray(goal).mean(0)); L = np.linalg.cholesky(g0).T
    i10, i01 = [k for k in range(m) if np.allclose(dx[:, k], 1) and np.allclose(dy[:, k], 0)][0], [k for k in range(m) if np.allclose(dy[:, k], 1) and np.allclose(dx[:, k], 0)][0]
    p = np.zeros(2 * m); p[i10], p[i01], p[m + i10], p[m + i01] = L[0, 0], L[0, 1], L[1, 0], L[1, 1]
    if seed: p = p + np.random.default_rng(seed).normal(size=p.shape) * .3 * np.linalg.norm(L) / (1 + np.tile(np.asarray(jnp.abs(dx).max(0) + jnp.abs(dy).max(0)), 2))
    s = least_squares(lambda p: np.asarray(rj(p)), p, jac=lambda p: np.asarray(jj(p)), x_scale='jac', max_nfev=200, loss='soft_l1')
    a, b = s.x[:m], s.x[m:]
    def f(q):
        q = np.clip(q, -.92, .92); dx, dy = terms(q, deg); ux, uy, vx, vy = dx @ a, dy @ a, dx @ b, dy @ b
        G = np.stack([np.stack([ux**2 + vx**2, ux * uy + vx * vy], -1), np.stack([ux * uy + vx * vy, uy**2 + vy**2], -1)], -2)
        return G + 1e-3 * np.trace(g0) * np.eye(2)
    return f, float(np.sqrt(np.mean(np.asarray(rj(s.x))**2) * 3))
_c = {}
def job(a):
    s, kind, seed, path, maps = a
    if (s, kind) not in _c:
        _c[s, kind] = load(path)[s] if kind == 'own' else (lambda z: Ruler(z['x'], z['x'], z[s]))(np.load(maps))
    R = _c[s, kind]; g = lambda q: R.g(np.clip(q, -.85, .85)); T = trials(g, 6000, np.random.default_rng(seed))
    F = as_ruler(fit(*T)); return s, kind, seed, [turn(F, circle(r)) for r in RS]
def one(a):
    s, k, path = a; f, e = _flat(load(path)[s].g, 7, .8, 25, k); x = np.linspace(-.85, .85, 81); X, Y = np.meshgrid(x, x, indexing='ij')
    return s, e, pack(f(np.c_[X.ravel(), Y.ravel()])).reshape(81, 81, 3)
if __name__ == '__main__':
    from multiprocessing import get_context
    mode, path, maps = sys.argv[1:4]; P = list(load(path))
    if mode == 'maps':
        with get_context('spawn').Pool(4) as p: o = p.map(one, [(s, k, path) for s in P for k in range(4 if s != 'sub11' else 14)], chunksize=1)
        best = {s: min((q for q in o if q[0] == s), key=lambda q: q[1]) for s in P}; print({s: round(b[1], 3) for s, b in best.items()})
        np.savez(maps, x=np.linspace(-.85, .85, 81), **{s: b[2] for s, b in best.items()})
    else:
        out, n, s0 = sys.argv[4], int(sys.argv[5]), int(sys.argv[6])
        J = [(s, k, s0 + i, path, maps) for i in range(n) for s in P for k in ('flat', 'own')]
        with get_context('spawn').Pool(4) as p: o = p.map(job, J, chunksize=2)
        np.savez(out, who=[x[0] for x in o], kind=[x[1] for x in o], seed=[x[2] for x in o], turn=np.array([x[3] for x in o]), rings=RS)
