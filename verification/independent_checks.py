#!/usr/bin/env python3
"""Independent small-instance and fixed-width arithmetic checks for replay kernels."""
from pathlib import Path
from fractions import Fraction
from itertools import product
import ctypes as C
import argparse
import json
import random
import struct
import subprocess
import tempfile
import time

if not __debug__:
    raise RuntimeError('Run with assertions enabled; omit -O and -OO.')

ROOT=None
R=random.Random(20261207)
MASK=(1<<64)-1

def build(source,tmp,name,extra=''):
    p=Path(tmp)/(name+'.c')
    p.write_text('#include "'+str(source)+'"\n'+extra)
    so=Path(tmp)/(name+'.so')
    subprocess.run(['cc','-O2','-std=c11','-shared','-fPIC',str(p),'-o',str(so)],check=True)
    return C.CDLL(str(so))

def height(code,n):
    h=[0]
    for j in range(n-1,-1,-1): h.append(h[-1]+1-2*((code>>j)&1))
    return h

def direct_B8(a,b,n):
    x,y=height(a,n),height(b,n)
    hit=[]; missing=[]
    # Corresponds to 2+x+y, 2-x+y, 2+x-y, 2-x-y.
    for sx,sy in ((1,1),(-1,1),(1,-1),(-1,-1)):
        t=next((t for t in range(1,n+1) if 2+sx*x[t]+sy*y[t]==0),None)
        if t is None: missing.append((sx,sy))
        else: hit.append(t)
    assert len(missing)<=2
    total=Fraction(sum(hit))
    if len(missing)==1:
        sx,sy=missing[0];total+=n+Fraction(2+sx*x[n]+sy*y[n],2)
    elif len(missing)==2:
        d,e=2+x[n],abs(y[n]);assert d>e
        total+=2*n+Fraction(3*d-e,2)
    value=2*total;assert value.denominator==1
    return int(value)

def direct_C2(a,b,n):
    if a==b:return 2*n
    x,y=height(a,n),height(b,n);ans=0
    for g0 in (-2,2):
        t=next((t for t in range(1,n+1) if g0+x[t]-y[t]==0),None)
        ans+=t if t is not None else n+abs(g0+x[n]-y[n])//2
    return ans

def upper_ref(law):
    Z=sum(w for code,L,w in law);A=B=0
    heights={ (code,L):height(code,L) for code,L,w in law}
    for (a,L,wa),(b,M,wb) in product(law,repeat=2):
        x,y=heights[a,L],heights[b,M]
        for s,tau in product((-1,1),repeat=2):
            meet=next((t for t in range(1,min(L,M)+1) if s*x[t]==2+tau*y[t]),None)
            if meet is not None:A+=wa*wb*meet
            else:
                if L!=M or 2+tau*y[L]-s*x[L]!=2:return None
                A+=wa*wb*L;B+=wa*wb
    return Z,A,B

