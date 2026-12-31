"""Download the two pairs of recordings the round-trip test used (OpenNeuro ds005620).

Run: python get_recordings.py [folder]. Fetches 120 seconds of each file.
Credit: Bajwa, Nilsen, Skukies, Aamodt, Ernst, Storm and Juel (2025), doi:10.1038/s41598-025-12695-z.
"""
import numpy as np, subprocess, sys, os
from scipy.signal import resample_poly
from concurrent.futures import ThreadPoolExecutor
S="1010 1016 1017 1022 1024 1033 1036 1045 1046 1054 1055 1057 1060 1061 1062 1064 1067 1068 1071 1074".split()
B="https://s3.amazonaws.com/openneuro.org/ds005620/"
OUT=sys.argv[1] if len(sys.argv)>1 else '/tmp/eeg'
os.makedirs(OUT,exist_ok=True)
def one(a):
    s,c=a; out=f'{OUT}/{s}_{c}.npz'
    if os.path.exists(out): return a,'have'
    name={'awake':'task-awake_acq-EC','sed':'task-sed_acq-rest_run-1','sed2nd':'task-sed_acq-rest_run-2','eo':'task-awake_acq-EO'}[c]
    base=f"{B}sub-{s}/eeg/sub-{s}_{name}_eeg"
    h=subprocess.run(['curl','-s',base+'.vhdr'],capture_output=True).stdout.decode()
    if 'NumberOfChannels' not in h: return a,'missing'
    n=int(h.split('NumberOfChannels=')[1].split()[0]); si=float(h.split('SamplingInterval=')[1].split()[0]); fs=1e6/si
    assert 'IEEE_FLOAT_32' in h and 'MULTIPLEXED' in h
    names=[l.split('=')[1].split(',')[0] for l in h.splitlines() if l.startswith('Ch') and '=' in l and l[2].isdigit()]
    off=int(30*fs)*n*4; ln=int(120*fs)*n*4
    for k in range(4):
        r=subprocess.run(['curl','-s','-m','500','-r',f'{off}-{off+ln-1}',base+'.eeg'],capture_output=True).stdout
        if len(r)==ln: break
    if len(r)!=ln: return a,f'short {len(r)} of {ln}'
    x=np.frombuffer(r,'<f4').reshape(-1,n).T
    q=int(round(fs/250)); y=resample_poly(x.astype(float),1,q,axis=1).astype('f4')
    np.savez_compressed(out,x=y,names=np.array(names),fs=250.)
    return a,(y.shape,fs)
with ThreadPoolExecutor(4) as ex:
    for r in ex.map(one,[(s,c) for s in S for c in ('awake','sed','eo','sed2nd')]): print(r,flush=True)
