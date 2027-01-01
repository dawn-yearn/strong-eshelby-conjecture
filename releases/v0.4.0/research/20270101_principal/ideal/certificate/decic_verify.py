"""Prove the decic face multiplicity and real-branch condition with integer arithmetic."""
import verify as V, crossing as C
from verify import here, K
import json
from collections import Counter
import sympy as S
from chart import slots
def forms():
    return [{tuple(I):w for I,w in row} for row in json.loads((here/'axial10s0.json').read_bytes())['forms']]
def facemap(mode):
    assert mode=='axial'
    return [{k:v for k,v in A.items() if k[3]==0} for A in slots('axial')]
def verify(F):
    assert len(F)==4
    V.replay(here/'axial10s0.json',unbounded=True)
    V.verify('axial',{(2,2,8):2**256},False,unbounded=True)
    original=V.prepared
    V.prepared=facemap
    try:
        for k,P in enumerate(F):
            assert C.rev(P)=={I:-v for I,v in P.items()}
            C.mirror(P)
            print('face gradient, form',k)
            # Odd reflection covers the omitted first derivatives.
            for i in [0,1,2,6,7,8]:
                D={}
                for I,a in P.items():
                    if i in I:
                        b=list(I)
                        b.remove(i)
                        D[tuple(b)]=I.count(i)*a
                V.verify('axial',D,unbounded=True)
    finally:V.prepared=original
def minor(F,ri):
    U=slots('axial')
    r,b,h,w,c=U[0].ring.gens
    def ev(q):return int(q.subs(r,ri).subs(b,1).subs(h,0).subs(w,1).as_expr())
    X=[ev(x) for x in U];T=[ev(x.diff(h))for x in U]
    M=[]
    for D in F:
        a,k=C.gradients(D,X,T)
        M.append([a[0]-a[4],a[1]-a[3],k[2],k[1]+k[3]])
    x=S.Matrix(M).det()
    print('r',ri,'integer determinant',x)
    assert x
def main():
    F=forms()
    verify(F)
    for r in [1,2]:minor(F,r)
if __name__=='__main__':main()