def main():
    global ROOT
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--certificate-root", "--certificates", dest="certificate_root", type=Path, required=True, help="Extracted Rendezvous_Exact_Certificates directory")
    ROOT=parser.parse_args().certificate_root.resolve()
    start=time.monotonic();counts={}
    with tempfile.TemporaryDirectory(prefix='rv-independent-') as tmp:
        lib=build(ROOT/'upper/trajectory_kernel.c',tmp,'upper',
          '\nint check_product(uint64_t out[4], uint64_t a0, uint64_t a1, uint64_t b0, uint64_t b1) {return add_product(out, (U128)a0|((U128)a1<<64), (U128)b0|((U128)b1<<64));}\n')
        f=lib.check_product;f.argtypes=[C.POINTER(C.c_uint64)]+[C.c_uint64]*4;f.restype=C.c_int
        edge=[0,1,(1<<32)-1,1<<32,(1<<64)-1,1<<64,(1<<64)+1,(1<<96)-1,1<<96,(1<<127)-1,1<<127,(1<<128)-1]
        cases=[(a,b,o) for a,b in product(edge,repeat=2) for o in (0,(1<<256)-1)]
        cases.extend((R.getrandbits(128),R.getrandbits(128),R.getrandbits(256)) for _ in range(2000))
        for a,b,o in cases:
            out=(C.c_uint64*4)(*[(o>>(64*i))&MASK for i in range(4)])
            overflow=f(out,a&MASK,a>>64,b&MASK,b>>64);actual=sum(int(out[i])<<(64*i) for i in range(4));expected=o+a*b
            assert actual==expected% (1<<256) and bool(overflow)==(expected >= 1<<256)
        counts['uint256_accumulation_cases']=len(cases)
        fn=lib.verify_trajectory_law
        fn.argtypes=[C.c_void_p,C.c_uint64,C.c_int,C.c_uint64,C.POINTER(C.c_uint64),C.POINTER(C.c_uint64)]
        fn.restype=C.c_int
        laws=[]
        for n in (2,4,6,8):
            bridge=[(c,n,R.randrange(1,100)) for c in range(1<<(n-1)) if height(c,n)[-1]==0]
            laws.append(bridge)
        laws.extend([[(3,3,1)],[(0,1,1)],[(3,3,1),(2,3,2)],[(1,2,1),(0,3,2)]])
        for _ in range(100):
            n=R.randrange(2,9);leaves=[(0,1)]
            for depth in range(1,n):
                new=[]
                for c,L in leaves:
                    if L==depth and R.random()<0.8:new.extend([(2*c,L+1),(2*c+1,L+1)])
                    else:new.append((c,L))
                leaves=new
            laws.append([(c,L,R.randrange(1,1<<50)) for c,L in leaves])
        for _ in range(60):
            n=R.choice((2,4,6,8))
            bridge=[c for c in range(1<<(n-1)) if height(c,n)[-1]==0]
            subset=R.sample(bridge,R.randrange(1,min(20,len(bridge))+1))
            laws.append([(c,n,1+R.getrandbits(120)) for c in subset])
        successes=0; failures=0
        for law in laws:
            H=max(L for c,L,w in law);law=sorted(law,key=lambda v:v[0]<<(H-v[1]))
            records=b''.join(struct.pack('<QBQQ',c<<(H-L),L,w&MASK,w>>64) for c,L,w in law)
            out=(C.c_uint64*24)();hist=(C.c_uint64*64)();ptr=C.cast(C.c_char_p(records),C.c_void_p)
            rc=fn(ptr,len(law),H,100000,out,hist);ref=upper_ref(law)
            if ref is None:assert rc in (21,22),(law,rc);failures+=1
            else:
                assert rc==0,(law,rc);successes+=1
                read=lambda lo,hi:sum(int(out[i])<<(64*(i-lo)) for i in range(lo,hi))
                assert (read(0,2),read(2,6),read(6,10))==ref
        counts.update(upper_direct_laws=len(laws),upper_valid_laws=successes,upper_invalid_laws=failures)
        lower=build(ROOT/'lower/kernel.c',tmp,'lower');tight=lower.tight8
        tight.argtypes=[C.c_int,C.c_int,C.POINTER(C.c_int32),C.POINTER(C.c_int32),C.POINTER(C.c_int16)]
        number=0
        for n in range(2,8):
            cells=[(a,a+(1<<d)) for d in range(n) for a in range(0,1<<(n-1),1<<d)]
            direct={(a,b):direct_B8(a,b,n) for a in range(1<<(n-1)) for b in range(a+1,1<<(n-1))}
            for a,e in cells:
                for b,fend in cells:
                    if e>b:continue
                    ss=(C.c_int32*2)(a,b);ee=(C.c_int32*2)(e,fend);out=(C.c_int16*4)()
                    tight(n,2,ss,ee,out)
                    expected=min(direct[u,v] for u in range(a,e) for v in range(b,fend))
                    assert out[1]==expected,(n,a,e,b,fend,out[1],expected)
                    number+=1
        counts['complete_small_lower_cell_pairs']=number
        directed=build(ROOT/'directed/directed18_corners.c',tmp,'directed');pc=directed.parity_costs
        pc.argtypes=[C.c_int,C.c_int,C.POINTER(C.c_int32),C.POINTER(C.c_int32),C.POINTER(C.c_uint8),C.POINTER(C.c_uint8)]
        comparisons=0
        for n in range(1,9):
            full=(1<<n)-1
            for _ in range(10):
                cells=[(0,1<<(n-1))]
                for d in range(n-1):
                    new=[]
                    for a,b in cells:
                        if b-a>1 and R.random()<0.7:mid=(a+b)//2;new.extend([(a,mid),(mid,b)])
                        else:new.append((a,b))
                    cells=new
                m=len(cells);ss=(C.c_int32*m)(*[a for a,b in cells]);ee=(C.c_int32*m)(*[b for a,b in cells]);same=(C.c_uint8*(m*m))();cross=(C.c_uint8*(m*m))()
                pc(n,m,ss,ee,same,cross)
                for i,(a,e) in enumerate(cells):
                    for j,(b,fend) in enumerate(cells):
                        if i<j:
                            want=min(direct_C2(u,v,n) for u in range(a,e) for v in range(b,fend));assert same[i*m+j]==want;comparisons+=1
                        want=min(direct_C2(u,full-v,n) for u in range(a,e) for v in range(b,fend));assert cross[i*m+j]==want;comparisons+=1
        counts['small_directed_cell_comparisons']=comparisons
    report={'status':'PASS','checks':counts,'seed':20261207,'seconds':time.monotonic()-start,
      'scope':'Independent exact small-instance comparisons and multiword accumulation boundaries; supplements the complete replay, not a replacement.'}
    (Path(__file__).with_name('independent_checks.json')).write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))
if __name__=='__main__':main()
