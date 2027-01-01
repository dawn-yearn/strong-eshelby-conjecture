"""Direct rational recurrence for the nonlinear map of the harmonic moments.

This small reference implementation keeps every angular degree at each node.
A node alpha is the list of powers of independent input harmonics (l,m).
The radial profile is s=log(1/R). U and V use shifts 2 and 4 respectively.
"""
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import factorial

def sub(a,b):
    return tuple(x-y for x,y in zip(a,b))

def indices(maxima,N):
    for n in range(1,N+1):
        for a in product(*(range(min(x,n)+1) for x in maxima)):
            if sum(a)==n:yield a

def spinshape(I,modes):
    m=sum(i*t for i,(l,t) in zip(I,modes))
    L=sum(i*l for i,(l,t) in zip(I,modes))
    return m,(L-m)%2,(L-abs(m))//2

def angular(a,b,p,q):
    """Cylindrical coefficient vectors, with p,q pairs (spin,odd)."""
    m,e=p
    n,f=q
    shift=(abs(m)+abs(n)-abs(m+n))//2
    l=len(a)+len(b)-1+shift+e*f
    V=[0]*l
    for i,u in enumerate(a):
        if u:
            for j,v in enumerate(b):
                V[i+j+shift]+=u*v
    if e*f:
        for j in reversed(range(1,l)):V[j]-=V[j-1]
    return V

@cache
def eig(m,e,i):
    """Coefficients of w^m t^e P_i(w wbar), monic at degree i."""
    l=abs(m)+e+2*i
    t=[0]*i+[1]
    for r in reversed(range(1,i+1)):
        j=abs(m)+e+2*r-2
        t[r-1]=-F(4*r*(abs(m)+r),l*(l+1)-j*(j+1))*t[r]
    return tuple(t)

def project(v,m,e):
    a=v.copy()
    for i in reversed(range(len(a))):
        if a[i]:
            for j,t in enumerate(eig(m,e,i)[:-1]):a[j]-=a[i]*t
    return a

def expand(v,m,e):
    a=[0]*len(v)
    for i,x in enumerate(v):
        if x:
            for j,t in enumerate(eig(m,e,i)):a[j]+=x*t
    return a

def solve(modes,maxima,N,source=None):
    """Optional source supplies a linear combination at first order."""
    S={}
    V={}
    for I in indices(maxima,N):
        n=sum(I)
        m,e,H=spinshape(I,modes)
        if n==1:
            U=[0]*H+[1] if source is None else source[I.index(1)]
            S[I]=[None,expand(U,m,e)]
            V[I]=U
            continue
        powers=[[0]*(H+1) for _ in range(n+1)]
        for beta in product(*(range(i+1) for i in I)):
            nb=sum(beta)
            if not nb or nb==n:continue
            gamma=sub(I,beta)
            a=S[beta][1]
            j=spinshape(beta,modes)[:2]
            k=spinshape(gamma,modes)[:2]
            for r,b in enumerate(S[gamma][1:],2):
                t=angular(a,b,j,k)
                for u,x in enumerate(t):powers[r][u]+=x
        P=[None,None]+[project(v,m,e) for v in powers[2:]]
        h=[0]*(H+1)
        v=[0]*(H+1)
        for i in range(H+1):
            l=abs(m)+e+2*i
            for k in range(2,n+1):
                x=P[k][i]*F(1,factorial(k))
                h[i]-=x*(l-2)**(k-1)
                v[i]+=x*(l-4)**(k-1)
            v[i]+=h[i]
        powers[1]=expand(h,m,e)
        S[I]=powers
        V[I]=v
    return S,V

if __name__=='__main__':
    import sys
    m=int(sys.argv[1])
    n=int(sys.argv[2])
    modes=[(m,m),(m,-m)]
    S,V=solve(modes,[n,n],n)
    for I,v in V.items():
        if I[0]<I[1]:continue
        print(I,'top',*[str(x) for x in v[-1:-4:-1]],'bottom',*[str(x) for x in v[:4]])
