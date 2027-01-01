"""Independent exact check of contractions and the additive partition identity."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from math import comb, factorial
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "20270101_principal" / "inverse"))
import transform


def falling(x, j):
    a = 1
    for i in range(j):
        a *= x-i
    return a


def C(a, b, k):
    return F(falling(a, k)*falling(b, k),
             factorial(k)*falling(F(a+b-k)+F(1, 2), k))


@cache
def kappa(a, b, k):
    cat = comb(2*k-2, k-1)//k
    return F(cat*falling(a, k)*falling(b, k), falling(F(a+b)-F(1, 2), 2*k-1))


@cache
def H(a, b, j):
    if not j:
        return {0: F(1)}
    res = Counter()
    for r, v in H(a, b, j-1).items():
        if r > j-1:
            res[r] += v*(r-j+1)
        for i in range(1, min(a, b)-r+1):
            res[r+i] += v*kappa(a-r, b-r, i)
    return res


@cache
def parts(S):
    if not S:
        return ((),)
    ans = []
    for p in parts(S[1:]):
        ans.append(((S[0],),)+p)
        for j in range(len(p)):
            ans.append(p[:j]+((S[0],)+p[j],)+p[j+1:])
    return tuple(ans)


def totals(S):
    return sum(max(x, 0) for x in S), sum(max(-x, 0) for x in S)


@cache
def contraction(S, root):
    if len(S) == 1:
        return {0: 1}
    a, b = totals(S)
    res = Counter()
    for p in parts(S):
        j = len(p)-1
        if not j:
            continue
        factors = {0: 1}
        for block in p:
            acc = Counter()
            for x, u in factors.items():
                for y, v in contraction(block, False).items():
                    acc[x+y] += u*v
            factors = acc
        for r, value in factors.items():
            for t, w in H(a-r, b-r, j-int(root)).items():
                res[r+t] += 2**j*(j if root else -1)*value*w
    return res


def projected(S, k):
    a, b = totals(S)
    return sum(v*C(a-r, b-r, k-r) for r, v in contraction(S, True).items() if r <= k)


def prediction(S, rho):
    def d(a, b):
        if not rho:
            return F(a*b, a+b)
        if rho == 1:
            return F(min(a, b))
        return a+b-((a+b)**2-4*rho*a*b)**0.5

    base = d(*totals(S))

    @cache
    def g(T):
        if len(T) == 1:
            return 1
        t = d(*totals(T))/base
        return -sum(t**(len(p)-1)*weight(p) for p in parts(T) if len(p)>1)

    def weight(p):
        w = 1
        for block in p:
            w *= g(block)
        return w

    if rho in (0, 1):
        # Test an arbitrary additive shift, distinct from the tangent.
        @cache
        def L(T):
            a, b = totals(T)
            return F(3*a-2*b, 5)

        @cache
        def shifted(T):
            return sum(L(T)**(len(p)-1)*weight(p) for p in parts(T))

        lhs = sum((2+L(S))**(len(p)-1)*weight(p) for p in parts(S))
        rhs = 0
        for p in parts(S):
            m = 2**(len(p)-1)
            for block in p:
                m *= shifted(block)
            rhs += m
        if lhs != rhs:
            raise ValueError(("shift", S, lhs, rhs))
    return sum((len(p)-1)*weight(p) for p in parts(S))


if __name__ == "__main__":
    cases = [(-3, 3), (-5, 2, 3), (-6, -3, 4, 5), (-4, -4, 3, 5),
             (-4, -3, 2, 2, 3), (-5, -2, 3, 3, 3),
             (-4, -3, -2, 2, 3, 4), (-4, -3, -2, 2, 2, 2, 3)]
    solver = transform.solve(transform.closure(cases))
    count = 0
    for S in cases:
        den, _, v = solver[transform.canon(S)]
        for k, x in enumerate(reversed(v)):
            if projected(S, k) != F((-1)**(len(S)+1)*x, den):
                raise ValueError(("contraction", S, k))
            count += 1
        print(S, "limit rho=0", prediction(S, 0), "rho=1", prediction(S, F(1)))
    print("exact projections", count, "PASS")
    for n in (4, 8, 16):
        S = (-n, -n, n, n, n)
        a, b = totals(S)
        for k in (3, n, 2*n):
            scaled = projected(S, k)/(16*falling(k, 3)*C(a, b, k))
            rho = k*(a+b-k)/(a*b)
            print("scale", n, "k", k, "normalized", round(float(scaled), 6),
                  "comparison", round(float(prediction(S, rho)), 6))

