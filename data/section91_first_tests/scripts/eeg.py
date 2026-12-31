import numpy as np,sys,csv
from settle import *
from multiprocessing import Pool
D='recordings/'                       # a folder holding OpenNeuro ds003775
def edf(f):
    h=open(f,'rb'); a=h.read(256); ns=int(a[252:256]); nr=int(a[236:244]); dur=float(a[244:252]); b=h.read(256*ns)
    g=lambda o,w:[b[o*ns+i*w:o*ns+(i+1)*w].decode('latin1').strip() for i in range(ns)]
    lab=g(0,16); pmin,pmax,dmin,dmax=[np.array(list(map(float,g(o,8)))) for o in(104,112,120,128)]
    n=[int(v) for v in g(216,8)]
    raw=np.fromfile(h,'<i2'); per=sum(n); raw=raw[:len(raw)//per*per].reshape(-1,per); c=np.r_[0,np.cumsum(n)]
    keep=[i for i in range(ns) if 'nnot' not in lab[i] and n[i]==max(n)]
    x=np.stack([raw[:,c[i]:c[i+1]].ravel()*(pmax[i]-pmin[i])/(dmax[i]-dmin[i]) for i in keep]); return x,max(n)/dur
def one(s):
    try:
        x,fs=edf(D+s+'.edf'); p,ok=prep(x,fs,1.0); return s,settle(p,ok,16,noise=False),forget(p,ok),len(p),ok.mean()
    except Exception as e: return s,np.nan,np.nan,0,str(e)
def forget(x,ok,fs=128):
    g=np.log(x.std(0)+1e-9); g=g-g[ok].mean(); g[~ok]=0
    ac=np.array([(g[:-l]*g[l:]).sum()/(g*g).sum() for l in range(1,3*fs)]); b=np.where(ac<np.exp(-1))[0]; return (b[0]+1)/fs if len(b) else 3.
if __name__=='__main__':
    ids=[r['participant_id'] for r in csv.DictReader(open(D+'p.tsv'),delimiter='\t')]
    with Pool(4) as P, open('settling.tsv','w') as o:
        o.write('id\ttau\tforget\tchannels\tkept\n')
        for r in P.imap(one,ids): o.write('\t'.join(map(str,r))+'\n')
