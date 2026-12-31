"""The planned run, exactly as plan.md says, then the figures it says to print beside it.
   python3 analyse.py F ../loto_france.tsv    |    python3 analyse.py P ../powerball.tsv
   Columns: date, balls (a-b-c-d-e), bonus, then winners with the bonus and 5,4,3,2 balls, the base prize, and
   winners without the bonus and 5,4,3 (and 2 in France)."""
import csv,sys
import numpy as np
from math import comb
from scipy.optimize import brentq
from scipy.stats import t as T,chi2
GAME={'F':dict(n=49,bonus=10,base=(0,1)),'P':dict(n=69,bonus=26,base=(0,))}
def odds(n): return np.array([comb(5,k)*comb(n-5,5-k)/comb(n,5) for k in range(6)])
def lean(r,k,base,P):
    """The lean e a ball at which tickets matching k balls, over the base prize, stand r times above fair odds."""
    q=sum(P[j] for j in base);f=lambda e:(1+e)**k*q/sum(P[j]*(1+e)**j for j in base)-r
    return brentq(f,-.9,3)
def load(p): return list(csv.DictReader(open(p),delimiter='\t'))
def col(R,c): return np.array([float(r[c]) for r in R])
def way1(a,b,q,k,base,P):
    ok=a>0;v=np.array([lean(x,k,base,P) for x in a[ok]/b[ok]/q]);return v.mean(),v.std(ddof=1)/len(v)**.5,len(v),v
def way2(a,b,q,k,base,P,block=10):
    f=lambda m:lean(a[m].sum()/b[m].sum()/q,k,base,P)
    g=np.arange(len(a))//block;G=g.max()+1;full=f(np.ones(len(a),bool))
    J=np.array([f(g!=i) for i in range(G)]);return full,((G-1)/G*((J-J.mean())**2).sum())**.5,G,J
def show(nm,e,se,df): print(f'  {nm}: lean {100*e:+.3f} % a ball, give or take {100*se:.3f}, z {e/se:+.2f}, ceiling {100*(e+T.ppf(.95,df)*se):.3f} %')
def main(g,path):
    G=GAME[g];n,base=G['n'],G['base'];P=odds(n);B=sum(P[j] for j in base);R=load(path)
    a,b=col(R,'b4'),col(R,'base')
    print(f"{g}: {len(R)} draws, {R[0]['date']} to {R[-1]['date']}, about {b.sum()/(B/G['bonus'])/1e6:,.0f} million tickets, {a.sum():,.0f} tickets with 4 balls and the bonus, {(a==0).sum()} draws with none")
    e,se,m,v=way1(a,b,P[4]/B,4,base,P);show('Way 1, as written',e,se,m-1)
    print(f'     spread of one draw {100*v.std(ddof=1):.1f} % a ball')
    e,se,m,J4=way2(a,b,P[4]/B,4,base,P);show('Way 2, totals    ',e,se,m-1);J={4:J4};E={4:e}
    print('  Shape, way 2')
    for k in(3,2): 
        e,se,m,J[k]=way2(col(R,f'b{k}'),b,P[k]/B,k,base,P);E[k]=e;show(f'   {k} balls        ',e,se,m-1)
    d=J[2]-J[4];s=((m-1)/m*((d-d.mean())**2).sum())**.5;print(f'   2 balls against 4: apart by {100*(E[2]-E[4]):+.3f}, give or take {100*s:.3f}, z {(E[2]-E[4])/s:+.2f}')
    D=np.array([[int(x) for x in r['balls'].split('-')] for r in R]);lo=(D<=12).sum(1);mid=((D>12)&(D<=31)).sum(1);low=(D<=31).sum(1)
    ok=a>0;y=np.log(a[ok]/b[ok]/(P[4]/B))
    print('  Favourites: the 4-ball prize against fair, by how many of the 5 balls drawn are 31 or lower')
    for c in range(6):
        w=low==c
        if w.sum(): r=a[w].sum()/b[w].sum()/(P[4]/B);print(f'    {c}: {w.sum():4d} draws, {r:.2f} times fair, looks like a lean of {100*lean(r,4,base,P):+.1f} % a ball')
    X=np.c_[np.ones(ok.sum()),lo[ok]-5*12/n,mid[ok]-5*19/n];c,*_=np.linalg.lstsq(X,y,rcond=None);res=y-X@c;s2=res@res/(len(y)-3)
    slope=4-(P[1]/B if 1 in base else 0);se=(s2*np.linalg.inv(X.T@X)[0,0])**.5
    show('Way 1, numbers drawn taken out',c[0]/slope,se/slope,len(y)-3)
    show('   the same, half the leftover variance given back',(c[0]+s2/2)/slope,se/slope,len(y)-3)
    five=col(R,'b5').sum()+col(R,'n5').sum();N=b.sum()/(B/G['bonus']);ex=N*P[5];x5=col(R,'b5')+col(R,'n5');ex5=b/(B/G['bonus'])*P[5]
    rs=np.random.default_rng(1);boot=np.array([(x5[i].sum()-ex5[i].sum())/(ex5[i].sum()/P[5]) for i in rs.integers(0,len(b),(4000,len(b)))])
    print(f'  All five balls: {five:,.0f} tickets, {ex:,.1f} expected; surplus ceiling {1e6*np.quantile(boot,.95):.3f} in a million tickets')
if __name__=='__main__': main(*sys.argv[1:3])
