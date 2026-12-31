import numpy as np,sys,json,itertools
from ana import windows,prep
def bin2(w): T=w.shape[-1]//2*2; return w[...,:T].reshape(*w.shape[:-1],T//2,2).sum(-1)
def moments(X):
    W,R,T=X.shape; return np.einsum('wit,wjt->wij',X[:,:,:-1],X[:,:,:-1])/(T-1), np.einsum('wit,wjt->wij',X[:,:,1:],X[:,:,:-1])/(T-1)
def fit(P0,P1): R=P0.shape[-1]; return np.linalg.solve(P0+.01*np.trace(P0)/R*np.eye(R),P1.T).T
sr=lambda v,p: np.sign(v)*np.abs(v)**(1/p)
def three(M):
    n=len(M); c=np.einsum('ij,jk,ki->ijk',M,M,M); c=c-c.transpose(0,2,1)  # M_ij M_jk M_ki - M_ik M_kj M_ji
    i,j,k=np.array(list(itertools.combinations(range(n),3))).T; return c[i,j,k]
def measure(X,rng,n=20):
    P0,P1=moments(X); W=len(X); o=[]
    for _ in range(n):
        p=rng.permutation(W); A,B=[fit(P0[q].mean(0),P1[q].mean(0)) for q in (p[:W//2],p[W//2:])]
        iu=np.triu_indices(len(A),1); ka,kb=(A-A.T)[iu],(B-B.T)[iu]
        o.append([(three(A)*three(B)).mean(),(ka*kb).mean(),((A*B.T)[iu].mean()+(A.T*B)[iu].mean())/2,(np.r_[A[iu],A.T[iu]]*np.r_[B[iu],B.T[iu]]).mean()])
    m=np.mean(o,0); return np.array([sr(m[0],6),sr(m[1],2),sr(m[2],2),sr(m[3],2)])
def session(k,seed=0,thin=True):
    z=np.load(f'bin_{k}.npz',allow_pickle=True); C=z['C'];T0=z['T0'];be=z['be'];rng=np.random.default_rng(seed)
    W={s:windows(C,T0,be,s) for s in ('awake','isoflurane','recovery') if (be==s).any()}
    r={s:W[s].mean((0,2)) for s in W}; m=np.minimum(r['awake'],r['isoflurane'])
    res={'k':k,'regions':[str(x) for x in z['regs']],'nw':{s:len(W[s]) for s in W},'rate':{s:float(r[s].mean()*100) for s in W}}
    for s in W:
        p=np.clip(m/np.maximum(r[s],1e-9),0,1) if thin else np.ones_like(m); w=rng.binomial(W[s],p[None,:,None])
        X=prep(bin2(w)); res[s]=measure(X,rng).tolist()
        P0,P1=moments(X); ev=np.linalg.eigvals(fit(P0.mean(0),P1.mean(0))); res['ev_'+s]=[[float(e.real),float(e.imag)] for e in ev]
    return res
if __name__=='__main__':
    rng=np.random.default_rng(1)
    def sim(M,W=300,T=112):
        n=len(M);X=np.zeros((W,n,T)); x=rng.normal(size=(W,n))
        for t in range(T+50):
            x=x@M.T+rng.normal(size=(W,n))
            if t>=50: X[:,:,t-50]=x
        return X/X.std((0,2))[None,:,None]
    n=5;I=np.eye(n)
    tri=.4*I+.3*np.roll(np.eye(3),1,0).__class__((5,5)) if False else None
    three3=.4*I.copy(); 
    for a,b in ((1,0),(2,1),(0,2)): three3[a,b]=.3
    ch=.4*I.copy(); 
    for a,b in ((1,0),(2,1),(2,0)): ch[a,b]=.3
    sy=.4*I.copy()
    for a,b in ((1,0),(2,1),(0,2)): sy[a,b]=sy[b,a]=.2
    for nm,M in (('loop of three',three3),('chain, no loop',ch),('two-way loop',sy)): print(nm,'round,from-to,answered,all',np.round(measure(sim(M),rng),4))
