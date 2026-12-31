"""Carry a small change of colour round a ring on a measured ruler, and read the turn.

A ruler is a field of 2x2 matrices g(x, y): the squared length of a small step dx is dx.g.dx.
Fields are held as splines of log g on a square grid, so g is always a proper ruler.
A positive turn goes the same way as the walk (ground curved like a globe),
a negative one goes against it (ground curved like a saddle).
"""
import numpy as np
from scipy.interpolate import RectBivariateSpline as RBS


def _fun(G, f):
    w, U = np.linalg.eigh(G)
    return np.einsum('...ij,...j,...kj->...ik', U, f(w), U)


def pack(G):
    L = _fun(np.asarray(G), np.log)
    return np.stack([L[..., 0, 0], L[..., 0, 1], L[..., 1, 1]], -1)


def unpack(l):
    l = np.asarray(l)
    return _fun(np.stack([np.stack([l[..., 0], l[..., 1]], -1), np.stack([l[..., 1], l[..., 2]], -1)], -2), np.exp)


class Ruler:
    def __init__(self, x, y, logG):                       # logG[ix, iy, 3]
        self.s = [RBS(x, y, logG[..., k], kx=4, ky=4) for k in range(3)]

    @classmethod
    def of(cls, f, half=0.9, n=61):                       # f(points[N,2]) -> g[N,2,2]
        x = np.linspace(-half, half, n)
        X, Y = np.meshgrid(x, x, indexing='ij')
        return cls(x, x, pack(f(np.c_[X.ravel(), Y.ravel()])).reshape(n, n, 3))

    def g(self, q):
        return unpack(np.stack([s.ev(q[:, 0], q[:, 1]) for s in self.s], -1))

    def dg(self, q, e=1e-4):                              # [N, l, i, j] = d g_ij / d x_l
        return np.stack([(self.g(q + e * u) - self.g(q - e * u)) / (2 * e) for u in np.eye(2)], 1)


def circle(r, n=720, c=(0, 0)):
    t = np.linspace(0, 2 * np.pi, n + 1)
    return np.c_[c[0] + r * np.cos(t), c[1] + r * np.sin(t)]


def turn(R, path):
    """Degrees by which an arrow carried round the closed path has turned."""
    mid, dq = (path[1:] + path[:-1]) / 2, np.diff(path, axis=0)
    g, d = R.g(mid), R.dg(mid)
    # low[l,i,j] = 1/2 (d_i g_jl + d_j g_il - d_l g_ij)
    low = .5 * (np.einsum('nijl->nlij', d) + np.einsum('njil->nlij', d) - d)
    G = np.einsum('nkl,nlij->nkij', np.linalg.inv(g), low)
    A = -np.einsum('nkij,ni->nkj', G, dq)
    # work in an orthonormal frame (symmetric root of g), where carrying is a pure rotation,
    # and add up the small angles, so that turns past 180 degrees are not folded back
    r = _fun(R.g(path), np.sqrt)
    tot, I = 0., np.eye(2)
    for k in range(len(A)):
        S = r[k + 1] @ (I + A[k] + A[k] @ A[k] / 2) @ np.linalg.inv(r[k])
        tot += np.arctan2(S[1, 0] - S[0, 1], S[0, 0] + S[1, 1])
    return np.degrees(tot)




def length(R, path):
    mid, dq = (path[1:] + path[:-1]) / 2, np.diff(path, axis=0)
    return np.sqrt(np.einsum('ni,nij,nj->n', dq, R.g(mid), dq)).sum()


def patch(R, half, n=30):
    """Turn of each small cell of a grid: its sum over a region must equal the turn round its edge."""
    x = np.linspace(-half, half, n + 1)
    out = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            a, b, c, d = (x[i], x[j]), (x[i + 1], x[j]), (x[i + 1], x[j + 1]), (x[i], x[j + 1])
            p = np.concatenate([np.linspace(u, v, 5)[:-1] for u, v in ((a, b), (b, c), (c, d), (d, a))] + [np.array([a])])
            out[i, j] = turn(R, p)
    return x, out
