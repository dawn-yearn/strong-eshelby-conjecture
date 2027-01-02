"""Exact univariate polynomial arithmetic over Fraction, interpolation,
Sturm sequences and real-root isolation.  Standard library only.

Polynomials are lists of Fraction coefficients, index = degree (p[0] constant).
"""
from fractions import Fraction as F

def trim(p):
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    return p

def padd(p, q):
    n = max(len(p), len(q))
    return trim([(p[i] if i < len(p) else F(0)) + (q[i] if i < len(q) else F(0)) for i in range(n)])

def psub(p, q):
    n = max(len(p), len(q))
    return trim([(p[i] if i < len(p) else F(0)) - (q[i] if i < len(q) else F(0)) for i in range(n)])

def pmul(p, q):
    if not p or not q:
        return []
    out = [F(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a:
            for j, b in enumerate(q):
                out[i + j] += a * b
    return trim(out)

def pscale(p, s):
    return trim([a * s for a in p])

def pderiv(p):
    return trim([F(i) * p[i] for i in range(1, len(p))])

def peval(p, x):
    # Horner
    acc = F(0)
    for a in reversed(p):
        acc = acc * x + a
    return acc

def pcompose_shift(p, a):
    """p(x+a) as polynomial in x (exact)."""
    out = [F(0)]
    for coef in reversed(p):
        out = padd(pmul(out, [a, F(1)]), [coef])
    return trim(out)

def interpolate(xs, ys):
    """Lagrange interpolation through (xs[i], ys[i]); returns coefficient list."""
    n = len(xs)
    result = [F(0)]
    for i in range(n):
        num = [F(1)]
        den = F(1)
        for j in range(n):
            if j == i:
                continue
            num = pmul(num, [F(-xs[j]), F(1)])
            den *= (xs[i] - xs[j])
        result = padd(result, pscale(num, ys[i] / den))
    return trim(result)

def sturm_chain(p):
    """Standard Sturm chain (Fraction). p squarefree assumed or handled."""
    p = trim(p)
    chain = [p, pderiv(p)]
    while True:
        a, b = chain[-2], chain[-1]
        if not b:
            break
        r = prem(a, b)
        if not r:
            break
        chain.append(pscale(r, F(-1)))
    return chain

def prem(a, b):
    """Pseudo-remainder of a by b (Fraction); avoids coefficient blowup via
    leading-coefficient scaling.  Returns remainder list."""
    a = trim(a); b = trim(b)
    if not b:
        return a
    if len(a) < len(b):
        return a
    lb = b[-1]
    degdiff = len(a) - len(b)
    # multiply a by lb^(degdiff+1) to keep division exact-ish (Fraction anyway)
    a = pscale(a, lb ** (degdiff + 1))
    while len(a) >= len(b) and a:
        shift = len(a) - len(b)
        factor = a[-1] / lb
        term = [F(0)] * shift + [factor]
        a = psub(a, pmul(term, b))
        a = trim(a)
    return a

def sign_variations(chain, x):
    """Number of sign changes in chain evaluated at x (zeros skipped)."""
    vals = [peval(p, x) for p in chain]
    signs = [(1 if v > 0 else -1) for v in vals if v != 0]
    return sum(1 for i in range(1, len(signs)) if signs[i] != signs[i - 1])

def count_roots(chain, a, b):
    """Number of distinct real roots in (a, b]."""
    return sign_variations(chain, a) - sign_variations(chain, b)

def isolate_roots(p, lo, hi, maxdepth=60):
    """Bisect to isolate real roots of squarefree p in (lo,hi).
    Returns list of (a,b) intervals each containing exactly one root,
    plus exact rational roots found.  lo,hi Fractions."""
    p = trim(p)
    chain = sturm_chain(p)
    total = count_roots(chain, lo, hi)
    intervals = []
    exact = []
    def rec(a, b, depth):
        n = count_roots(chain, a, b)
        if n == 0:
            return
        # check endpoints / midpoint for exact roots
        mid = (a + b) / 2
        if peval(p, a) == 0:
            exact.append(a)
        if n == 1:
            if peval(p, mid) == 0:
                exact.append(mid)
                return
            if depth >= maxdepth or b - a < F(1, 10**10):
                intervals.append((a, b))
                return
            # refine even single-root intervals to narrow the bracket
            if count_roots(chain, a, mid) == 1:
                rec(a, mid, depth + 1)
            else:
                rec(mid, b, depth + 1)
            return
        if depth >= maxdepth or b - a < F(1, 10**12):
            intervals.append((a, b))
            return
        rec(a, mid, depth + 1)
        rec(mid, b, depth + 1)
    if peval(p, hi) == 0:
        exact.append(hi)
    rec(lo, hi, 0)
    return intervals, sorted(set(exact)), total

def cauchy_bound(p):
    """Cauchy bound: all real/complex roots satisfy |x| <= 1 + max|a_i/a_d|."""
    p = trim(p)
    if len(p) <= 1:
        return F(1)
    lead = p[-1]
    return F(1) + max((abs(a / lead) for a in p[:-1]), default=F(0))

def make_squarefree(p):
    """Return p / gcd(p, p') using polynomial gcd over Fraction."""
    p = trim(p)
    d = pderiv(p)
    g = pgcd(p, d)
    if g and len(g) > 1:
        return pdivexact(p, g)
    return p

def pgcd(a, b):
    a = trim(a); b = trim(b)
    while b:
        a, b = b, prem(a, b)
        b = trim(b)
    # normalize monic
    if a:
        a = pscale(a, F(1) / a[-1])
    return a

def pdivexact(a, b):
    """Exact division a/b assuming b divides a (Fraction)."""
    a = trim(a); b = trim(b)
    if not b:
        raise ZeroDivisionError
    q = [F(0)] * (len(a) - len(b) + 1)
    r = a[:]
    while len(r) >= len(b) and r:
        shift = len(r) - len(b)
        factor = r[-1] / b[-1]
        q[shift] = factor
        r = psub(r, pmul([F(0)] * shift + [factor], b))
        r = trim(r)
    if r:
        raise AssertionError("not exact division")
    return trim(q)