import json,numpy as np
from scipy.stats import wilcoxon,binomtest
R=json.load(open('res.json')); by={}
for r in R: by.setdefault(r['k'].split('_')[0],[]).append(r)
print(len(by))
names=['going round','from-to','answered','all links']
D={}
for a,rs in by.items(): D[a]={s:np.mean([r[s] for r in rs if s in r],0) for s in ('awake','isoflurane','recovery') if any(s in r for r in rs)}
for a in D: print(a,[np.round(D[a][s],3).tolist() for s in D[a]], len(by[a][0]['regions']))
A=np.array([D[a]['awake'] for a in D]);I=np.array([D[a]['isoflurane'] for a in D]);Q=np.array([D[a]['recovery'] for a in D if 'recovery' in D[a]]);AQ=np.array([D[a]['awake'] for a in D if 'recovery' in D[a]]);IQ=np.array([D[a]['isoflurane'] for a in D if 'recovery' in D[a]])
for i,n in enumerate(names):
    d=A[:,i]-I[:,i]; print(n,'awake',A[:,i].mean().round(4),'iso',I[:,i].mean().round(4),'higher',(d>0).sum(),'/',len(d),'sign p',round(binomtest(int((d>0).sum()),len(d),alternative='greater').pvalue,4),'wilcoxon',round(wilcoxon(d,alternative='greater').pvalue,4),'| rec',Q[:,i].mean().round(4),'(awake',AQ[:,i].mean().round(4),'iso',IQ[:,i].mean().round(4),')',len(Q))
e=1e-3; lr=lambda i: np.log(np.maximum(A[:,i],e)/np.maximum(I[:,i],e))
print('specific: round falls more than from-to in',(lr(0)>lr(1)).sum(),'and than answered',(lr(0)>lr(2)).sum())
