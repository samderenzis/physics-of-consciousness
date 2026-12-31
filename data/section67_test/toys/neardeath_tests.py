"""The two near-death tests and their calibration.
neardeath_tests.py calibrate | extract <raw.xlsx> | run
'extract' keeps the 16 scale answers and the danger question only: no IDs, ages or written accounts."""
import sys, os, json, itertools, numpy as np
from scipy.stats import rankdata, norm
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = HERE + '/../data/'
ITEMS = ['time','thoughts','past','understanding','peace','joy','oneness','light','senses','elsewhere','future','body','otherworld','being','dead','border']
F_SET = ['time','past','future','elsewhere','body']; O_SET = ['time','thoughts','senses','past','understanding']; E_SET = ['light','otherworld','being','dead','border']
BASE = ['oneness','understanding','time']; ix = {n:i for i,n in enumerate(ITEMS)}
SETS = np.array(list(itertools.combinations(range(16),5))); A5 = [(a,b) for a in range(5) for b in range(a+1,5)]
def corr(X): R = np.apply_along_axis(rankdata,0,X); return np.corrcoef(R.T)
def factor(C, k, miss=(), it=150):
    R = C.copy(); n = len(R)
    for a,b in miss: R[a,b] = R[b,a] = 0.1
    h = np.full(n,.4)
    for _ in range(it):
        np.fill_diagonal(R, h); w,v = np.linalg.eigh(R); L = v[:,-k:]*np.sqrt(np.clip(w[-k:],0,None)); M = L@L.T
        h = np.clip(np.diag(M),.02,.95)
        for a,b in miss: R[a,b] = R[b,a] = M[a,b]
    return M
def bundle(X):
    C = corr(X); E = C - factor(C,1); s = sum(E[SETS[:,a],SETS[:,b]] for a,b in A5)/10
    f = lambda S: float((s < np.mean([E[ix[a],ix[b]] for a,b in itertools.combinations(S,2)]) - 1e-12).mean())
    return dict(F=f(F_SET), O=f(O_SET), E=f(E_SET))
CL = [['time','thoughts','past','understanding'],['peace','joy','oneness','light'],['senses','elsewhere','future','body'],['otherworld','being','dead','border']]
BLOCKS = [(a,b) for A in CL for B in CL if A is not B for a in itertools.combinations(A,2) for b in itertools.combinations(B,3)]
def timespace(X):
    """do time items and space items go together more than other pairs taken from two of the scale maker's groups?"""
    C = corr(X); E = C - factor(C,1); f = lambda a,b: np.mean([E[ix[i],ix[j]] for i in a for j in b])
    s = np.array([f(a,b) for a,b in BLOCKS]); v = f(('time','past'),('elsewhere','future','body')); return float((s < v-1e-12).mean()), float(v)
def barrier(X):
    C = corr(X); m = [(ix['border'],ix[b]) for b in BASE]; M = factor(C,3,m); return float(np.mean([C[a,b]-M[a,b] for a,b in m]))
def boot(X, rng, B): n = len(X); return np.array([barrier(X[rng.integers(0,n,n)]) for _ in range(B)])
def make(rng, n, truth, d=0.):
    """invented people. truth: 'one' = one strength only; 'clusters' = strength + the scale maker's four groups"""
    freq = dict(time=.87,thoughts=.65,senses=.63,body=.53); g = rng.normal(size=n); L = np.zeros((n,16)); var = np.ones(16)
    cl = [['time','thoughts','past','understanding'],['peace','joy','oneness','light'],['senses','elsewhere','future','body'],['otherworld','being','dead','border']]
    L += .55*g[:,None]; var -= .55**2
    if truth in ('clusters','bundle','barrier'):
        for c in cl:
            u = rng.normal(size=n)
            for i in c: L[:,ix[i]] += .4*u; var[ix[i]] -= .16
    if truth == 'bundle':
        u = rng.normal(size=n)
        for i in F_SET: L[:,ix[i]] += d*u; var[ix[i]] -= d*d
    L += rng.normal(size=(n,16))*np.sqrt(var); X = np.zeros((n,16))
    T = lambda i: (norm.isf(freq.get(ITEMS[i],.28)), norm.isf(freq.get(ITEMS[i],.28)*.4))
    if truth == 'barrier':
        at = L[:,ix['border']] > T(ix['border'])[0]
        for b in BASE: L[at,ix[b]] -= d
    for i in range(16): a,b = T(i); X[:,i] = (L[:,i]>a).astype(int)+(L[:,i]>b)
    return X
