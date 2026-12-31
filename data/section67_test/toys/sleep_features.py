"""Turn the last 20 s of each recording into band powers. No labels are read.
Usage: sleep_features.py <cache folder> <out.npz>"""
import sys, glob, os, numpy as np
from multiprocessing import Pool
from scipy.signal import welch
import mne
BANDS = dict(delta=(1,4), theta=(4,8), alpha=(8,12), sigma=(12,16), beta=(18,25), gamma=(25,40))
pos = mne.channels.make_standard_montage('GSN-HydroCel-257').get_positions()['ch_pos']
names = [f'E{i}' for i in range(1,257)] + ['Cz']
XYZ = np.array([pos[n] for n in names]); XYZ = XYZ - XYZ.mean(0); 
u = XYZ/np.linalg.norm(XYZ,axis=1,keepdims=True)
up = (XYZ - XYZ.min(0))[:,2]; SCALP = up > np.quantile(up, .30)       # drop face, cheeks, neck
def one(f):
    d = np.load(f); fs = float(d['fs']); x = d['x'][:, -int(20*fs):].astype(float)
    x -= x.mean(1, keepdims=True)
    F, p = welch(x, fs, nperseg=int(2*fs))
    tot = np.log(p[:, (F>=1)&(F<=40)].sum(1) + 1e-9); hi = np.log(p[:, (F>=30)&(F<=45)].sum(1) + 1e-9)
    def z(v): m = np.median(v[SCALP]); return (v-m)/(1.4826*np.median(abs(v[SCALP]-m))+1e-9)
    good = SCALP & (abs(z(tot)) < 4) & (z(hi) < 4)
    y = x - x[good].mean(0)
    F, p = welch(y, fs, nperseg=int(2*fs))
    P = np.stack([np.log(p[:, (F>=a)&(F<b)].mean(1)+1e-9) for a,b in BANDS.values()], 1)
    P[~good] = np.nan
    return os.path.basename(f)[:-4], P, good.sum()
if __name__ == '__main__':
    fs = sorted(glob.glob(sys.argv[1]+'/*.npz'))
    with Pool(4) as pool: R = pool.map(one, fs)
    np.savez_compressed(sys.argv[2], rec=[r[0] for r in R], P=np.array([r[1] for r in R], 'f4'), ngood=[r[2] for r in R], xyz=XYZ, scalp=SCALP, bands=list(BANDS))
    print(len(R), 'recordings; scalp channels', SCALP.sum(), '; good channels min/median', min(r[2] for r in R), np.median([r[2] for r in R]))
