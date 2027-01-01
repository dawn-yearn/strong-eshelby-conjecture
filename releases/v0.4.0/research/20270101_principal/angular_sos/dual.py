"""Integer checks of a separating functional for degree-four angular SOS.

The proposal uses SVD, fixed-point projections and pivoted QR. Verification
uses arbitrary precision integers. LAPACK inverse proposes a witness verified
with integers before use. All large arrays are local to this small check.
"""
import json
import sys
import math
from pathlib import Path
import numpy as np
from moments import Model
from fractions import Fraction as F

file=Path(__file__).with_name('dual8.json')


def system(m,exps):
    # Real, rotation and reflection invariant moment coefficients.
    cols=m.invariant(4)
    idx={I:i for i,I in enumerate(cols)}
    def wt(I):
        return 1<<sum(exps[i] for i in I)
    assert all(exps[i]==exps[m.j[i]] for i in range(m.n))
    assert min(exps)>=0
    # Remove one redundant product for each spin via
    # Re(conj(C_{2,m}^0) C_{2,m}^1) = Re(conj(C_{2,m}^1) C_{2,m}^0).
    keys=set()
    for s in range(6):
        A,B=m.rows(2,s)
        assert A and B
        J=m.conj(min(B))
        if s==0:
            J=m.orbit(J)
            assert B[J] == B[m.conj(J)]
        else: assert B[m.conj(J)]
        keys.add((2,s,0,J))
    rows=[]
    for k,r in m.ideal(4):
        if k in keys:
            keys.remove(k)
            continue
        a={idx[I]:b*wt(I) for I,b in r.items() if b}
        g=math.gcd(*a.values())
        rows.append({i:z//g for i,z in a.items()})
    assert not keys
    return cols,rows,idx,wt


def propose():
    import scipy.linalg as la
    from gram import Cone
    m=Model(8)
    K=Cone(m)
    x=K.id.copy()
    # Run a few more steps after the first separation for more margin.
    for i in range(900):
        p=K.psd(x)
        x+=1.65*(K.relax(2*p-x)-p)
        if i%100==99: x=K.trim(x)
    dual=K.trim(K.subspace(x)-x)
    print('search',K.interval(dual))
    # Replace harmonic normalization by an exact integer variable scale.
    e=[round(math.log2(a)) for a in m.ns]
    exps=[z-min(e) for z in e]
    cols,rows,idx,wt=system(m,exps)
    B=matrix(cols,rows)
    y=np.zeros(len(cols))
    vals=K.coeff(dual)/K.sqrtcnt
    for I,i in K.idx.items():
        if i<K.count:
            y[idx[I]]=vals[i]*m.scale(I)*(1<<(-4*min(e)))/wt(I)
    loose=[idx[I] for I in cols if m.grade(I)==1]
    y[loose]=np.linalg.lstsq(B[:,loose],-B@y,rcond=1e-11)[0]
    piv=[int(i) for i in la.qr(B,mode='economic',pivoting=True)[2][:len(rows)]]
    A=B[:,piv]
    print('raw residual, condition',np.linalg.norm(B@y,np.inf),np.linalg.cond(A,np.inf))
    y[piv]-=np.linalg.solve(A,B@y)
    y/=np.linalg.norm(y,np.inf)
    print('corrected residual',np.linalg.norm(B@y,np.inf))
    obj=dict(exps=exps,piv=piv,y=[round(float(a)*(1<<48)) for a in y])
    file.write_text(json.dumps(obj,separators=(',',':'))+'\n',encoding='ascii')


def matrix(cols,rows):
    B=np.zeros((len(rows),len(cols)))
    for r,a in enumerate(rows):
        den=max(map(abs,a.values()))
        for j,c in a.items(): B[r,j]=c/den
    return B


def bareiss(A):
    """Strict positivity by Sylvester's criterion on exact integer matrices."""
    n=len(A)
    prev=1
    for i in range(n):
        p=A[i][i]
        assert p>0,(n,i,p)
        for j in range(i+1,n):
            for k in range(j,n):
                q,r=divmod(A[j][k]*p-A[i][j]*A[i][k],prev)
                assert not r
                A[j][k]=q
        prev=p


def verify():
    obj=json.loads(file.read_text(encoding='ascii'))
    m=Model(8)
    cols,rows,idx,wt=system(m,obj['exps'])
    piv,y=obj['piv'],obj['y']
    assert len(piv)==len(rows)==len(set(piv)) and min(piv)>=0 and max(piv)<len(cols)
    assert len(y)==len(cols) and all(type(a) is int for a in y)
    print('columns, independent rows',len(cols),len(rows))
    # Construct a candidate approximate right inverse and verify it, quantized.
    den=1<<44
    inv=np.linalg.inv(matrix(cols,rows)[:,piv])
    J=[[round(float(b)*den) for b in a] for a in inv]
    norm=F(max(sum(map(abs,a)) for a in J),den)
    pos={i:j for j,i in enumerate(piv)}
    err=F(0)
    res=F(0)
    for r,a in enumerate(rows):
        d=max(map(abs,a.values()))
        v=[0]*len(rows)
        v[r]=-d*den
        for i,c in a.items():
            if i not in pos: continue
            v=[x+c*b for x,b in zip(v,J[pos[i]])]
        err=max(err,F(sum(map(abs,v)),den*d))
        res=max(res,F(abs(sum(c*y[i] for i,c in a.items())),d))
    print('inverse norm, relative error, residual (display only)',*(float(a) for a in (norm,err,res)))
    assert err<1
    delta=math.ceil(norm*res/(1-err))
    print('integer coordinate error bound',delta)
    # Y on each quadratic block is positive definite modulo actual quadratic rows.
    # Give those rows an arbitrary positive weight. The denominator is cleared.
    for s,L in sorted(m.monomials(2).items()):
        if s<0: continue
        L=[I for I in L if m.grade(I)>0]
        if not L: continue
        n=len(L)
        A=[[y[idx[m.orbit(tuple(sorted(m.conj(I)+J)))]]-(n*delta if i==j else 0)
           for i,I in enumerate(L)] for j,J in enumerate(L)]
        assert all(A[i][j]==A[j][i] for i in range(n) for j in range(n))
        if s<=5:
            factor=1
            for r in m.rows(2,s):
                v=[r.get(I,0)*wt(I) for I in L]
                assert all(m.grade(I)>0 for I in r)
                M=max(map(abs,v))**2
                A=[[a*M+(1<<48)*factor*v[i]*v[j] for i,a in enumerate(row)] for j,row in enumerate(A)]
                factor*=M
        bareiss(A)
        print('strict',s,n)
    print('verified')


if __name__=='__main__':
    if '--propose' in sys.argv: propose()
    verify()
