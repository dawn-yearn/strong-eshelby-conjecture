"""Independent exact checks for the polar audit (branch G).

Standard-library only.  This file deliberately avoids importing the internal
polynomial/product routines of science.py except where explicitly comparing
against them.
"""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from math import comb, factorial as fact, prod
from pathlib import Path
import sys

RESEARCH = Path(__file__).resolve().parents[2]
POLAR = RESEARCH / "20270102_polar"
sys.path.insert(0, str(POLAR))
import science as sci

# ---------- independent Cartesian polynomial arithmetic ----------
# Polynomial in (x,y,z), no sphere relation is used until integration.
def padd(p, q, scale=F(1)):
    out = defaultdict(F, p)
    for k, v in q.items():
        out[k] += scale * v
        if out[k] == 0:
            del out[k]
    return dict(out)

def pmul(p, q):
    out = defaultdict(F)
    for (i, j, k), a in p.items():
        for (u, v, w), b in q.items():
            out[(i+u, j+v, k+w)] += a*b
    return {k: v for k, v in out.items() if v}

def ppow(p, n):
    out = {(0, 0, 0): F(1)}
    for _ in range(n):
        out = pmul(out, p)
    return out

def peval(p, x, y, z):
    return sum(a * (x**i) * (y**j) * (z**k) for (i, j, k), a in p.items())

@lru_cache(None)
def monomial_avg(i, j, k):
    if ((i | j | k) & 1):
        return F(0)
    def dfact(m):
        r = 1
        for t in range(1, m, 2):
            r *= t
        return r
    num = dfact(i) * dfact(j) * dfact(k)
    den = 1
    for t in range(1, i+j+k+2, 2):
        den *= t
    return F(num, den)

def sphere_avg(p):
    return sum(a * monomial_avg(*e) for e, a in p.items())

# ---------- independent spherical-harmonic basis ----------
@lru_cache(None)
def legendre_poly(l):
    """P_l(z), dict exponent -> Fraction."""
    if l == 0:
        return {0: F(1)}
    if l == 1:
        return {1: F(1)}
    p0 = legendre_poly(l-1)
    p1 = legendre_poly(l-2)
    out = defaultdict(F)
    # (2l-1) z P_{l-1} - (l-1) P_{l-2}
    for e, a in p0.items():
        out[e+1] += F(2*l-1, l) * a
    for e, a in p1.items():
        out[e] -= F(l-1, l) * a
    return {e: a for e, a in out.items() if a}

@lru_cache(None)
def poly_derivative(p_tuple, order):
    p = dict(p_tuple)
    for _ in range(order):
        p = {e-1: a*e for e, a in p.items() if e >= 1}
    return tuple(sorted(p.items()))

def z_poly_deriv(l, m):
    base = legendre_poly(l)
    for _ in range(m):
        base = {e-1: a*e for e, a in base.items() if e >= 1}
    return base

