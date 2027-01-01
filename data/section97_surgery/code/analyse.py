"""Per-case measures under FIXED-RULES.md. usage: analyse.py CODE_DIR DIR clinical.csv OUT.tsv"""
import sys,glob,os,csv
sys.path.insert(0,sys.argv[1]); import meas, numpy as np
from multiprocessing import Pool
CODE,D,CLIN,OUT=sys.argv[1:5]
clin={int(r['caseid']):r for r in csv.DictReader(open(CLIN,encoding='utf-8-sig'))}
def S(z,k):
    if k not in z or np.ndim(z[k])<2 or z[k].shape[1]<5: return None
    t,v=z[k]; m=np.isfinite(v)
    return (t[m],v[m]) if m.sum()>4 else None
def at(s,t,default=np.nan): return float(np.interp(t,s[0],s[1])) if s else default
def one(f):
    cid=int(os.path.basename(f)[:4])
    try: z=np.load(f)
    except Exception: return None
    r={'caseid':cid,'volatile':0,'n_supp':0,'n_amp':0,'n_sqi':0,'n_flat':0}
    b=S(z,'BIS.BIS'); q=S(z,'BIS.SQI'); sr=S(z,'BIS.SR'); emg=S(z,'BIS.EMG')
    if b is None: return r
    t,v=b
    if q: v=np.where(np.interp(t,q[0],q[1])>=50,v,np.nan)
    m=np.isfinite(v)&(v>0); t,v=t[m],v[m]
    if len(t)<60: return r
    aw=np.where(v>80)[0]
    t_awake=t_loc=t_roc=np.nan
    if len(aw):
        i=aw[0]; lo=np.where((t>t[i])&(v<60))[0]
        if len(lo): t_awake,t_loc=float(t[i]),float(t[lo[0]])
    lo=np.where(v<60)[0]
    t_roc60=np.nan
    if len(lo):
        j=lo[-1]; hi=np.where((t>t[j])&(v>70))[0]
        if len(hi): t_roc=float(t[hi[0]])
        hi60=np.where((t>t[j])&(v>60))[0]
        if len(hi60): t_roc60=float(t[hi60[0]])
    r['t_roc60']=t_roc60
    r.update(t_awake=t_awake,t_loc=t_loc,t_roc=t_roc,desc_s=t_loc-t_awake)
    for nm,k in (('ppf_ce','Orchestra.PPF20_CE'),('ppf_cp','Orchestra.PPF20_CP'),('sevo','Primus.EXP_SEVO'),('des','Primus.EXP_DES')):
        s=S(z,k)
        if s is None: continue
        if nm in ('sevo','des') and s[1].max()>0.1: r['volatile']=1
        if np.isfinite(t_loc): r[nm+'_loc']=at(s,t_loc)
        if np.isfinite(t_roc): r[nm+'_roc']=at(s,t_roc)
        if np.isfinite(t_roc60): r[nm+'_roc60']=at(s,t_roc60)
        if nm=='ppf_ce':
            for sh in (30,60):
                if np.isfinite(t_loc): r[f'ppf_ce_loc_m{sh}']=at(s,t_loc-sh)
                if np.isfinite(t_roc): r[f'ppf_ce_roc_p{sh}']=at(s,t_roc+sh)
        if nm=='ppf_ce' and np.isfinite(t_loc):
            w=(s[0]>=t_awake-60)&(s[0]<=t_loc+600)
            if w.sum()>3: r['t_ce_peak']=float(s[0][w][int(np.argmax(s[1][w]))])
    if not np.isfinite(t_loc): return r
    parts=meas.load_eeg(z)
    lo_t,hi_t=t_awake-60,t_loc+600
    rows=[]
    seen=set()
    for nm,(o,a) in parts.items():
        i0=max(0,int((lo_t-o)*meas.FS)); i1=min(len(a),int((hi_t-o)*meas.FS)+1)
        if i1-i0<20*meas.FS: continue
        for tc,d in meas.windows(nm,o+i0/meas.FS,a[i0:i1]):
            k=round(tc,1)
            if k in seen: continue
            seen.add(k)
            if q and np.interp(tc,q[0],q[1])<50: r['n_sqi']+=1; continue
            if sr and np.interp(tc,sr[0],sr[1])>0: r['n_supp']+=1; continue
            if d['var']<1.0: r['n_flat']+=1; continue
            d['t']=tc; d['bis']=float(np.interp(tc,t,v)); d['emg']=at(emg,tc)
            rows.append(d)
    r['n_win']=len(rows)
    if not rows: return r
    rows.sort(key=lambda d:d['t'])
    T=np.array([d['t'] for d in rows]); BIS=np.array([d['bis'] for d in rows])
    awake=[d for d in rows if d['bis']>80 and d['t']<t_loc]
    pre=[d for d in rows if t_loc-60<=d['t']<=t_loc]
    r['n_awake']=len(awake); r['n_pre']=len(pre)
    if len(awake)>=6 and len(pre)>=3:
        for key,short in (('tau','tau'),('tau_no_delta','tnd'),('ar1_resid','res'),('var','var'),('p_delta','del'),('emg','emg')):
            a0=float(np.median([d[key] for d in awake])); a1=float(np.median([d[key] for d in pre]))
            r[short+'_awake']=a0; r[short+'_pre']=a1
    # test 2: where is the largest tau between waking and 600 s past the crossing
    tau=np.array([d['tau'] for d in rows]); ok=np.isfinite(tau)&(T>=t_awake)
    if ok.sum()>=9:
        k=int(np.argmax(np.where(ok,tau,-np.inf)))
        r['t_peak']=float(T[k]); r['peak_near']=int(abs(T[k]-t_loc)<=120)
        dl=np.array([d['p_delta'] for d in rows]); r['t_delta_peak']=float(T[ok][int(np.argmax(dl[ok]))])
        tnd=np.array([d['tau_no_delta'] for d in rows]); ok2=ok&np.isfinite(tnd)
        if ok2.sum()>=9: r['t_peak_nd']=float(T[ok2][int(np.argmax(tnd[ok2]))]); r['peak_near_nd']=int(abs(r['t_peak_nd']-t_loc)<=120)
        r['frac_near']=float((np.abs(T[ok]-t_loc)<=120).mean()); r['n_range']=int(ok.sum())
    return r
