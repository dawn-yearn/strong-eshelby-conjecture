"""Independent direct check of G and L assembly on a small non-ellipsoid."""
from fractions import Fraction as F
from functools import lru_cache
from math import comb
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import audit_math as am
import audit_algebra as aa
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "20270102_polar"))
import science as sci

def solid_basis(l, m):
    """Harmonic homogeneous polynomial extending science basis Y_{l,m}."""
    h = abs(m)
    sect = {(i, j, 0): c for (i, j), c in am.sector_xy(m).items()}
    zd = am.z_poly_deriv(l, h)
    r2 = {(2, 0, 0): F(1), (0, 2, 0): F(1), (0, 0, 2): F(1)}
    out = {}
    for d, a in zd.items():
        rem = l - h - d
        if rem < 0 or rem % 2:
            raise AssertionError((l, m, d))
        term = am.pmul(sect, am.pmul({(0, 0, d): a}, am.ppow(r2, rem // 2)))
        out = am.padd(out, term)
    return out

def monomial_direction_decomp(i, j, k):
    """Decompose v1^i v2^j v3^k on S^2 into KEYS coords (degrees <= d)."""
    p = {(i, j, k): F(1)}
    d = i + j + k
    keys = [(l, m) for l in range(0, d+1) for m in range(-l, l+1) if (l - d) % 2 == 0 or l <= d]
    # use all degrees up to d (parity not important; odd vanish)
    out = {}
    for l in range(0, d+1):
        for m in range(-l, l+1):
            bp = am.basis_poly(l, m)
            num = am.sphere_avg(am.pmul(p, bp))
            if num:
                den = am.sphere_avg(am.pmul(bp, bp))
                out[(l, m)] = num / den
    return out

class ShapeIntegration:
    def __init__(self, Rpoly):
        self.R = Rpoly
        self.rpow = {}
        self.Mcache = {}
    def Rpower(self, n):
        if n not in self.rpow:
            self.rpow[n] = am.ppow(self.R, n)
        return self.rpow[n]
    def moment(self, d, l, m):
        key = (d, l, m)
        if key not in self.Mcache:
            Rpow = self.Rpower(d+3)
            bp = am.basis_poly(l, m)
            val = F(3, d+3) * am.sphere_avg(am.pmul(Rpow, bp))
            self.Mcache[key] = val
        return self.Mcache[key]
    def integral_poly(self, P):
        total = F(0)
        for (i, j, k), a in P.items():
            if not a:
                continue
            d = i+j+k
            for (l, m), c in monomial_direction_decomp(i, j, k).items():
                total += a * c * self.moment(d, l, m)
        return total

def ball_integral_poly(P):
    total = F(0)
    for (i, j, k), a in P.items():
        if not a:
            continue
        d = i+j+k
        # only l=0 harmonic component of direction monomial
        const = am.sphere_avg({(i, j, k): F(1)})
        total += a * const * F(3, d+3)
    return total

def check():
    task = dict(m=3, a="1/8", order=1, tilt="0", mix="0", extra=4,
                cut=2, k=[1], probe=0)
    axes = sci.spec(task)
    depth = 1
    req = sci.request(axes, depth)
    # independent moments
    den, Hcode, bd = sci.make_shape(task)
    Rnum = am.shape_num_poly(task)
    R = {e: v / (1+bd) for e, v in Rnum.items()}
    SI = ShapeIntegration(R)
    M_code, _ = sci.moments(task, req)
    for (d, h), val in M_code.items():
        if SI.moment(d, h[0], h[1]) != val:
            raise AssertionError(("independent M mismatch", d, h, SI.moment(d,h[0],h[1]), val))
    V_code, G_code, L_code = sci.assemble(axes, M_code, depth)
    V = SI.integral_poly({(0, 0, 0): F(1)})
    if V != V_code:
        raise AssertionError(("V", V, V_code))
    # probes f_i and their integrals
    f_polys = []
    mvals = []
    for (l, m) in axes:
        chi = am.ppow({(2, 0, 0): F(1), (0, 2, 0): F(1), (0, 0, 2): F(1)}, 0)
        r2 = {(2, 0, 0): F(1), (0, 2, 0): F(1), (0, 0, 2): F(1)}
        f = am.pmul(am.padd({(0, 0, 0): F(1)}, r2, -1), solid_basis(l, m))
        f_polys.append(f)
        mvals.append(SI.integral_poly(f))
    # G independent
    G = []
    for i in range(len(axes)):
        row = []
        for j in range(i+1):
            prod = am.pmul(f_polys[i], f_polys[j])
            omega = SI.integral_poly(prod)
            full = ball_integral_poly(prod)
            val = full - omega + mvals[i]*mvals[j]/V
            if val != G_code[i][j]:
                raise AssertionError(("G mismatch", i, j, val, G_code[i][j]))
            row.append(val)
        G.append(row)
    # L independent: expand f_i in radial orthogonal basis verified earlier, then direct transfer
    # Precompute P'_{n+1} polynomial coefficients by exponent q.
    # For each probe i, symbol b:
    for ii, (l, m) in enumerate(axes):
        al = sci.expand(depth, l)
        ypoly = am.basis_poly(l, m)
        for jj, (ls, ms) in enumerate(sci.SYMS):
            bpoly = am.basis_poly(ls, ms)
            # p_b on sphere represented by bpoly; product with y on sphere
            prod_ang = am.pmul(ypoly, bpoly)
            # T_p(S_{n,l}1_B)(x) = int P'_{n+1}(v.x) prod_ang(v) dsigma
            # integrate x over Omega directly:
            total = F(0)
            for n, coeff in al.items():
                if coeff == 0:
                    continue
                # pdot polynomial in v: P'_{n+1}(v.x)
                der = {e-1: a*e for e, a in sci.leg(n+1).items() if e >= 1}
                # For each term bq (v.x)^q, expand in x monomials alpha and v^alpha
                # integral over v of v^alpha * prod_ang(v)
                # then integrate x^alpha over Omega.
                Sn_int = F(0)
                for q, bq in der.items():
                    if bq == 0:
                        continue
                    for a in range(q+1):
                        for bb in range(q-a+1):
                            c = q-a-bb
                            mult = comb(q, a)*comb(q-a, bb)
                            # coefficient bq*mult * x1^a x2^bb x3^c
                            # angular integral int v1^a v2^bb v3^c prod_ang(v)
                            vmon = {(a, bb, c): F(1)}
                            angint = am.sphere_avg(am.pmul(vmon, prod_ang))
                            if angint:
                                # integral over Omega x^alpha = r^{d} v^alpha
                                d = q
                                # decompose v^alpha into harmonics and use SI.moment(d,l,m)
                                xint = F(0)
                                for (hl, hm), hc in monomial_direction_decomp(a, bb, c).items():
                                    xint += hc * SI.moment(d, hl, hm)
                                Sn_int += bq * mult * angint * xint
                total += coeff * Sn_int
            if total != L_code[ii][jj]:
                raise AssertionError(("L mismatch", ii, jj, (l,m),(ls,ms), total, L_code[ii][jj]))
    return len(axes), len(sci.SYMS), V, 'all G,L entries matched'

if __name__ == "__main__":
    print(check())
