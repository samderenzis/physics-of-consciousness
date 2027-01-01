"""How much of the apparent hysteresis is just when the clock is read? usage: lag.py CODE DIR OUT.tsv"""
import sys,glob,os,csv
sys.path.insert(0,sys.argv[1]); import numpy as np
D,OUT=sys.argv[2],sys.argv[3]
SH=[0,15,30,45,60,75,90,120,150,180]
def S(z,k):
    if k not in z or np.ndim(z[k])<2 or z[k].shape[1]<5: return None
    t,v=z[k]; m=np.isfinite(v); return (t[m],v[m]) if m.sum()>4 else None
rows=[]
for f in sorted(glob.glob(D+'/*.npz')):
    z=np.load(f); cid=int(os.path.basename(f)[:4])
    b=S(z,'BIS.BIS'); ce=S(z,'Orchestra.PPF20_CE'); q=S(z,'BIS.SQI')
    if b is None or ce is None: continue
    t,v=b
    if q: v=np.where(np.interp(t,q[0],q[1])>=50,v,np.nan)
    m=np.isfinite(v)&(v>0); t,v=t[m],v[m]
    aw=np.where(v>80)[0]; lo=np.where(v<60)[0]
    if not len(aw) or not len(lo): continue
    d=np.where((t>t[aw[0]])&(v<60))[0]
    if not len(d): continue
    t_loc=float(t[d[0]]); hi=np.where((t>t[lo[-1]])&(v>70))[0]
    if not len(hi): continue
    t_roc=float(t[hi[0]])
    r={'caseid':cid,'t_loc':t_loc,'t_roc':t_roc}
    for s in SH: r[f'H{s}']=float(np.interp(t_loc-s,ce[0],ce[1])-np.interp(t_roc+s,ce[0],ce[1]))
    # how fast the modelled dose moves at each crossing, per second
    for nm,tt,sg in (('down',t_loc,-1),('up',t_roc,1)):
        r['rate_'+nm]=float((np.interp(tt+15,ce[0],ce[1])-np.interp(tt-15,ce[0],ce[1]))/30.0)
    Hs=[r[f'H{s}'] for s in SH]
    z0=np.nan
    for i in range(1,len(SH)):
        if Hs[i-1]>0>=Hs[i]: z0=SH[i-1]+(SH[i]-SH[i-1])*Hs[i-1]/(Hs[i-1]-Hs[i]); break
    r['shift_to_zero']=z0
    rows.append(r)
ks=['caseid','t_loc','t_roc']+[f'H{s}' for s in SH]+['rate_down','rate_up','shift_to_zero']
w=csv.DictWriter(open(OUT,'w',newline=''),ks,delimiter='\t',restval=''); w.writeheader()
for r in rows: w.writerow({k:(round(v,4) if isinstance(v,float) else v) for k,v in r.items()})
print(f"cases with both crossings and a propofol dose: {len(rows)}")
for s in SH:
    h=np.array([r[f'H{s}'] for r in rows]); print(f"  dose read {s:3d} s earlier down / later up: H median {np.median(h):+.2f} ug/mL, positive in {(h>0).mean()*100:3.0f} %")
zz=np.array([r['shift_to_zero'] for r in rows],float); ok=np.isfinite(zz)
print(f"  shift that wipes the hysteresis out: median {np.median(zz[ok]):.0f} s (n {ok.sum()} of {len(rows)}; the rest need more than 180 s)")
rd=np.array([r['rate_down'] for r in rows]); ru=np.array([r['rate_up'] for r in rows])
print(f"  dose speed at the crossing: going down {np.median(rd)*60:+.2f} ug/mL a minute, coming up {np.median(ru)*60:+.2f}")
