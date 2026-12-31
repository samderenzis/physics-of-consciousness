import sys,csv,numpy as np
from eight import load; from walk import *
P=load(sys.argv[1])                    # canonical.csv, set hong_2025_ellipsoids of the public collection color-perception-datasets
D='../'
with open(D+'eight_people_steps.tsv','w') as f:
    f.write('person\tx\ty\tsxx\tsxy\tsyy\n')
    for a,(s,R) in enumerate(P.items()):
        for i in range(0,103,6):
            for j in range(0,103,6):
                S=R.S[i,j]*1e4; f.write(f'P{a+1}\t{R.x[i]:.2f}\t{R.x[j]:.2f}\t{S[0,0]:.4g}\t{S[0,1]:.4g}\t{S[1,1]:.4g}\n')
# Ennis & Zaidi, read off Figures 1 and 2 on screen (pixels to plane units); three pixels either way
rows=[]
def add(way,shape,seen): 
    for o,(dx,dy) in enumerate(seen): 
        u,v=(2331,5714) if way=='free' else (2430,5905)
        rows.append((way,shape,f'O{o+1}',round(float(np.hypot(dx/u/.045,dy/v/.0227)),2)))
add('free','diamond',[(90,88),(85,50),(13,74),(4,51)]); add('free','square',[(108,147),(29,16),(60,1),(7,17)])
add('words','diamond',[(0,2),(2,5),(0,2),(1,8)]); add('words','square',[(15,14),(6,2),(6,8),(1,2)])
import re
for l in open('mid.txt'):
    m=re.match(r'(.+?)\s+apart: square ([\d.]+)\s+diamond ([\d.]+)',l); n=m[1].strip()
    if n.startswith('sub'): n='P%d'%(list(P).index(n)+1); 
    else: n=n.replace(' ','_')
    for sh,v in(('square',m[2]),('diamond',m[3])): rows.append(('curved_ground',sh,n,v))
with open(D+'midpoint_misses.tsv','w') as f:
    f.write('way\tshape\twho\tapart\n'); [f.write('\t'.join(map(str,r))+'\n') for r in rows]
sel=lambda w:[float(r[3]) for r in rows if r[0]==w and not str(r[2]).endswith('formula')]
for w in('free','words','curved_ground'): print(w,sorted(sel(w)),'median',np.median(sel(w)))
with open(D+'turns_by_set.tsv','w') as f:
    f.write('set\tpeople\teye\tturn_0.4\tturn_0.6\tspread_0.6\tlevel_0.6\n')
    f.write('Hong and others 2026, mean\t8\tused to one grey\t3.0\t121.8\t15.0\t65\nKoenderink and others 2026, middle field\t8\tused to each colour in turn\t8.7\t20.7\t7.8\t12.8\n')
    import re
    for l in open('earlier.txt'):
        m=re.match(r'(\w+)\s+(\d+) places\s+0.4: \[\s*(-?\d+)\..*?0.6: \[\s*(-?\d+)\.',l)
        if m: f.write({'PGN':'MacAdam 1942','WRJB':'Brown and MacAdam 1949, first','DLM':'Brown and MacAdam 1949, second','GF':'Wyszecki and Fielder 1971, first','AR':'Wyszecki and Fielder 1971, second','GW':'Wyszecki and Fielder 1971, third'}[m[1]]+f'\t1\tmatching lights by hand\t{m[3]}\t{m[4]}\t\t\n')