def sector_xy(m):
    """Re((x+iy)^m) for m>0, Im(...) for m<0, and 1 for m=0."""
    h = abs(m)
    out = {}
    if m == 0:
        return {(0, 0): F(1)}
    # (x+iy)^h = sum_j C(h,j) i^j x^{h-j} y^j
    for j in range(h+1):
        if m > 0:
            if j % 2:
                continue
            coeff = F((-1) ** (j // 2) * comb(h, j))
        else:
            if j % 2 == 0:
                continue
            coeff = F(((-1) ** ((j - 1) // 2)) * comb(h, j))
        out[(h-j, j)] = coeff
    return out

@lru_cache(None)
def basis_poly(l, m):
    """Homogeneous Cartesian polynomial for the science basis Y_{l,m}."""
    zpart = z_poly_deriv(l, abs(m))
    xy = sector_xy(m)
    out = defaultdict(F)
    for (i, j), a in xy.items():
        for d, b in zpart.items():
            out[(i, j, d)] += a*b
    return dict(out)

def basis_eval(l, m, x, y, z):
    return peval(basis_poly(l, m), x, y, z)

# ---------- checks ----------
def sphere_reduce(p):
    """Reduce a polynomial modulo x^2+y^2+z^2=1 to A(x,y)+z B(x,y)."""
    out = defaultdict(F)
    for (i, j, k), a in p.items():
        e = k & 1
        r = k // 2
        # (1 - x^2 - y^2)^r
        poly2 = {(0, 0): F(1)}
        for _ in range(r):
            new = defaultdict(F)
            for (u, v), c in poly2.items():
                new[(u, v)] += c
                new[(u+2, v)] -= c
                new[(u, v+2)] -= c
            poly2 = dict(new)
        for (u, v), c in poly2.items():
            out[(i+u, j+v, e)] += a*c
    return {k: v for k, v in out.items() if v}

def check_coupling(max_l=4):
    keys = [(l, m) for l in range(0, max_l+1) for m in range(-l, l+1)]
    count = 0
    for a in keys:
        for b in keys:
            if a[0] + b[0] > 2*max_l:
                continue
            prodpoly = pmul(basis_poly(*a), basis_poly(*b))
            coeffs = sci.coupling(a, b)
            rec = {}
            for (l, m), c in coeffs.items():
                if c:
                    rec = padd(rec, basis_poly(l, m), F(c))
            if sphere_reduce(rec) != sphere_reduce(prodpoly):
                raise AssertionError(("coupling mismatch", a, b, coeffs,
                                      sphere_reduce(rec), sphere_reduce(prodpoly)))
            count += 1
    return count

def shape_num_poly(task):
    """Reconstruct the numerator 1 + a A + eps a^2 B as Cartesian polynomial.

    B is computed independently by harmonic projection of A^2.
    """
    m = int(task["m"])
    a = F(task["a"])
    tilt = F(task.get("tilt", "0"))
    mix = F(task.get("mix", "0"))
    extra = int(task.get("extra", m+1))
    A = {(i, j, 0): c for (i, j), c in sector_xy(m).items()}
    if mix:
        A = padd(A, {(i, j, 0): c*mix for (i, j), c in sector_xy(extra).items()})
    if tilt:
        # 2 tilt x z
        A = padd(A, {(1, 0, 1): 2*tilt})
    H = padd({(0, 0, 0): F(1)}, A, a)
    if int(task.get("order", 1)) == 2:
        sq = pmul(A, A)
        B = {}
        maxdeg = 2*max([m, extra if mix else 0, 2 if tilt else 0])
        # project A^2 onto cos harmonics (l,s), non-sectoral l>=3, s<l
        for l in range(3, maxdeg+1):
            for s in range(0, l):
                bp = basis_poly(l, s)
                num = sphere_avg(pmul(sq, bp))
                den = sphere_avg(pmul(bp, bp))
                if num:
                    coeff = num / den * F(l-1, 2)
                    B = padd(B, bp, coeff)
        H = padd(H, B, a*a)
    return H

def check_shape_and_moments():
    tasks = [
        dict(m=3, a="1/8", order=1, tilt="0", mix="0", extra=4),
        dict(m=3, a="1/8", order=2, tilt="0", mix="0", extra=4),
        dict(m=3, a="1/8", order=2, tilt="1/2", mix="0", extra=4),
        dict(m=4, a="1/10", order=2, tilt="1/2", mix="1/2", extra=5),
    ]
    results = []
    for task in tasks:
        den, Hcode, bdcode = sci.make_shape(task)
        Hnum = shape_num_poly(task)
        # Compare radial numerator at generic rational point
        # Use a Pythagorean rational point on the sphere.
        x, y, z = F(3, 13), F(4, 13), F(12, 13)
        code_val = F(0)
        for j, poly in Hcode.items():
            for d, coeff in poly.items():
                code_val += F(coeff, den) * (x**(abs(j) if False else 1))
        # reconstruct code radial value via Laurent Fourier / complex sectors
        # Easier: evaluate Hcode sum_j c_j(z) * (Re/Im w^|j|) with factor 2 for j>0.
        # Build complex x+iy powers symbolically at rational x,y.
        def wpow(j):
            # return Re/Im of (x+iy)^j using exact rational arithmetic
            re = F(0); im = F(0)
            for q in range(j+1):
                c = F(comb(j, q))
                # (x+iy)^j term i^q x^{j-q} y^q
                if q % 4 == 0: re += c * x**(j-q) * y**q
                elif q % 4 == 1: im += c * x**(j-q) * y**q
                elif q % 4 == 2: re -= c * x**(j-q) * y**q
                else: im -= c * x**(j-q) * y**q
            return re, im
        code_val = F(0)
        for j, poly in Hcode.items():
            zpoly = sum(F(coeff, den) * z**d for d, coeff in poly.items())
            if j == 0:
                code_val += zpoly
            elif j > 0:
                code_val += 2 * zpoly * wpow(j)[0]
            else:
                # not used by these tasks
                code_val += 2 * zpoly * wpow(-j)[1]
        true_val = peval(Hnum, x, y, z)
        # both are divided by 1+bdcode
        if code_val != true_val / (1+bdcode):
            raise AssertionError(("shape eval mismatch", task, code_val, true_val/(1+bdcode), bdcode))
        results.append((task, str(bdcode)))
    return results

def check_moments_against_shape():
    tasks = [
        dict(m=3, a="1/8", order=1, tilt="0", mix="0", extra=4),
        dict(m=3, a="1/8", order=2, tilt="0", mix="0", extra=4),
        dict(m=3, a="1/8", order=2, tilt="1/2", mix="0", extra=4),
    ]
    req = {
        0: {(0, 0)},
        2: {(0, 0), (2, 0), (2, 1), (2, 2), (2, -1)},
        4: {(0, 0), (2, 0), (4, 0), (4, 1), (4, 4)},
        6: {(0, 0), (2, 1), (4, 2), (6, 0)},
    }
    summary = []
    for task in tasks:
        den, Hcode, bd = sci.make_shape(task)
        Rpoly = shape_num_poly(task)
        # match code's denominator 1+bd
        scale = F(1, 1+bd)
        Rpoly = {k: v*scale for k, v in Rpoly.items()}
        M,_ = sci.moments(task, req)
        for d, ys in req.items():
            power = ppow(Rpoly, d+3)
            for l, m in ys:
                if l > d or ((d-l) & 1):
                    continue
                bp = basis_poly(l, m)
                integrand = pmul(power, bp)
                val = F(3, d+3) * sphere_avg(integrand)
                if val != M[d, (l, m)]:
                    raise AssertionError(("moment mismatch", task, d, l, m, val, M[d,(l,m)]))
        summary.append((task, len(M), str(bd)))
    return summary

def solid_basis(l, m):
    """Homogeneous harmonic polynomial extending basis Y_{l,m}."""
    h = abs(m)
    sect = {(i, j, 0): c for (i, j), c in sector_xy(m).items()}
    zd = z_poly_deriv(l, h)
    r2 = {(2, 0, 0): F(1), (0, 2, 0): F(1), (0, 0, 2): F(1)}
    out = {}
    for d, a in zd.items():
        rem = l - h - d
        if rem < 0 or rem % 2:
            raise AssertionError((l, m, d))
        term = pmul(sect, pmul({(0, 0, d): a}, ppow(r2, rem // 2)))
        out = padd(out, term)
    return out

def check_radial_transfer():
    """Check the Legendre/radial formula for S_{n,l}(x) with p=1."""
    x, y, z = F(1, 5), F(2, 5), F(2, 5)
    r2 = x*x + y*y + z*z
    if r2 != F(9, 25):
        raise AssertionError
    r = F(3, 5)
    for n in range(0, 9):
        for l in range(0, n+1):
            if (n-l) % 2:
                continue
            der = {e-1: a*e for e, a in sci.leg(n+1).items() if e >= 1}
            pv = {}
            for q, b in der.items():
                for i in range(q+1):
                    for j in range(q-i+1):
                        k = q-i-j
                        c = b*comb(q, i)*comb(q-i, j)*(x**i)*(y**j)*(z**k)
                        pv[(i, j, k)] = pv.get((i, j, k), F(0)) + c
            for m in range(-l, l+1):
                val = sphere_avg(pmul(pv, basis_poly(l, m)))
                rad = sci.radial(n, l)
                pred = sum(c*(r**(q-l))*peval(solid_basis(l, m), x, y, z)
                           for q, c in rad.items())
                if val != pred:
                    raise AssertionError(("radial mismatch", n, l, m, val, pred))
    return "n<=8 all (l,m)"

def check_ellipsoid_moments():
    """Independent affine-map integration for ellipsoid semiaxes (1,1,t)."""
    task = dict(shape="ellipsoid", ratio="2/3")
    req = {d: {(l, m) for l in range(d+1) for m in range(-l, l+1)
               if (d-l) % 2 == 0} for d in range(0, 6)}
    M, _ = sci.moments(task, req)
    t = F(2, 3)
    def ball_int(P):
        tot = F(0)
        for (i, j, k), a in P.items():
            d = i+j+k
            tot += a * F(3, d+3) * sphere_avg({(i, j, k): F(1)})
        return tot
    for d, ys in req.items():
        for l, m in ys:
            H = solid_basis(l, m)
            Hsub = {(i, j, k): a*(t**k) for (i, j, k), a in H.items()}
            q = (d-l)//2
            r2 = {(2, 0, 0): F(1), (0, 2, 0): F(1), (0, 0, 2): t*t}
            P = pmul(Hsub, ppow(r2, q))
            val = t * ball_int(P)
            if val != M[d, (l, m)]:
                raise AssertionError(("ellipsoid moment", d, l, m, val, M[d,(l,m)]))
    return "d<=5 all harmonics"

if __name__ == "__main__":
    n = check_coupling(4)
    print("coupling checks OK:", n)
    print("shape checks:", check_shape_and_moments())
    print("moment checks:", check_moments_against_shape())
    print("ellipsoid moments:", check_ellipsoid_moments())
    print("radial transfer p=1:", check_radial_transfer())
