import numpy as np,importlib.util,os
from ring2 import *
sp=importlib.util.spec_from_file_location('w',os.path.expanduser('~/study/v11/toys/58_wilder_theories/01_walk_round_colour.py')); w=importlib.util.module_from_spec(sp); sp.loader.exec_module(w)
def smooth(Q,L=68):
    Y=colour.Lab_to_XYZ(np.array([L,0,0]),WP)[1]; f=lambda q:colour.XYZ_to_Lab(colour.xyY_to_XYZ(np.c_[q,np.full(len(q),Y)]),WP); h=1e-5
    lab=f(Q); J=np.stack([(f(Q+h*u)-f(Q-h*u))/(2*h) for u in np.eye(2)],-1)[:,1:]; out=[]
    for l,j in zip(lab,J):
        c=np.hypot(l[1],l[2]); t=np.arctan2(l[2],l[1]); T=np.array([[np.cos(t),np.sin(t)],[-np.sin(t)/c,np.cos(t)/c]]); g=w.metric(c,np.degrees(t)); out.append(j.T@T.T@g@T@j)
    return np.array(out)
for C in(10,20,30,40):
    mid,dq,e,pts=mk(C,360); print(C,'formula itself',round(carry(smooth(pts),dq,e)),'| seen through 25 places',np.round([carry(unpack(weights(pts,k)@pack(smooth(P))),dq,e) for k in KIND]))
