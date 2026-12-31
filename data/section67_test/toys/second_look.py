"""Not scored. Where 'aware, but can't say of what' sits between blanks and dreams, tried several ways.
Written AFTER the scored results were seen."""
import sys, json; sys.argv = ['x','none']
from sleep_tests import *
lab = labels(); rng = np.random.default_rng(9); keep = three(lab); run = np.array([int(r[-2:]) for r in rec])
back2 = scalp & (xyz[:,1] <= np.quantile(xyz[scalp,1], .2)); xy = xyz[scalp]
def T(d, stat=np.mean, ps=keep, ok=None):
    ok = np.isfinite(d) if ok is None else ok & np.isfinite(d); t = []
    for p in ps:
        g = [d[(sub==p)&(lab==s)&ok] for s in 'EWN']
        if min(map(len,g)): t.append([stat(x) for x in g])
    return np.array(t)
def summary(t):
    n = len(t); B = [t[rng.integers(0,n,n)].mean(0) for _ in range(3000)]; m = t.mean(0); pos = np.array([(b[1]-b[2])/(b[0]-b[2]) for b in B])
    sw = lambda a,b: float(np.mean([abs(((t[:,a]-t[:,b])*rng.choice([-1,1],n)).mean()) >= abs((t[:,a]-t[:,b]).mean()) for _ in range(4000)]))
    return dict(people=n, place=float((m[1]-m[2])/(m[0]-m[2])), place95=[float(q) for q in np.quantile(pos,[.025,.975])], p_dream_vs_aware=sw(0,1), p_aware_vs_blank=sw(1,2))
slow = np.nanmean(P[:,back,0],1); out = {}
out['slow waves, back third'] = summary(T(slow)); out['same, medians'] = summary(T(slow,np.median))
r = slow.copy()
for p in np.unique(sub): i = sub==p; m = np.median(r[i]); s = 1.4826*np.median(abs(r[i]-m)); r[i] = np.clip(r[i], m-2.5*s, m+2.5*s)
out['same, odd recordings clipped'] = summary(T(r)); out['slow waves, back fifth'] = summary(T(np.nanmean(P[:,back2,0],1)))
out['slow over fast, back third'] = summary(T(z)); out['fast 25 to 40, back third'] = summary(T(np.nanmean(P[:,back,5],1)))
t = slow.copy()      # take out drift through the night
for p in np.unique(sub):
    i = sub==p; A = np.c_[np.ones(i.sum()), run[i]]; t[i] = t[i] - A@np.linalg.lstsq(A,t[i],rcond=None)[0]
out['same, drift through the night removed'] = summary(T(t))
s = T(slow); out['leave one person out, place runs from'] = [float(f([(np.delete(s,i,0).mean(0)[1]-np.delete(s,i,0).mean(0)[2])/(np.delete(s,i,0).mean(0)[0]-np.delete(s,i,0).mean(0)[2]) for i in range(len(s))])) for f in (min,max)]
pm = np.array([T(np.nanmean(P[:, idx[patch==k],0],1)).mean(0) for k in range(12)]); out['patches'] = [dict(front_back=float(xy[patch==k][:,1].mean()), place=float((a[1]-a[2])/(a[0]-a[2]))) for k,a in enumerate(pm)]
json.dump(out, open(HERE+'/../data/second_look.json','w'), indent=1)
for k,v in out.items(): print(k, v if k=='patches' else {a:(np.round(b,3).tolist() if not isinstance(b,int) else b) for a,b in v.items()} if isinstance(v,dict) else v)
