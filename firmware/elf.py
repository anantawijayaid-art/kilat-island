
import struct
def muat(p):
    b=open(p,'rb').read();ph,sh=struct.unpack_from('<II',b,28);pes,pn,ses,sn,_=struct.unpack_from('<HHHHH',b,42);seg=[];sym={}
    for i in range(pn):
        t,off,va,pa,fs,ms,fl,al=struct.unpack_from('<8I',b,ph+i*pes)
        if t==1:seg.append((va,b[off:off+fs],ms,fl))
    S=[struct.unpack_from('<10I',b,sh+i*ses) for i in range(sn)]
    for s in S:
        if s[1]==2:
            st=S[s[6]]
            for k in range(0,s[5],16):
                n,v,sz,inf,o,x=struct.unpack_from('<IIIBBH',b,s[4]+k)
                if n:e=b.index(b'\0',st[4]+n);sym[b[st[4]+n:e].decode()]=v
    return sym,seg
