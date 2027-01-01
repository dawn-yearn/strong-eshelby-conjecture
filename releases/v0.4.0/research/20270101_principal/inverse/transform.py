"""Exact harmonic inversion at a sphere. Pure Python, no quadrature.

An input label m with |m|>=2 means w^m or its conjugate. The labels
1,-1 mean wt and its conjugate. Zero means u-2/3, u=w*wbar. All three
are degree two. A sorted tuple of signed labels identifies a derivative
in Newtonian moment coordinates, with repeated labels permitted.

At a node I the raw arrays A[k-1] contain the cylindrical coefficients
of d_I(s^k/k!) with s=log(1/R). V is in the monic harmonic basis.
All integers use common denominator den per node. No degree-drop,
positivity or other discovery hypothesis is assumed by the recurrence.
"""
from collections import Counter
from functools import lru_cache
from fractions import Fraction as F
from itertools import product
from math import comb, factorial, gcd, lcm, prod
from time import monotonic

def demand(ok,msg):
    if not ok:raise ValueError(msg)

def shape(I):
    L=sum(max(abs(x),2) for x in I)
    m=sum(I)
    return m,(L-m)%2,(L-abs(m))//2

def canon(I):
    J=tuple(-x for x in reversed(I))
    return min(I,J)

def fact(I):
    return prod(factorial(n) for n in Counter(I).values())

def split(I):
    """Leibniz on one distinguished occurrence, then on all others."""
    counts=Counter(I)
    a=min(counts,key=lambda x:(counts[x],-abs(x),x))
    counts[a]-=1
    keys=tuple(counts)
    counts=tuple(counts[k] for k in keys)
    for Ns in product(*(range(c+1) for c in counts)):
        if Ns==counts:continue
        b=tuple(x for j,x in enumerate(keys) for _ in range(Ns[j]+int(x==a)))
        c=tuple(x for j,x in enumerate(keys) for _ in range(counts[j]-Ns[j]))
        yield b,c,prod(comb(i,j) for i,j in zip(counts,Ns))

