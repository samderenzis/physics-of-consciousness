"""Before the data: what 6,000 trials a person can show, for made-up people who see by a known formula."""
from people import *; from walk import *; from formula import ruler
print('d67',D67)
from multiprocessing import get_context
RS=[.2,.4,.6]
def scaled(m):
    f=ruler(m); s=np.sqrt(np.linalg.det(f(np.array([[.02,.01]])))[0]) # noise about 0.03 at grey
    return lambda q: f(q)/s/.03**2
def job(a):
    m,s=a; R=Ruler.of(scaled(m)); T=trials(R.g,6000,np.random.default_rng(s)); w=fit(*T); F=as_ruler(w); return m,[turn(F,circle(r)) for r in RS]
if __name__=='__main__':
    t=time.time(); 
    with get_context('spawn').Pool(4) as p: o=p.map(job,[(m,s) for m in('CIE 1976','CIE 1994','CIE 2000') for s in range(8)])
    print(time.time()-t)
    for m in('CIE 1976','CIE 1994','CIE 2000'):
        x=np.array([v for k,v in o if k==m]); print(m,'true',[round(turn(Ruler.of(scaled(m)),circle(r))) for r in RS],'mean',x.mean(0).round(),'sd',x.std(0).round(1))
