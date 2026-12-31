"""The screen test, tried on made-up people. For each of 12 hues:
  1. a pair of colours 30 degrees apart on the inner ring; set a second pair (inner colour, further out) to look equally different.
     That gives the spoke x.
  2. the same inner pair; set a pair on the ring one spoke further out to look equally different. That gives an angle phi.
Turn = 360 - 57.3 * sum(30/phi - 1) * (6.283/6.33), and level ground gives phi = 19.64 each time."""
import sys, numpy as np
from scipy.optimize import brentq
from walk import Ruler, turn, circle
from formula import ruler, lab
from scipy.optimize import root
# rings are drawn in the everyday Lab wheel (equal chroma, equal brightness) and moved to the plane the eight people saw
_g = np.linspace(-1.05, 1.05, 85); _X, _Y = np.meshgrid(_g, _g); _q = np.c_[_X.ravel(), _Y.ravel()]
with np.errstate(invalid='ignore'): _ab = lab(_q)[:, 1:]
from scipy.interpolate import CloughTocher2DInterpolator as _CT
_inv = _CT(_ab, _q)
def P(r, h): return _inv(r * np.cos(np.radians(h)), -r * np.sin(np.radians(h)))
def dist(R, a, b, n=16):
    t = (np.arange(n) + .5) / n; q = a + t[:, None] * (b - a); return np.sqrt(np.einsum('i,nij,j->n', b - a, R.g(np.clip(q, -.85, .85)), b - a)).mean()
FLAT = 12 * (30 / np.degrees(2 * np.arcsin(np.sin(np.radians(15)) / (1 + 2 * np.sin(np.radians(15))))) - 1)
def one(R, r1, sig=0, rng=None, reps=1, top=34, bias=0):
    """sig: how far a setting misses, as a share of the size of the difference"""
    tot, out = 0, []
    for h in np.arange(12) * 30.:
        L = dist(R, P(r1, h - 15), P(r1, h + 15)); k = []
        f = lambda x: dist(R, P(r1, h), P(r1 + x, h)); xs, ps = [], []
        for _ in range(reps):
            m = L * np.exp(sig * rng.normal() if sig else 0); xs.append(top - r1 if f(top - r1) < m else brentq(lambda x: f(x) - m, 1e-2, top - r1, xtol=.01))
        x = np.median(xs); r2 = r1 + x; g = lambda p: dist(R, P(r2, h - p / 2), P(r2, h + p / 2))
        for _ in range(reps):
            m = L * np.exp(sig * rng.normal() if sig else 0); ps.append(90 if g(90) < m else brentq(lambda p: g(p) - m, .5, 90, xtol=.02))
        phi = np.exp(np.mean(np.log(ps))); tot += 30 / phi - 1; out.append(r2)
    return 360 * (1 - tot / FLAT), np.mean(out)
if __name__ == '__main__':
    from eight import load
    Q = {'1994 formula': Ruler.of(ruler('CIE 1994'), .85), 'flat': Ruler.of(ruler('CIE 1976'), .85)}; Q.update(load(sys.argv[1])); r1 = float(sys.argv[2]); rng = np.random.default_rng(0)
    A = []
    for k, R in Q.items():
        t, r2 = one(R, r1); true = [turn(R, np.array([P(r, a) for a in np.linspace(0, 360, 181)])) for r in (r1, (r1 + r2) / 2, r2)]
        n = [one(R, r1, .2, rng, 4)[0] for _ in range(12)]; A.append((t, true[1])); print(f'{k:13s} test reads {t:5.0f}; carried on rings {r1}, {(r1+r2)/2:.0f}, {r2:.0f}: {np.round(true)}; with misses of 20 %, 4 rounds: {np.mean(n):.0f} +- {np.std(n):.0f}')
