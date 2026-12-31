import numpy as np
from settle import *
from scipy.stats import spearmanr
from scipy.linalg import expm
from multiprocessing import Pool
def one(seed):
    r=np.random.default_rng(seed); n=40; fs=256; T=240
    W=r.lognormal(0,1.2,(n,n))*(r.random((n,n))<.25); W=W+W.T; h=n//2; c=np.exp(r.uniform(np.log(.02),0)); W[:h,h:]*=c; W[h:,:h]*=c
    L=np.diag(W.sum(1))-W; L*=40/L.diagonal().mean()
    J=r.normal(size=(n,n)); J=(J-J.T)*3; 
    A=-L+J-np.eye(n)*.3; ev=np.sort(np.linalg.eigvals(A).real)[::-1]; E=expm(A/fs)
    x=np.zeros((T*fs,n)); e=r.normal(size=(T*fs,n))
    for t in range(1,T*fs): x[t]=E@x[t-1]+e[t]
    y=r.normal(size=(60,n))@x.T; y+=.2*y.std()*r.normal(size=y.shape)
    o=[-1/ev[1]]
    for lo in(.5,1):
        p,ok=prep(y,fs,lo); o+=[settle(p,ok,16,noise=False),settle(p,ok,16),settle(p,ok,8),slow_ac(p,ok)]
    return o
if __name__=='__main__':
    R=np.array(Pool(4).map(one,range(200,260))); print(np.round(R[:5],3)); print('true range',R[:,0].min(),R[:,0].max())
    print([round(spearmanr(R[:,0],R[:,k])[0],2) for k in range(1,R.shape[1])])
