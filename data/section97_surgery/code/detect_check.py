"""Rival 6: can the estimator see a real slowing in series the same shape as the recordings?
Run before the sealed set. usage: detect_check.py CODE_DIR"""
import sys; sys.path.insert(0,sys.argv[1]); import meas, numpy as np
FS=128
def ar1_tau(n,tau_s,rng):
    phi=np.exp(-1.0/(tau_s*FS)) if np.ndim(tau_s)==0 else np.exp(-1.0/(np.asarray(tau_s)*FS))
    phi=np.broadcast_to(phi,(n,)).copy()
    x=np.zeros(n); e=rng.normal(size=n)
    for t in range(1,n): x[t]=phi[t]*x[t-1]+e[t]*np.sqrt(1-phi[t]**2)
    return x*20.0
def run(label,tau_start,tau_end,seed,dur=180.0):
    rng=np.random.default_rng(seed); n=int(dur*FS)
    taus=np.linspace(tau_start,tau_end,n)
    x=ar1_tau(n,taus,rng).astype(np.float32)
    got=[d['tau']*1000 for _,d in meas.windows('x',0.0,x,amp_max=1e9)]
    first=np.median(got[:3]); last=np.median(got[-3:])
    print(f"  {label:26s} windows {len(got):3d}  tau first {first:6.1f} ms  last {last:6.1f} ms  change {100*(last-first)/first:+6.1f} %")
    return first,last
print("Detectability check, 180 s of series, 20 s windows stepped 10 s, same estimator")
ups=[run(f"rising 20->60 ms (seed {s})",0.020,0.060,s) for s in (1,2,3)]
flats=[run(f"flat 20 ms (seed {s})",0.020,0.020,s) for s in (11,12,13)]
rise=[100*(b-a)/a for a,b in ups]; flat=[100*(b-a)/a for a,b in flats]
print(f"  median change: rising {np.median(rise):+.1f} %, flat {np.median(flat):+.1f} %")
print(f"  VERDICT: {'estimator sees a real threefold slowing' if np.median(rise)>20 and abs(np.median(flat))<10 else 'ESTIMATOR NOT FIT, stop here'}")
