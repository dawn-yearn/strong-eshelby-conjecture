"""Independent small cross-checks and exact Hankel falsification. Local only."""
from hashlib import sha256
import json
from fractions import Fraction as F
from math import prod
import formal
import transform as tr
import observables as o

cases=[(-5,4,-1,0,2,-2),(-4,4,-1,1,0,0),(-3,-3,-3,3,3,3),(-6,4,3,-2,-1),
       (-3,5,3,-7),(-4,-3,0,1,1,2,3),(-7,-3,5,5),(-8,-8,5,6,7)]
def compare():
    S=tr.solve(tr.closure([tuple(sorted(I)) for I in cases]))
    tables=[]
    for J in cases:
        I=tuple(sorted(J))
        labels=sorted(set(I))
        a=tuple(I.count(l) for l in labels)
        q=formal.solve([(max(2,abs(l)),l) for l in labels],a,len(I))[1][a]
        assert tuple(q)==tr.rational(I,S[tr.canon(I)])
        tables.append([str(x) for x in q])
    h=sha256((json.dumps(tables,sort_keys=True,separators=(',',':'))+'\n').encode()).hexdigest()
    print('ordinary Taylor rows at eight independent multidegrees',h,flush=True)
    assert h=='6eda6d19959e3b7493c1056dc91456ca72a4c0dd470a37ee5b045327a697b349'

def gaussian(A):
    M=[row.copy() for row in A]
    out=[]
    for i,row in enumerate(M):
        u=row[i]
        out.append(u)
        for q in M[i+1:]:
            a=q[i]/u
            for k in range(i,len(q)):
                q[k]-=row[k]*a
    return out

def check(law):
    cfg=dict(type='family',r=3,zonal=0,law=law,order=30)
    S,X,c,keep=o.project(cfg)
    if law=='branch':
        assert not any(o.all_residuals(S,X,c,cfg).values())
    Y=[-tr.rational(I,S[I])[3] for I in [(-3,)*j+(3,)*j for j in range(1,16)]]
    assert min(Y)>0
    A=[Y[i:i+8] for i in range(8)]
    y=gaussian(A)
    s=''.join(o.sgn(v) for v in y)
    assert s=='+++++++-' and o.interval_pivots(A)[0]==s
    sign,prec=o.interval_pivots(A)
    print(law,s,'interval bits',prec,'pivots approx',[float(q) for q in y])
    print('rational series in signed hex pairs',[[hex(q.numerator),hex(q.denominator)] for q in Y])
    print('last pivot bit lengths',abs(y[-1].numerator).bit_length(), y[-1].denominator.bit_length(),flush=True)

if __name__=='__main__':
    compare()
    for law in ('raw','branch'):check(law)
    print('PASS')
