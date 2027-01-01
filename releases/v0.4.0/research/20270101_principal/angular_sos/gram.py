"""Floating-point search for degree-four sums of squares in the angular ideal.

All exact source coefficients are recomputed by moments.py. No rank or sign
claim without a separate certificate. Gram monomials are indexed by spin.
"""
import numpy as np
from scipy.linalg import svd
from moments import Model
import argparse


def image(M, tol=2.e-11):
    if not M.size:
        return M[:, :0].copy(), np.array([])
    Q, w, _ = svd(M, full_matrices=False, check_finite=False)
    return Q[:, w>tol], w


def normalize(M):
    return M/np.maximum(np.linalg.norm(M,axis=0), 1e-300)


class Cone:
    def __init__(self, model, only2=False, verbose=True):
        m=self.m=model
        orbits=m.invariant(4)
        allowed=[i for i in orbits if m.grade(i)>=2]
        rest=[i for i in orbits if m.grade(i)<2]
        self.idx={I:i for i,I in enumerate(allowed+rest)}
        self.count=len(allowed)
        self.basis={}
        self.null={}
        self.R=[]
        self.starts=[]
        self.track=[]
        start=0
        self.ns=0
        for spin,b in sorted(m.monomials(2).items()):
            if spin<0: continue
            basis=[I for I in b if m.grade(I)>0]
            n=len(basis)
            if not n: continue
            self.basis[spin]=basis
            self.R.extend(self.idx[m.orbit(tuple(sorted(m.conj(i)+j)))] for i in basis for j in basis)
            if spin<=m.maxspin(2):
                C=np.array([[r.get(I,0)*m.scale(I) for I in basis]
                           for r in m.rows(2,spin)]).T
                U,_=image(normalize(C))
                self.null[spin]=np.eye(n)-U@U.T
            else:
                self.null[spin]=np.eye(n)
            self.starts.append((start,n,spin))
            self.track.extend(int(i==j and m.grade(i)==2) for i in basis for j in basis)
            start+=n*n
            self.ns+=n
        self.size=start
        self.R=np.asarray(self.R,dtype=np.int32)
        self.track=np.array(self.track,dtype=float)
        self.sqrtcnt=np.sqrt(np.bincount(self.R,minlength=len(allowed)))
        assert np.all(self.sqrtcnt>0)
        self.scale=1/self.sqrtcnt[self.R]
        rel=[(key,r) for key,r in m.ideal(4) if not only2 or key[0]==2]
        self.rel=rel
        M=np.zeros((len(orbits),len(rel)))
        for j,(key,r) in enumerate(rel):
            for I,c in r.items(): M[self.idx[I],j]=c*m.scale(I)
        M=normalize(M)
        extra,_=image(M[self.count:].T)
        Y=M[:self.count]/self.sqrtcnt[:,None]
        W=Y-(Y@extra)@extra.T
        self.U,w=image(W)
        self.rank=len(self.U.T)
        if verbose:
            print('N',m.N,'vars',m.n,'invariants',len(orbits),'allowed',self.count,
                  'relations',len(rel),'projected ranks',extra.shape[1],self.rank,
                  'Gram',self.size,'total side',self.ns,'compressed',round(sum(np.trace(x) for x in self.null.values())))
            if self.rank:
                print('singular margin',w[self.rank-1],w[self.rank] if self.rank<len(w) else '-')
        self.id=self.pack(self.null)
        self.anchor=self.subspace(self.id)
        self.a2=self.anchor@self.anchor

    def pack(self,M):
        return np.concatenate([M[s].ravel() for off,n,s in self.starts])

    def blocks(self,x):
        for off,n,s in self.starts:
            yield s, x[off:off+n*n].reshape(n,n)

    def coeff(self,x):
        return np.bincount(self.R,x,minlength=self.count)/self.sqrtcnt

    def subspace(self,x):
        b=self.coeff(x)
        a=self.U@(self.U.T@b)-b
        return x+a[self.R]*self.scale

    def relax(self,x):
        y=self.subspace(x)
        return y+(self.ns-self.id@y)*self.anchor/self.a2

    def trim(self,x):
        return self.pack({s:P@X@P for s,X in self.blocks(x) for P in (self.null[s],)})

    def psd(self,x):
        out=[]
        for s,M in self.blocks(x):
            a,P=np.linalg.eigh(M)
            out.append(((P*np.maximum(a,0))@P.T).ravel())
        return np.concatenate(out)

    def interval(self,x,show=False):
        a=np.inf
        b=-np.inf
        d=0
        data=[]
        for s,M in self.blocks(x):
            t,V=np.linalg.eigh(self.null[s])
            V=V[:,t>0.5]
            if not V.shape[1]: continue
            v=np.linalg.eigvalsh(V.T@M@V)
            if show: data.append((s,len(v),int((v>1.e-8).sum()),float(v.min()),float(v.max())))
            a=min(a,v.min())
            b=max(b,v.max())
            d+=(v>1.e-8).sum()
        if show: print('spin,size,positive,min,max',data)
        return a,b,d

    def inspect(self):
        gaps=np.maximum(0.,1.-np.sum(self.U**2,axis=1))**0.5
        self.good=[I for I,j in self.idx.items() if j<self.count and gaps[j]<2.e-7]
        print('in ideal',len(self.good),'diagonal monomials',
            [self.m.vars[i] for i in range(self.m.n) if self.m.h[i] and self.m.s[i]>=0 and
             tuple(sorted([i,i,self.m.j[i],self.m.j[i]])) in self.good])
        A=self.trim(self.anchor)
        print('projection norms',self.a2, np.linalg.norm(A-self.anchor),
              'range',*self.interval(A))

    def solve(self,steps=1000,rate=1.65,show=False):
        if self.a2<1.e-18: return
        x=self.id.copy()
        for i in range(steps+1):
            p=self.psd(x)
            v=self.relax(2*p-x)
            gap=v-p
            if (i in (0,1,5,10,30,100,300,500) or i==steps or (i>0 and i%1000==0)):
                y=self.trim(self.relax(p))
                dist=np.linalg.norm(gap)
                cost=np.linalg.norm(x)
                a,b,d=self.interval(y)
                dual=self.trim(self.subspace(x)-x)
                da,db,dd=self.interval(dual)
                print('%6d residual %.4g scale %.4g primal [%.4g,%.4g] rank %d pure %.4g dual [%.4g,%.4g]' %
                    (i,dist,cost,a,b,d,y@self.track,da,db),flush=True)
                if dist<1.e-10 or db<-1.e-7 or da>1.e-7:
                    break
            x=x+rate*gap
            if i%100==99: x=self.trim(x)
        if show:
            self.interval(y,True)
            self.interval(dual,True)
        return x,y,dual


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('N',type=int)
    parser.add_argument('--steps',default=300,type=int)
    parser.add_argument('--rate',default=1.65,type=float)
    parser.add_argument('--only2',action='store_true')
    parser.add_argument('--show',action='store_true')
    a=parser.parse_args()
    K=Cone(Model(a.N),a.only2)
    K.inspect()
    K.solve(a.steps,a.rate,a.show)

if __name__=='__main__':
    main()