if __name__ == '__main__':
    mode = sys.argv[1]; rng = np.random.default_rng(3); n = 285
    if mode == 'calibrate':
        print('TEST 3, how often the time-with-space block reaches the 95th percentile, and falls under the 50th')
        for t,d in (('one',0),('clusters',0),('bundle',.35),('bundle',.5)):
            p = np.array([timespace(make(rng,n,t,d))[0] for _ in range(150)]); print(f'  truth {t} {d}: {np.mean(p>=.95):.2f} {np.mean(p<.5):.2f}  middle {np.median(p):.2f}')
        print('TEST 4, how often the whole 90% range is under zero, and how often over')
        for t,d in (('one',0),('clusters',0),('barrier',.4),('barrier',.7)):
            lo = hi = 0; est = []
            for _ in range(int(os.environ.get('REPS',40))):
                X = make(rng,n,t,d); q = np.quantile(boot(X,rng,60),[.05,.95]); lo += q[1]<0; hi += q[0]>0; est.append(barrier(X))
            print(f'  truth {t} {d}: {lo/int(os.environ.get('REPS',40)):.2f} {hi/int(os.environ.get('REPS',40)):.2f}  middle {np.median(est):+.3f}')
    elif mode == 'extract':
        import openpyxl
        rows = list(openpyxl.load_workbook(sys.argv[2], read_only=True).worksheets[0].iter_rows(values_only=True))[2:]
        W = [3,3,3,3,4]+[3]*11; S = []; c = 28
        for w in W: S.append(list(range(c,c+w))); c += w
        with open(OUT+'neardeath_answers.tsv','w') as f:
            f.write('danger\t'+'\t'.join(ITEMS)+'\n'); k = bad = 0
            for r in rows:
                if r[24] is None: continue
                a = []
                for i,s in enumerate(S):
                    h = [j for j,q in enumerate(s) if r[q] is not None]
                    a.append(None if len(h)!=1 else (max(0,h[0]-1) if i==4 else h[0]))
                if None in a: bad += 1; continue
                f.write(('real' if r[26] is not None else 'felt')+'\t'+'\t'.join(map(str,a))+'\n'); k += 1
        print('kept', k, 'incomplete', bad)
    else:
        T = [l.rstrip('\n').split('\t') for l in open(OUT+'neardeath_answers.tsv')][1:]; X = np.array([t[1:] for t in T],float)
        half = np.arange(len(X))%2; b = boot(X,rng,1000)
        res = dict(people=len(X), told_at_all={i: round(float((X[:,j]>0).mean()),3) for j,i in enumerate(ITEMS)},
            test3=dict(whole=timespace(X), even=timespace(X[half==0]), odd=timespace(X[half==1])), named_bundles_not_scored=bundle(X),
            test4=dict(shortfall=barrier(X), range95=list(np.quantile(b,[.025,.975])), p_under_zero=float((np.sum(b>=0)+1)/1001), even=barrier(X[half==0]), odd=barrier(X[half==1]),
                       at_border=int((X[:,15]>0).sum()), plain={bb: [float((X[X[:,15]>0][:,ix[bb]]).mean()), float((X[X[:,15]==0][:,ix[bb]]).mean())] for bb in BASE}))
        json.dump(res, open(OUT+'neardeath_result.json','w'), indent=1); print(json.dumps(res,indent=1))
