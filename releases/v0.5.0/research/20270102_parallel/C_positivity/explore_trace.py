"""Exploratory float scan of tr(H|_W(e,c)) for pilot unit 2 depth 4.

NOT a certificate.  Locates the global minimum over axes e and parameter c
(including limiting regimes) to guide the exact certificate.  Reads the
stored lower matrix (read-only) and the G-audit / polar helpers.
"""
from fractions import Fraction as F
from math import factorial, sin, cos, pi, sqrt
from pathlib import Path
import json, sys

HERE = Path(__file__).resolve().parent
RESEARCH = HERE.parents[1]
sys.path.insert(0, str(HERE.parent / "G_audit"))
sys.path.insert(0, str(RESEARCH / "20270102_polar"))
import audit_math as am
import audit_cert as ac
import common_measure as cm

KEYS = [(l, m) for l in (2, 4) for m in range(-l, l + 1)]
KEYS_ALL = [(0, 0)] + KEYS
NORMS = [float(F(factorial(l + abs(m)), (1 if m == 0 else 2) * (2 * l + 1) * factorial(l - abs(m))))
         for l, m in KEYS]

# ---- float harmonic machinery (basis polys + monomial averages precomputed) ----
_BP = [am.basis_poly(l, m) for l, m in KEYS_ALL]          # exact dict
_BPf = [{e: float(v) for e, v in bp.items()} for bp in _BP]
_MON = {}
def monavg(i, j, k):
    key = (i, j, k)
    if key not in _MON:
        _MON[key] = float(am.monomial_avg(i, j, k))
    return _MON[key]

def pmulf(p, q):
    out = {}
    for (i, j, k), a in p.items():
        for (u, v, w), b in q.items():
            key = (i + u, j + v, k + w)
            out[key] = out.get(key, 0.0) + a * b
    return out

def savg(p):
    return sum(a * monavg(*e) for e, a in p.items())

_DEN = [savg(pmulf(bp, bp)) for bp in _BPf]
def coordsf(poly):
    pf = {e: float(v) for e, v in poly.items()}
    return [savg(pmulf(pf, bp)) / d for bp, d in zip(_BPf, _DEN)]

def meanzero(poly):
    cc = coordsf(poly)
    return [cc[KEYS_ALL.index(k)] for k in KEYS]

def paddf(p, q, s=1.0):
    out = dict(p)
    for k, v in q.items():
        out[k] = out.get(k, 0.0) + s * v
    return {k: v for k, v in out.items() if v != 0.0}

def gens(e, c):
    ex, ey, ez = e
    E = {(1, 0, 0): ex, (0, 1, 0): ey, (0, 0, 1): ez}
    coords = [{(1, 0, 0): 1.0}, {(0, 1, 0): 1.0}, {(0, 0, 1): 1.0}]
    g = [pmulf(E, v) for v in coords]
    E2 = pmulf(E, E)
    R2 = {(2, 0, 0): 1.0, (0, 2, 0): 1.0, (0, 0, 2): 1.0}
    q = paddf(E2, R2, -c)
    for i in range(3):
        for j in range(i, 3):
            g.append(pmulf(q, pmulf(coords[i], coords[j])))
    return g

def basis_float(e, c):
    rows = [meanzero(g) for g in gens(e, c)]
    B = []
    for r in rows:
        # float rank check via Gram-Schmidt residual
        v = r[:]
        for b in B:
            dot = sum(x * y for x, y in zip(v, b))
            nb = sum(y * y for y in b)
            if nb > 0:
                v = [x - dot / nb * y for x, y in zip(v, b)]
        if sum(x * x for x in v) > 1e-16:
            # normalize for stability
            n = sqrt(sum(x * x for x in v))
            B.append([x / n for x in v])
    return B  # rows are L2-orthonormal-ish (Euclidean in harmonic coords, NOT weighted)

