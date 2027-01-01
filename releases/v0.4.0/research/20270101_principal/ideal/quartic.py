"""Recover the fixed-load extra quartics and prove them over the integral chart."""
from math import gcd
from functools import reduce
import numpy as np
import json,sys
from pathlib import Path
from sympy.polys.domains import ZZ
from sympy.polys.rings import ring
import kernel as K
from recover import indices,lift,validate_receipt
base=Path(__file__).resolve().parent

def obtain(m):
    J=indices('joint',4,m)
    i=[29,24][m]
    assert J[i]==[(0,6,9,11),(0,7,10,10)][m]
    sets=[]
    for p in [1009,2017,5003]:
        F=[]
        for c in (0,1,-1,2,5):
            cfg=dict(task='lift',prime=p,degree=4,mode='joint',c=[c,1],seed=374+p+13*c+23*m,limit=None,spin=m)
            d=K.kernel_block(cfg,lambda:None)
            assert d['kernel']==1
            v=validate_receipt(cfg,d)[2][0]
            F.append(np.asarray(v)*pow(int(v[i]),-1,p)%p)
        A,B,C,D,E=F
        H=np.concatenate([A, (B-C)*((p+1)//2)%p,(B+C-2*A)*((p+1)//2)%p])
        assert not np.any((H.reshape(3,-1).T@[1,2,4]-D)%p)
        assert not np.any((H.reshape(3,-1).T@[1,5,25]-E)%p)
        sets.append((p,[i],[H]))
    v,=lift(sets)
    w=np.asarray(v).reshape(3,-1)
    print('weight',m,'length',len(J),'normalization',v[i],'max',abs(w).max())
    for j,f in enumerate(w):
        print(' power',j,'contents',reduce(gcd,f),'support by B degree',
              [sum(x!=0 and sum(a>=5 for a in J[h])==k for h,x in enumerate(f)).item() for k in range(5)])
    return [[list(u),[int(h) for h in h3]] for u,h3 in zip(J,w.T) if any(h3)]

def load():
    return json.loads((base/'quartic.json').read_text())

def expand(M,U,c,p=None):
    val=U[0].ring.zero
    for I,(r,s,h) in M:
        w=r+s*c+h*c*c
        for i in I:
            w=w*U[i]
            if p is not None:w=w%p
        val+=w
    return val

def exact(forms):
    R,t,z,a,b,f,l,c=ring('t,z,a,b,f,l,c',ZZ)
    p=t*t+z*z-1
    X,Y=K.chart(t,z,a,b,f,l,c,p,False)
    U=list(X[1:6])+list(Y)
    for m,M in enumerate(forms):
        assert all(sum(K.SPIN[i] for i in I)==m for I,w in M)
        if not m:
            H={tuple(I):tuple(x) for I,x in M}
            assert all(H[tuple(sorted(int(K.FLIP[i]) for i in I))]==tuple(-u for u in x) for I,x in M)
        rem=expand(M,U,c,p)
        print('exact reduction',m,len(rem),'terms')
        assert not rem

if __name__=='__main__':
    forms=[obtain(m) for m in range(2)]
    if 'save' in sys.argv:
        (base/'quartic.json').write_text(json.dumps(forms,separators=(',',':'))+'\n')
    assert load()==forms
    exact(forms)
