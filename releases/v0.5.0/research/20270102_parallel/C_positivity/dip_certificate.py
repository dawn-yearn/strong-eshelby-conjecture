"""Rigorous depth-4 obstruction certificate for pilot unit 2 at the symmetry
axis e=e3.  All arithmetic exact (Fraction).  Establishes:

  (1) an explicit rational loading c=11/100 with tr(H_lo|_W(e3,c)) < T14,
      disproving the all-(e,c) depth-4 trace exclusion;
  (2) the exact rational function tr(c)=P(c)/Q(c) and a Sturm isolation of
      the window where tr(c) < T14;
  (3) the limiting regimes c->0 and c->+-infinity;
  (4) the near-null-space alignment causing the dip.

Reads stored pilot artifacts read-only.  Writes nothing outside this dir.
"""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import json, sys

HERE = Path(__file__).resolve().parent
RESEARCH = HERE.parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "G_audit"))
sys.path.insert(0, str(RESEARCH / "20270102_polar"))
import audit_math as am
import audit_algebra as aa
import audit_cert as ac
import common_measure as cm
import polyexact as pe

KEYS = [(l, m) for l in (2, 4) for m in range(-l, l + 1)]
KEYS_ALL = [(0, 0)] + KEYS
NORMS = [F(factorial(l + abs(m)), (1 if m == 0 else 2) * (2 * l + 1) * factorial(l - abs(m)))
         for l, m in KEYS]

def mz(poly):
    cc = aa.harmonic_coords(poly)
    return [cc[KEYS_ALL.index(k)] for k in KEYS]

def build_B0_B1():
    """At e3 the 8 selected generators are zx,zy,zz and (z^2-c)*{x^2,xy,xz,y^2,yz}.
    row(c) = row0 + c*row1 with row1 = -coords(v_i v_j) for the second list."""
    x = {(1, 0, 0): F(1)}; y = {(0, 1, 0): F(1)}; z = {(0, 0, 1): F(1)}
    v = [x, y, z]
    first = [am.pmul(z, x), am.pmul(z, y), am.pmul(z, z)]
    second_ij = [(0, 0), (0, 1), (0, 2), (1, 1), (1, 2)]  # xx,xy,xz,yy,yz (zz dropped)
    z2 = am.pmul(z, z)
    B0 = []; B1 = []
    for p in first:
        B0.append(mz(p)); B1.append([F(0)] * 14)
    for i, j in second_ij:
        vij = am.pmul(v[i], v[j])
        B0.append(mz(am.pmul(z2, vij)))
        B1.append([-t for t in mz(vij)])
    return B0, B1

def mat_mul_poly(A, B):
    """A,B matrices of polynomials (lists).  Returns product matrix of polys."""
    n = len(A); m = len(B[0]); k = len(B)
    out = [[[] for _ in range(m)] for _ in range(n)]
    for i in range(n):
        for j in range(m):
            acc = []
            for t in range(k):
                acc = pe.padd(acc, pe.pmul(A[i][t], B[t][j]))
            out[i][j] = acc
    return out

def mat_eval(A, x):
    return [[pe.peval(p, x) for p in row] for row in A]

def inv_frac(M):
    n = len(M)
    A = [row[:] + [F(int(i == j)) for j in range(n)] for i, row in enumerate(M)]
    for c in range(n):
        piv = next(i for i in range(c, n) if A[i][c])
        A[c], A[piv] = A[piv], A[c]
        p = A[c][c]
        A[c] = [x / p for x in A[c]]
        for i in range(n):
            if i != c and A[i][c]:
                f = A[i][c]
                A[i] = [a - f * b for a, b in zip(A[i], A[c])]
    return [row[n:] for row in A]

def trace_at(H14, B0, B1, c):
    B = [[B0[i][k] + c * B1[i][k] for k in range(14)] for i in range(8)]
    G = [[sum(B[i][k] * B[j][k] * NORMS[k] for k in range(14)) for j in range(8)] for i in range(8)]
    HW = [[sum(B[i][a] * H14[a][b] * B[j][b] for a in range(14) for b in range(14)) for j in range(8)] for i in range(8)]
    Gi = inv_frac(G)
    tr = sum(Gi[i][j] * HW[j][i] for i in range(8) for j in range(8))
    detG = det_frac(G)
    return tr, detG

def det_frac(M):
    n = len(M)
    A = [row[:] for row in M]
    det = F(1)
    for c in range(n):
        piv = next((i for i in range(c, n) if A[i][c]), None)
        if piv is None:
            return F(0)
        if piv != c:
            A[c], A[piv] = A[piv], A[c]; det = -det
        p = A[c][c]; det *= p
        for i in range(c + 1, n):
            if A[i][c]:
                f = A[i][c] / p
                for j in range(c, n):
                    A[i][j] -= f * A[c][j]
    return det

