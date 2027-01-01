"""Does the 1/e time measure relaxation, or the period of whatever rhythm dominates?
usage: estimator.py CODE DIR MEAS.tsv"""
import sys,csv
sys.path.insert(0,sys.argv[1]); import meas, numpy as np
from multiprocessing import Pool
CODE,D,MEAS=sys.argv[1:4]
base={int(r['caseid']):r for r in csv.DictReader(open(MEAS),delimiter='\t')}
want=[c for c,r in base.items() if r['tau_awake'] not in ('','nan')][:250]
def one(cid):
    z=np.load(f'{D}/{cid:04d}.npz'); r=base[cid]; t_loc=float(r['t_loc'])
    out=[]
    for nm,(o,a) in meas.load_eeg(z).items():
        i0=max(0,int((t_loc-360-o)*meas.FS)); i1=min(len(a),int((t_loc+360-o)*meas.FS))
        if i1-i0<20*meas.FS: continue
        for tc,d in meas.windows(nm,o+i0/meas.FS,a[i0:i1]):
            if d['var']<1.0: continue
            P=np.array([d['p_delta'],d['p_theta'],d['p_alpha'],d['p_beta'],d['p_gamma']])
            sh=P/P.sum()
            # centre frequency of the 1-45 Hz power
            f=np.array([2.5,6,11,22,37.5]); fc=float((f*sh).sum())
            out.append((d['tau'],fc,sh[2],sh[0],tc-t_loc))
    return out
if __name__=='__main__':
    with Pool(4) as P: rows=[x for l in P.map(one,want,chunksize=6) for x in l]
    a=np.array(rows); ok=np.isfinite(a[:,0])&(a[:,0]>0)
    a=a[ok]
    tau,fc,al,de=a[:,0]*1000,a[:,1],a[:,2],a[:,3]
    def rho(x,y):
        rx=np.argsort(np.argsort(x)).astype(float); ry=np.argsort(np.argsort(y)).astype(float)
        return float(np.corrcoef(rx,ry)[0,1])
    print(f"{len(a)} windows from {len(want)} patients around the crossing")
    print(f"  tau against the centre frequency of the 1-45 Hz power: Spearman {rho(tau,fc):+.3f}")
    print(f"  tau against the share of power in 8-14 Hz:             Spearman {rho(tau,al):+.3f}")
    print(f"  tau against the share of power in 1-4 Hz:              Spearman {rho(tau,de):+.3f}")
    q=np.quantile(fc,[0,.2,.4,.6,.8,1.0])
    print("  median tau by centre frequency, and a quarter of that frequency's period:")
    for i in range(5):
        m=(fc>=q[i])&(fc<=q[i+1]); f0=np.median(fc[m])
        print(f"    {q[i]:4.1f} to {q[i+1]:4.1f} Hz (median {f0:4.1f}): tau {np.median(tau[m]):6.1f} ms, quarter period {250/f0:6.1f} ms, half period {500/f0:6.1f} ms")
