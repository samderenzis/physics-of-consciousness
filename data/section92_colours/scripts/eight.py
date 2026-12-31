"""The turn for each of the eight people of Hong and others. Usage: eight.py canonical.csv"""
import sys, numpy as np, csv
from walk import Ruler, turn, circle, pack, patch, length, _fun, unpack
RS = (.2, .3, .4, .5, .6, .7, .8)
def load(path):
    d = {}
    for r in csv.DictReader(open(path)):
        d.setdefault(r['subject'], []).append([float(r[k]) for k in ('x_c', 'y_c', 'sigma_xx', 'sigma_xy', 'sigma_yy')])
    out = {}
    for s, v in d.items():
        v = np.array(v); x = np.unique(v[:, 0].round(6)); n = len(x)
        v = v[np.lexsort((v[:, 1], v[:, 0]))]; assert n * n == len(v)
        S = np.stack([v[:, [2, 3]], v[:, [3, 4]]], 1)
        out[s] = Ruler(x, x, pack(np.linalg.inv(S)).reshape(n, n, 3)); out[s].x, out[s].S = x, S.reshape(n, n, 2, 2)
    return out
if __name__ == '__main__':
    P = load(sys.argv[1]); T = []
    for s, R in P.items():
        T.append([turn(R, circle(r)) for r in RS]); n = len(R.x)
        print(s, 'noise at grey', np.sqrt(np.linalg.det(R.S[n // 2, n // 2]))**.5, np.round(T[-1]))
    T = np.array(T); print('mean', T.mean(0).round(1), 'sd', T.std(0, ddof=1).round(1), 'se', (T.std(0, ddof=1) / len(T)**.5).round(1))
