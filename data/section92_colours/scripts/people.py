"""Made-up people who see by a given ruler: 6,000 odd-one-out trials each, then the same kind of
smooth fit that Hong and others used (their model, their prior, our own code)."""
import os
os.environ.setdefault('XLA_FLAGS', '--xla_cpu_multi_thread_eigen=false intra_op_parallelism_threads=1')
import numpy as np, jax, jax.numpy as jnp
from scipy.optimize import minimize
from scipy.interpolate import PchipInterpolator
from walk import Ruler, unpack
jax.config.update('jax_enable_x64', True)

# chance of picking the odd one out, against its distance in units of the inner noise
_r = np.random.default_rng(0); _z = _r.normal(size=(3, 200000, 2)); D = np.linspace(0, 9, 46)
def _pc(d):
    a, b, c = _z[0], _z[1], _z[2] + np.array([d, 0])
    s = lambda u, v: ((u - v)**2).sum(1)
    return np.mean(s(a, b) < np.minimum(s(a, c), s(b, c)))
P = np.maximum.accumulate([1 / 3] + [_pc(d) for d in D[1:]])
_f = PchipInterpolator(D, P); DD = np.linspace(0, 9, 2001); PP = _f(DD)
D67 = np.interp(.667, PP, DD)
jDD, jPP = jnp.array(DD), jnp.array(PP)
pc = lambda d: 1 / 3 + (jnp.interp(jnp.minimum(d, 8.99), jDD, jPP) - 1 / 3) * .9995

ETA = .0003 * .4**np.add.outer(np.arange(5), np.arange(5))
SC = jnp.array(np.sqrt(ETA))[:, :, None, None]
def cheb(x): return jnp.stack([jnp.ones_like(x), x, 2 * x**2 - 1, 4 * x**3 - 3 * x, 8 * x**4 - 8 * x**2 + 1], -1)
def sigma(w, q):
    U = jnp.einsum('ni,nj,ijkl->nkl', cheb(q[:, 0]), cheb(q[:, 1]), w.reshape(5, 5, 2, 3) * SC)
    return jnp.einsum('nkl,nml->nkm', U, U) + 1e-9 * jnp.eye(2)
def _nll(w, a, b, y):
    S = (2 * sigma(w, a) + sigma(w, b)) / 3; d = b - a
    det = S[:, 0, 0] * S[:, 1, 1] - S[:, 0, 1]**2
    m = (S[:, 1, 1] * d[:, 0]**2 - 2 * S[:, 0, 1] * d[:, 0] * d[:, 1] + S[:, 0, 0] * d[:, 1]**2) / det
    p = pc(jnp.sqrt(m + 1e-12))
    return -(y * jnp.log(p) + (1 - y) * jnp.log1p(-p)).sum() + .5 * (w**2).sum()
_vg = jax.jit(jax.value_and_grad(_nll))

def trials(G, n, rng, lim=.75):
    """references anywhere in the plane, the odd one near its threshold (first 900 spread widely)"""
    a = rng.uniform(-lim, lim, (n, 2)); t = rng.uniform(0, 2 * np.pi, n); u = np.c_[np.cos(t), np.sin(t)]
    thr = D67 / np.sqrt(np.einsum('ni,nij,nj->n', u, G(a), u))
    k = np.exp(rng.normal(0, .35, n)); k[:900] = np.exp(rng.uniform(-1.5, 1.2, 900))
    b = np.clip(a + (np.minimum(thr * k, .6))[:, None] * u, -1, 1)
    S = (2 * np.linalg.inv(G(a)) + np.linalg.inv(G(b))) / 3; d = b - a
    dist = np.sqrt(np.einsum('ni,nij,nj->n', d, np.linalg.inv(S), d))
    return a, b, (rng.random(n) < np.asarray(pc(jnp.array(dist)))).astype(float)

def fit(a, b, y, w0=None, it=400):
    if w0 is None:
        w = np.zeros((5, 5, 2, 3)); w[0, 0, 0, 0] = w[0, 0, 1, 1] = .06 / np.sqrt(ETA[0, 0]); w += .01 * np.random.default_rng(1).normal(size=w.shape); w0 = w.ravel()
    f = lambda w: tuple(np.asarray(v, float) for v in _vg(w, a, b, y))
    return minimize(lambda w: (lambda r: (float(r[0]), r[1]))(f(w)), w0, jac=True, method='L-BFGS-B', options=dict(maxiter=it)).x

def as_ruler(w, half=.9, n=61):
    return Ruler.of(lambda q: np.linalg.inv(np.asarray(sigma(jnp.array(w), jnp.array(q)))), half, n)
