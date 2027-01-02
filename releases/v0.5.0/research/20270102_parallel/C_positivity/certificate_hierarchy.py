"""Exact common-measure depth-hierarchy certificate for unit 2 at e=e3.

W(e3,c) is depth-independent, so the same exact basis B(c)=B0+c*B1 serves all
depths.  For each stored depth k we form tr_k(c)=P_k(c)/Q(c) (Q=det Gram,
depth-independent), isolate via Sturm the window where tr_k<T14 and the global
min over c, and evaluate the obstruction loading c=11/100 exactly.

Also verifies (float, labelled) that e3 is the global worst axis at each depth.
All threshold decisions are exact Fraction.
"""
from fractions import Fraction as F
from math import sin, cos, pi
from pathlib import Path
import json, sys
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import dip_certificate as dc
import polyexact as pe
import explore_trace as et
import common_measure as cm
import audit_cert as ac

def load_exact_H14(k):
    base = et.RESEARCH / '20270102_office/prepared/el_02a_pilot/results/office/el_02a_pilot/collected'
    u = json.loads((base / 'units' / '00000002.json').read_bytes())
    rec = next(r for r in u['result']['results'] if r['k'] == k)
    H = ac.get_matrix(rec)
    return [[H[i + 1][j + 1] for j in range(14)] for i in range(14)]

def rational_trace_function(H14, B0, B1, npoints=25):
    xs = [F(i) for i in range(npoints)]
    dets = []; Ps = []
    for c in xs:
        tr, detG = dc.trace_at(H14, B0, B1, c)
        dets.append(detG); Ps.append(tr * detG)
    Q = pe.interpolate(xs, dets)
    P = pe.interpolate(xs, Ps)
    # verify at extra points
    for c in [F(1, 2), F(-3), F(31), F(11, 100), F(1, 7), F(2, 3)]:
        tr, detG = dc.trace_at(H14, B0, B1, c)
        if pe.peval(Q, c) != detG or pe.peval(P, c) != tr * detG:
            raise AssertionError(('interp mismatch', c))
    return P, Q

def analyze(k, H14, B0, B1, T14):
    P, Q = rational_trace_function(H14, B0, B1)
    Fpoly = pe.psub(P, pe.pscale(Q, T14))
    Fsq = pe.make_squarefree(Fpoly)
    BF = pe.cauchy_bound(Fpoly) + 1          # global root bound for F
    iv, ex, n = pe.isolate_roots(Fsq, -BF, BF)
    seps = sorted(set([-BF] + [a for a, b in iv] + [b for a, b in iv] + [BF] + ex))
    neg = []
    for i in range(len(seps) - 1):
        if seps[i + 1] <= seps[i]:
            continue
        mid = (seps[i] + seps[i + 1]) / 2
        if pe.peval(Fpoly, mid) < 0:
            neg.append((seps[i], seps[i + 1]))
    # merge adjacent certified negative gaps into maximal intervals
    merged = []
    for a, b in neg:
        if merged and merged[-1][1] == a:
            merged[-1] = (merged[-1][0], b)
        else:
            merged.append((a, b))
    neg = merged
    # min over c: roots of R=P'Q-PQ' (global Cauchy bound)
    R = pe.psub(pe.pmul(pe.pderiv(P), Q), pe.pmul(P, pe.pderiv(Q)))
    Rsq = pe.make_squarefree(R)
    BR = pe.cauchy_bound(R) + 1
    iv2, ex2, n2 = pe.isolate_roots(Rsq, -BR, BR)
    cands = []
    for a, b in iv2:
        mid = (a + b) / 2
        tr, _ = dc.trace_at(H14, B0, B1, mid)
        cands.append((tr, mid, a, b))
    for r in ex2:
        tr, _ = dc.trace_at(H14, B0, B1, r)
        cands.append((tr, r, r, r))
    tr0, _ = dc.trace_at(H14, B0, B1, F(0))
    lead = P[-1] / Q[-1]
    gmin = min(cands) if cands else (lead, None, None, None)
    # global min over c also considers the limit at infinity (lead)
    gmin = min(gmin, (lead, None, None, None))
    tr_dip, _ = dc.trace_at(H14, B0, B1, F(11, 100))
    # F>0 globally <=> 0 real roots AND F>0 at one point (lead coeff sign)
    F_lead_pos = Fpoly[-1] > 0
    F_at0 = pe.peval(Fpoly, F(0))
    globally_positive = (n == 0 and len(ex) == 0 and F_lead_pos and F_at0 > 0)
    return dict(k=k, degP=len(P) - 1, degQ=len(Q) - 1, nrootsF=n,
                neg_windows=neg, min_tr=gmin[0], min_c=gmin[1],
                min_bracket=(gmin[2], gmin[3]), tr0=tr0, lead=lead,
                tr_dip=tr_dip, dip_below=tr_dip < T14, min_below=gmin[0] < T14,
                globally_positive=globally_positive, BF=BF)

def main():
    tasks = json.loads((et.RESEARCH / '20270102_polar/pilot_tasks.json').read_bytes())
    V, T, L = cm.central_inertia(tasks[2])
    kl = cm.kappa_lower(V, L); T14 = F(14) - 6 * kl
    B0, B1 = dc.build_B0_B1()
    print('T14 exact =', T14, '=', float(T14))
    print('Basis B(c)=B0+c*B1 at e3 is depth-independent; Q=det Gram shared.\n')
    results = []
    for k in [4, 6, 8, 10]:
        H14 = load_exact_H14(k)
        r = analyze(k, H14, B0, B1, T14)
        results.append(r)
        print('depth %2d: degP=%d degQ=%d  roots(F)=%d' % (k, r['degP'], r['degQ'], r['nrootsF']))
        print('   tr(0)=%.6f  lim_inf=%.6f  tr(11/100)=%.8f  dip<T14=%s'
              % (float(r['tr0']), float(r['lead']), float(r['tr_dip']), r['dip_below']))
        print('   global min over c at e3 = %.10f  at c~%s  min<T14=%s'
              % (float(r['min_tr']), float(r['min_c']) if r['min_c'] is not None else None, r['min_below']))
        if r['neg_windows']:
            for a, b in r['neg_windows']:
                print('   certified tr<T14 window: (%.8f, %.8f)' % (float(a), float(b)))
        else:
            print('   NO window with tr<T14 at e3  ==> e3-axis fully excluded at this depth')
        print('   F_n>0 GLOBALLY for all c in R (0 real roots, lead>0, F(0)>0): %s'
              % r['globally_positive'])
    # float check: e3 global worst axis at each depth
    print('\nFloat check that e3 is the global worst axis (min over e,c):')
    def e_of(th, ph): return (sin(th)*cos(ph), sin(th)*sin(ph), cos(th))
    cs = [-1000, -10, -1, 0, 0.05, 0.1, 0.11, 0.12, 0.15, 0.2, 0.3, 1, 3, 10, 1000]
    for k in [4, 6, 8, 10]:
        H, H14, rec = et.load_H(2, k)
        best = (1e18, None, None)
        for thd in range(0, 91, 5):
            for phd in range(0, 61, 10):
                e = e_of(thd*pi/180, phd*pi/180)
                for c in cs:
                    tr = et.trace_phys(H14, e, c)
                    if tr is not None and tr < best[0]:
                        best = (tr, (thd, phd), c)
        print('  depth %2d: min_over_ec=%.6f at th,ph=%s c=%s  (e3 worst=%s)'
              % (k, best[0], best[1], best[2], best[1] == (0, 0)))
    print('\nDone.  Threshold/window decisions exact Fraction; axis scan float (labelled).')

if __name__ == '__main__':
    main()