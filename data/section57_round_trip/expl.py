import json,numpy as np
from scipy.stats import binomtest
R=json.load(open('res.json')); by={}
for r in R: by.setdefault(r['k'].split('_')[0],[]).append(r)
f=lambda v: v[1]/v[3]          # one-way share of all links
g=lambda v: v[2]/v[3]
for nm,h in (('one-way share',f),('answered share',g),('round/all',lambda v:v[0]/v[3])):
    A=[];I=[];Q=[]
    for a,rs in by.items():
        m={s:np.mean([r[s] for r in rs if s in r],0) for s in ('awake','isoflurane','recovery') if any(s in r for r in rs)}
        A.append(h(m['awake']));I.append(h(m['isoflurane']));Q.append(h(m['recovery']) if 'recovery' in m else np.nan)
    A,I,Q=map(np.array,(A,I,Q)); n=(I>A).sum(); print(nm,'awake',np.median(A).round(3),'iso',np.median(I).round(3),'rec',np.nanmedian(Q).round(3),'iso higher in',n,'/17 p2',round(binomtest(int(n),17).pvalue,4),'rec below iso',np.nansum(Q<I),'/',np.isfinite(Q).sum())
# slow modes
for s in ('awake','isoflurane'):
    t=[np.mean([-20/np.log(max(abs(complex(*e)),1e-9)) for e in r['ev_'+s]]) for r in R]; mx=[max(-20/np.log(abs(complex(*e))) for e in r['ev_'+s]) for r in R]; im=[np.mean([abs(e[1]) for e in r['ev_'+s]]) for r in R]
    print(s,'mean mode life ms',np.median(t).round(1),'longest',np.median(mx).round(1),'mean |imag|',np.median(im).round(4))
