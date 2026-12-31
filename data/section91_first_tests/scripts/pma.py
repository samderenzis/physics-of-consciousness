import numpy as np,csv
from scipy.stats import rankdata
P={r['participant_id']:r for r in csv.DictReader(open('recordings/participants.tsv'),delimiter='\t')}
S={r['id']:r for r in csv.DictReader(open('settling.tsv'),delimiter='\t')}
T='cw_1 cw_2 cw_3 cw_4 tmt_2 tmt_3 tmt_4'.split(); I=[i for i in P if i in S and S[i]['tau']!='nan' and all(P[i][t] not in('n/a','') and float(P[i][t])>0 for t in T) and P[i]['age']!='n/a']
f=lambda k:np.array([float(P[i][k]) for i in I]); Z=np.array([np.log(f(t)) for t in T]); Z=(Z-Z.mean(1,keepdims=True))/Z.std(1,keepdims=True)
age=f('age'); sex=np.array([P[i]['sex']=='f' for i in I])*1.; tau=np.array([float(S[i]['tau']) for i in I]); fg=np.array([float(S[i]['forget']) for i in I])
X=np.c_[np.ones(len(I)),age,age**2,sex]; res=lambda v:(lambda r:r-X@np.linalg.lstsq(X,r,rcond=None)[0])(rankdata(v))
r=np.random.default_rng(1)
def test(a,b,nm):
    a,b=res(a),res(b); c=np.corrcoef(a,b)[0,1]; sh=np.array([np.corrcoef(a,r.permutation(b))[0,1] for _ in range(10000)])
    z=np.arctanh(c);s=1/np.sqrt(len(a)-6); print(f'{nm}: r {c:+.3f}, one-sided p {(sh>=c).mean():.3f}, 95% {np.tanh(z-1.96*s):+.2f} to {np.tanh(z+1.96*s):+.2f}')
print('people',len(I),'tau median',np.median(tau),np.percentile(tau,[5,95]),'forget',np.median(fg))
hard=[T.index(t) for t in('cw_3','cw_4','tmt_4')]
test(tau,Z.mean(0),'MAIN settling vs slowness'); test(tau,Z[hard].mean(0),'three hard tasks'); test(fg,Z.mean(0),'forgetting vs slowness')
print('raw age-slowness',np.corrcoef(age,Z.mean(0))[0,1],'age-tau',np.corrcoef(age,tau)[0,1])
b=np.polyfit(np.log(tau),np.array([np.log(f(t)) for t in T]).mean(0),1); print('log-log slope',b[0])
