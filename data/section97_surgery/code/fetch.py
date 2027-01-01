"""Fetch VitalDB cases from PhysioNet's official open bucket, check fingerprints, keep only what this test needs.
usage: fetch.py CODE_DIR DL_DIR OUT_DIR LIST_FILE SECONDS_LIMIT"""
import sys,os,time,hashlib,urllib.request,csv
sys.path.insert(0,sys.argv[1]); import vital, numpy as np
from multiprocessing import Pool
DL,OUT,LIST,LIM=sys.argv[2],sys.argv[3],sys.argv[4],float(sys.argv[5])
B='https://s3.amazonaws.com/physionet-open/vitaldb/1.0.0/vital_files/'
SHA={l.split()[1].split('/')[-1]:l.split()[0] for l in open(DL+'/SHA256SUMS.txt') if 'vital_files/' in l}
T0=4102444800.0
NUM=['BIS/BIS','BIS/EMG','BIS/SQI','BIS/SR','Orchestra/PPF20_CE','Orchestra/PPF20_CP','Orchestra/PPF20_CT','Orchestra/PPF20_RATE',
 'Orchestra/RFTN20_CE','Orchestra/RFTN50_CE','Orchestra/RFTN20_RATE','Orchestra/RFTN50_RATE','Primus/EXP_SEVO','Primus/EXP_DES','Primus/INSP_SEVO','Primus/INSP_DES','Primus/MAC',
 'Primus/ETCO2','Primus/RR_CO2','Primus/MV','Primus/TV','Solar8000/HR','Solar8000/ETCO2','Solar8000/ART_MBP','Solar8000/NIBP_MBP']
HEAD,TAIL=1800,5400
def one(cid):
    out=f'{OUT}/{cid:04d}.npz'
    if os.path.exists(out): return cid,'have'
    if time.time()>END: return cid,'time'
    try:
        fn=f'{cid:04d}.vital'; raw=None
        for k in range(3):
            try: raw=urllib.request.urlopen(B+fn,timeout=60).read(); break
            except Exception as e: time.sleep(2)
        if raw is None: return cid,'net'
        if hashlib.sha256(raw).hexdigest()!=SHA[fn]: return cid,'sha'
        p=f'/dev/shm/{fn}'; open(p,'wb').write(raw)
        try: num,wav,_,_=vital.read(p,set(NUM),{'BIS/EEG1_WAV','BIS/EEG2_WAV'})
        finally: os.remove(p)
        d={}
        for k,(t,v) in num.items():
            d[k.replace('/','.')]=np.array([t-T0,v],np.float32)
        end=max([l[-1][0]-T0 for _,l in wav.values()],default=0)
        for k,(sr,l) in wav.items():
            n=int((end+5)*128); x=np.full(n,np.nan,np.float32)
            for t,s in l:
                i=int(round((t-T0)*128))
                if i<0: continue
                m=min(len(s),n-i)
                if m>0: x[i:i+m]=s[:m]
            a=np.where(np.isfinite(x),np.clip(np.round(x*10),-32000,32000),-32768).astype(np.int16)
            c=k[-8]; 
            cut=max(0,n-TAIL*128)
            d['eeg'+k[7]+'_head']=a[:HEAD*128]; d['eeg'+k[7]+'_tail']=a[cut:]; d['tail0']=np.float64(cut/128)
        d['end']=np.float64(end)
        np.savez_compressed(out+'.tmp.npz',**d); os.replace(out+'.tmp.npz',out)
        return cid,'ok'
    except Exception as e: return cid,'err '+repr(e)[:80]
if __name__=='__main__':
    END=time.time()+LIM
    ids=[int(x) for x in open(LIST)]
    from collections import Counter
    c=Counter()
    with Pool(6) as P:
        for cid,r in P.imap_unordered(one,ids):
            c[r.split()[0]]+=1
            if r.startswith('err') or r in('sha','net'): print(cid,r,flush=True)
    print(dict(c))
