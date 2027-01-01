"""Attempts to break the sealed result. usage: break.py CODE_DIR DIR MEAS.tsv OUT.tsv"""
import sys,csv,os,glob
sys.path.insert(0,sys.argv[1]); import meas, numpy as np
from multiprocessing import Pool
CODE,D,MEAS,OUT=sys.argv[1:5]
base={int(r['caseid']):r for r in csv.DictReader(open(MEAS),delimiter='\t')}
want=[c for c,r in base.items() if r['tau_awake'] not in ('','nan')]
def S(z,k):
    if k not in z or np.ndim(z[k])<2 or z[k].shape[1]<5: return None
    t,v=z[k]; m=np.isfinite(v); return (t[m],v[m]) if m.sum()>4 else None
def one(args):
    cid,chan,win=args
    f=f'{D}/{cid:04d}.npz'
    z=np.load(f); r=base[cid]
    t_awake,t_loc=float(r['t_awake']),float(r['t_loc'])
    b=S(z,'BIS.BIS'); q=S(z,'BIS.SQI'); sr=S(z,'BIS.SR')
    t,v=b
    if q: v=np.where(np.interp(t,q[0],q[1])>=50,v,np.nan)
    m=np.isfinite(v)&(v>0); t,v=t[m],v[m]
    aw,pre=[],[]
    for nm,(o,a) in meas.load_eeg(z,chan).items():
        i0=max(0,int((t_awake-60-o)*meas.FS)); i1=min(len(a),int((t_loc+10-o)*meas.FS))
        if i1-i0<win*meas.FS: continue
        for tc,d in meas.windows(nm,o+i0/meas.FS,a[i0:i1],win=win,step=win/2):
            if q and np.interp(tc,q[0],q[1])<50: continue
            if sr and np.interp(tc,sr[0],sr[1])>0: continue
            if d['var']<1.0: continue
            bis=float(np.interp(tc,t,v))
            if bis>80 and tc<t_loc: aw.append(d)
            elif t_loc-60<=tc<=t_loc: pre.append(d)
    if len(aw)<6 or len(pre)<3: return None
    out={'caseid':cid,'chan':chan,'win':win}
    for k in ('tau','tau_no_delta','ar1_resid'):
        out[k+'_a']=float(np.median([d[k] for d in aw])); out[k+'_p']=float(np.median([d[k] for d in pre]))
    return out
def report(rows,label):
    if not rows: print(f"  {label}: nothing measurable"); return
    for k,nm in (('tau','primary tau'),('tau_no_delta','4-45 Hz'),('ar1_resid','AR(2) residual')):
        a=np.array([r[k+'_a'] for r in rows]); b=np.array([r[k+'_p'] for r in rows])
        print(f"  {label:34s} {nm:15s} n {len(rows):4d}  rises in {(b>a).mean()*100:3.0f} %  median change {np.median((b-a)/np.abs(a))*100:+5.0f} %")
if __name__=='__main__':
    print("BREAKING THE RESULT")
    from math import erf,sqrt
    n=len(want); k=sum(1 for c in want if float(base[c]['tau_pre'])>float(base[c]['tau_awake']))
    zsc=(k-n/2)/sqrt(n/4.0); p=2*(1-0.5*(1+erf(abs(zsc)/sqrt(2))))
    print(f"1. Is 'rises in {100*k/n:.0f} %' more than a coin toss? {k} of {n}, p = {p:.2e}. So the small rise is real and far under the pass mark.")
    print("2. Flat surrogates, to see what the measure does when nothing slows:")
    rngs=[np.random.default_rng(100+i) for i in range(40)]
    def flat_pair(g):
        x=np.zeros(0)
        phi=np.exp(-1.0/(0.02*meas.FS))
        def mk(dur):
            n2=int(dur*meas.FS); e=g.normal(size=n2); y=np.zeros(n2)
            for i in range(1,n2): y[i]=phi*y[i-1]+e[i]*np.sqrt(1-phi**2)
            return (y*20).astype(np.float32)
        a=[d['tau'] for _,d in meas.windows('a',0.0,mk(120),amp_max=1e9)]
        b=[d['tau'] for _,d in meas.windows('b',0.0,mk(60),amp_max=1e9)]
        return np.median(a),np.median(b)
    pairs=[flat_pair(g) for g in rngs]
    print(f"   flat series: 'rises' in {np.mean([b>a for a,b in pairs])*100:.0f} % of 40 runs, median change {np.median([(b-a)/a for a,b in pairs])*100:+.0f} %")
    jobs=[(c,'eeg2',20.0) for c in want]
    with Pool(4) as P: r2=[x for x in P.map(one,jobs,chunksize=8) if x]
    print("3. The other forehead channel, same rules:")
    report(r2,'channel 2')
    jobs=[(c,'eeg1',40.0) for c in want]
    with Pool(4) as P: r4=[x for x in P.map(one,jobs,chunksize=8) if x]
    print("4. Windows twice as long (40 s), same rules:")
    report(r4,'40 s windows')
    print("5. Only the slowest inductions, where a ramp is closest to the study's test:")
    for lo in (300,600):
        sub=[c for c in want if float(base[c]['desc_s'])>=lo]
        rows=[{'caseid':c,'tau_a':float(base[c]['tau_awake']),'tau_p':float(base[c]['tau_pre']),
               'tau_no_delta_a':float(base[c]['tnd_awake']),'tau_no_delta_p':float(base[c]['tnd_pre']),
               'ar1_resid_a':float(base[c]['res_awake']),'ar1_resid_p':float(base[c]['res_pre'])} for c in sub]
        report(rows,f'descent >= {lo} s')
    print("6. Cases given no volatile agent at all:")
    sub=[c for c in want if base[c]['volatile']=='0']
    rows=[{'caseid':c,'tau_a':float(base[c]['tau_awake']),'tau_p':float(base[c]['tau_pre']),
           'tau_no_delta_a':float(base[c]['tnd_awake']),'tau_no_delta_p':float(base[c]['tnd_pre']),
           'ar1_resid_a':float(base[c]['res_awake']),'ar1_resid_p':float(base[c]['res_pre'])} for c in sub]
    report(rows,'propofol only')
    w=csv.DictWriter(open(OUT,'w',newline=''),['caseid','chan','win','tau_a','tau_p','tau_no_delta_a','tau_no_delta_p','ar1_resid_a','ar1_resid_p'],delimiter='\t',extrasaction='ignore')
    w.writeheader(); [w.writerow(x) for x in r2+r4]