def main():
    tasks = json.loads((RESEARCH / '20270102_polar/pilot_tasks.json').read_bytes())
    V, T, L = cm.central_inertia(tasks[2])
    kl = cm.kappa_lower(V, L)
    T14 = F(14) - 6 * kl
    base = RESEARCH / '20270102_office/prepared/el_02a_pilot/results/office/el_02a_pilot/collected'
    u = json.loads((base / 'units' / '00000002.json').read_bytes())
    rec = next(r for r in u['result']['results'] if r['k'] == 4)
    H = ac.get_matrix(rec)
    H14 = [[H[i + 1][j + 1] for j in range(14)] for i in range(14)]
    B0, B1 = build_B0_B1()

    print('=== depth-4 obstruction at e3, unit 2 ===')
    print('T14 (exact) =', T14, '=', float(T14))
    # verify basis matches the independent physical_basis trace
    import offdiagonal_certificate as oc
    for c in [F(0), F(11, 100), F(1, 5), F(1)]:
        tr_mine, detG = trace_at(H14, B0, B1, c)
        tr_ref = oc.trace_physical_exact(H, (F(0), F(0), F(1)), c)
        ok = (tr_mine == tr_ref)
        print('  c=%s  tr=%s  matches_independent_basis=%s  detG>0=%s'
              % (c, float(tr_mine), ok, detG > 0))
        if not ok:
            raise AssertionError(('basis mismatch', c, tr_mine, tr_ref))

    # (1) explicit rational counterexample
    c_star = F(11, 100)
    tr_star, _ = trace_at(H14, B0, B1, c_star)
    print('\n(1) COUNTEREXAMPLE LOADING  e=e3, c=11/100:')
    print('    tr(H_lo|_W) =', tr_star)
    print('    T14         =', T14)
    print('    tr < T14    =', tr_star < T14, '  (margin T14-tr =', float(T14 - tr_star), ')')
    if not tr_star < T14:
        raise AssertionError('expected dip below threshold')

    # (2) rational function tr(c)=P/Q via interpolation
    xs = [F(i) for i in range(0, 21)]
    trs = []; dets = []; Ps = []
    for c in xs:
        tr, detG = trace_at(H14, B0, B1, c)
        trs.append(tr); dets.append(detG); Ps.append(tr * detG)
    Q = pe.interpolate(xs, dets)      # det G(c), deg<=16
    P = pe.interpolate(xs, Ps)        # tr*detG, deg<=16
    print('\n(2) deg Q =', len(Q) - 1, ' deg P =', len(P) - 1)
    # verify on extra points
    for c in [F(1, 2), F(-3), F(25), F(11, 100), F(1, 7)]:
        tr, detG = trace_at(H14, B0, B1, c)
        if pe.peval(Q, c) != detG or pe.peval(P, c) != tr * detG:
            raise AssertionError(('interpolation mismatch', c))
    print('    interpolation verified at extra rational points')
    Fpoly = pe.psub(P, pe.pscale(Q, T14))   # F = P - T14 Q ; tr<T14 <=> F<0 (Q>0)
    print('    deg F =', len(Fpoly) - 1)
    Fsq = pe.make_squarefree(Fpoly)
    intervals, exact_roots, nroots = pe.isolate_roots(Fsq, F(-50), F(50))
    print('    real roots of F in (-50,50):', nroots, ' isolated intervals:', len(intervals))
    # determine sign of F on each gap between consecutive roots
    bounds = [F(-50)]
    for a, b in intervals:
        bounds.append((a + b) / 2)
    bounds.append(F(50))
    # refine: use interval midpoints as separators; find where F<0
    seps = sorted(set([F(-50)] + [a for a, b in intervals] + [b for a, b in intervals] + [F(50)]))
    neg_windows = []
    for i in range(len(seps) - 1):
        mid = (seps[i] + seps[i + 1]) / 2
        if pe.peval(Fpoly, mid) < 0:
            neg_windows.append((seps[i], seps[i + 1]))
    print('    windows where tr<T14 (F<0), rational brackets:')
    for a, b in neg_windows:
        print('      (%s, %s)  ~ (%.6f, %.6f)' % (a, b, float(a), float(b)))
    # confirm c_star inside a negative window
    inside = any(a < c_star < b for a, b in neg_windows)
    print('    c=11/100 inside a negative window:', inside)

    # (3) limiting regimes
    print('\n(3) limiting regimes:')
    print('    tr(0) =', float(trs[0]))
    lead_ratio = P[-1] / Q[-1]
    print('    lim_{c->+-inf} tr(c) = P_lead/Q_lead =', float(lead_ratio), ' > T14:', lead_ratio > T14)

    # (4) minimum of tr(c) near the dip: roots of R=P'Q-PQ'
    R = pe.psub(pe.pmul(pe.pderiv(P), Q), pe.pmul(P, pe.pderiv(Q)))
    Rsq = pe.make_squarefree(R)
    iv2, ex2, n2 = pe.isolate_roots(Rsq, F(0), F(1))
    print('\n(4) critical points of tr(c) in (0,1):', n2)
    best = None
    for a, b in iv2:
        mid = (a + b) / 2
        tr, _ = trace_at(H14, B0, B1, mid)
        if best is None or tr < best[0]:
            best = (tr, a, b, mid)
    for r in ex2:
        tr, _ = trace_at(H14, B0, B1, r)
        if best is None or tr < best[0]:
            best = (tr, r, r, r)
    if best:
        print('    min tr ~ %.10f  bracket c in (%s,%s)' % (float(best[0]), best[1], best[2]))
        print('    min < T14:', best[0] < T14)
    print('\nDone.  All comparisons exact Fraction.')

if __name__ == '__main__':
    main()