"""Exact finite pair ranks, an endpoint correction and two skew certificates.

Python >= 3.9, standard library only, assertions enabled. See PAIR.md.
"""
from fractions import Fraction as F
from itertools import product
from math import comb


def add(poly, key, weight):
    val = poly.get(key, 0) + weight
    if val:
        poly[key] = val
    else:
        poly.pop(key, None)


def triples(degree):
    return [(a, b, t - a - b) for t in range(degree + 1)
            for a in range(t + 1) for b in range(t + 1 - a)]


def plus(a, b, sign=1):
    return tuple(x + sign*y for x, y in zip(a, b))


def monomial(poly, x, n, coeff):
    # Reduce n_z^2 = 1-n_x^2-n_y^2 on the diagonal of the pair graph.
    if n[2] >= 2:
        for j, w in [((0, 0, -2), 1), ((2, 0, -2), -1), ((0, 2, -2), -1)]:
            monomial(poly, x, plus(n, j), w*coeff)
    else:
        add(poly, x+n, F(coeff))


def diagonal(kind, power, A):
    # Necessary diagonal rows. For A != 0 the analytic kernel extends exactly.
    ix = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    result = {}
    if kind == 4:  # scalar b in the sign convention of PAIR.md
        monomial(result, power, (0, 0, 0), 2*A)
        monomial(result, power, (0, 0, 2), -2)
        return result
    for j, u in enumerate(ix):
        if not power[j]:
            continue
        base = plus(power, u, -1)
        if kind == 0:  # first law
            monomial(result, base, plus(u, ix[2]), power[j])
        else:  # three components of the gradient law
            pair = plus(u, ix[kind-1])
            monomial(result, base, pair, A*power[j])
            monomial(result, base, plus(pair, (0, 0, 2)), -3*power[j])
    return result


def rank(rows, remove_angular=False):
    basis = {}
    for original in rows:
        r = {key: val for key, val in original.items()
             if not remove_angular or any(key[:3])}
        while r:
            pivot = min(r)
            if pivot not in basis:
                basis[pivot] = {k: v/r[pivot] for k, v in r.items()}
                break
            value = r[pivot]
            for k, v in basis[pivot].items():
                add(r, k, -value*v)
    return len(basis)


def ranks():
    print("degree N F gradient Kvalue pair joint_mod_angles pair_plus_M products")
    for d in range(2, 7):
        n = len(triples(d))
        assert n == comb(d+3, 3)
        answers = set()
        for A in [F(14, 5), F(1), F(1, 2)]:
            rows = [[diagonal(k, m, A) for m in triples(d)] for k in range(5)]
            joint = sum(rows, [])
            angles = []
            for m in triples(2):
                if sum(m) == 2:
                    p = {}
                    monomial(p, (0, 0, 0), m, 1)
                    angles.append(p)
            result = (rank(rows[0]), rank(sum(rows[1:4], [])), rank(rows[4]),
                      rank(joint), rank(joint, True), rank(joint+angles))
            assert result == (n-1, 3*n-6, n, 5*n-9, 5*n-18, 5*n-7)
            answers.add(result)
        assert len(answers) == 1
        print(d, n, *answers.pop(), n*(n+1)//2)


def positive2(a, b, c):
    # Form a x^2 + b xz + c z^2.
    assert a > 0 and 4*a*c-b*b > 0
    return 4*a*c-b*b


def check_H(k, B, a, t, m_max=8):
    # H_xx=k, H_zz=1, H_xz=b>0, B=b^2. R_zx=a/b. Use X=b*x.
    assert k > B > 0
    A = F(14, 5)
    C = 3-A
    u, v, w = (k-a)/B, 2+a*(k-1)/B, 1+a
    n = positive2(u, v, w)
    # P0=(A X^2/B-C z^2) N + (2ak Xz/B+2a z^2)(X^2/B+z^2)
    p = [A*u/B, (A*v+2*a*k/B)/B, A*w/B-C*u+2*a/B,
         -C*v+2*a*k/B, -C*w+2*a]
    x, y, z, w1, w2 = p[0], p[1]/2, p[2]-2*t, p[3]/2, p[4]
    minors = [x, x*z-y*y, (x*z-y*y)*w2+2*y*t*w1-x*w1*w1-z*t*t]
    assert min(minors) > 0
    yl = [positive2(A*u+m*A/B, A*v+2*a*k/B, A*w+2*a-C*m)
          for m in [0, m_max]]
    print("H", k, B, a, "N", n, "Gram", *minors, "y2", *yl)
    # Independent evaluations using the homogeneous matrix expression.
    for X, y, z, m in product(range(-2, 3), range(3), range(3), [1, 4, 8]):
        length = X*X/B+y*y+z*z
        q = k*X*X/B+2*X*z+z*z+m*y*y
        R1 = a*((z*(k*X/B+z))-X*(X+z)/B)
        N = u*X*X+v*X*z+w*z*z+m*y*y
        assert q+R1 == N
        P = (A*length-3*z*z)*(q+R1)+2*z*a*(k*X/B+z)*length
        P0 = sum(val*X**(4-i)*z**i for i, val in enumerate(p))
        L = ((A*u+m*A/B)*X*X+(A*v+2*a*k/B)*X*z+(A*w+2*a-C*m)*z*z)
        assert P == P0+L*y*y+A*m*y**4


def perimeter_case():
    # Unit ball covariogram C(t)/pi = 4/3 - t + t^3/12 for 0<=t<=2.
    # Compare against the BV lower bound when T=2.
    def moment(k, j):
        return F(2**(1+j), (1+j)*comb(k+j+1, j+1))
    first_failure = {}
    for scale in [F(1), F(1, 2), F(99, 100)]:
        for k in range(1000):
            exact = (F(4, 3)*moment(k, 1)-moment(k, 2)+moment(k, 4)/12)
            lower = scale*F(4, 3)*moment(k, 1)-moment(k, 2)
            if exact*scale**2 < lower:
                first_failure[scale] = k
                break
    assert first_failure == {F(1, 2): 7, F(99, 100): 10}
    print("BV test: first rejected order for each fractional ball", first_failure)


if __name__ == "__main__":
    assert __debug__
    ranks()
    check_H(5, F(4), F(1, 7), F(-1, 10))
    check_H(F(199, 39), F(6144, 39**2), F(1, 7), F(-1, 10))
    perimeter_case()
