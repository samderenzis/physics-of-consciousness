"""Windowed measures on one BIS forehead EEG channel. No verdicts here."""
import numpy as np
FS=128
def load_eeg(z,which='eeg1'):
    out={}
    for part,t0 in (('head',0.0),('tail',float(z['tail0']))):
        k=which+'_'+part
        if k not in z: continue
        a=z[k].astype(np.float32); a[a==-32768]=np.nan; a/=10.0
        out[part]=(t0,a)
    return out
def bandpass(x,lo,hi):
    n=len(x); f=np.fft.rfftfreq(n,1/FS); X=np.fft.rfft(x)
    X[(f<lo)|(f>hi)]=0
    return np.fft.irfft(X,n)
def acf_tau(x,maxlag=128):
    x=x-x.mean(); d=(x*x).sum()
    if d<=0: return np.nan
    n=len(x)
    fn=1<<int(np.ceil(np.log2(2*n)))
    F=np.fft.rfft(x,fn); ac=np.fft.irfft(F*np.conj(F),fn)[:maxlag+1]/d
    below=np.where(ac<np.exp(-1.0))[0]
    if not len(below): return np.nan
    i=below[0]
    if i==0: return 0.0
    a,b=ac[i-1],ac[i]
    return (i-1+(a-np.exp(-1.0))/max(a-b,1e-12))/FS
def ar1(x):
    x=x-x.mean(); d=(x*x).sum()
    return float((x[1:]*x[:-1]).sum()/d) if d>0 else np.nan
def decimate(x,q):
    k=(len(x)//q)*q
    return x[:k].reshape(-1,q).mean(1)
def bandpower(x,lo,hi):
    f=np.fft.rfftfreq(len(x),1/FS); P=np.abs(np.fft.rfft(x))**2
    m=(f>=lo)&(f<=hi)
    return float(P[m].sum()/len(x))
def windows(part,t0,a,win=20.0,step=10.0,amp_max=200.0):
    """Yield (t_centre, dict) for clean windows."""
    w=int(win*FS); s=int(step*FS)
    for i in range(0,len(a)-w+1,s):
        seg=a[i:i+w]
        if not np.isfinite(seg).all(): continue
        if np.max(np.abs(seg))>amp_max: continue        # electrocautery / movement
        if np.all(seg==seg[0]): continue
        x=bandpass(seg.astype(np.float64),1.0,45.0)
        d={'tau':acf_tau(x),'ar1_4hz':ar1(decimate(x,32)),'var':float(np.var(x)),
           'p_delta':bandpower(x,1,4),'p_theta':bandpower(x,4,8),'p_alpha':bandpower(x,8,14),
           'p_beta':bandpower(x,14,30),'p_gamma':bandpower(x,30,45)}
        y=bandpass(seg.astype(np.float64),4.0,45.0)
        d['tau_no_delta']=acf_tau(y)
        # AR(2) residual autocorrelation: what is left after the rhythm is fitted out
        X=np.column_stack([x[1:-1],x[:-2]]); yy=x[2:]
        try:
            c,_,_,_=np.linalg.lstsq(X,yy,rcond=None); r=yy-X@c
            d['ar1_resid']=ar1(r)
        except np.linalg.LinAlgError: d['ar1_resid']=np.nan
        yield t0+(i+w/2)/FS,d
