import numpy as np
from scipy.signal import butter,sosfiltfilt
STEP=0.025
def prep(x,fs,lo=0.5):
    """channels x samples -> lo-45 Hz, 128/s, bad channels and bad seconds out, average reference"""
    x=x-x.mean(1,keepdims=True)
    x=sosfiltfilt(butter(3,[lo,45],'band',fs=fs,output='sos'),x,axis=1)[:, ::int(fs//128)]
    s=np.log(x.std(1)+1e-12); m=np.median(s); x=x[np.abs(s-m)<3*1.4826*np.median(np.abs(s-m))+.5]
    x=x-x.mean(0); n=x.shape[1]//128; p=np.abs(x[:,:n*128].reshape(len(x),n,128)).max((0,2))
    return x[:,:n*128],np.repeat(p<4*np.median(p),128)
def settle(x,ok,k=16,fs=128,noise=True):
    """slowest mode of the one-step rule; with noise=True the step is taken from lag 1 to lag 2, which leaves recording noise out"""
    u,_,_=np.linalg.svd(x[:,ok]@x[:,ok].T); y=u[:,:k].T@x; y/=y[:,ok].std(1,keepdims=True); L=round(STEP*fs)
    def C(l):
        a=ok[:-l]&ok[l:]; return y[:,l:][:,a]@y[:,:-l][:,a].T/a.sum()
    E=C(2*L)@np.linalg.pinv(C(L),rcond=.02) if noise else C(L)@np.linalg.inv(y[:,ok]@y[:,ok].T/ok.sum())
    mu=np.abs(np.linalg.eigvals(E)); return -(L/fs)/np.log(min(mu.max(),.9999))
def slow_ac(x,ok,k=16,fs=128):
    """longest memory of any one component, from its own lag 25 to 100 ms"""
    u,_,_=np.linalg.svd(x[:,ok]@x[:,ok].T); y=u[:,:k].T@x; out=[]
    for v in y:
        c=[(v[:-l][o]*v[l:][o]).mean() for l in(3,6,9,13) for o in[ok[:-l]&ok[l:]]]
        out.append(abs(c[-1]/c[0]))
    return -(10/fs)/np.log(min(max(out),.9999))
