"""Made-up rulers with a known turn, then the turn the industry's formulas predict."""
import numpy as np
from walk import Ruler, turn, circle, patch
from formula import ruler, lab
I = np.eye(2)
def globe(k):                       # curvature k, conformal; turn known exactly: 360 * k r^2/(1+k r^2)... in these coordinates
    return lambda q: 4 * I[None] / (1 + k * (q**2).sum(1))[:, None, None]**2
def bent(q):                        # flat ground seen through a warped map: must give 0
    x, y = q.T
    J = np.stack([np.stack([1 + .6 * x, .5 * y], -1), np.stack([.4 * y, 1.5 + .4 * x - .3 * y], -1)], -2)
    # map (x+.3x^2+.25y^2, 1.5y+.4xy-.15y^2): dF2/dx=.4y, dF2/dy=1.5+.4x-.3y
    return np.einsum('nki,nkj->nij', J, J)
def polar(a, b):                    # g_rr=1/(1+ar)^2, ring = 2 pi r/(1+br): turn = 360(1-(1+ar)/(1+br)^2)
    def f(q):
        q = q + 1e-9; r = np.hypot(*q.T); u = q / r[:, None]; v = np.c_[-u[:, 1], u[:, 0]]
        return np.einsum('ni,nj->nij', u, u) / ((1 + a * r)**2)[:, None, None] + np.einsum('ni,nj->nij', v, v) / ((1 + b * r)**2)[:, None, None]
    return f
if __name__ == '__main__':
    print('ground                      ring  known   found')
    for r in (.3, .6):
        for n, f, t in (('globe k=1', globe(1), 360 * 2 * r * r / (1 + r * r)), ('saddle k=-0.5', globe(-.5), -360 * r * r / (1 - .5 * r * r)),
                        ('flat, warped map', bent, 0), ('rings and spokes 3,1', polar(3, 1), 360 * (1 - (1 + 3 * r) / (1 + r)**2))):
            print(f'{n:26s} {r:5.1f} {t:7.2f} {turn(Ruler.of(f, n=121), circle(r)):7.2f}')
    R = Ruler.of(globe(1)); x, p = patch(R, .6, 12)
    e = np.concatenate([np.linspace(u, v, 200)[:-1] for u, v in zip([(-.6, -.6), (.6, -.6), (.6, .6), (-.6, .6)], [(.6, -.6), (.6, .6), (-.6, .6), (-.6, -.6)])] + [np.array([[-.6, -.6]])])
    print('sum of small cells against the edge walk:', p.sum().round(2), round(turn(R, e), 2))
    print('chroma on the rings', [(r, np.hypot(*lab(circle(r, 8))[:, 1:].T).round().astype(int).tolist()) for r in (.2, .4, .6, .8)])
    for m in ('CIE 1976', 'CIE 1994', 'CIE 2000'):
        for n in (61, 121):
            print(m, n, [(r, round(turn(Ruler.of(ruler(m), n=n), circle(r)), 1)) for r in (.2, .4, .6, .8)])
