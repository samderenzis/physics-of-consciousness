import mne,numpy as np,sys
from scipy.signal import decimate
p,o=sys.argv[1:3]
r=mne.io.read_raw_ctf(p,preload=False,verbose='error'); picks=mne.pick_types(r.info,meg=True,ref_meg=False)
picks=[i for i in picks if r.ch_names[i].startswith('M')]
tr=r.get_data(picks=[c for c in r.ch_names if 'UADC001' in c])[0]; X=[]
for i in range(0,len(picks),45): X.append(decimate(r.get_data(picks=picks[i:i+45]),4,ftype='fir',axis=1).astype('f4'))
X=np.vstack(X); np.savez(o,X=X,tr=tr.astype('f4'),fs=r.info['sfreq']); print(o,X.shape,r.info['sfreq'],np.abs(tr).max())