if __name__=='__main__':
    fs=sorted(glob.glob(D+'/*.npz'))
    with Pool(4) as P: out=[x for x in P.map(one,fs,chunksize=4) if x]
    ks=['caseid','t_awake','t_loc','t_roc','desc_s','volatile','ppf_ce_loc','ppf_ce_roc','ppf_cp_loc','ppf_cp_roc','sevo_loc','sevo_roc','des_loc','des_roc',
        'n_win','n_awake','n_pre','n_supp','n_sqi','n_flat','tau_awake','tau_pre','tnd_awake','tnd_pre','res_awake','res_pre','var_awake','var_pre','del_awake','del_pre','emg_awake','emg_pre','t_peak','peak_near','frac_near','n_range','t_roc60','ppf_ce_roc60','ppf_cp_roc60','sevo_roc60','des_roc60','t_ce_peak','t_delta_peak','t_peak_nd','peak_near_nd','ppf_ce_loc_m30','ppf_ce_loc_m60','ppf_ce_roc_p30','ppf_ce_roc_p60']
    w=csv.DictWriter(open(OUT,'w',newline=''),ks,delimiter='\t',restval='',extrasaction='ignore')
    w.writeheader()
    for r in out: w.writerow({k:(round(v,4) if isinstance(v,float) else v) for k,v in r.items()})
    print('cases',len(out),'with tau pair',sum(1 for r in out if 'tau_awake' in r))
