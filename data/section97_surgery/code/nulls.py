"""Tighter nulls for the two EEG tests. usage: nulls.py CODE"""
import sys; sys.path.insert(0,sys.argv[1]); import meas, numpy as np
FS=meas.FS
def flat(g,dur,tau=0.02):
    n=int(dur*FS); phi=np.exp(-1.0/(tau*FS)); e=g.normal(size=n); y=np.zeros(n)
    for i in range(1,n): y[i]=phi*y[i-1]+e[i]*np.sqrt(1-phi**2)
    return (y*20).astype(np.float32)
def taus(x,win=20.0): return [d['tau'] for _,d in meas.windows('x',0.0,x,win=win,amp_max=1e9)]
N=200
rise=[];chg=[]
for i in range(N):
    g=np.random.default_rng(900+i)
    a=np.median(taus(flat(g,130))); b=np.median(taus(flat(g,60)))
    rise.append(b>a); chg.append((b-a)/a)
print(f"Test 1 null, {N} flat series with no slowing at all:")
print(f"  'rises' in {np.mean(rise)*100:.0f} % of runs (95 % of runs between {np.percentile(chg,2.5)*100:+.0f} % and {np.percentile(chg,97.5)*100:+.0f} % change), median change {np.median(chg)*100:+.1f} %")
print(f"  so the share rising under no effect is {np.mean(rise)*100:.0f} %, not 50 %: the measure is biased by the awake window being longer.")
# equal-length control
rise2=[]
for i in range(N):
    g=np.random.default_rng(1900+i)
    rise2.append(np.median(taus(flat(g,60)))>np.median(taus(flat(g,60))))
print(f"  with the two stretches the same length, 'rises' in {np.mean(rise2)*100:.0f} % of runs")
# Test 2 null: where does the largest tau fall in a flat series?
g=np.random.default_rng(77); hits=[]
for i in range(N):
    t=taus(flat(np.random.default_rng(2900+i),900))
    k=int(np.argmax(t)); hits.append(abs(k-len(t)//2)<=12)   # +-120 s of the middle, windows step 10 s
print(f"Test 2 null: in a flat series the largest tau lands within 120 s of the middle in {np.mean(hits)*100:.0f} % of runs (the band holds {25/len(t)*100:.0f} % of the windows)")
