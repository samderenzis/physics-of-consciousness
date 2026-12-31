"""Made-up draws, to check the method before real ones are opened. Everything here is invented."""
import numpy as np
from math import comb
rng=np.random.default_rng(7)
def elem(p,k):
    e=np.zeros(k+1);e[0]=1
    for x in p:
        for j in range(k,0,-1): e[j]+=e[j-1]*x
    return e
def tiers(w,drawn,balls):
    """Chance that a person who picks 5 different balls with weights w matches k of the drawn ones."""
    mask=np.zeros(balls,bool);mask[drawn]=True
    a=elem(w[mask],5);b=elem(w[~mask],5);t=np.array([a[k]*b[5-k] for k in range(6)]);return t/t.sum()
def solve(r,k,base,P):
    lo,hi=-.5,.5
    f=lambda e:(1+e)**k*sum(P[j] for j in base)/sum(P[j]*(1+e)**j for j in base)
    for _ in range(60):
        m=(lo+hi)/2
        if f(m)<r: lo=m
        else: hi=m
    return (lo+hi)/2
def run(lean,draws,balls=49,bonus=10,N=5e6,self_share=.8,base=(0,1)):
    P=np.array([comb(5,k)*comb(balls-5,5-k)/comb(balls,5) for k in range(6)])
    w=np.ones(balls);w[:31]=1.6;w[:12]=2.0;w[6]=2.4
    A=[];B=[]
    for _ in range(draws):
        d=rng.choice(balls,5,replace=False)
        t=self_share*tiers(w,d,balls)+(1-self_share)*P
        t=t*(1+lean)**np.arange(6);t/=t.sum();n=N*np.exp(rng.normal(0,.5))/bonus
        A.append(rng.poisson(n*t[4]));B.append(rng.poisson(n*sum(t[j] for j in base)))
    A=np.array(A,float);B=np.array(B,float);q=P[4]/sum(P[j] for j in base);ok=A>0
    one=np.mean([solve(x,4,base,P) for x in A[ok]/B[ok]/q]);two=solve(A.sum()/B.sum()/q,4,base,P)
    return one,two
REPS=400
if __name__=='__main__':
    for lean in(0,.01):
        r=np.array([run(lean,1000) for _ in range(REPS)])*100
        print(f'planted {100*lean:.1f} %: way 1 {r[:,0].mean():+.2f}, way 2 {r[:,1].mean():+.2f} (spread of one run {r[:,1].std():.2f}, error of this mean {r[:,1].std()/REPS**.5:.2f})')
