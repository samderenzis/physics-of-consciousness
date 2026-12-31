import numpy as np,urllib.request,concurrent.futures as cf,re,json
from scipy.signal import welch,decimate
B="https://s3.amazonaws.com/openneuro.org/ds005620/"
subs=[l.split('\t')[0].replace('sub-SD_','') for l in urllib.request.urlopen(B+'participants.tsv').read().decode('utf-8-sig').strip().split('\n')[1:]]
FS=5000
def get(s,f):
    b=f"{B}sub-{s}/eeg/sub-{s}_{f}_eeg"
    try: h=urllib.request.urlopen(b+'.vhdr',timeout=30).read().decode('utf8','replace')
    except Exception as e: return None
    nc=int(re.search(r"NumberOfChannels=(\d+)",h)[1]); si=float(re.search(r"SamplingInterval=([\d.]+)",h)[1]); fs=1e6/si; fl='FLOAT' in h
    names=re.findall(r"^Ch\d+=([^,]+),",h,re.M); bw=4 if fl else 2
    q=urllib.request.Request(b+'.eeg',headers={'Range':f'bytes=0-{int(60*fs)*nc*bw-1}'})
    d=np.frombuffer(urllib.request.urlopen(q,timeout=100).read(),'<f4' if fl else '<i2'); d=d[:len(d)//nc*nc].reshape(-1,nc).T.astype('f4')
    ok=[i for i,n in enumerate(names) if n not in('VEOG','HEOG','EMG','ECG','EOG')]; d=d[ok]
    k=int(fs/250); 
    for q_ in ([10,2] if k==20 else [k] if k<13 else [k//4,4]): d=decimate(d,q_,ftype='fir',axis=1)
    f_s=fs/k; sd=d.std(1); g=(sd>.1*np.median(sd))&(sd<5*np.median(sd)); d=d[g]-d[g].mean(0)
    W=int(2*f_s); m=d.shape[1]//W; e=d[:,:m*W].reshape(len(d),m,W); f,P=welch(e,f_s,nperseg=W,axis=-1); b=(f>=1)&(f<=30); df=f[1]-f[0]
    p=(P[...,b]).sum(-1)*df; J=(P[...,b]*(2*np.pi*f[b])**2).sum(-1)*df
    spec=np.median(P,axis=(0,1))
    return float(np.median(p)),float(np.median(J)),f.tolist(),spec.tolist(),int(g.sum()),fs
def one(s): return s,get(s,'task-awake_acq-EC'),get(s,'task-sed2_acq-rest_run-1')
with cf.ThreadPoolExecutor(5) as ex: r=list(ex.map(one,subs))
json.dump(r,open('shaking_raw.json','w'))
r=[x for x in r if x[1] and x[2]]; print('people',len(r))
a=np.array([x[1][:2] for x in r]); b=np.array([x[2][:2] for x in r])
for nm,u,v in(('P',a[:,0],b[:,0]),('J',a[:,1],b[:,1]),('J/P',a[:,1]/a[:,0],b[:,1]/b[:,0])):
    L=np.r_[u,v];y=np.r_[np.ones(len(u)),np.zeros(len(v))]; acc=max(((L>c)==y).mean() for c in np.sort(L)); acc2=max(((L<c)==y).mean() for c in np.sort(L))
    print(nm,'lower asleep in',(v<u).sum(),'of',len(u),'median ratio sed/awake',np.median(v/u).round(2),'best single limit parts',round(acc,2),'other way',round(acc2,2))
