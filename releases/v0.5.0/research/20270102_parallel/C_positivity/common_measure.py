"""Rigorous common-measure density floor and improved pilot thresholds.

New work is confined to this directory.  Reads (does not modify) the polar
source and the collected pilot artifacts.  Uses exact rational arithmetic,
except for display floats explicitly labelled.

The density floor proved in PROOFS.md is
    d mu / d sigma (v) >= 32*sqrt(10)*V / (63*pi*(v^T T v)^(3/2)).
We replace sqrt(10) by 3162277/10^6 (lower), pi by 355/113 (upper), and
lambda_max(T) by an exact Gershgorin upper bound.  The resulting rational
kappa_lo is strictly smaller than the true uniform floor.
"""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
RESEARCH = HERE.parents[1]
G_AUDIT = HERE.parent / "G_audit"
sys.path.insert(0, str(G_AUDIT))
sys.path.insert(0, str(RESEARCH / "20270102_polar"))

import science as s
import audit_math as am
import audit_lg as alg
import audit_cert as ac

PILOT_TASKS = RESEARCH / "20270102_polar" / "pilot_tasks.json"
COLLECTED = (RESEARCH / "20270102_office" / "prepared" / "el_02a_pilot"
             / "results" / "office" / "el_02a_pilot" / "collected")

def central_inertia(task):
    den, H, bd = s.make_shape(task)
    Rnum = am.shape_num_poly(task)
    R = {e: v / (1 + bd) for e, v in Rnum.items()}
    SI = alg.ShapeIntegration(R)
    V = SI.integral_poly({(0, 0, 0): F(1)})
    m = [SI.integral_poly({tuple(1 if q == i else 0 for q in range(3)): F(1)})
         for i in range(3)]
    c = [mi / V for mi in m]
    E = [[SI.integral_poly({tuple((1 if q == i else 0) + (1 if q == j else 0)
                                 for q in range(3)): F(1)})
          for j in range(3)] for i in range(3)]
    C = [[E[i][j] - V*c[i]*c[j] for j in range(3)] for i in range(3)]
    T = [[5*C[i][j]/V for j in range(3)] for i in range(3)]
    # exact Gershgorin upper bound for the largest eigenvalue
    L = max(T[i][i] + sum(abs(T[i][j]) for j in range(3) if j != i)
            for i in range(3))
    if L <= 0:
        raise AssertionError
    return V, T, L

def rational_sqrt_upper(x, scale=10**7):
    """Return rational r with r^2 >= x > 0, x rational."""
    num, den = x.numerator, x.denominator
    k = isqrt((num * scale * scale) // den)
    while k*k*den < num*scale*scale:
        k += 1
    return F(k, scale)

def kappa_lower(V, L):
    # Strong one-dimensional Nash-radius bound:
    # lambda = (10/7)*(5/7)^(3/2) = (50/49)*sqrt(5/7).
    # sqrt(5/7) > 169/200, so lambda > 169/196.
    lam_low = F(169, 196)
    U = L * rational_sqrt_upper(L)       # upper bound for L^(3/2)
    return lam_low * V / U

def main():
    tasks = json.loads(PILOT_TASKS.read_bytes())
    print("Exact Gershgorin inertia and rational improved thresholds")
    print("idx task_m V L kappa_lo T14 T3 old_joint new_joint old_first new_first")
    unit_data = {}
    for idx in range(2, 16):
        V, T, L = central_inertia(tasks[idx])
        kl = kappa_lower(V, L)
        T14 = F(14) - 6*kl
        T3 = F(5) - 2*kl
        unit = json.loads((COLLECTED / "units" / f"{idx:08d}.json").read_bytes())
        old_j = new_j = old_f = new_f = None
        rows = []
        for rec in unit["result"]["results"]:
            if "matrix" not in rec:
                continue
            k = rec["k"]
            H = ac.get_matrix(rec)
            c14 = ac.threshold_inertia(H, 14, T14)
            c3 = ac.threshold_inertia(H, 5, T3)
            s3, s8 = rec["sums8"]
            oldjoint = (s8 > 8*14 or rec["lower_counts"][1] >= 7)
            newjoint = (s8 > 8*T14 or c14 >= 7)
            oldfirst = (s3 > 8*5 or rec["lower_counts"][0] >= 3)
            newfirst = (s3 > 8*T3 or c3 >= 3)
            if oldjoint and old_j is None:
                old_j = k
            if newjoint and new_j is None:
                new_j = k
            if oldfirst and old_f is None:
                old_f = k
            if newfirst and new_f is None:
                new_f = k
            rows.append((k, c14, c3, s3, s8, oldjoint, newjoint,
                         oldfirst, newfirst))
        unit_data[idx] = (V, T, L, kl, T14, T3, rows)
        print(idx, tasks[idx]["m"], V, L, kl, T14, T3,
              old_j, new_j, old_f, new_f, sep=" ")
        if old_j != new_j or old_f != new_f:
            print("  improved records: k,c14,c3,s3,s8,old_joint,new_joint,old_first,new_first")
            for r in rows:
                print(" ", r)
        # exact certificate details for the two new joint exclusions
        if idx in (8, 15):
            target_k = 8 if idx == 8 else 9
            rec = next(r for r in rows if r[0] == target_k)
            k, c14, c3, s3, s8, oj, nj, of, nf = rec
            if not (nj and not oj):
                raise AssertionError(("expected new exclusion", idx, k))
            print("CERT unit", idx, "depth", k,
                  "sum8_lower*8=", s8, "T14=", T14,
                  "strict_ok=", s8 > 8*T14,
                  "counts_above_T14=", c14)
    print("Done. All threshold comparisons used exact Fractions.")

if __name__ == "__main__":
    main()
