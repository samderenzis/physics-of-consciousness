import csv,numpy as np
L={r['id']:r for r in csv.DictReader(open('ledger.tsv'),delimiter='\t')}
S={r['id']:r for r in csv.DictReader(open('scores.tsv'),delimiter='\t')}
print('unscored:',[i for i in L if i not in S])
own=lambda w:0 if w.startswith('study') else (1 if 'sharp' in w or 'worked' in w or 'numbers' in w else 2)
I=[i for i in S if int(S[i]['testability'])>0]
key=lambda i:(-int(S[i]['size'])-int(S[i]['testability']),-int(S[i]['size']),own(L[i]['whose']),-int(S[i]['odds']))
I.sort(key=key)
a=np.array([[int(S[i][k]) for k in('size','testability','odds')] for i in I]);r=np.random.default_rng(0)
top=np.zeros(len(I));n=10000
for _ in range(n):
    b=np.clip(a[:,:2]+r.integers(-1,2,(len(I),2)),0,5); s=b.sum(1)+b[:,0]*.01+r.random(len(I))*.001
    top[np.argsort(-s)[:5]]+=1
for k,i in enumerate(I[:32]): print(k+1,i,L[i]['name'],a[k],a[k,:2].sum(),f'{100*top[k]/n:.0f}%')
print('zero:',[(i,L[i]['name'],S[i]['size']) for i in S if S[i]['testability']=='0'])
for nm,v in(('product',a[:,0]*a[:,1]),('three',a.sum(1)),('size',a[:,0])): print(nm,[L[I[j]]['name'] for j in np.argsort(-v,kind='stable')[:6]])
