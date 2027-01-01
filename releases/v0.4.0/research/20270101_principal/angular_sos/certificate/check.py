"""Verify a homogeneous angular certificate by integer arithmetic alone.

Independent of optimizer, row generator, NumPy and SciPy. No assertion flags.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement as tuples
from math import comb, factorial, gcd, lcm, prod
from pathlib import Path
import gzip
import json
import sys

def ensure(condition,message):
    if not condition:
        raise ValueError(message)

def integers(seq):
    ensure(all(type(x) is int for x in seq),'integer required')

def primitive(v):
    d=gcd(*v)
    return tuple(x//d for x in v) if d else tuple(v)

@lru_cache(None)
def legendre(n):
    """Integer coefficients of 2^n P_n."""
    if n==0:return (1,)
    if n==1:return (0,2)
    a=(0,)+legendre(n-1)
    b=legendre(n-2)+(0,0)
    t=[2*(2*n-1)*x-4*(n-1)*y for x,y in zip(a,b)]
    ensure(not any(x%n for x in t),'Legendre recurrence')
    return tuple(x//n for x in t)

@lru_cache(None)
def h(l,r):
    v=legendre(l)
    for j in range(r):
        v=tuple(i*x for i,x in enumerate(v) if i)
    return primitive(v)

def multiply(u,v):
    b=[0]*(len(u)+len(v)-1)
    for i,a in enumerate(u):
        if a:
            for j,x in enumerate(v):
                if x:b[i+j]+=a*x
    return tuple(b)

@lru_cache(None)
def product(H):
    if not H:return (1,)
    return multiply(product(H[:-1]),h(*H[-1]))

@lru_cache(None)
def integrate(z,g):
    """Common denominator for half integral of z(t)(1-t^2)^g."""
    L=lcm(*range(1,67,2))
    ensure(len(z)+2*g<=66,'integration degree')
    return sum(a*sum((-1)**b*comb(g,b)*(L//(i+2*b+1)) for b in range(g+1))
               for i,a in enumerate(z) if not i%2 and a)

@lru_cache(None)
def rowpair(H,r,k):
    j=2*k+2
    tests=[h(j,r),h(j+2,r)] if r!=j else [(9,0,-11*(2*j+1))]
    M=sum(b for _,b in H)+r
    ensure(M%2==0,'spin parity')
    return tuple(integrate(multiply(product(H),z),M//2) for z in tests)

def check(obj):
    kind=obj['kind']
    ensure(kind in ('control','free','resonance'),'unrecognized variant')
    full=(kind=='resonance')
    N,d=(6,4) if kind=='control' else (8,6)
    level=d//2
    labels=[(l,m) for l in range(0,N+1,2) for m in range(-l,l+1)
            if not (l in (4,6) and abs(m)<=3)
            and not (full and (l,abs(m))==(6,4))]
    conjugates=[labels.index((l,-m)) for l,m in labels]
    indices=range(len(labels))
    def conj(I):return tuple(sorted(conjugates[i] for i in I))
    def orbit(I):return min(I,conj(I))
    def spin(I):return sum(labels[i][1] for i in I)
    def grade(I):return sum(labels[i][0]>2 for i in I)
    def amplitudes(I):return tuple(sorted((labels[i][0],abs(labels[i][1])) for i in I))
    scales=obj['scales']
    v=obj['coefficients']
    D=obj['divisor']
    integers(scales)
    integers(v)
    integers([D])
    ensure(len(scales)==len(labels) and min(scales)>0 and D>0,'invalid scale')
    ensure(all(scales[i]==scales[conjugates[i]] for i in indices),'asymmetric scale')
    for i,(l,r) in enumerate(labels):
        if 0<=r<=3+full:
            ensure(not any(rowpair(((l,r),),r,1)),'uncancelled linear test')
    if full:
        ensure(rowpair(((6,4),),4,1)[0]!=0,'sectoral elimination')
    low={}
    for k in range(d-1):
        table={}
        for I in tuples(indices,k):
            table.setdefault(spin(I),[]).append(I)
        low[k]=table
    A=Counter()
    pos=0
    for k in range(2,d+1):
        mmax=min(2*k+1+full,N*(d-k))
        table=[[] for r in range(mmax+1)]
        for I in tuples(indices,k):
            r=spin(I)
            if 0<=r<=mmax:table[r].append(I)
        for r,L in enumerate(table):
            Js=low[d-k].get(-r,[])
            if not Js or not L:continue
            raw=[]
            for I in L:
                a=factorial(k)//prod(factorial(x) for x in Counter(I).values())
                raw.append(tuple(a*x for x in rowpair(amplitudes(I),r,k)))
            rows=[]
            for w in zip(*raw):
                if any(w):
                    rows.append([(I,x) for I,x in zip(L,primitive(w)) if x])
            for J in Js:
                if not r and J>conj(J):continue
                for row in rows:
                    a=v[pos]
                    pos+=1
                    if not a:continue
                    for I,b in row:
                        A[orbit(tuple(sorted(I+J)))]+=a*b
        print('power',k,'cumulative multipliers',pos,'terms',len(A),flush=True)
    ensure(pos==len(v),'incorrect multiplier count')
    for I in A:
        A[I]*=prod(scales[i] for i in I)
    ensure(all(not x or grade(I)>=2 for I,x in A.items()),'low part failed')
    blocks=iter(obj['blocks'])
    side=0
    mindiag=None
    for r in range(level*N+1):
        basis=[I for I in low[level].get(r,[]) if grade(I)]
        n=len(basis)
        if not n:continue
        s,C,diag=next(blocks)
        integers([s])
        integers(diag)
        ensure(r==s and len(C)==len(diag)==n and min(diag)>0,'invalid block')
        side+=n
        mindiag=min(mindiag,min(diag)) if mindiag is not None else min(diag)
        for i,I in enumerate(basis):
            integers(C[i])
            ensure(len(C[i])==i+1,'triangular factor')
            X=conj(I)
            for j in range(i+1):
                J=basis[j]
                dot=sum(a*b for a,b in zip(C[i],C[j]))
                coeff=2*dot if j<i else dot+diag[i]
                A[orbit(tuple(sorted(X+J)))]-=D*coeff
    ensure(list(blocks)==[],'unused Gram block')
    ensure(all(not c or (len(I)==d and spin(I)==0 and grade(I)>=2)
               for I,c in A.items()),'bad remainder support')
    error=sum(abs(c) for c in A.values())
    bound=mindiag*D
    ensure(error<bound,'coefficient error exceeds available diagonal')
    print('strict certificate',kind,'degree',d,'variables',len(labels),'side',side)
    print('sum absolute residual',error)
    print('minimum diagonal times divisor',bound)
    print('floor bound/error',bound//error if error else 'exact')
    print('PASS')

if __name__=='__main__':
    for path in sys.argv[1:]:
        with gzip.open(Path(path),'rt',encoding='ascii') as f:
            check(json.load(f))
