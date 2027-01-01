"""Test a coupled homogeneous certificate with holomorphic word multipliers."""
import math,sys
from collections import Counter
from functools import cache
from fractions import Fraction as F
import numpy as np
from scipy.linalg import qr
import transform as tr
import observables as o

def build(N,degree,c=None,S=None):
    if S is None:S=tr.solve(tr.mixed(N))
    @cache
    def z(p,q):
        I=tr.canon(tr.sectoral(p,q))
        t=[x*(-1)**(1+len(I)) for x in tr.rational(I,S[I])]
        if c is not None and not q and len(p)==1:
            m=p[0]
            t.append(-o.slope(m)*(c-o.resonance(m)))
        return t
    @cache
    def seq(p):
        ans=[]
        for piece in tr.down(p):
            if len(piece)>degree:continue
            pref=tuple(sorted(-i for i in piece))
            R=list(p)
            for x in pref:R.remove(x)
            ans.append((pref,tuple(R)))
        return ans
    def form(p,q):
        r=Counter({((),k):v for k,v in enumerate(z(p,q)) if v and k>=3})
        for a,b in [(p,q),(q,p)]:
            for pref,tail in seq(a):
                for k,v in enumerate(z(b,tail)):
                    if v and k>=(1 if c is not None else 2):r[pref,k]+=v
        return r
    blocks=[]
    ids={}
    data=[]
    for M in range(3,N+1):
        P=sorted(tr.parts(M),key=lambda a:(len(a),a))
        blocks.append(P)
        for p in P:
            for q in P:
                r=form(p,q)
                for k in r:ids.setdefault(k,len(ids))
                data.append(r)
    A=np.zeros((len(data),len(ids)))
    for i,r in enumerate(data):
        for k,v in r.items():A[i,ids[k]]=float(v)
    shifts=[]; scale=np.ones(len(data)); a=0
    for P in blocks:
        n=len(P)
        t=slice(a,a+n*n)
        shifts.append((t,n))
        x=np.sqrt(np.diag(A[t,ids[(),3]].reshape(n,n)))
        scale[t]=np.outer(x,x).ravel()
        a+=n*n
    B=A/scale[:,None]
    factors=np.linalg.norm(B,axis=0)
    B/=factors[None,:]
    Q,R,piv=qr(B,mode='economic',pivoting=True)
    rank=sum(abs(np.diag(R))>1.e-10)
    return B,Q[:,:rank].copy(),R,piv,shifts,ids,factors,data

def proj(v,blocks):
    z=np.empty_like(v); w=[]
    for t,n in blocks:
        A=v[t].reshape(n,n)
        d,F=np.linalg.eigh((A+A.T)/2)
        z[t]=((F*np.maximum(d,0))@F.T).ravel()
        w.append(d[0])
    return z,np.array(w)
def solve(N,degree,c,steps,S):
    B,Q,R,piv,L,ids,fac,raw=build(N,degree,c,S)
    P=Q.T.copy()
    X=np.concatenate([np.eye(n).ravel() for t,n in L])
    a=X.copy();x=X.copy()
    for k in range(steps):
        r,d=proj(x-X,L)
        y=X+r
        u=P@(2*y-x)
        z=Q@u
        x+=1.7*(z-y)
        if k%100==0 or k+1==steps:
            _,w=proj(z,L)
            if min(w)>.01:break
    print(N,degree,c,Q.shape,'step',k,'size',round(float(np.linalg.norm(z)),2),'lo',round(float(min(w)),6),'pivot',np.argmin(w)+3,flush=True)
    return Q,R,piv,u,ids,fac,raw,L
if __name__=='__main__':
    N=int(sys.argv[1])
    S=tr.solve(tr.mixed(N))
    for M in [10,11,12,13,14,15,16,18,20]:
        if M>N:break
        for degree,c in [(0,None),(1,None),(1,F(1,9)),(2,None),(2,F(1,9))]:
            solve(M,degree,c,2000,S)
