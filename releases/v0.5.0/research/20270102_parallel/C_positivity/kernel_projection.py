"""Exact projection kernel K_W(t,c) for the physical 8D subspace.

Read-only dependencies: ../../G_audit/audit_math.py and audit_algebra.py.
"""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
G_AUDIT = HERE.parent / "G_audit"
sys.path.insert(0, str(G_AUDIT))
import audit_math as am
import audit_algebra as aa

KEYS = [(l, m) for l in (2, 4) for m in range(-l, l+1)]
KEYS_ALL = [(0, 0)] + KEYS

def coords_mean_zero(poly):
    coords = aa.harmonic_coords(poly)
    return [coords[KEYS_ALL.index(k)] for k in KEYS]

def physical_generators(c):
    x = {(1, 0, 0): F(1)}
    y = {(0, 1, 0): F(1)}
    z = {(0, 0, 1): F(1)}
    vars_ = [x, y, z]
    gens = [am.pmul(z, x), am.pmul(z, y), am.pmul(z, z)]
    q = {(0, 0, 2): F(1), (0, 0, 0): -c}
    for i in range(3):
        for j in range(i, 3):
            gens.append(am.pmul(q, am.pmul(vars_[i], vars_[j])))
    return gens

def select_independent(rows):
    basis = []
    for r in rows:
        if aa.rank_fraction(basis + [r]) > len(basis):
            basis.append(r)
    return basis

def norms():
    return [F(factorial(l + abs(m)),
              (1 if m == 0 else 2) * (2*l + 1) * factorial(l - abs(m)))
            for l, m in KEYS]

def basis_and_gram(c):
    rows = [coords_mean_zero(g) for g in physical_generators(c)]
    B = select_independent(rows)
    if len(B) != 8:
        raise AssertionError((c, len(B)))
    N = norms()
    G = [[sum(B[i][k]*B[j][k]*N[k] for k in range(14)) for j in range(8)]
         for i in range(8)]
    return B, G

def mat_inv(A):
    n = len(A)
    M = [[A[i][j] for j in range(n)] + [F(int(i == j)) for j in range(n)]
         for i in range(n)]
    for col in range(n):
        piv = next(i for i in range(col, n) if M[i][col])
        M[col], M[piv] = M[piv], M[col]
        p = M[col][col]
        M[col] = [v / p for v in M[col]]
        for i in range(n):
            if i != col and M[i][col]:
                f = M[i][col]
                M[i] = [a - f*b for a, b in zip(M[i], M[col])]
    return [row[n:] for row in M]

def kernel_polynomial(c):
    """Return K_W(t,c) coefficients in t^0,...,t^8 (even polynomial)."""
    B, G = basis_and_gram(c)
    Ginv = mat_inv(G)
    samples = []
    for q in [F(0), F(1, 3), F(1, 4), F(2, 3), F(1)]:
        t = (1 - q*q) / (1 + q*q)
        s = 2*q / (1 + q*q)
        yvec = [am.basis_eval(l, m, s, F(0), t) for l, m in KEYS]
        z = [sum(B[i][k]*yvec[k] for k in range(14)) for i in range(8)]
        val = sum(z[i]*Ginv[i][j]*z[j] for i in range(8) for j in range(8))
        samples.append((t*t, val))
    # check distinct u
    if len({u for u, _ in samples}) != 5:
        raise AssertionError
    A = [[u**j for j in range(5)] + [val] for u, val in samples]
    for col in range(5):
        piv = next(i for i in range(col, 5) if A[i][col])
        A[col], A[piv] = A[piv], A[col]
        p = A[col][col]
        A[col] = [v/p for v in A[col]]
        for i in range(5):
            if i != col and A[i][col]:
                f = A[i][col]
                A[i] = [a - f*b for a, b in zip(A[i], A[col])]
    coeff_u = [A[i][5] for i in range(5)]
    coeff_t = [F(0)]*9
    for j, a in enumerate(coeff_u):
        coeff_t[2*j] = a
    return coeff_t

def poly_eval(coeff, t):
    return sum(a * (t**i) for i, a in enumerate(coeff))

def integral_even(coeff):
    # average over S^2 = 1/2 int_-1^1 K(t) dt, even K => int_0^1 K(t)dt
    return sum(a / F(i+1) for i, a in enumerate(coeff) if i % 2 == 0)

def main():
    print("c, K_W(0,c), K_W(1,c), sphere_average")
    for c in [F(-10), F(-1), F(0), F(1, 3), F(1), F(2), F(10), F(100)]:
        coeff = kernel_polynomial(c)
        k0 = poly_eval(coeff, F(0))
        k1 = poly_eval(coeff, F(1))
        avg = integral_even(coeff)
        if k1 != 14:
            raise AssertionError(("pole value", c, k1))
        if avg != 8:
            raise AssertionError(("average", c, avg))
        print(c, k0, k1, avg, sep=", ")
    print("All exact pole values = 14 and all sphere averages = 8.")

if __name__ == "__main__":
    main()
