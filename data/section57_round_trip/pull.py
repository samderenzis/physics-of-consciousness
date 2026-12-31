import nwb,sys,json,numpy as np,time
k=sys.argv[1]; U=nwb.urls(); t0=time.time()
M=[r for r in json.load(open('meta.json')) if r.get('k')==k][0]
f=nwb.op(U[k],2**24)
s=lambda x:[y.decode() if isinstance(y,bytes) else str(y) for y in x[:]]
loc=np.array(s(f['units/location'])); idx=f['units/spike_times_index'][:].astype(np.int64)
t=f['intervals/trials']; T0=t['start_time'][:]; be=np.array(s(t['behavioral_epoch']))
st=f['units/spike_times'][:]
# region x 10 ms counts
fib={'root','fiber tracts','cing','ccg','ccb','ccs','or','fp','alv','fi','int','bsc','scwm','em','ar','st','dhc','fxs','ml','cc','arb','fa','ec','amc','onl','lot','act','opt','cpd','V3','VL','chpl','SEZ/RC','nan',''}
regs=[r for r in sorted(set(loc)) if r not in fib and (loc==r).sum()>=15]
tmax=max(M['be'][b][1] for b in M['be'])+10; nb=int(tmax*100)+1
C=np.zeros((len(regs),nb),np.int32); st0=np.r_[0,idx[:-1]]
for u in range(len(loc)):
    if loc[u] in regs:
        x=st[st0[u]:idx[u]]; x=x[(x>=0)&(x<tmax)]
        C[regs.index(loc[u])]+=np.bincount((x*100).astype(int),minlength=nb).astype(np.int32)[:nb]
np.savez_compressed(f'bin_{k}.npz',C=C,regs=np.array(regs),n=np.array([(loc==r).sum() for r in regs]),T0=T0,be=be)
print(k,regs,round(time.time()-t0,1),flush=True)
