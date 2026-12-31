"""The two sleep tests, the pipeline check, and their calibration.
sleep_tests.py calibrate | run"""
import sys, os, csv, glob, json, numpy as np
from scipy.optimize import minimize
from scipy.cluster.vq import kmeans2
from scipy.stats import norm
HERE = os.path.dirname(os.path.abspath(__file__)); D = np.load(HERE + '/../data/sleep_band_powers.npz')
LAB = os.environ.get('SLEEP_LABELS', '/home/claude/nemardatasets/nm001100')
rec = [str(r) for r in D['rec']]; P = D['P'].astype(float); xyz = D['xyz']; scalp = D['scalp']
sub = np.array([r[:6] for r in rec])
def labels():
    out = []
    for r in rec:
        row = next(csv.DictReader(open(f'{LAB}/{r[:6]}/eeg/{r}_events.tsv'), delimiter='\t'))
        out.append({'conscious_experience':'E','experience_without_recall':'W','no_experience':'N'}[row['experience_category']])
    return np.array(out)
# --- depth of sleep, from the back third of the scalp: slow power over fast power
back = scalp & (xyz[:,1] <= np.quantile(xyz[scalp,1], 1/3))
depth = np.nanmean(P[:,back,0] - P[:,back,4], 1); z = (depth-depth.mean())/depth.std()
# --- the shape of each recording: 12 patches x 6 bands, overall loudness removed
cen, patch = kmeans2(xyz[scalp], 12, seed=7, minit='++'); idx = np.where(scalp)[0]
V = np.stack([np.nanmean(P[:, idx[patch==k]], 1) for k in range(12)], 1).reshape(len(rec), -1)
V = V - V.mean(1, keepdims=True); V = (V - V.mean(0))/V.std(0)
def nll(p, y, z, floor):
    a, b = p[:2]; c = 1/(1+np.exp(-p[2])) if floor else 0.
    q = c + (1-c)/(1+np.exp(-(a - np.exp(b)*z))); q = np.clip(q, 1e-6, 1-1e-6)
    return -(y*np.log(q) + (1-y)*np.log(1-q)).sum()
def fit_floor(y, z):
    r0 = min((minimize(nll, s, (y,z,False), method='Nelder-Mead') for s in ([.5,0.],[.5,-1.5])), key=lambda r:r.fun)
    r1 = min((minimize(nll, [r0.x[0]-.3, r0.x[1]+d, c], (y,z,True), method='Nelder-Mead', options=dict(maxiter=800)) for c in (-3.,-.5) for d in (0,.7)), key=lambda r:r.fun)
    return dict(slope=np.exp(r0.x[1]), floor=1/(1+np.exp(-r1.x[2])), lr=2*(r0.fun-r1.fun))
def spread(V, lab, sub, keep):
    X = V - V.mean(1, keepdims=True); X /= np.linalg.norm(X, axis=1, keepdims=True); out = {}
    for s in 'EWN':
        M = np.array([X[(sub==p)&(lab==s)].mean(0) for p in keep]); G = M@M.T; n = len(keep)
        out[s] = 1 - (G.sum()-np.trace(G))/(n*(n-1))
    return out['W'] - (out['E']+out['N'])/2, out
def three(lab): return [p for p in np.unique(sub) if set(lab[sub==p]) == set('EWN')]
def permute(lab, rng):
    l = lab.copy()
    for p in np.unique(sub): i = np.where(sub==p)[0]; l[i] = rng.permutation(l[i])
    return l
