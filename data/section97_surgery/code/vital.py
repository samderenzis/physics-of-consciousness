"""Read chosen tracks from a VitalDB .vital file. Written for this task from the published format."""
import gzip, struct
import numpy as np
FMT={1:('f',4,'<f4'),2:('d',8,'<f8'),3:('b',1,'i1'),4:('B',1,'u1'),5:('h',2,'<i2'),6:('H',2,'<u2'),7:('i',4,'<i4'),8:('I',4,'<u4')}
def read(path, want=None, wave_want=None):
    """Return {name: (times, values)} for numbers and {name: (rate, [(t0, samples)])} for waves."""
    b=gzip.open(path,'rb').read()
    if b[:4]!=b'VITA': raise ValueError('not a vital file')
    pos=10+struct.unpack_from('<H',b,8)[0]
    dev={0:''}; trk={}; num={}; wav={}; text={}; n=len(b)
    def s(p):
        l=struct.unpack_from('<I',b,p)[0]; return b[p+4:p+4+l].decode('utf8','replace'), p+4+l
    while pos+5<=n:
        typ,dl=struct.unpack_from('<bI',b,pos); p=pos+5; end=p+dl; pos=end
        if end>n: break
        if typ==9:
            did=struct.unpack_from('<I',b,p)[0]; t,q=s(p+4); nm,q=s(q); dev[did]=nm or t
        elif typ==0:
            tid,ty,fm=struct.unpack_from('<HBB',b,p); nm,q=s(p+4)
            srate=0.;gain=1.;off=0.;did=0
            try:
                u,q=s(q); q+=12; srate=struct.unpack_from('<f',b,q)[0]; q+=4
                gain,off=struct.unpack_from('<dd',b,q); q+=17
                did=struct.unpack_from('<I',b,q)[0]
            except struct.error: pass
            full=(dev.get(did,'')+'/' if dev.get(did,'') else '')+nm
            trk[tid]=(ty,fm,full,srate,gain,off)
        elif typ==1:
            il,dt,tid=struct.unpack_from('<HdH',b,p)
            if tid not in trk: continue
            ty,fm,full,sr,gain,off=trk[tid]; q=p+2+il
            if ty==1:
                if wave_want is None or full not in wave_want: continue
                c=struct.unpack_from('<I',b,q)[0]
                wav.setdefault(full,(sr,[]))[1].append((dt,np.frombuffer(b,FMT[fm][2],c,q+4).astype(np.float32)*gain+off))
            elif ty==2:
                if want is not None and full not in want: continue
                num.setdefault(full,[]).append((dt,struct.unpack_from('<'+FMT[fm][0],b,q)[0]))
            elif ty==5:
                st,_=s(q+4); text.setdefault(full,[]).append((dt,st))
    num={k:tuple(np.array(v).T) for k,v in num.items()}
    return num,wav,text,{v[2]:v for v in trk.values()}
