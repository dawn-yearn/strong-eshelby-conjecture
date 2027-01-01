"""Integer coefficients for both parameter-free laws on polynomial q=R^{-2}.

A variable x[l,m] multiplies exp(i m phi)(1-t^2)^(|m|/2) B[l,|m|](t).
B is the corresponding Legendre derivative made primitive over Z.
Real form x[l,-m]=conj x[l,m]. Rows are Clebsch products, not quadrature.
"""
from collections import Counter
from functools import cache
from itertools import combinations_with_replacement as cwr
from math import comb, factorial as fac, gcd, lcm, prod, sqrt
from fractions import Fraction as F


def primitive(p):
    d = gcd(*p)
    return tuple(a//d for a in p) if d else tuple(p)


@cache
def harmonic(l, m):
    m = abs(m)
    c = [0]*(l+1-m)
    for i in range((l+m+1)//2, l+1):
        c[2*i-l-m] = (-1)**(l-i)*comb(l, i)*fac(2*i)//fac(2*i-l-m)
    return primitive(c)


@cache
def times(x, y):
    z = [0]*(len(x)+len(y)-1)
    for i, a in enumerate(x):
        if a:
            for j, b in enumerate(y):
                if b: z[i+j] += a*b
    return tuple(z)


@cache
def beta(j, m):
    """Half the integral of t^(2j)*(1-t^2)^m over [-1,1]."""
    if m == 0:
        return F(1, 2*j+1)
    return beta(j, m-1)*2*m/(2*j+2*m+1)


@cache
def squared_norm(l, m):
    m = abs(m)
    c = times(harmonic(l, m), harmonic(l, m))
    return sum(a*beta(i//2, m) for i, a in enumerate(c) if a and i%2 == 0)


@cache
def coefficient(factors, n, m):
    """Half integral of a product of real angular amplitudes against test n,m."""
    M = (m+sum(t[1] for t in factors))//2
    c = harmonic(n, m)
    for l, k in factors: c = times(c, harmonic(l, k))
    return sum(a*beta(i//2, M) for i, a in enumerate(c) if a and i%2 == 0)


def adapt(row):
    if not row: return {}
    den = lcm(*(a.denominator for a in row.values()))
    g = gcd(*(int(a*den) for a in row.values()))
    return {i: int(a*den)//g for i, a in row.items()}


class Model:
    def __init__(self, N, remove=(), keep=None):
        self.N = N
        self.vars = [(l,m) for l in range(0,N+1,2) for m in range(-l,l+1)
                     if (l not in (4,6) or abs(m)>3) and (l,abs(m)) not in remove
                     and (keep is None or keep(l,abs(m)))]
        self.s = [m for l,m in self.vars]
        self.h = [l >= 4 for l,m in self.vars]
        self.j = [self.vars.index((l,-m)) for l,m in self.vars]
        self.ns = [1/sqrt(float(squared_norm(l, m))) for l,m in self.vars]
        self.n = len(self.s)

    def conj(self, I):
        return tuple(sorted(self.j[i] for i in I))

    def orbit(self, I):
        return min(I, self.conj(I))

    def spin(self, I):
        return sum(self.s[i] for i in I)

    def grade(self, I):
        return sum(self.h[i] for i in I)

    def scale(self, I):
        return prod(self.ns[i] for i in I)

    @cache
    def monomials(self, d):
        ans = {}
        for I in cwr(range(self.n), d):
            ans.setdefault(self.spin(I),[]).append(I)
        return ans

    @cache
    def rows(self, k, m):
        """Ordered pair of rows with spin m from q^k, m>=0."""
        assert m>=0
        rows = [{},{}]
        for I in self.monomials(k).get(m,[]):
            factors = tuple(sorted((self.vars[i][0],abs(self.s[i])) for i in I))
            count = fac(k)//prod(fac(n) for n in Counter(I).values())
            for j in range(2):
                n = 2*k+2+2*j
                c = count*coefficient(factors,n,m)
                if c: rows[j][I] = c
        return tuple(adapt(row) for row in rows)

    def invariant(self,d):
        return [I for I in self.monomials(d).get(0,[]) if I<=self.conj(I)]

    def maxspin(self,k):
        return 2*k+1

    def ideal(self,d):
        for k in range(2,d+1):
            for m in range(self.maxspin(k)+1):
                for J in self.monomials(d-k).get(-m,[]):
                    if not m and J>self.conj(J): continue
                    for b,r in enumerate(self.rows(k,m)):
                        if not r: continue
                        eq = Counter()
                        for I,a in r.items(): eq[self.orbit(tuple(sorted(I+J)))] += a
                        if eq: yield (k,m,b,J),dict(eq)


if __name__=='__main__':
    for n in (4,6,8):
        model=Model(n)
        print(n,model.vars)
        for k in (2,3,4):
            rows=list(model.ideal(k))
            print(k,len(model.invariant(k)),len(rows))
        print('zonal')
        for row in model.rows(2,0):
            print({tuple(model.vars[i] for i in I):a for I,a in row.items()})
