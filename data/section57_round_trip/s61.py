import json,numpy as np,sys
from nwb import op
from multiprocessing import Pool
A=json.load(open('a61.json')); s=lambda x:[y.decode() if isinstance(y,bytes) else str(y) for y in x]
def one(a):
    from ana2 import bin2,measure; from ana import prep
    try:
        f=op([x for x in a['contentUrl'] if 's3' in x][0],2**22)
        sh=np.array(s(f['units/location'][:])); g=np.array([f[x].name if x else '' for x in f['units/electrode_group'][:]]); idx=f['units/spike_times_index'][:].astype(int); st=f['units/spike_times'][:]
        S=f['processing/behavior/states']; lab=np.array(s(S['label'][:])); t0=S['start_time'][:];t1=S['stop_time'][:]
        regs=[r for r in np.unique(g) if (g==r).sum()>=5]; nb=int(t1.max()*100)+300; C=np.zeros((len(regs),nb),np.int32); b=np.r_[0,idx[:-1]]
        for u in range(len(g)):
            if g[u] in regs:
                x=st[b[u]:idx[u]]; x=x[(x>=0)&(x<nb/100)]; C[regs.index(g[u])]+=np.bincount((x*100).astype(int),minlength=nb).astype(np.int32)[:nb]
        rng=np.random.default_rng(0); W={}
        for nm,pat in (('wake',('awake','wake')),('nrem',('non-rem','nonrem','nrem'))):
            w=[]
            for l,a0,a1 in zip(lab,t0,t1):
                if l.lower() in pat:
                    for i in range(int(np.ceil(a0*100)),int(a1*100)-225,225): w.append(C[:,i:i+225])
            if len(w)>1500: w=[w[i] for i in np.sort(rng.choice(len(w),1500,False))]
            W[nm]=np.array(w)
        out={'k':a['path'].split('/')[1][:26],'n':len(regs),'labels':sorted(set(lab)),'nw':{k:len(v) for k,v in W.items()}}
        r={k:W[k].mean((0,2)) for k in W}; m=np.minimum(r['wake'],r['nrem'])
        for k in W:
            p=np.clip(m/np.maximum(r[k],1e-9),0,1); out[k]=measure(prep(bin2(rng.binomial(W[k],p[None,:,None]))),rng,n=10).tolist()
        return out
    except Exception as e: return {'k':a['path'],'err':repr(e)}
if __name__=='__main__':
    with Pool(8) as p: R=p.map(one,A,chunksize=1)
    json.dump(R,open('res61.json','w'))
    ok=[r for r in R if 'err' not in r and r['n']>=3]; print([r for r in R if 'err' in r][:3],len(ok),ok[0]['labels'])
    by={}; 
    for r in ok: by.setdefault(r['k'][:9],[]).append((r['wake'][1]/r['wake'][3],r['nrem'][1]/r['nrem'][3],r['wake'][0],r['nrem'][0],r['wake'][3],r['nrem'][3]))
    for a,v in by.items(): v=np.array(v); print(a,len(v),'one-way share wake',np.median(v[:,0]).round(3),'nrem',np.median(v[:,1]).round(3),'higher in',(v[:,1]>v[:,0]).sum(),'round',np.median(v[:,2:4],0).round(3),'links',np.median(v[:,4:],0).round(3))
    v=np.concatenate(list(by.values())); print('all',(v[:,1]>v[:,0]).sum(),len(v))
