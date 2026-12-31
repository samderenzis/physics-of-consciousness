import numpy as np
from scipy.linalg import logm,expm
from colour.models.datasets.macadam_ellipses import DATA_MACADAM_1942_ELLIPSES as M
P=M[:,:2]; W=np.array([.3127,.3290]); C=np.array([(0,0),(0,1),(1,1)])
def ruler(a,b,t):
    c,s=np.cos(t),np.sin(t); R=np.array([[c,-s],[s,c]]); return R@np.diag([1/a**2,1/b**2])@R.T
def pack(G): L=logm(G).real; return np.array([L[0,0],L[0,1],L[1,1]])
def unpack(l): return expm(np.array([[l[0],l[1]],[l[1],l[2]]]))
D=np.array([pack(ruler(a*1e-3,b*1e-3,np.radians(t))) for a,b,t in M[:,2:5]])
def basis(Q,kind):
    x,y=((Q-W)/.1).T
    return np.stack([np.ones_like(x),x,y]+([x*x,x*y,y*y] if kind>=2 else [])+([x**3,x*x*y,x*y*y,y**3] if kind>=3 else []),1)
def field(D,kind):
    if isinstance(kind,int): B=np.linalg.lstsq(basis(P,kind),D,rcond=None)[0]; return lambda q:unpack(basis(q[None],kind)[0]@B)
    def f(q):
        w=np.exp(-((P-q)**2).sum(1)/2/kind**2); X=np.c_[np.ones(25),P-q]; A=X.T*w; return unpack(np.linalg.solve(A@X+1e-9*np.eye(3),A@D)[0])
    return f
def turn(f,r,n=180):
    e=1e-4; v=None; ph=np.linspace(0,2*np.pi,n+1); v=np.array([1.,0.])/np.sqrt(f(W+r*np.array([1,0]))[0,0]); 
    v0=v.copy()
    for i in range(n):
        m=(ph[i]+ph[i+1])/2; q=W+r*np.array([np.cos(m),np.sin(m)]); dq=r*np.array([-np.sin(m),np.cos(m)])*(ph[1])
        d=np.array([(f(q+e*u)-f(q-e*u))/(2*e) for u in np.eye(2)])
        low=.5*(np.einsum('jil->ijl',d)+np.einsum('ijl->ijl',d)-np.einsum('lij->ijl',d)); G=np.einsum('kl,ijl->kij',np.linalg.inv(f(q)),low)
        A=-np.einsum('kij,i->kj',G,dq); v=v+A@(v+.5*A@v)
    g=f(W+r*np.array([1.,0])); J=np.sqrt(np.linalg.det(g)); return np.degrees(np.arctan2(J*(v0[0]*v[1]-v0[1]*v[0]),v0@g@v))
if __name__=='__main__':
    from multiprocessing import Pool
    K=[1,2,3,.08,.12]
    print('radius',[.02,.04,.06])
    for k in K: print(k,[round(turn(field(D,k),r)) for r in(.02,.04,.06)])
    rng=np.random.default_rng(3); flat=pack(expm(sum(logm(unpack(d)).real for d in D)/25))
    def null(s):
        r=np.random.default_rng(s); 
        ev,U=np.linalg.eigh(unpack(flat)); a,b=1/np.sqrt(ev[0]),1/np.sqrt(ev[1]); t=np.arctan2(U[1,0],U[0,0])
        X=np.array([pack(ruler(a*np.exp(.1*r.normal()),b*np.exp(.1*r.normal()),t+np.radians(5)*r.normal())) for _ in range(25)])
        return [turn(field(X,k),.04,60) for k in K]
    globals()['null']=null
    N=np.array([null(s) for s in range(30)])
    print('flat ground, 2.5 to 97.5 %',[(K[i],np.round(np.percentile(N[:,i],[2.5,97.5]))) for i in range(5)])
    g=D.copy(); 
    def boot(s):
        r=np.random.default_rng(1000+s); X=[]
        for a,b,t in M[:,2:5]: X.append(pack(ruler(a*1e-3*np.exp(.1*r.normal()),b*1e-3*np.exp(.1*r.normal()),np.radians(t+5*r.normal()))))
        return [turn(field(np.array(X),k),.04,60) for k in K]
    B=np.array([boot(s) for s in range(30)]); print('measured, with 10% errors',np.round(B.mean(0)),np.round(B.std(0)))
