"""The industry's colour-difference formulas as rulers on the plane used by Hong and others.
W = (0,0) is the grey they adapted to. The matrices are the study's published calibration."""
import numpy as np, colour
W2RGB = np.array([[.5, 0, .5], [-.16296626, -.07042182, .49999396], [0, .5, .5]])
RGB2XYZ = np.array([[76.3851607076046, 66.8549386921218, 35.9786465286522],
                    [40.6520329584885, 134.474696124184, 15.5472959188311],
                    [5.5566653947149, 25.3201087264869, 186.445266904815]])
XW = RGB2XYZ @ np.ones(3)
def xyz(q): return (np.c_[q, np.ones(len(q))] @ W2RGB.T) @ RGB2XYZ.T
def lab(q):
    t = xyz(q) / XW; d = 6 / 29
    f = np.where(t > d**3, np.cbrt(t), t / 3 / d**2 + 4 / 29)
    return np.c_[116 * f[:, 1] - 16, 500 * (f[:, 0] - f[:, 1]), 200 * (f[:, 1] - f[:, 2])]
def ruler(method='CIE 2000', h=2e-4):
    de = (lambda a, b: np.linalg.norm(a - b, axis=1)) if method == 'CIE 1976' else (lambda a, b: colour.delta_E(a, b, method=method))
    def f(q):
        m = lambda u: (de(lab(q - h / 2 * u), lab(q + h / 2 * u)) / h)**2
        x, y, s = m(np.array([1., 0])), m(np.array([0, 1.])), m(np.array([1., 1.]))
        o = (s - x - y) / 2
        return np.stack([np.stack([x, o], -1), np.stack([o, y], -1)], -2)
    return f
