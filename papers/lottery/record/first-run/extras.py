"""Extra looks, thought of after the planned French run. None of them can change the verdict.
   python3 extras.py ../          (the data folder)"""
import sys,csv
import numpy as np
from math import comb
from scipy.optimize import brentq
from scipy.stats import t as T,norm
sys.path.insert(0,__file__.rsplit('/',1)[0] if '/' in __file__ else '.')
from analyse import odds,load,col,way1,way2,show
def share_lean(r,k,P):
    """Lean at which the share of all bonus tickets that match k balls is r times fair."""
    return brentq(lambda e:(1+e)**k/sum(P[j]*(1+e)**j for j in range(6))-r,-.9,3)
def features(D,n):
    """What was drawn, each count set against its exact fair average, so the averages here can't matter."""
    I=np.zeros((len(D),n));I[np.arange(len(D))[:,None],D-1]=1;I=I[:,:-1]-5/n
    pr=lambda m:(lambda c:c*(c-1)/2-comb(5,2)*comb(m,2)/comb(n,2))((D<=m).sum(1))
    S=np.sort(D,1);adj=(np.diff(S,axis=1)==1).sum(1)-(n-1)*comb(5,2)/comb(n,2)
    return np.c_[I,pr(12),pr(31),adj]
def way3(hit,T_,k,P,D=None,n=49,block=10):
    y=hit/T_/P[k]
    f=(lambda m:y[m].mean()) if D is None else (lambda m:np.linalg.lstsq(np.c_[np.ones(m.sum()),F[m]],y[m],rcond=None)[0][0])
    if D is not None: F=features(D,n)
    g=np.arange(len(y))//block;G=g.max()+1;full=share_lean(f(np.ones(len(y),bool)),k,P)
    J=np.array([share_lean(f(g!=i),k,P) for i in range(G)]);return full,((G-1)/G*((J-J.mean())**2).sum())**.5,G
def main(d):
    R=load(d+'loto_france.tsv');P=odds(49);D=np.array([[int(x) for x in r['balls'].split('-')] for r in R])
    b={k:col(R,c) for k,c in((5,'b5'),(4,'b4'),(3,'b3'),(2,'b2'),(0,'base'))};T_=sum(b.values())
    print('France, share of ALL tickets with the right Chance number (their total doesn\'t depend on the balls drawn)')
    out={}
    for k in(4,3,2):
        e,s,G=way3(b[k],T_,k,P);show(f'{k} balls, plain                 ',e,s,G-1)
        e,s,G=way3(b[k],T_,k,P,D);show(f'{k} balls, numbers drawn taken out',e,s,G-1);out[k]=(e,s)
    n={4:col(R,'n4'),3:col(R,'n3'),2:col(R,'n2')}
    print('  Chance number right or not. T times 10 stands in for all tickets, but favourite Chance numbers swing T')
    for k in(4,3,2):
        y=(b[k]+n[k])/10;e,s,G=way3(y,T_,k,P,D);show(f'{k} balls, draw by draw (fooled) ',e,s,G-1);r=y/T_/P[k]
        f=lambda m:share_lean(y[m].sum()/T_[m].sum()/P[k],k,P);g=np.arange(len(y))//10;G=g.max()+1;J=np.array([f(g!=i) for i in range(G)])
        show(f'{k} balls, totals                ',f(np.ones(len(y),bool)),((G-1)/G*((J-J.mean())**2).sum())**.5,G-1)
    ch=col(R,'bonus').astype(int);q=T_/(n[2]+b[2]);v=np.array([q[ch==c].mean() for c in range(1,11)]);v/=v.mean();print('   how popular each Chance number is, 1 to 10:',' '.join(f'{x:.2f}' for x in v),f' averaging one over it lifts every prize by {100*((1/v).mean()*v.mean()-1):.1f} %')
    h=len(R)//2
    for nm,m in(('first half ',slice(0,h)),('second half',slice(h,None))):
        e,s,G=way3(b[4][m],T_[m],4,P,D[m]);show(f'4 balls, {nm} by date    ',e,s,G-1)
    print('Was the machine fair? chi-square of the 49 balls:',end=' ')
    c=np.bincount(D.ravel(),minlength=50)[1:];x=((c-c.mean())**2/c.mean()).sum()*48/44;from scipy.stats import chi2;print(f'{x:.1f} on 48, p = {chi2.sf(x,48):.2f}')
    print('\nPowerball, the 39 draws that could be read')
    R=load(d+'powerball.tsv');P=odds(69);a,z=col(R,'b4'),col(R,'base')
    print(f'  {len(R)} draws, about {z.sum()/P[0]*26/1e6:,.0f} million tickets, {a.sum():,.0f} with 4 balls and the Powerball')
    e,s,m,v=way1(a,z,P[4]/P[0],4,(0,),P);show('Way 1, as written',e,s,m-1)
    e,s,m,J4=way2(a,z,P[4]/P[0],4,(0,),P,block=2);show('Way 2, totals    ',e,s,m-1)
    for k in(3,2,1): e,s,m,J=way2(col(R,f'b{k}'),z,P[k]/P[0],k,(0,),P,block=2);show(f'  {k} balls, way 2',e,s,m-1)
    p=d+'loto_france_2008_2017.tsv'
    print('\nFrance, October 2008 to March 2017 (six prizes, so 4 balls are set against 2, Chance or not)')
    R=load(p);P=odds(49);D=np.array([[int(x) for x in r['balls'].split('-')] for r in R]);a,c2,c3=col(R,'n4'),col(R,'n2'),col(R,'n3')
    g=np.arange(len(a))//10;G=g.max()+1
    for nm,x,k in(('4 against 2',a,4),('3 against 2',c3,3)):
        f=lambda m:(x[m].sum()/c2[m].sum()/(P[k]/P[2]))**(1/(k-2))-1
        full=f(np.ones(len(a),bool));J=np.array([f(g!=i) for i in range(G)]);s=((G-1)/G*((J-J.mean())**2).sum())**.5;show(f'{nm}, totals, {len(R)} draws',full,s,G-1)
def simulate(reps=60,draws=1537):
    from simulate import tiers
    rng=np.random.default_rng(11);n=49;P=odds(n);w=np.ones(n);w[:31]=1.6;w[:12]=2.0;w[6]=2.4
    for lean in(0,.005):
        o=[]
        for _ in range(reps):
            D=np.array([np.sort(rng.choice(n,5,replace=False))+1 for _ in range(draws)]);H=[];TT=[];H2=[];H3=[]
            for d in D:
                t=.5*tiers(w,d-1,n)+.5*P;t=t*(1+lean)**np.arange(6);t/=t.sum();N=4.2e5*np.exp(rng.normal(0,.4));H.append(rng.poisson(N*t[4]));TT.append(N);H2.append(rng.poisson(N*t[2]));H3.append(rng.poisson(N*t[3]))
            o.append([way3(np.array(h,float),np.array(TT),k,P,D,block=400)[0] for h,k in((H,4),(H3,3),(H2,2))])
        o=np.array(o)*100
        for j,k in enumerate((4,3,2)): print(f'  made-up draws, planted {100*lean:.1f} %, {k} balls: numbers-taken-out way gives {o[:,j].mean():+.3f}, spread of one run {o[:,j].std():.3f}, error of this mean {o[:,j].std()/reps**.5:.3f}')
if __name__=='__main__':
    if sys.argv[1]=='simulate': simulate()
    else: main(sys.argv[1])
