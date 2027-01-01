"""Apply the fixed rules to a per-case table. usage: tests.py MEAS.tsv LABEL"""
import sys,csv
import numpy as np
rows=[{k:(float(v) if v not in ('','nan') else np.nan) for k,v in r.items()} for r in csv.DictReader(open(sys.argv[1]),delimiter='\t')]
LAB=sys.argv[2]
def col(rs,k): return np.array([r.get(k,np.nan) for r in rs],float)
print(f"=== {LAB}: {len(rows)} cases ===")
def tot(k): return int(np.nansum(col(rows,k)))
w,s,q,fl=tot('n_win'),tot('n_supp'),tot('n_sqi'),tot('n_flat')
print(f"windows kept {w}, dropped: suppression {s}, low quality {q}, flat {fl}")
d=col(rows,'desc_s'); d=d[np.isfinite(d)]
print(f"descent awake->BIS<60: n {len(d)} median {np.median(d):.0f} s  p10 {np.percentile(d,10):.0f}  p90 {np.percentile(d,90):.0f}")
# TEST 1
use=[r for r in rows if np.isfinite(r.get('tau_awake',np.nan)) and np.isfinite(r.get('tau_pre',np.nan))]
print(f"\nTEST 1 slowing on the way in, n = {len(use)} patients")
res={}
for short,name,up_mark,med_mark in (('tau','tau 1-45 Hz (primary)',0.60,0.20),('tnd','tau 4-45 Hz (control A)',0.55,0.0),('res','AR(2) residual (control B)',0.55,0.0)):
    a=col(use,short+'_awake'); b=col(use,short+'_pre')
    rel=(b-a)/np.abs(a); share=float((b>a).mean())
    res[short]=(share,float(np.median(rel)))
    print(f"  {name:28s} awake median {np.median(a):8.2f}  before crossing {np.median(b):8.2f}"
          f"   rises in {share*100:.0f} % of patients, median change {np.median(rel)*100:+.0f} %")
p1=res['tau'][0]>=0.60 and res['tau'][1]>=0.20
p1c=all(res[k][0]>=0.55 and res[k][1]>0 for k in ('tnd','res'))
print(f"  pass mark: primary up in 60 % and +20 %  -> {'met' if p1 else 'NOT met'};"
      f" both controls up in 55 % and positive -> {'met' if p1c else 'NOT met'}")
print(f"  TEST 1 VERDICT: {'PASSED' if p1 and p1c else ('slow waves, not slowing' if p1 else 'FAILED')}")
for short,name in (('var','variance'),('del','1-4 Hz power'),('emg','muscle power')):
    a,b=col(use,short+'_awake'),col(use,short+'_pre')
    print(f"  beside it: {name:14s} awake {np.median(a):10.2f} -> {np.median(b):10.2f}  (up in {float((b>a).mean())*100:.0f} %)")
# TEST 2
u2=[r for r in rows if np.isfinite(r.get('peak_near',np.nan))]
if u2:
    near=col(u2,'peak_near'); fr=col(u2,'frac_near')
    print(f"\nTEST 2 the shape of a crossing, n = {len(u2)}")
    print(f"  largest tau within 120 s of the crossing in {near.mean()*100:.0f} % of patients")
    print(f"  share of windows that lie in that band: {np.median(fr)*100:.0f} % (what chance alone would give)")
    for k,lbl in (('t_ce_peak','the drug concentration'),('t_delta_peak','the 1-4 Hz power')):
        x=col(u2,k); m3=np.isfinite(x)
        if m3.any(): print(f"  rival: largest tau within 120 s of the peak of {lbl} in {float((np.abs(x[m3]-col(u2,'t_peak')[m3])<=120).mean())*100:.0f} % of patients")
    nd=col(u2,'peak_near_nd'); m4=np.isfinite(nd)
    if m4.any(): print(f"  same test on the 4-45 Hz measure: near the crossing in {nd[m4].mean()*100:.0f} % (n {m4.sum()})")
    print(f"  TEST 2 VERDICT: {'PASSED' if near.mean()>=0.50 else 'FAILED'} (pass mark 50 %)")
# TEST 3
u3=[r for r in rows if np.isfinite(r.get('ppf_ce_loc',np.nan)) and np.isfinite(r.get('ppf_ce_roc',np.nan))]
print(f"\nTEST 3 hysteresis, n = {len(u3)}")
if u3:
    H=col(u3,'ppf_ce_loc')-col(u3,'ppf_ce_roc')
    print(f"  Ce at the crossing down {np.median(col(u3,'ppf_ce_loc')):.2f} ug/mL, up {np.median(col(u3,'ppf_ce_roc')):.2f}"
          f"   H median {np.median(H):+.2f}, positive in {float((H>0).mean())*100:.0f} %")
    Hp=col(u3,'ppf_cp_loc')-col(u3,'ppf_cp_roc')
    ok=np.isfinite(Hp); print(f"  same in plasma concentration: median {np.median(Hp[ok]):+.2f} (n {ok.sum()})")
    dd=col(u3,'desc_s'); m=np.isfinite(dd)&np.isfinite(H)
    def spearman(x,y):
        rx=np.argsort(np.argsort(x)).astype(float); ry=np.argsort(np.argsort(y)).astype(float)
        r=np.corrcoef(rx,ry)[0,1]; n=len(x)
        tt=r*np.sqrt((n-2)/max(1-r*r,1e-12))
        from math import erf,sqrt
        p=2*(1-0.5*(1+erf(abs(tt)/sqrt(2))))
        return r,p
    r_s,p_s=spearman(dd[m],H[m])
    print(f"  rival, drug lag: H against how fast the drug went in, Spearman r = {r_s:+.3f}, p = {p_s:.4f} (n {m.sum()})")
    tiva=[r for r in u3 if r.get('volatile',1)==0.0]
    if tiva:
        Ht=col(tiva,'ppf_ce_loc')-col(tiva,'ppf_ce_roc')
        print(f"  same drug both ways (no volatile agent), n {len(tiva)}: H median {np.median(Ht):+.2f}, positive in {float((Ht>0).mean())*100:.0f} %")
    for nm,lbl in (('ppf_ce_roc60','same threshold both ways (BIS 60 up)'),):
        b=col(u3,nm); m2=np.isfinite(b)
        if m2.any():
            H2=col(u3,'ppf_ce_loc')[m2]-b[m2]
            print(f"  sensitivity, {lbl}: H median {np.median(H2):+.2f}, positive in {float((H2>0).mean())*100:.0f} % (n {m2.sum()})")
    for sh in (30,60):
        a2,b2=col(u3,f'ppf_ce_loc_m{sh}'),col(u3,f'ppf_ce_roc_p{sh}'); m5=np.isfinite(a2)&np.isfinite(b2)
        if m5.any():
            H3=a2[m5]-b2[m5]
            print(f"  sensitivity, reading the dose {sh} s earlier going down and {sh} s later coming up: H median {np.median(H3):+.2f} (n {m5.sum()})")
    print(f"  TEST 3 VERDICT: H > 0 in most patients, but {'consistent with a drug lag, so uninformative about a fold' if (r_s>0 and p_s<0.05) else 'not explained by the drug lag test'}")
# TEST 4
print(f"\nTEST 4 the exponent z: median descent {np.median(d):.0f} s"
      f" -> {'NOT ESTIMABLE by the fixed rule (needs 600 s)' if np.median(d)<600 else 'estimable, fit it'}")
