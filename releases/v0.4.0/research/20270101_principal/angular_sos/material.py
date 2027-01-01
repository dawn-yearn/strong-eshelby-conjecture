"""Full K row on the physical reference sphere for a fixed rational c."""
from fractions import Fraction as F
from functools import cache
from collections import Counter
from math import factorial as fac, prod, sqrt
from moments import Model, harmonic, times, beta, adapt


@cache
def product(factors):
    h=(1,)
    n=0
    for m,a in factors:
        h=times(h,a)
        n+=m
    return n,h


class Material(Model):
    def __init__(self, N, c, keep=None):
        self.c=F(c)
        self.d=1-2*self.c
        super().__init__(N,remove=((6,4),),keep=keep)
        assert N>=6
        self.b=(143*self.d-117)/180
        self.funcs=[]
        for i,(l,m) in enumerate(self.vars):
            m=abs(m)
            B=harmonic(l,m)
            if (l,m)==(4,4):
                assert harmonic(6,4)==(-1,0,11)
                B=(1-self.b,0,11*self.b)
                self.ns[i]=1/sqrt(float(self.integrate(2*m,times(B,B))))
            self.funcs.append((m,B))

    @staticmethod
    def integrate(m,B):
        assert m%2==0
        return sum(x*beta(i//2,m//2) for i,x in enumerate(B) if x and i%2==0)

    def maxspin(self,k):
        return 2*k+2

    @cache
    def rows(self,k,m):
        assert m>=0
        n=2*k+2
        if m==n:
            tests=[(self.d,0,-(2*n+1))]
        else:
            tests=[harmonic(n,m),harmonic(n+2,m)]
        rows=[{} for _ in tests]
        for I in self.monomials(k).get(m,[]):
            a,g=product(tuple(sorted(self.funcs[i] for i in I)))
            count=fac(k)//prod(fac(j) for j in Counter(I).values())
            for r,f in zip(rows,tests):
                z=count*self.integrate(m+a,times(g,f))
                if z: r[I]=z
        return tuple(adapt(r) for r in rows)


if __name__=='__main__':
    import sys
    from gram import Cone
    for c in sys.argv[1:]:
        M=Material(8,c)
        assert all(not r for m in range(5) for r in M.rows(1,m))
        print('load',c,'mix',M.b)
        K=Cone(M)
        K.inspect()
        K.solve(1000)
