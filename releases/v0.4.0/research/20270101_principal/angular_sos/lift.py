"""A matrix-free angular SOS search at degrees four and six.

Numerical discovery only. R maps Gram entries to invariant coefficients.
The free fields are a Gram null polynomial and exact angular equation
multipliers. Variables are rescaled, and linear terms in the defect are
removed by a small orthogonal projection. No third-party conic solver.
"""
import math
import time
from functools import cache
from collections import Counter
from itertools import combinations_with_replacement as cwr
import numpy as np
from scipy.sparse import coo_matrix
from scipy.linalg import svd
from fractions import Fraction as F
from moments import Model, harmonic, times, beta, primitive

@cache
def int_table(N,k):
    return math.lcm(*range(1,N*k+2*k+6,2))

@cache
def integrals(N,k,n,m,M):
    scale=int_table(N,k)
    test=harmonic(n,m) if n>=0 else (9,0,-11*(2*m+1))
    result=[]
    for j in range(m%2,k*N+1,2):
        v=scale*sum(c*beta((j+i)//2,M) for i,c in enumerate(test) if c)
        # Some unreachable j values can exceed the nominal total degree.
        if v.denominator!=1: break
        result.append(int(v))
    return tuple(result)

@cache
def amp(factors):
    c=(1,)
    for l,m in factors: c=times(c,harmonic(l,m))
    return c

@cache
def fastcoeff(N,k,factors,n,m):
    c=amp(factors)
    M=(m+sum(v for l,v in factors))//2
    h=integrals(N,k,n,m,M)
    cc=c[m%2::2]
    assert len(cc)<=len(h)
    return sum(a*b for a,b in zip(cc,h))

def multiplicity(I):
    return math.factorial(len(I))//math.prod(math.factorial(x) for x in Counter(I).values())


class Fast(Model):
    def __init__(self,N,degree,beat=lambda:None,keep=None,resonance=False):
        self.beat=beat
        self.degree=degree
        self.absolute=None
        self.resonance=resonance
        super().__init__(N,remove=((6,4),) if resonance else (),keep=keep)

    def maxspin(self,k):
        return 2*k+1+int(self.resonance)

    @cache
    def monomials(self,d):
        if d<=4: return super().monomials(d)
        ans={}
        for i,I in enumerate(cwr(range(self.n),d)):
            if not i%16000: self.beat()
            s=self.spin(I)
            if abs(s)>self.N*(self.degree-d): continue
            ans.setdefault(s,[]).append(I)
        return ans

    @cache
    def rows(self,k,m):
        assert m<=self.maxspin(k)
        labels=(-1,) if m==2*k+2 else (2*k+2,2*k+4)
        ans=[{} for _ in labels]
        for j,I in enumerate(self.monomials(k).get(m,[])):
            if j%1000==0: self.beat()
            factors=tuple(sorted((self.vars[i][0],abs(self.s[i])) for i in I))
            a=multiplicity(I)
            for b,n in enumerate(labels):
                g=fastcoeff(self.N,k,factors,n,m)
                if g: ans[b][I]=a*g
        for a in ans:
            if a:
                d=math.gcd(*a.values())
                for I in a: a[I]//=d
        return tuple(ans)


def eigproj(A,shift=0.,with_gradient=True):
    M=A.copy()
    M.flat[::len(M)+1]-=shift
    if not with_gradient: return np.linalg.eigvalsh(M)
    w,Q=np.linalg.eigh(M)
    r=np.searchsorted(w,0.)
    return w, (Q[:,:r]*w[:r])@Q[:,:r].T


class Lift:
    def __init__(self,m,d,defect_scale=1.,sym=True,beat=lambda:None,verbose=True):
        self.m=m
        self.d=d
        self.beat=beat
        self.t0=time.perf_counter()
        self.verbose=verbose
        assert d in (4,6)
        cols=m.invariant(d)
        support=[I for I in cols if m.grade(I)>=2]
        low=[I for I in cols if m.grade(I)==1]
        self.cols=support+low
        self.idx={I:k for k,I in enumerate(self.cols)}
        self.n=len(support)
        self.log('columns',self.n,'low',len(low))
        self.R=[]
        self.co=[]
        self.parts=[]
        self.diag=[]
        self.spins={}
        self.target=[]
        self.total=0
        self.factor=[u*(defect_scale if h else 1.) for h,u in zip(m.h,m.ns)]
        for s,L in sorted(m.monomials(d//2).items()):
            if s<0: continue
            basis=[I for I in L if m.grade(I)>0]
            self.spins[s]=basis
            z=len(basis)
            if z==0: continue
            self.parts.append((len(self.R),z,s))
            self.total+=z
            f=np.array([(math.sqrt(multiplicity(I)*(2 if s else 1)) if sym else 1.)
                      for I in basis])
            self.co.extend(np.outer(f,f).ravel())
            self.diag.extend(np.eye(z).ravel())
            self.target.extend(np.diag([float(m.grade(I)==d//2) for I in basis]).ravel())
            for i,I in enumerate(basis):
                if i%60==0: beat()
                c=m.conj(I)
                self.R.extend(self.idx[m.orbit(tuple(sorted(c+J)))] for J in basis)
        self.R=np.array(self.R,dtype=np.int32)
        self.co=np.asarray(self.co)
        self.sqrtcnt=np.sqrt(np.bincount(self.R,self.co**2,minlength=self.n))
        assert np.all(self.sqrtcnt>0)
        self.co/=self.sqrtcnt[self.R]
        self.diag=np.array(self.diag)
        self.target=np.array(self.target)
        self.log('Gram',len(self.R),self.total,'max side',max(n for _,n,_ in self.parts))
        W=np.array([math.prod(self.factor[i] for i in I) for I in self.cols])
        W[:self.n]/=self.sqrtcnt
        self.W=W
        r=[]; c=[]; v=[]
        self.keys=[]
        for j,(key,row) in enumerate(m.ideal(d)):
            if j%100==0: beat()
            self.keys.append(key)
            for u,(I,a) in enumerate(row.items()):
                if u%20000==19999: beat()
                if a==0: continue
                i=self.idx[I]
                r.append(i);c.append(j);v.append(float(a)*W[i])
        beat()
        M=coo_matrix((v,(r,c)),shape=(len(W),len(self.keys))).tocsc()
        del r,c,v
        self.log('sparse',M.shape,M.nnz)
        scale=1./np.maximum(np.sqrt(np.bincount(np.repeat(np.arange(M.shape[1]),
                     np.diff(M.indptr)),weights=M.data**2,minlength=M.shape[1])),1.e-90)
        M=M.multiply(scale).tocsr()
        self.scale=scale
        self.B=M[:self.n].tocsr()
        self.T=self.B.T.tocsr()
        L=M[self.n:]
        self.act=np.unique(L.indices)
        self.C=L[:,self.act].toarray()
        if self.C.size:
            U,w,_=svd(self.C.T,full_matrices=False,check_finite=False)
            self.P=np.ascontiguousarray(U[:,w>1.e-10])
        else: self.P=np.empty((len(self.act),0))
        self.log('low rank',self.C.shape,self.P.shape[1])
        beat()
        self.bound=self.estimate()

    def log(self,*args):
        if self.verbose:print('%.3fs'%(time.perf_counter()-self.t0),*args,flush=True)

    def null(self,a):
        if not len(self.act): return a
        q=a[self.act]
        v=a.copy()
        v[self.act]=q-self.P@(self.P.T@q)
        return v

    def estimate(self):
        x=self.null(np.random.default_rng(17).normal(size=self.B.shape[1]))
        x/=np.linalg.norm(x)
        for i in range(80):
            y=self.null(self.T@(self.B@x))
            n=np.linalg.norm(y)
            if n==0: return 1.
            x=y/n
            if i%25==0: self.beat()
        self.log('estimated L',n)
        return max(1.,n*1.035)

    def forward(self,X):
        return np.bincount(self.R,self.co*X,minlength=self.n)

    def adjoint(self,z):
        return self.co*z[self.R]

    def blocks(self,X):
        for off,n,s in self.parts:
            yield s,X[off:off+n*n].reshape((n,n))

    def negative(self,X):
        out=np.empty_like(X)
        lo=1.e90; hi=-lo; count=0
        for off,n,s in self.parts:
            sl=slice(off,off+n*n)
            w,g=eigproj(X[sl].reshape(n,n))
            out[sl]=g.ravel()
            lo=min(lo,w[0]);hi=max(hi,w[-1])
            count+=np.sum(w<0.)
        return out,(lo,hi,int(count))

    def construct(self,H,lam):
        lam=self.null(lam)
        return H+self.adjoint((self.B@lam)-self.forward(H)),lam

    def init(self):
        return (np.zeros_like(self.diag),np.zeros(self.B.shape[1]),
                np.zeros_like(self.diag),np.zeros(self.B.shape[1]),0,0)

    def iterate(self,steps,state=None,shift=1.,restart=0,callback=None,pure=False):
        """FISTA on distance from the strictly positive cone. No gradients stored."""
        H,a,X,b,start,j=self.init() if state is None else state
        target=self.target if pure else self.diag
        for i in range(start,start+steps):
            self.beat()
            if restart and j>=restart: j=0
            mom=j/(j+3)
            hx=H+mom*(H-X)
            ax=a+mom*(a-b)
            G,ax=self.construct(hx,ax)
            R,info=self.negative(G-target*shift)
            r=self.forward(R)
            X,H=H,hx-(R-self.adjoint(r))
            b,a=a,ax-self.null(self.T@r)/self.bound
            j+=1
            step=i+1
            state=(H,a,X,b,step,j)
            if step in (1,2,5,10,20,50,100,200,500) or step%1000==0 or step==start+steps:
                self.log('step',step,'d %.6g lo %.6g hi %.6g neg %d penalty %.6g mult %.6g'%
                  (np.linalg.norm(R),info[0]+shift,info[1]+shift,info[2],
                   np.linalg.norm(G),np.linalg.norm(ax)))
            if callback and callback(state,info): break
            if not pure and info[0]>-shift*.5:
                self.log('strict candidate at',step,info)
                break
        return state


if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument('N',type=int)
    p.add_argument('d',type=int)
    p.add_argument('steps',type=int)
    p.add_argument('--scale',type=float,default=1.)
    p.add_argument('--restart',type=int,default=0)
    p.add_argument('--pure',action='store_true')
    p.add_argument('--no-sym',action='store_true')
    a=p.parse_args()
    M=Fast(a.N,a.d)
    K=Lift(M,a.d,a.scale,not a.no_sym)
    H,x,*_=K.iterate(a.steps,restart=a.restart,pure=a.pure)
    y,z=K.construct(H,x)
    print('check',np.linalg.norm(K.forward(y)-K.B@z),np.linalg.norm(K.C@z[K.act]),
          min(float(np.linalg.eigvalsh(B)[0]) for s,B in K.blocks(y)))
