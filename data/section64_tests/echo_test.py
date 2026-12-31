import numpy as np,sys
from scipy.signal import butter,sosfiltfilt
from numpy.lib.stride_tricks import sliding_window_view as sw
FS=200.; L=int(1.2*FS); HW=int(.1*FS); off=np.arange(-HW,HW+1)
def onsets(tr,fs):
    h=sosfiltfilt(butter(4,80,'high',fs=fs,output='sos'),tr.astype('f8')); env=np.sqrt(np.convolve(h**2,np.ones(24)/24,'same'))
    th=max(4*np.median(env),.2*np.percentile(env,99.8)); on=np.flatnonzero((env[1:]>th)&(env[:-1]<=th))/fs
    return on[np.r_[True,np.diff(on)>.3]]
def load(f):
    z=np.load(f); X=z['X'].astype('f8'); t=onsets(z['tr'],float(z['fs'])); X-=X.mean(1,keepdims=True)
    X=sosfiltfilt(butter(4,[1,40],'band',fs=600,output='sos'),X,axis=1)[:,::3]; X/=np.median(X.std(1))
    a=np.abs(X).max(0); X=X*(a<8*np.median(a)); return X,t
def design(X,t):
    ix=np.round(t*FS).astype(int); a,b=ix[0],min(ix[-1]+L,X.shape[1]); s=np.zeros(X.shape[1]); s[ix]=1
    return sw(np.r_[np.zeros(L-1),s],L)[:,::-1][a:b],X[:,a:b].T,ix-a
def run(files,N=2000,seed=0,plant=True):
    g=np.random.default_rng(seed); Ds,Ys,I=[],[],[]
    for f in files:
        X,t=load(f); d=np.diff(t); print(f,'tones',len(t),'gaps',np.percentile(d,[0,50,100]).round(2)); D,Y,ix=design(X,t); Ds.append(D);Ys.append(Y);I.append(ix)
    G=sum(D.T@D for D in Ds)+10*np.eye(L); H=np.linalg.solve(G,sum(D.T@Y for D,Y in zip(Ds,Ys)))
    C=np.cov(np.vstack(Ys).T); e,V=np.linalg.eigh(C); k=e>e.max()*1e-4; W=V[:,k]/np.sqrt(e[k])
    vt=np.linalg.svd((H@W)[:100],full_matrices=False)[2]; F=W@vt[:3].T
    h=H@F; R=[Y@F-D@h for D,Y in zip(Ds,Ys)]; sd=np.vstack(R).std(0); h=h/sd; R=[r/sd for r in R]
    pk=np.abs(h[:,0]).argmax()/FS; print('  gate: plain response peaks at',pk,'s; height',np.abs(h[:,0]).max().round(2),'noise units')
    # neighbours
    c2,T,ru=[],[],[]
    for q,ix in enumerate(I):
        for i in range(len(ix)-1):
            tt=ix[i+1]-ix[i]
            if tt<=2.0*FS and ix[i+1]+tt+HW<len(R[q]): c2.append(ix[i+1]);T.append(tt);ru.append(q)
    c2,T,ru=map(np.array,(c2,T,ru)); print('  pairs',len(T))
    offs=np.cumsum([0]+[len(r)+400 for r in R[:-1]])
    def cat(R): return np.vstack([np.vstack([r,np.zeros((400,3))]) for r in R])
    base=c2+offs[ru]
    def stat(A,T):
        E=A[(base+T)[:,None]+off]; o=E[::2].mean(0); q=E[1::2].mean(0); return (o*q).sum(),E.mean(0)
    A=cat(R); A=np.vstack([A,np.zeros((400,3))]); real,wave=stat(A,T); nul=np.array([stat(A,g.permutation(T))[0] for _ in range(N)])
    p=(1+(nul>=real).sum())/(N+1); print('  echo score %.4f, shuffled %.4f +- %.4f, p = %.3f'%(real,nul.mean(),nul.std(),p))
    if plant:
        j=int(pk*FS); sh=np.zeros((2*HW+1,3)); lo=max(0,j-HW); sh[:]=h[lo:lo+2*HW+1]
        for gn in (.02,.05,.1,.2):
            B=A.copy()
            for b,tt in zip(base,T): B[b+tt+off]+=gn*sh
            v=stat(B,T)[0]; nn=np.array([stat(B,g.permutation(T))[0] for _ in range(200)]); print('  planted echo of %.0f %% of a tone response: beats %.0f %% of shuffles'%(100*gn,100*(v>nn).mean()))
    return dict(real=real,null=nul,h=h,wave=wave,p=p,pk=pk)
if __name__=='__main__':
    r=run(sys.argv[2:]); np.savez(sys.argv[1],**r)
