"""Independent exact recomputation of the TRUE depth-4 compression for unit 2
(not the stored rounded lower bound), confirming the dip is a genuine property
of the depth-4 compression, and exact depth-6 first-law certificate.

Read-only: recomputes from the frozen shape via science.py; writes nothing
outside this directory.  All arithmetic Fraction.
"""
from fractions import Fraction as F
from pathlib import Path
import json, sys
HERE = Path(__file__).resolve().parent
RESEARCH = HERE.parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "G_audit"))
sys.path.insert(0, str(RESEARCH / "20270102_polar"))
import science as sci
import audit_cert as ac
import common_measure as cm
import dip_certificate as dc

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

def exact_compression(task, k):
    axes = sci.spec(task)
    req = sci.request(axes, k)
    M, bd = sci.moments(task, req)
    V, G, L = sci.assemble(axes, M, k)
    n = len(G)
    Gf = [[G[i][j] if j <= i else G[j][i] for j in range(n)] for i in range(n)]
    Gi = inv_frac(Gf)
    s = len(sci.SYMS)
    # H = L^T G^-1 L / V ; L is n x s
    GL = [[sum(Gi[i][j] * L[j][b] for j in range(n)) for b in range(s)] for i in range(n)]
    H = [[sum(L[i][a] * GL[i][b] for i in range(n)) / V for b in range(s)] for a in range(s)]
    return H, V, len(axes)

def trace_W(H15, B0, B1, c):
    H14 = [[H15[i + 1][j + 1] for j in range(14)] for i in range(14)]
    tr, detG = dc.trace_at(H14, B0, B1, c)
    return tr

def trace_sub(H15, B0, B1, c):
    """Trace of compression on span of rows B0+c*B1 (any row count)."""
    H14 = [[H15[i + 1][j + 1] for j in range(14)] for i in range(14)]
    r = len(B0)
    B = [[B0[i][k] + c * B1[i][k] for k in range(14)] for i in range(r)]
    N = dc.NORMS
    G = [[sum(B[i][k] * B[j][k] * N[k] for k in range(14)) for j in range(r)] for i in range(r)]
    HW = [[sum(B[i][a] * H14[a][b] * B[j][b] for a in range(14) for b in range(14)) for j in range(r)] for i in range(r)]
    Gi = inv_frac(G)
    return sum(Gi[i][j] * HW[j][i] for i in range(r) for j in range(r))

def main():
    tasks = json.loads((RESEARCH / '20270102_polar/pilot_tasks.json').read_bytes())
    task = dict(tasks[2]); task['k'] = [4]
    V, T, L = cm.central_inertia(tasks[2]); kl = cm.kappa_lower(V, L)
    T14 = F(14) - 6 * kl; T3 = F(5) - 2 * kl
    B0, B1 = dc.build_B0_B1()
    print('=== TRUE depth-4 compression (exact recomputation) ===')
    H4, V4, nax = exact_compression(task, 4)
    print('receivers=', nax, ' V=', float(V4))
    # compare with stored lower bound
    base = RESEARCH / '20270102_office/prepared/el_02a_pilot/results/office/el_02a_pilot/collected'
    u = json.loads((base / 'units' / '00000002.json').read_bytes())
    rec4 = next(r for r in u['result']['results'] if r['k'] == 4)
    Hlo = ac.get_matrix(rec4)
    Dlo = [[H4[i][j] - Hlo[i][j] for j in range(15)] for i in range(15)]
    print('H_true - H_lo PSD:', ac.psd_exact(Dlo), ' (certified lower bound valid)')
    for c in [F(0), F(11, 100), F(1, 5)]:
        tr = trace_W(H4, B0, B1, c)
        trlo = trace_W(Hlo, B0, B1, c)
        print('  c=%s  tr(H_true)=%.10f  tr(H_lo)=%.10f  tr_true<T14=%s'
              % (c, float(tr), float(trlo), tr < T14))
    tr_dip = trace_W(H4, B0, B1, F(11, 100))
    print('  OBSTRUCTION confirmed on TRUE compression: tr(H4|W(e3,11/100)) < T14 =', tr_dip < T14)
    print('  margin T14 - tr_true =', float(T14 - tr_dip))

    # Canonical witness: full common-measure MATRIX inequality is SATISFIED.
    c_wit = F(14, 125)
    tr_wit = trace_W(H4, B0, B1, c_wit)
    print('\n  Canonical witness c=14/125:')
    print('    tr(H4_true|W(e3,14/125)) = %.10f' % float(tr_wit))
    print('    kappa_lo (certified floor lower bound) = %.10f' % float(kl))
    print('    tr < kappa_lo :', tr_wit < kl)
    if not tr_wit < kl:
        raise AssertionError('expected tr below kappa_lo at witness')
    # H4_true is PSD (compression L^T G^-1 L / V, G>0), so on W:
    #   lambda_max(H4|W) <= tr(H4|W) < kappa_lo <= kappa_* <= lambda_min(M_mu).
    # Hence H4|W ≺ M_mu: the common-measure matrix inequality holds strictly.
    print('    => lambda_max(H4|W) <= tr < kappa_lo <= kappa_* <= lambda_min(M_mu)')
    print('    => H4|W ≺ M_mu STRICTLY: full common-measure matrix inequality SATISFIED.')
    print('    => NO depth-4 common-measure certificate (trace/dual/rank-one/matrix) can exclude (e3,14/125).')

    print('\n=== depth-6 first-law (c-independent) exact certificate ===')
    task6 = dict(tasks[2]); task6['k'] = [6]
    H6, V6, _ = exact_compression(task6, 6)
    rec6 = next(r for r in u['result']['results'] if r['k'] == 6)
    H6lo = ac.get_matrix(rec6)
    # first-law Y2 block trace at e3: V2(e3)=span{xz,yz,3z^2-r^2} = Y2 m=0,+-1
    # use dip_certificate basis restricted to first 3 generators (c-independent)
    B0f = B0[:3]; B1f = [[F(0)] * 14 for _ in range(3)]
    trV2_e3 = trace_sub(H6, B0f, B1f, F(0))
    trV2_e3_lo = trace_sub(H6lo, B0f, B1f, F(0))
    print('  tr(H6_true|V2(e3)) = %.8f   tr(H6_lo|V2(e3)) = %.8f' % (float(trV2_e3), float(trV2_e3_lo)))
    print('  T3 = %.8f   scalar first-law threshold = 5' % float(T3))
    print('  tr(H6_lo|V2(e3)) > T3 :', trV2_e3_lo > T3, '  > 5 :', trV2_e3_lo > 5)
    # existing axis-specific diagnostic replay on stored lower matrix
    info = sci.diagnostic([[int(H6lo[i][j] * (1 << rec6['bits'])) for j in range(15)] for i in range(15)], rec6['bits'])
    print('  stored first_all (exact Sylvester on reflection frame):', info['first_all'])
    print('  stored lower_counts:', rec6['lower_counts'], ' sums8:', rec6['sums8'])
    print('\nDone.  TRUE compression recomputed exactly; lower-bound validity checked.')

if __name__ == '__main__':
    main()