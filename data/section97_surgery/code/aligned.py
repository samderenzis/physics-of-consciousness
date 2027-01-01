"""Per-patient tau and slow-wave power in bins around the BIS crossing. usage: aligned.py CODE DIR MEAS.tsv OUT.tsv"""
import sys,csv
sys.path.insert(0,sys.argv[1]); import meas, numpy as np
from multiprocessing import Pool
CODE,D,MEAS,OUT=sys.argv[1:5]
base={int(r['caseid']):r for r in csv.DictReader(open(MEAS),delimiter='\t')}
want=[c for c,r in base.items() if r['tau_awake'] not in ('','nan')]
EDGES=np.arange(-360,361,60.0)
def S(z,k):
    if k not in z or np.ndim(z[k])<2 or z[k].shape[1]<5: return None
    t,v=z[k]; m=np.isfinite(v); return (t[m],v[m]) if m.sum()>4 else None
def one(cid):
    z=np.load(f'{D}/{cid:04d}.npz'); r=base[cid]
    t_awake,t_loc=float(r['t_awake']),float(r['t_loc'])
    q=S(z,'BIS.SQI'); sr=S(z,'BIS.SR')
    got={}
    for nm,(o,a) in meas.load_eeg(z).items():
        i0=max(0,int((t_loc-400-o)*meas.FS)); i1=min(len(a),int((t_loc+400-o)*meas.FS))
        if i1-i0<20*meas.FS: continue
        for tc,d in meas.windows(nm,o+i0/meas.FS,a[i0:i1]):
            if q and np.interp(tc,q[0],q[1])<50: continue
            if sr and np.interp(tc,sr[0],sr[1])>0: continue
            if d['var']<1.0: continue
            k=round(tc,1)
            if k not in got: got[k]=(tc-t_loc,d)
    out={'caseid':cid}
    aw=float(r['tau_awake']); awnd=float(r['tnd_awake']); awd=float(r['del_awake'])
    for i in range(len(EDGES)-1):
        sel=[d for dt,d in got.values() if EDGES[i]<=dt<EDGES[i+1]]
        if not sel: continue
        out[f'tau_{i}']=float(np.median([d['tau'] for d in sel]))/aw
        out[f'tnd_{i}']=float(np.median([d['tau_no_delta'] for d in sel]))/awnd
        out[f'del_{i}']=float(np.median([d['p_delta'] for d in sel]))/max(awd,1e-9)
    return out
if __name__=='__main__':
    with Pool(4) as P: rows=P.map(one,want,chunksize=8)
    ks=['caseid']+[f'{p}_{i}' for p in ('tau','tnd','del') for i in range(len(EDGES)-1)]
    w=csv.DictWriter(open(OUT,'w',newline=''),ks,delimiter='\t',restval='',extrasaction='ignore')
    w.writeheader()
    for r in rows: w.writerow({k:(round(v,4) if isinstance(v,float) else v) for k,v in r.items()})
    print('patients',len(rows))
    for p,nm in (('tau','tau 1-45'),('tnd','tau 4-45'),('del','1-4 Hz power')):
        line=[]
        for i in range(len(EDGES)-1):
            x=np.array([r[f'{p}_{i}'] for r in rows if f'{p}_{i}' in r])
            line.append(f'{EDGES[i]:+.0f}s n{len(x)}:{np.median(x):.2f}' if len(x)>20 else '-')
        print(f'  {nm:14s}',' '.join(line))
