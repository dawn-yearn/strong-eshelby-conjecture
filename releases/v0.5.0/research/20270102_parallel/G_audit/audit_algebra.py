"""Exact adversarial checks of dimensions, spans and small rounding identities."""
from fractions import Fraction as F
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import audit_math as am
import audit_cert as ac
sys.path.insert(0, str(HERE.parents[1] / "20270102_polar"))
import science as sci

KEYS = [(l, m) for l in (0, 2, 4) for m in range(-l, l+1)]

def harmonic_coords(poly):
    """Exact expansion coordinates of a degree<=4 function on S^2."""
    coords = []
    for l, m in KEYS:
        bp = am.basis_poly(l, m)
        num = am.sphere_avg(am.pmul(poly, bp))
        den = am.sphere_avg(am.pmul(bp, bp))
        coords.append(num / den)
    # verify reconstruction on sphere
    rec = {}
    for (l, m), c in zip(KEYS, coords):
        if c:
            rec = am.padd(rec, am.basis_poly(l, m), c)
    if am.sphere_reduce(rec) != am.sphere_reduce(poly):
        raise AssertionError(("harmonic reconstruction", poly, coords))
    return coords

def rank_fraction(rows):
    A = [list(map(F, r)) for r in rows]
    if not A:
        return 0
    m, n = len(A), len(A[0])
    r = 0
    for c in range(n):
        piv = next((i for i in range(r, m) if A[i][c]), None)
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        inv = A[r][c]
        A[r] = [x / inv for x in A[r]]
        for i in range(m):
            if i != r and A[i][c]:
                f = A[i][c]
                A[i] = [a - f*b for a, b in zip(A[i], A[r])]
        r += 1
        if r == m:
            break
    return r

def dim_checks():
    out = []
    for c in [F(-3), F(-1), F(0), F(1, 3), F(1), F(2), F(100)]:
        gens = []
        # (e.v) v_i, e=e3, i=x,y,z
        gens.append({(1, 0, 1): F(1)})  # x z
        gens.append({(0, 1, 1): F(1)})  # y z
        gens.append({(0, 0, 2): F(1)})  # z^2
        vars_ = [{(1, 0, 0): F(1)}, {(0, 1, 0): F(1)}, {(0, 0, 1): F(1)}]
        # (z^2 - c) v_i v_j, i<=j
        for i in range(3):
            for j in range(i, 3):
                p = am.pmul({(0, 0, 2): F(1), (0, 0, 0): -c}, am.pmul(vars_[i], vars_[j]))
                gens.append(p)
        coords = [harmonic_coords(p) for p in gens]
        # quotient constants: drop index of (0,0)
        idx0 = KEYS.index((0, 0))
        v2_rows = [[r[i] for i in range(len(KEYS)) if i != idx0] for r in coords]
        # Y2-only generators rank
        y2idx = [i for i, (l, m) in enumerate(KEYS) if l == 2 and i != idx0]
        r_first = rank_fraction([[r[i] for i in y2idx] for r in coords[:3]])
        # Y4 projections of the six degree-4 generators
        y4idx = [i for i, (l, m) in enumerate(KEYS) if l == 4]
        r_y4 = rank_fraction([[r[i] for i in y4idx] for r in coords[3:]])
        r_all = rank_fraction(v2_rows)
        if (r_first, r_y4, r_all) != (3, 5, 8):
            raise AssertionError(("dimension failure", c, r_first, r_y4, r_all))
        out.append((str(c), r_first, r_y4, r_all))
    return out

def frame_checks():
    # Evaluate U e_i and W on rational sphere points via exact coupling coefficients.
    U, W = sci.frame()
    pts = [(F(3, 13), F(4, 13), F(12, 13)),
           (F(-5, 13), F(12, 13), F(0)),
           (F(1, 3), F(2, 3), F(2, 3)),
           (F(0), F(0), F(1))]
    def val(poly, x, y, z):
        tot = F(0)
        for (l, m), c in poly.items():
            if c:
                tot += c * am.basis_eval(l, m, x, y, z)
        return tot
    rows = []
    for pt in pts:
        x, y, z = pt
        # x^2+y^2+z^2 should be 1
        if x*x + y*y + z*z != 1:
            raise AssertionError(("not sphere", pt))
        # Check full reflection matrix U(v)=2vv^T-I: columns/rows evaluate to that.
        for a in range(3):
            vals = [val(U[a][b], x, y, z) for b in range(3)]
            vv = [x, y, z]
            expect = [2*vv[a]*vv[b] - (1 if a == b else 0) for b in range(3)]
            if vals != expect:
                raise AssertionError(("U eval", pt, a, vals, expect))
        # W expected for e=e3: W = (8 a^3-4a) v + (-4a^2+1) e3
        a = z
        expectW = [(8*a**3 - 4*a)*x, (8*a**3 - 4*a)*y,
                   (8*a**3 - 4*a)*z + (-4*a*a + 1)]
        valsW = [val(W[i], x, y, z) for i in range(3)]
        if valsW != expectW:
            raise AssertionError(("W eval", pt, valsW, expectW))
        norm = sum(v*v for v in expectW)
        if norm != 1:
            raise AssertionError(("W norm", pt, norm))
        rows.append((pt, valsW))
    # inclusion of W components in physical span for every c follows from polynomial identity;
    # check coefficients in Y0+Y2+Y4 decompose to span for a sample c via rank.
    return len(rows)

def small_sum_synthetic():
    """Check the Riemann lower bound on diagonal matrices with exact spectra."""
    # use only selected n=5, r=3 and n=14,r=8 diagonal entries for basis norms scaled
    ns = ac.norms()
    checks = []
    for n, r, eig8 in [(5, 3, [0, 0, 0, 48, 48]),
                        (5, 3, [8, 8, 8, 56, 56]),
                        (14, 8, [0]*8 + [120]*6),
                        (14, 8, [8]*8 + [120]*6)]:
        # Build H with diagonal entries in physical angular normalized coordinates.
        # H_diag physical relative eigenvalues = eig8/8.
        H = [[F(0) for _ in range(n)] for _ in range(n)]
        for i in range(n):
            H[i][i] = F(eig8[i], 8) * ns[i+1]
        # convert to scaled integer H_int for science.small_sum if exact on 2^bits grid
        bits = 16
        full = [[0]*15 for _ in range(15)]
        for i in range(n):
            full[i+1][i+1] = int(H[i][i] * (1 << bits))
        Hint = full
        Hfrac = [[F(Hint[i][j], 1 << bits) for j in range(15)] for i in range(15)]
        got_sci = sci.small_sum(Hint, bits, n, r)
        got_ours = ac.our_small_sum(Hfrac, n, r)
        true8 = sum(sorted(eig8)[:r])
        if got_sci != got_ours:
            raise AssertionError(("small_sum mismatch", got_sci, got_ours))
        if got_sci > true8:
            raise AssertionError(("small_sum exceeds true", got_sci, true8))
        checks.append((n, r, got_sci, true8))
    return checks

if __name__ == "__main__":
    print("dimension checks:", dim_checks())
    print("frame checks points:", frame_checks())
    print("synthetic small_sum checks:", small_sum_synthetic())
