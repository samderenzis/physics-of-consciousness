import numpy as np,sys,json
L=10
def lagcorr(X):           # X: windows x regions x time (already z-scored) -> lags x R x R
    W,R,T=X.shape
    return np.stack([np.einsum('wit,wjt->wij',X[:,:,:T-l],X[:,:,l:])/(T-l) for l in range(1,L+1)],1) # W,L,R,R
def split(K):
    a=K.mean(-1); g=a[...,:,None]-a[...,None,:]; return g,K-g
def measure(X,rng,n=20):
    P=lagcorr(X); W=len(P); o=[]
    for _ in range(n):
        p=rng.permutation(W); A,B=P[p[:W//2]].mean(0),P[p[W//2:]].mean(0)
        ka,kb=A-A.transpose(0,2,1),B-B.transpose(0,2,1); sa,sb=A+A.transpose(0,2,1),B+B.transpose(0,2,1)
        off=~np.eye(A.shape[-1],dtype=bool)
        (ga,ca),(gb,cb)=split(ka),split(kb)
        S=(sa*sb)[:,off].sum(); o.append([(ca*cb).sum()/S,(ga*gb).sum()/S,(ka*kb).sum()/S])
    return np.mean(o,0)
def windows(C,T0,be,state):
    s=np.where(be==state)[0]; out=[]
    for i in s:
        a=T0[i]+1.5; b=(T0[i+1] if i+1<len(T0) else T0[i]+4)-.05
        i0=int(np.ceil(a*100)); i1=i0+225
        if i1<=int(b*100)+1 and i1<=C.shape[1]: out.append(C[:,i0:i1])
    return np.array(out)
def prep(w):
    x=np.sqrt(w.astype(float)); x-=x.mean(-1,keepdims=True); sd=np.sqrt((x**2).mean((0,2))); return x/sd[None,:,None]
def session(k,seed=0,d=''):
    z=np.load(f'{d}bin_{k}.npz',allow_pickle=True); C=z['C'];T0=z['T0'];be=z['be'];rng=np.random.default_rng(seed)
    W={s:windows(C,T0,be,s) for s in ('awake','isoflurane','recovery') if (be==s).any()}
    r={s:W[s].mean((0,2)) for s in W}; m=np.minimum(r['awake'],r['isoflurane'])
    res={'regions':[str(x) for x in z['regs']],'nw':{s:len(W[s]) for s in W}}
    for s in W:
        p=np.clip(m/np.maximum(r[s],1e-9),0,1); w=rng.binomial(W[s],p[None,:,None]); res[s]=measure(prep(w),rng).tolist()
    return res
if __name__=='__main__':
    # check on made-up data: a ring (round), a chain (from-to), neither
    rng=np.random.default_rng(1)
    def sim(M,W=300,T=225,n=5):
        X=np.zeros((W,n,T)); x=rng.normal(size=(W,n))
        for t in range(T+50):
            x=x@M.T+rng.normal(size=(W,n)); 
            if t>=50: X[:,:,t-50]=x
        return X/X.std((0,2))[None,:,None]
    n=5;I=np.eye(n);ring=.6*I+.3*np.roll(I,1,0);sym=.6*I+.15*(np.roll(I,1,0)+np.roll(I,-1,0));chain=.6*I+.3*np.eye(n,k=-1)
    for nm,M in (('ring',ring),('chain',chain),('two-way',sym)): print(nm,np.round(measure(sim(M),rng),5))
