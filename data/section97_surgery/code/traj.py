"""Per-case transition geometry on the cached cases. Descriptive only, on the building set."""
import sys,glob,os,csv
sys.path.insert(0,sys.argv[1]); import numpy as np
D=sys.argv[2]
def S(z,k):
    if k not in z or z[k].shape[1]<5: return None
    t,v=z[k]; m=np.isfinite(v); return t[m],v[m]
rows=[]
for f in sorted(glob.glob(D+'/*.npz')):
    cid=int(os.path.basename(f)[:4]); z=np.load(f)
    b=S(z,'BIS.BIS'); q=S(z,'BIS.SQI')
    if b is None: continue
    t,v=b
    if q is not None: v=np.where(np.interp(t,q[0],q[1])>=50,v,np.nan)
    m=np.isfinite(v)&(v>0); t,v=t[m],v[m]
    if len(t)<100: continue
    r={'caseid':cid}
    aw=np.where(v>80)[0]
    if len(aw):
        i=aw[0]; lo=np.where((t>t[i])&(v<60))[0]
        if len(lo): r['desc_s']=round(float(t[lo[0]]-t[i]),1); r['t_loc']=round(float(t[lo[0]]),1); r['t_awake']=round(float(t[i]),1)
    lo=np.where(v<60)[0]
    if len(lo):
        j=lo[-1]; hi=np.where((t>t[j])&(v>70))[0]
        if len(hi): r['asc_s']=round(float(t[hi[0]]-t[j]),1); r['t_roc']=round(float(t[hi[0]]),1)
    for nm,k in (('ppf','Orchestra.PPF20_CE'),('sevo','Primus.EXP_SEVO'),('des','Primus.EXP_DES')):
        s=S(z,k)
        if s is None or len(s[0])<50: continue
        for lbl,key in (('loc','t_loc'),('roc','t_roc')):
            if key in r: r[nm+'_'+lbl]=round(float(np.interp(r[key],s[0],s[1])),3)
        r[nm+'_max']=round(float(s[1].max()),3)
    rows.append(r)
ks=['caseid','t_awake','t_loc','desc_s','t_roc','asc_s','ppf_loc','ppf_roc','ppf_max','sevo_loc','sevo_roc','sevo_max','des_loc','des_roc','des_max']
w=csv.DictWriter(open(sys.argv[3],'w',newline=''),ks,delimiter='\t',restval=''); w.writeheader(); [w.writerow(r) for r in rows]
def med(k,f=lambda r:True):
    x=[r[k] for r in rows if k in r and f(r)]
    return (len(x),round(float(np.median(x)),2),round(float(np.percentile(x,10)),2),round(float(np.percentile(x,90)),2)) if x else (0,)
print('cases',len(rows))
for k in ks[1:]: print(f'{k:10s} n,median,p10,p90 =',med(k))
both=[r for r in rows if 'desc_s' in r and 'asc_s' in r]; print('both limbs:',len(both))
print('hysteresis in sevo (loc-roc), n and median:',)
for nm in ('ppf','sevo','des'):
    h=[r[nm+'_loc']-r[nm+'_roc'] for r in rows if nm+'_loc' in r and nm+'_roc' in r]
    if h: print(' ',nm,len(h),round(float(np.median(h)),3),'positive:',sum(1 for x in h if x>0))