def mat_inv(A):
    n = len(A)
    M = [row[:] + [1.0 if i == j else 0.0 for j in range(n)] for i, row in enumerate(A)]
    for c in range(n):
        p = max(range(c, n), key=lambda i: abs(M[i][c]))
        if abs(M[p][c]) < 1e-14:
            raise ZeroDivisionError
        M[c], M[p] = M[p], M[c]
        d = M[c][c]
        M[c] = [x / d for x in M[c]]
        for i in range(n):
            if i != c:
                f = M[i][c]
                if f:
                    M[i] = [a - f * b for a, b in zip(M[i], M[c])]
    return [row[n:] for row in M]

def trace_phys(H14, e, c):
    B = basis_float(e, c)   # 8 x 14, Euclidean-orthonormal rows in harmonic coords
    if len(B) != 8:
        return None
    # G = B N B^T ; HW = B H14 B^T ; trace = tr(G^-1 HW)
    G = [[sum(B[i][k] * B[j][k] * NORMS[k] for k in range(14)) for j in range(8)] for i in range(8)]
    HW = [[sum(B[i][a] * H14[a][b] * B[j][b] for a in range(14) for b in range(14)) for j in range(8)] for i in range(8)]
    Gi = mat_inv(G)
    return sum(Gi[i][j] * HW[j][i] for i in range(8) for j in range(8))

def load_H(idx, k):
    base = RESEARCH / '20270102_office/prepared/el_02a_pilot/results/office/el_02a_pilot/collected'
    u = json.loads((base / 'units' / f'{idx:08d}.json').read_bytes())
    rec = next(r for r in u['result']['results'] if r['k'] == k)
    H = ac.get_matrix(rec)
    H14 = [[float(H[i + 1][j + 1]) for j in range(14)] for i in range(14)]
    return H, H14, rec

def fib_sphere(n):
    pts = []
    ga = pi * (3 - sqrt(5))
    for i in range(n):
        z = 1 - 2 * (i + 0.5) / n
        r = sqrt(max(0.0, 1 - z * z))
        th = ga * i
        pts.append((r * cos(th), r * sin(th), z))
    return pts

def main():
    tasks = json.loads((RESEARCH / '20270102_polar/pilot_tasks.json').read_bytes())
    V, T, L = cm.central_inertia(tasks[2])
    kl = cm.kappa_lower(V, L)
    T14 = float(F(14) - 6 * kl)
    H, H14, rec = load_H(2, 4)
    print('unit2 depth4  V=', float(V), 'kappa_lo=', float(kl), 'T14=', T14)
    print('stored sums8=', rec['sums8'], 'lower_counts=', rec['lower_counts'])
    # eigenvalues of H14 (float, via Jacobi) for context
    print('H14 diag (first 14):', [round(H14[i][i], 4) for i in range(14)])

    cs = [-1000, -100, -10, -3, -1, -1/3, 0, 1/3, 1, 3, 10, 100, 1000]
    axes = [(0, 0, 1), (1, 0, 0), (0, 1, 0), (1/3, 2/3, 2/3), (3/13, 4/13, 12/13)]
    axes += fib_sphere(160)
    best = (1e18, None, None)
    worst_low = []
    for e in axes:
        for c in cs:
            tr = trace_phys(H14, e, c)
            if tr is None:
                continue
            if tr < best[0]:
                best = (tr, e, c)
            if tr < T14:
                worst_low.append((tr, e, c))
    print('MIN over scan:', best[0], 'at e=', best[1], 'c=', best[2])
    print('num below T14:', len(worst_low))
    if worst_low:
        worst_low.sort()
        print('lowest few:', worst_low[:5])
    # fixed e3 c0 reference
    print('e3,c0 trace=', trace_phys(H14, (0, 0, 1), 0))
    # c -> infinity limit at e3: basis of W(e,inf)
    print('large-c traces at e3:', [(c, trace_phys(H14, (0, 0, 1), c)) for c in [10, 100, 1000, 1e4, 1e5]])

if __name__ == '__main__':
    main()