def clear(rows):
    d=lcm(*(x.denominator for row in rows for x in row))
    return d,tuple(tuple(x.numerator*(d//x.denominator) for x in row) for row in rows)

@lru_cache(72)
def matrices(m,e,H):
    """Both integer triangular basis changes, with separate denominators.

    Derive each from -Delta_sphere acting on monomials. Rows are ordered
    by the output index, and only entries j>=i are stored.
    """
    l=m+e
    eig=[(l+2*i)*(l+2*i+1) for i in range(H+1)]
    p=[[1] for _ in range(H+1)]
    b=[[1] for _ in range(H+1)]
    for i in range(H+1):
        x=1
        for j in range(i+1,H+1):
            x*=F(4*j*(m+j),eig[j]-eig[i])
            p[i].append(x)
        x=1
        for j in reversed(range(i)):
            x*=-F(4*(j+1)*(m+j+1),eig[i]-eig[j])
            b[j].append(x)
    return clear(p),clear(b)

def matvec(A,x):
    return [sum(a*b for a,b in zip(row,x[i:])) for i,row in enumerate(A)]

def solve_node(I,S,beat=lambda:None):
    beat()
    n=len(I)
    if n==1:
        if I[0]==0:
            return 3,[[-2,3]],[0,3]
        return 1,[[1]],[1]
    m,e,H=shape(I)
    D=1
    pieces=[]
    for r,(J,K,f) in enumerate(split(I)):
        if not r%64:beat()
        j,b,_=shape(J)
        k,c,_=shape(K)
        u,A,_=S[canon(J)]
        v,B,_=S[canon(K)]
        sh=(abs(j)+abs(k)-abs(m))//2
        D=lcm(D,u*v)
        pieces.append((u*v,f,A[0],B,sh,b*c))
    powers=[[0]*(H+1) for _ in range(n)]
    for r,(a,f,h,B,sh,odd) in enumerate(pieces):
        if not r%12:beat()
        mult=f*(D//a)
        if odd:
            h=[h[0]]+[x-y for x,y in zip(h[1:],h)]+[-h[-1]]
        hc=[(i+sh,x*mult) for i,x in enumerate(h) if x]
        for k,t in enumerate(B,1):
            if len(t)>16 or len(h)>16:beat()
            v=powers[k]
            for i,u in hc:
                if len(t)>48 and i%8==0:beat()
                for j,y in enumerate(t):
                    if y:v[i+j]+=u*y
    beat()
    (a,P),(b,Q)=matrices(abs(m),e,H)
    beat()
    # Accumulate both rows before recovering the new term in s.
    A=[0]*(H+1)
    V=[0]*(H+1)
    for r,g in enumerate(powers[1:],1):
        if not r%4:beat()
        for i,y in enumerate(matvec(P,g)):
            l=abs(m)+e+2*i
            A[i]-=(l-2)**r*y
            V[i]+=(l-4)**r*y
    V=[b*(x+y) for x,y in zip(A,V)]
    powers[0]=matvec(Q,A)
    M=a*b
    for row in powers[1:]:
        for i in range(H+1):row[i]*=M
    D*=M
    common=gcd(D,*V,*(gcd(*row) for row in powers))
    if common>1:
        D//=common
        V=[x//common for x in V]
        for row in powers:
            for i in range(H+1):row[i]//=common
    return D,powers,V

def rational(I,item):
    D,A,V=item
    den=D*fact(I)
    return tuple(F(x,den) for x in V)

def down(I):
    counts=Counter(I)
    for p in product(*(range(i+1) for i in counts.values())):
        if any(p):yield canon(tuple(x for x,j in zip(counts,p) for _ in range(j)))

def closure(target):
    return sorted({J for I in target for J in down(I)},key=lambda I:(len(I),I))

def solve(nodes,beat=lambda:None,consume=lambda I,v:None):
    store={}
    for I in nodes:
        store[I]=solve_node(I,store,beat)
        consume(I,store[I])
    return store

def parts(n,lo=3):
    if n==0:yield ()
    for i in range(lo,n+1):
        for a in parts(n-i,i):yield (i,)+a

def sectoral(P,Q):
    return tuple(-x for x in reversed(Q))+tuple(P)

def mixed(N,lo=3):
    A=[a for n in range(N+1) for a in parts(n,lo)]
    return sorted({canon(sectoral(a,b)) for i,a in enumerate(A) for b in A[:i+1]
                   if a or b},key=lambda I:(len(I),I))

def runner(name,N,k):
    import tracemalloc
    import psutil
    proc=psutil.Process()
    start=monotonic()
    if name=='all':nodes=mixed(N,k)
    elif name=='pair':
        nodes=sorted({canon((-k,)*i+(k,)*j) for i in range(N+1)
                      for j in range(N-i+1) if i+j},key=lambda I:(len(I),I))
    elif name=='row':nodes=closure([(-N,)+a for a in parts(N,k)])
    else:raise ValueError(name)
    print('nodes',len(nodes),'seconds',monotonic()-start,flush=True)
    last=[0]
    maxima=[0,0,0,0]
    def audit(I,item):
        D,A,V=item
        m,e,H=shape(I)
        if len(I)>1:
            demand(not any(v and i>H+2-len(I) for i,v in enumerate(V)),'degree')
            maxima[0]+=sum(v*(-1)**len(I)>0 for v in V)
        maxima[1]=max(D.bit_length(),maxima[1])
        maxima[2]+=1
        maxima[3]+=len(V)
        if last[0]!=len(I):
            last[0]=len(I)
            print(len(I),maxima,'elapsed',round(monotonic()-start,3),
                  'MiB',round(proc.memory_info().rss/2**20,2),flush=True)
    S=solve(nodes,consume=audit)
    print('end',maxima,round(monotonic()-start,3),round(proc.memory_info().rss/2**20,2))

if __name__=='__main__':
    import sys
    runner(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]))
