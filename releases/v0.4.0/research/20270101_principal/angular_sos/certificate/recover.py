"""Turn a search state into an untrusted integer witness for check.py."""
from pathlib import Path
import argparse
import sys
import math
import gzip
import json
from collections import defaultdict
from fractions import Fraction
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from campaign import Fast,Lift,Scheme,restore,signature,multiplicity

VAR=48
MULT=210
FAC=45

def eliminate(low,trial):
    """Project onto exact nullspace. Rounding is allowed anywhere except a pivot."""
    pivots={}
    for data in sorted(low.values(),key=len):
        row={i:Fraction(a) for i,a in data.items() if a}
        while row:
            j=min(row,key=lambda i:(i not in pivots,abs(row[i]),i))
            if j not in pivots:
                p=row.pop(j)
                pivots[j]={i:-a/p for i,a in row.items()}
                break
            c=row.pop(j)
            for i,a in pivots[j].items():
                row[i]=row.get(i,0)+c*a
                if not row[i]: del row[i]
    for j in reversed(pivots):
        trial[j]=sum(a*trial[i] for i,a in pivots[j].items())
    assert all(sum(a*trial[i] for i,a in data.items())==0 for data in low.values())
    den=math.lcm(*(a.denominator for a in trial))
    out=[int(v*den) for v in trial]
    print('low',len(low),'rank',len(pivots),'common denominator bits',den.bit_length(),flush=True)
    return den,out


def make(kind,path,output):
    N,d=(6,4) if kind=='control' else (8,6)
    m=Fast(N,d,resonance=kind=='resonance')
    K=Lift(m,d)
    S=Scheme(K,False)
    if kind=='control':
        x=S.initial()
        for i in range(600):x,_=S.advance(x,i)
    else:
        k,x,history,digest=restore(path,signature(dict(case=kind,steps=48000)),S)
        print('input',kind,k,digest,history[-1],flush=True)
    G,b,_=S.point(x)
    print(S.report(x,0),flush=True)
    low=defaultdict(dict)
    for j,(key,row) in enumerate(m.ideal(d)):
        assert key==K.keys[j]
        for I,v in row.items():
            if m.grade(I)<2: low[I][j]=v
    mult=[round(math.ldexp(float(a*t),MULT)) for a,t in zip(b,K.scale)]
    den,mult=eliminate(low,mult)
    scales=[round(math.ldexp(float(v),VAR)) for v in K.factor]
    assert min(scales)>0
    factors=[]
    gap=.125
    for s,M in K.blocks(G):
        n=len(M)
        if not n:continue
        R=np.linalg.cholesky((M+M.T)*.5-gap*np.eye(n))
        C=[]
        diag=[]
        for i,I in enumerate(K.spins[s]):
            weight=math.sqrt((2 if s else 1)*multiplicity(I))
            weight*=math.prod(scales[u]/(2**VAR*K.factor[u]) for u in I)
            C.append([round(math.ldexp(weight*float(r),FAC)) for r in R[i,:i+1]])
            diag.append(round(math.ldexp(gap*weight*weight,2*FAC)))
        factors.append([s,C,diag])
    obj=dict(kind=kind,scales=scales,coefficients=mult,
             divisor=den*2**(MULT+d*VAR-2*FAC),blocks=factors)
    with gzip.GzipFile(str(output),'wb',compresslevel=6,mtime=0) as f:
        f.write(json.dumps(obj,separators=(',',':')).encode('ascii'))
    print('written',output,output.stat().st_size,'bytes')


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('kind',choices=('control','free','resonance'))
    p.add_argument('output',type=Path)
    p.add_argument('--folder',type=Path)
    a=p.parse_args()
    make(a.kind,a.folder,a.output)
