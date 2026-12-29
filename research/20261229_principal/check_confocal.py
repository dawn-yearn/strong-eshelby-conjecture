"""Five-dimensional equal-capacity tests for confocal_comparison.md.
No inference on nonellipsoidal stationary points is made.
The integration coordinate for the comparison is z=t^(1/3).
"""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq

v5=8*np.pi**2/15
u,w=leggauss(56)
u,w=(u+1)/2, w/2

class Solid:
    def __init__(self,s,r=None,c=None):
        self.s=np.asarray(s)
        self.r=np.eye(5) if r is None else r
        self.c=np.zeros(5) if c is None else c
        self.vol=v5*np.prod(self.s)**.5
        self.k,self.B,self.j=self.ints(1.)
        self.cap=5*self.vol/self.k
        self.mass2=self.cap*(self.r**2@self.s/5+self.c**2)
        self.u2=self.j/self.k*self.cap/5
    def ints(self,x):
        z=x*u
        y=z*z
        ell=1/y-1
        d=1+(self.s[None,:]-1)*y[:,None]
        q=x*w*y*np.prod(self.s)**.5/np.prod(d,axis=1)**.5
        return q.sum(), ((q*y)[:,None]/d).sum(axis=0), q@ell
    def level(self,t):
        x=brentq(lambda z:self.ints(z)[0]-t*self.k,1.e-14,1.,xtol=2.e-15) if t<1. else 1.
        ell=1/x**2-1
        widths=self.s+ell
        A=self.vol/v5/np.prod(widths)**.5
        V=self.vol/A
        M=self.mass2+self.cap*ell/5
        fp=self.k/widths
        return ell,A,V,M,fp,self.ints(x)[1]

def test(E,K,lam,kind):
    i=E.s.argmax()
    assert abs(E.cap-K.cap)<1.e-10
    Q=E.B-lam*(1-E.s*E.B/E.k)
    dp=K.mass2-E.mass2
    dJ=.5*Q@dp-lam*(K.u2-E.u2)
    dH=.5*E.B@dp
    gap=dJ-Q[i]/E.B[i]*dH
    assert gap>=-1.e-8
    j0=j1=0.
    for z,dz in zip(u,w):
        t=z**3
        ell,A,V,M,fp,f=E.level(t)
        ell2,A2,V2,M2,fp2,f2=K.level(t)
        dM=M2-M
        dV=V2-V
        # Test low levels through moment quadrature, omitting subtractions
        # with extreme scaling from checks that depend on cancellation.
        j0+=3*z*z*dz*t*dV
        j1+=3*z*z*dz*.5*(f/A)@dM
        if z<.015: continue
        dVp=-V2*fp2.sum()/A2+V*fp.sum()/A
        hp=.5*fp@dM-A*dV
        hpp=(fp**2)@dM/A-2*fp.sum()*dV-A*dVp
        b=fp[i]/A
        ratio=V2/V
        val=hpp-2*b*hp - b*E.vol*(5*ratio**1.6-8*ratio+3)
        assert val> -1.e-7*(1+abs(hpp)), (kind,z,val)
        if kind=='translation':
            assert abs(val)<2.e-6*(1+abs(hpp)), (z,val)
    if kind=='translation':
        assert abs(gap)<1.e-9
    return gap,abs(dJ-dH+2*lam*j1),abs(K.u2-E.u2-2*j0)

if __name__=="__main__":
    rng=np.random.default_rng(471)
    rows=[]
    for n in range(24):
        E=Solid(np.exp(rng.uniform(-1.,1.,5)))
        s=np.exp(rng.uniform(-1.,1.,5))
        U=Solid(s)
        c=rng.normal(size=5)/3
        r=np.linalg.qr(rng.normal(size=(5,5)))[0]
        K=Solid(s*(E.cap/U.cap)**(2./3),r,c)
        lam=(.55,1.,1.8)[n%3]*np.min(E.B/(1.-E.s*E.B/E.k))
        rows.append(test(E,K,lam,'anisotropic'))
        offset=np.eye(5)[np.argmax(E.s)]*.3
        rows.append(test(E,Solid(E.s,c=offset),lam,'translation'))
    print("comparisons",len(rows),"min_nontranslation_gap",min(r[0] for r in rows[::2]))
    print("max_translation_gap_error",max(abs(r[0]) for r in rows[1::2]))
    print("max_F_and_layer_errors",np.max(np.array(rows)[:,1:],axis=0))
    assert np.max(np.array(rows)[:,1:])<2.e-6
