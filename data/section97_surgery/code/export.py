"""Derived tables for the repository. usage: export.py CODE DIR MEAS.tsv OUTDIR"""
import sys,csv
sys.path.insert(0,sys.argv[1]); import meas, numpy as np
from multiprocessing import Pool
CODE,D,MEAS,OUT=sys.argv[1:5]
base={int(r['caseid']):r for r in csv.DictReader(open(MEAS),delimiter='\t')}
want=[c for c,r in base.items() if r['tau_awake'] not in ('','nan')]
def one(cid):
    z=np.load(f'{D}/{cid:04d}.npz'); r=base[cid]; t_loc=float(r['t_loc'])
    g=np.random.default_rng(cid); out=[]
    for nm,(o,a) in meas.load_eeg(z).items():
        i0=max(0,int((t_loc-360-o)*meas.FS)); i1=min(len(a),int((t_loc+360-o)*meas.FS))
        if i1-i0<20*meas.FS: continue
        for tc,d in meas.windows(nm,o+i0/meas.FS,a[i0:i1]):
            if d['var']<1.0 or not np.isfinite(d['tau']): continue
            if g.random()>0.12: continue
            P=np.array([d['p_delta'],d['p_theta'],d['p_alpha'],d['p_beta'],d['p_gamma']]); sh=P/P.sum()
            out.append({'caseid':cid,'t_rel':round(tc-t_loc,1),'tau_ms':round(d['tau']*1000,2),
                        'centre_hz':round(float((np.array([2.5,6,11,22,37.5])*sh).sum()),3),
                        'share_1_4':round(float(sh[0]),4),'share_8_14':round(float(sh[2]),4)})
    return out
if __name__=='__main__':
    with Pool(4) as P: rows=[x for l in P.map(one,want,chunksize=8) for x in l]
    w=csv.DictWriter(open(OUT+'/surgery_windows.tsv','w',newline=''),['caseid','t_rel','tau_ms','centre_hz','share_1_4','share_8_14'],delimiter='\t')
    w.writeheader(); [w.writerow(r) for r in rows]
    print('windows',len(rows))
