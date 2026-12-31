import json,sys
from ana2 import session
from multiprocessing import Pool
ks=open('ks.txt').read().split()
if __name__=='__main__':
    with Pool(4) as p: R=p.map(session,ks,chunksize=1)
    json.dump(R,open('res.json','w'))
