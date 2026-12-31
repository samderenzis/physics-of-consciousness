"""Puts the pass marks to the numbers. Usage: tally.py canonical.csv sims_glob out_folder"""
import sys, glob, numpy as np
from scipy.stats import chi2, t as tdist
from walk import turn, circle
from eight import load
RS = (.2, .3, .4, .5, .6)
P = load(sys.argv[1]); Z = [np.load(f) for f in sorted(glob.glob(sys.argv[2]))]; c = lambda k: np.concatenate([z[k] for z in Z])
who, kind, seed, T = c('who'), c('kind'), c('seed'), c('turn'); S = list(P); n = len(np.unique(seed))
read = np.array([[turn(P[s], circle(r)) for r in RS] for s in S]); get = lambda k: np.array([T[(who == s) & (kind == k)][:n] for s in S])
flat, own = get('flat'), get('own'); rng = np.random.default_rng(0)
print('made-up runs each', n)
draw = lambda A, m=20000: A[np.arange(8)[None, :], rng.integers(0, n, (m, 8))].mean(1)       # group means of eight
F, O = draw(flat), draw(own)
for i, r in enumerate(RS):
    m, sd = read[:, i].mean(), read[:, i].std(ddof=1); h = tdist.ppf(.975, 7) * sd / 8**.5; f = flat[:, :, i]; q = np.percentile(F[:, i], [2.5, 97.5])
    noise = own[:, :, i].std(1, ddof=1); x = ((read[:, i] - m)**2 / noise**2).sum(); w = 1 / noise**2; mw = (w * read[:, i]).sum() / w.sum(); Q = (w * (read[:, i] - mw)**2).sum()
    print(f'ring {r}: mean {m:6.1f} (95% {m-h:.0f} to {m+h:.0f}), signs {int((read[:, i] > 0).sum())}+/8, level ground {f.mean():.0f} ({q[0]:.0f} to {q[1]:.0f}); spread {sd:.0f} against {np.sqrt((noise**2).mean()):.0f} from trials, Q {Q:.1f}, p {chi2.sf(Q, 7):.1e}')
with open(sys.argv[3] + '/turns_eight_people.tsv', 'w') as o:
    o.write('person\t' + '\t'.join(f'turn_{r}\tspread_{r}\tlevel_mean_{r}\tlevel_spread_{r}' for r in RS) + '\n')
    for a, s in enumerate(S): o.write(f'P{a+1}\t' + '\t'.join(f'{read[a,i]:.1f}\t{own[a,:,i].std(ddof=1):.1f}\t{flat[a,:,i].mean():.1f}\t{flat[a,:,i].std(ddof=1):.1f}' for i in range(5)) + '\n')
# steps outward and round the ring, against a step at grey, the mean over people and hues
print('step sizes against grey (out, round), after making the step at grey a circle')
with open(sys.argv[3] + '/step_growth.tsv', 'w') as o:
    o.write('ring\tout\tround\n')
    for r in (.05, .1, .2, .3, .4, .5, .6, .7):
        a, b = [], []
        for s in S:
            g0 = P[s].g(np.zeros((1, 2)))[0]; C = np.linalg.inv(np.linalg.cholesky(g0).T); q = circle(r, 72)[:-1]
            G = np.einsum('ki,nkl,lj->nij', C, P[s].g(q), C); u = q @ np.linalg.inv(C).T; u /= np.linalg.norm(u, axis=1)[:, None]; v = np.c_[-u[:, 1], u[:, 0]]
            L = np.linalg.inv(G); a += list(-.5 * np.log(np.einsum('ni,nij,nj->n', u, G, u))); b += list(-.5 * np.log(np.einsum('ni,nij,nj->n', v, G, v)))
        o.write(f'{r}\t{np.exp(np.mean(a)):.2f}\t{np.exp(np.mean(b)):.2f}\n'); print(r, np.exp(np.mean(a)).round(2), np.exp(np.mean(b)).round(2))
