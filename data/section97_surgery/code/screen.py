"""Screen cached cases: does each have awake EEG, a descent, an ascent, and a dose channel?
usage: screen.py DIR clinical.csv OUT.tsv"""
import sys,glob,csv,os
import numpy as np
D,CLIN,OUT=sys.argv[1],sys.argv[2],sys.argv[3]
clin={int(r['caseid']):r for r in csv.DictReader(open(CLIN,encoding='utf-8-sig'))}
def series(z,k):
    if k not in z: return None
    a=z[k]
    if a.shape[1]<5: return None
    return a[0],a[1]
rows=[]
for f in sorted(glob.glob(D+'/*.npz')):
    cid=int(os.path.basename(f)[:4]); z=np.load(f)
    r={'caseid':cid,'end':float(z['end']),'tail0':float(z['tail0']) if 'tail0' in z else -1}
    c=clin[cid]
    for k in ('anestart','aneend','opstart','opend','caseend'): r[k]=c[k]
    b=series(z,'BIS.BIS')
    if b is None: r['bis']='none'; rows.append(r); continue
    t,v=b; ok=np.isfinite(v)&(v>0)
    sq=series(z,'BIS.SQI'); q=np.interp(t,sq[0],sq[1]) if sq else np.full(len(t),100.)
    good=ok&(q>=50)
    r['bis_n']=int(good.sum()); r['bis_t0']=float(t[good][0]) if good.any() else -1; r['bis_t1']=float(t[good][-1]) if good.any() else -1
    if good.any():
        tg,vg=t[good],v[good]
        r['bis_max_first600']=float(vg[tg<tg[0]+600].max()) if (tg<tg[0]+600).any() else -1
        r['bis_min']=float(vg.min())
        r['bis_max_last900']=float(vg[tg>tg[-1]-900].max()) if (tg>tg[-1]-900).any() else -1
        # descent: first time BIS<60 ; ascent: last time BIS<60 then rise above 70
        lo=np.where(vg<60)[0]
        r['t_lo_first']=float(tg[lo[0]]) if len(lo) else -1
        hi_after=np.where((tg>tg[lo[-1]])&(vg>70))[0] if len(lo) else []
        r['t_hi_last']=float(tg[hi_after[0]]) if len(hi_after) else -1
    for k,nm in (('Orchestra.PPF20_CE','ppf_ce'),('Primus.EXP_SEVO','sevo'),('Primus.EXP_DES','des'),('Primus.MAC','mac'),('BIS.SR','sr'),('BIS.EMG','emg')):
        s=series(z,k)
        r[nm+'_n']=0 if s is None else int(np.isfinite(s[1]).sum())
        if s is not None and np.isfinite(s[1]).any(): r[nm+'_max']=float(np.nanmax(s[1]))
    for w in ('eeg1_head','eeg1_tail'):
        if w in z:
            a=z[w].astype(np.float32); a[a==-32768]=np.nan
            r[w+'_frac']=round(float(np.isfinite(a).mean()),3)
    rows.append(r)
ks=sorted({k for r in rows for k in r})
w=csv.DictWriter(open(OUT,'w',newline=''),['caseid']+[k for k in ks if k!='caseid'],delimiter='\t',restval='')
w.writeheader(); [w.writerow(r) for r in rows]
print('cases',len(rows))
import collections
def frac(f): return sum(1 for r in rows if f(r))
print('with BIS EEG head+tail:',frac(lambda r:r.get('eeg1_head_frac',0)>0.5 and r.get('eeg1_tail_frac',0)>0.5))
print('awake start (BIS>80 in first 600s):',frac(lambda r:r.get('bis_max_first600',-1)>80))
print('reaches BIS<60:',frac(lambda r:r.get('t_lo_first',-1)>0))
print('returns >70 at end:',frac(lambda r:r.get('t_hi_last',-1)>0))
print('awake+down+up:',frac(lambda r:r.get('bis_max_first600',-1)>80 and r.get('t_lo_first',-1)>0 and r.get('t_hi_last',-1)>0))
print('propofol Ce:',frac(lambda r:r.get('ppf_ce_n',0)>100),'sevo:',frac(lambda r:r.get('sevo_n',0)>100),'des:',frac(lambda r:r.get('des_n',0)>100))
print('all three + ppf:',frac(lambda r:r.get('bis_max_first600',-1)>80 and r.get('t_lo_first',-1)>0 and r.get('t_hi_last',-1)>0 and r.get('ppf_ce_n',0)>100))
print('all three + gas:',frac(lambda r:r.get('bis_max_first600',-1)>80 and r.get('t_lo_first',-1)>0 and r.get('t_hi_last',-1)>0 and (r.get('sevo_n',0)>100 or r.get('des_n',0)>100)))
