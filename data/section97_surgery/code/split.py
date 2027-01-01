"""Split people (not cases) into a small building set and a sealed set, before any result. usage: split.py clinical.csv OUTDIR"""
import csv,sys,hashlib
rows=list(csv.DictReader(open(sys.argv[1],encoding='utf-8-sig')))
dev,test=[],[]
for r in rows:
    if r['ane_type']!='General': continue
    h=int(hashlib.sha256(('tipping-2026-12-31:'+r['subjectid']).encode()).hexdigest(),16)%100
    (dev if h<12 else test).append(int(r['caseid']))
open(sys.argv[2]+'/dev.txt','w').write('\n'.join(map(str,dev))); open(sys.argv[2]+'/sealed.txt','w').write('\n'.join(map(str,test)))
print(len(rows),len(dev),len(test))
