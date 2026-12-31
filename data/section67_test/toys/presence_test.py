"""The sensed-presence test and its calibration (Luhrmann and others 2021, open data).
presence_test.py calibrate <data folder> | build <data folder> | run <data folder>"""
import sys, os, json, numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); m, path = sys.argv[1:3]; rng = np.random.default_rng(5)
LEAN = dict(s4=['por_score','pv_score','abs_score','hall_score','para_score','subject_religiosity'], s3=['abs_score','subject_religiosity'], s2=['por_score','subject_religiosity'])
def load(i): return pd.read_csv(f'{path}/sense_spirit_study{i}.csv')
def low(d, cols, frac): return np.all([d[c] <= d[c].quantile(frac) for c in cols], axis=0)
def ratio(y, L): return y[L].mean()/y.mean()
def ci(y, L, B=4000):
    n = len(y); return [float(q) for q in np.nanquantile([ratio(y[i],L[i]) for i in (rng.integers(0,n,n) for _ in range(B))],[.025,.975])]
if m == 'calibrate':       # study 4's leanings only; its reports of presences are not touched
    d = load(4).dropna(subset=LEAN['s4']); Z = d[LEAN['s4']].apply(lambda c:(c-c.mean())/c.std()).values; lead = Z.mean(1)/Z.mean(1).std()
    for f in (.4,.5): print('people low on all six, cut', f, int(low(d,LEAN['s4'],f).sum()), 'of', len(d))
    L = low(d, LEAN['s4'], .5)
    print('ratio (low leaning people over everyone), middle and 5-95% of invented studies')
    for r in (.6,.7,.8):
        for free in (0,.4,.7):
            q = []
            for _ in range(400):
                t = r*lead + np.sqrt(1-r*r)*rng.normal(size=len(d)); own = np.exp(.9*t); own /= own.mean()   # leaning drives it, skewed like counts
                oth = rng.gamma(1.5,1/1.5,len(d)); q.append(ratio((1-free)*own+free*oth, L))
            print(f'  leaning tie {r}, share there for everyone {free}: {np.median(q):.2f} ({np.quantile(q,.05):.2f} to {np.quantile(q,.95):.2f})')
elif m == 'build':
    for i,k in ((3,'s3'),(2,'s2')):
        d = load(i).dropna(subset=LEAN[k]+['spev_score']); L = low(d,LEAN[k],.5); y = d.spev_score.values
        print('study',i,'n',len(d),'low',int(L.sum()),'mean',round(y.mean(),3),'min',y.min(),'max',y.max(),'ratio',round(ratio(y,L),3))
else:
    d = load(4).dropna(subset=LEAN['s4']+['spev_score']); L = low(d,LEAN['s4'],.5); y = d.spev_score.values
    res = dict(people=len(d), low=int(L.sum()), mean_all=float(y.mean()), mean_low=float(y[L].mean()), top_of_scale=float(y.max()), ratio=float(ratio(y,L)), range95=ci(y,L), low_who_report_none=float((y[L]==0).mean()), all_who_report_none=float((y==0).mean()),
        by_country={c: dict(low=int((L&(d.country==c)).sum()), mean_all=float(y[d.country==c].mean()), mean_low=float(y[L&(d.country==c)].mean()) if (L&(d.country==c)).any() else None) for c in d.country.unique()})
    X = np.c_[np.ones(len(d)), d[LEAN['s4']].apply(lambda c:(c-c.min())).values]; b = np.linalg.lstsq(X,y,rcond=None)[0]
    res['straight_line_at_no_leaning_over_mean'] = float(b[0]/y.mean()); res['share_of_spread_explained'] = float(1-((y-X@b)**2).sum()/((y-y.mean())**2).sum())
    json.dump(res, open(HERE+'/../data/presence_result.json','w'), indent=1); print(json.dumps(res,indent=1))
