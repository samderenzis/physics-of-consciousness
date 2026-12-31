import numpy as np,sys,os,importlib.util
import colour
from colour.models.datasets.macadam_ellipses import DATA_MACADAM_1942_ELLIPSES as M
WP=np.array([.3101,.3162]) # Illuminant C, near MacAdam's surround
P=M[:,:2]
def sfun(G,f):
    w,U=np.linalg.eigh(G); return np.einsum('...ij,...j,...kj->...ik',U,f(w),U)
pack=lambda G:(lambda L:np.stack([L[...,0,0],L[...,0,1],L[...,1,1]],-1))(sfun(G,np.log))
unpack=lambda l:sfun(np.stack([np.stack([l[...,0],l[...,1]],-1),np.stack([l[...,1],l[...,2]],-1)],-2),np.exp)
def ruler(a,b,t):
    c,s=np.cos(t),np.sin(t); R=np.stack([np.stack([c,-s],-1),np.stack([s,c],-1)],-2); return np.einsum('...ij,...j,...kj->...ik',R,np.stack([1/a**2,1/b**2],-1),R)
def weights(Q,kind):
    """linear map from 25 values to values at Q"""
    if isinstance(kind,int):
        def B(q):
            x,y=((q-WP)/.1).T; c=[np.ones_like(x),x,y]
            if kind>1:c+=[x*x,x*y,y*y]
            if kind>2:c+=[x**3,x*x*y,x*y*y,y**3]
            return np.stack(c,1)
        return B(Q)@np.linalg.pinv(B(P))
    out=[]
    for q in Q:
        w=np.exp(-((P-q)**2).sum(1)/2/kind**2); X=np.c_[np.ones(25),P-q]; out.append(np.linalg.solve((X.T*w)@X+1e-9*np.eye(3),X.T*w)[0])
    return np.array(out)
def lab_ring(C,n,L=68):
    h=np.linspace(0,2*np.pi,2*n+1); lab=np.stack([np.full_like(h,L),C*np.cos(h),C*np.sin(h)],1)
    return colour.XYZ_to_xy(colour.Lab_to_XYZ(lab,WP))
def mk(C,n=180):
    Q=lab_ring(C,n); mid=Q[1::2]; dq=Q[2::2]-Q[:-2:2]; e=2e-4
    pts=np.concatenate([mid]+[mid+s*e*u for u in np.eye(2) for s in(1,-1)]+[Q[:1]]); return mid,dq,e,pts
def carry(Gs,dq,e):
    n=len(dq); g=Gs[:n]; d=np.stack([(Gs[(1+2*k)*n:(2+2*k)*n]-Gs[(2+2*k)*n:(3+2*k)*n])/(2*e) for k in(0,1)],1)
    low=.5*(np.einsum('njil->nijl',d)+np.einsum('nijl->nijl',d)-np.einsum('nlij->nijl',d)); G=np.einsum('nkl,nijl->nkij',np.linalg.inv(g),low); A=-np.einsum('nkij,ni->nkj',G,dq)
    g0=Gs[-1]; T=np.eye(2)
    for a in A: T=(np.eye(2)+a+a@a/2)@T
    v0=np.array([1,0])/np.sqrt(g0[0,0]); v=T@v0; return np.degrees(np.arctan2(np.sqrt(np.linalg.det(g0))*(v0[0]*v[1]-v0[1]*v[0]),v0@g0@v))
def de2000(Q,L=68):
    """ruler of CIEDE2000 in x,y at fixed lightness, by small steps"""
    Y=colour.Lab_to_XYZ(np.array([L,0,0]),WP)[1]; f=lambda q:colour.XYZ_to_Lab(colour.xyY_to_XYZ(np.c_[q,np.full(len(q),Y)]),WP); h=1e-4; b=f(Q)
    m=lambda u:(colour.delta_E(b,f(Q+h*u),method='CIE 2000')/h)**2
    x,y,s=m(np.array([1.,0])),m(np.array([0,1.])),m(np.array([1.,1])); o=(s-x-y)/2; return np.stack([np.stack([x,o],-1),np.stack([o,y],-1)],-2)
KIND=[1,2,3,.05,.08,.12]
a,b,t=M[:,2]*1e-3,M[:,3]*1e-3,np.radians(M[:,4])
if __name__=='__main__':
    for C in(10,20,30,40):
        mid,dq,e,pts=mk(C); Wk={k:weights(pts,k) for k in KIND}
        real=[carry(unpack(Wk[k]@pack(ruler(a,b,t))),dq,e) for k in KIND]
        ctl=[carry(unpack(Wk[k]@pack(de2000(P))),dq,e) for k in KIND]; direct=carry(de2000(pts),dq,e)
        r=np.random.default_rng(0); flat=np.repeat(pack(ruler(a,b,t)).mean(0)[None],25,0); w,U=np.linalg.eigh(unpack(flat[0])); fa,fb=1/np.sqrt(w[0]),1/np.sqrt(w[1]); ft=np.arctan2(U[1,0],U[0,0])
        def noisy(a,b,t): return pack(ruler(a*np.exp(.1*r.normal(size=25)),b*np.exp(.1*r.normal(size=25)),t+np.radians(5)*r.normal(size=25)))
        N=np.array([[carry(unpack(Wk[k]@x),dq,e) for k in KIND] for x in(noisy(fa,fb,ft) for _ in range(150))])
        print(f'chroma {C} ring half-width {np.ptp(mid,0)/2}'); print('  MacAdam    ',np.round(real)); print('  flat 95%   ',np.round(np.percentile(np.abs(N),95,0))); print(f'  CIEDE2000 direct {direct:.0f}; through 25 ellipses',np.round(ctl))