if __name__ == '__main__':
    lab = labels(); rng = np.random.default_rng(1); mode = sys.argv[1]
    if mode == 'calibrate':
        # labels used only for how many of each kind each person has; shuffled before touching a signal
        print('TEST 1, can a floor be seen? share of simulated studies with the likelihood ratio above 2.71')
        for b in (.3,.6,1.,1.5):
            row = []
            for c in (0,.3,.45):
                k = 0; fl = []
                for _ in range(60):
                    a = 0.
                    for _ in range(25):
                        m = (c+(1-c)/(1+np.exp(-(a-b*z)))).mean(); a += 3*(.63-m)
                    y = (rng.random(len(z)) < c+(1-c)/(1+np.exp(-(a-b*z)))).astype(float); r = fit_floor(y, z); k += r['lr']>2.71; fl.append(r['floor'])
                row.append(f'floor {c}: {k/60:.2f} (median fitted {np.median(fl):.2f})')
            print(f'  slope {b}: ', ' | '.join(row))
        print('TEST 2, can sameness be seen?'); keep = three(lab); print('  people with all three kinds:', len(keep))
        base = permute(lab, rng); _, o = spread(V, base, sub, keep); print('  spread with shuffled labels', {k: round(v,3) for k,v in o.items()})
        X = V - V.mean(1,keepdims=True); X /= np.linalg.norm(X,axis=1,keepdims=True)
        null = np.sort([spread(V, permute(lab,rng), sub, keep)[0] for _ in range(1000)]); crit = np.quantile(null, .05); print('  5% line', round(crit,3))
        for s in (0,.1,.2,.3,.4):
            hit = []; red = []
            for _ in range(150):
                l = permute(lab, rng); Y = X.copy(); t = X[rng.permutation(len(X))[:20]].mean(0); t /= np.linalg.norm(t)
                Y[l=='W'] = (1-s)*Y[l=='W'] + s*t; T, o = spread(Y, l, sub, keep); hit.append(T<crit); red.append(o['W']/((o['E']+o['N'])/2))
            print(f'  pull {s}: spread ratio {np.mean(red):.2f}, seen in {np.mean(hit):.2f} of studies')
    else:
        d = np.nanmean(P[:,back,0],1)
        diff = [d[(sub==p)&(lab=='E')].mean()-d[(sub==p)&(lab=='N')].mean() for p in np.unique(sub)]
        obs = np.mean(diff); nl = []
        for _ in range(4000):
            l = permute(lab,rng); nl.append(np.nanmean([d[(sub==p)&(l=='E')].mean()-d[(sub==p)&(l=='N')].mean() for p in np.unique(sub)]))
        w = [p for p in np.unique(sub) if set(lab[sub==p])==set('EWN')]
        mm = {s: np.mean([d[(sub==p)&(lab==s)].mean() for p in w]) for s in 'EWN'}
        res = dict(check=dict(people=len(diff), slow_power_dream_minus_blank=obs, p_one_sided=(np.sum(np.array(nl)<=obs)+1)/4001, position_of_aware_no_recall=(mm['W']-mm['N'])/(mm['E']-mm['N']), means=mm))
        y = (lab!='N').astype(float); r = fit_floor(y, z); ps = np.unique(sub); bs = []
        for _ in range(300):
            i = np.concatenate([np.where(sub==p)[0] for p in rng.choice(ps, len(ps))]); bs.append(fit_floor(y[i], z[i])['floor'])
        order = np.argsort(z); q = np.array_split(order, 7)
        res['test1'] = {**r, 'floor_95': list(np.quantile(bs,[.025,.975])), 'share_with_experience_by_depth_seventh': [float(y[i].mean()) for i in q], 'depth_seventh': [float(z[i].mean()) for i in q]}
        keep = three(lab); T, o = spread(V, lab, sub, keep); null = np.array([spread(V, permute(lab,rng), sub, keep)[0] for _ in range(5000)])
        half = {}
        for h in (0,1):
            k = [p for p in keep if int(p[4:])%2==h]; half[['even','odd'][h]] = dict(people=len(k), ratio=(lambda t: t['W']/((t['E']+t['N'])/2))(spread(V,lab,sub,k)[1]))
        res['test2'] = dict(people=len(keep), spread=o, ratio=o['W']/((o['E']+o['N'])/2), p_more_alike=(np.sum(null<=T)+1)/5001, p_less_alike=(np.sum(null>=T)+1)/5001, halves=half)
        json.dump(res, open(HERE+'/../data/sleep_result.json','w'), indent=1, default=float); print(json.dumps(res, indent=1, default=float))
