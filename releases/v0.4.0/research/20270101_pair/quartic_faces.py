"""Strict positivity on selected faces of the HIGHER_OBLIQUE certificate.

Use positive integer nodes and exact extrapolation to repeated axes. No
floating point functions of the upstream higher_oblique module are called.
"""
from fractions import Fraction
from math import comb, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent/"20261228_independent"))
from high_exact import matrix, det


def difference(j, x, y, i):
    """R at ell=(1-i,i,2) minus R at ell=(1-i,i,1), up to a positive factor."""
    u = (1+x+y, 1+y, 1)
    a = (j*j-2, (j-1)**2+1, j-1)
    U = prod(u[k]**a[k]*(sum(u)-u[k])**(j*(j+1)-1-4*(k==1))
             for k in range(3))

    def value(t):
        rows, scale = matrix(j, u, (1,1,1), (1-i, i, t))
        return Fraction((-1)**(j-1)*det(rows), U*t*scale**(2*j+1))

    return value(2)-value(1)


def check(j, N):
    for i in (0,1):
        a = difference(j, 1, 1, i)
        assert a > 0
        print(j, 1, 1, i, a)
    for x, y in [(0,1),(1,0)]:
        a = sum((-1)**(r-1)*comb(N+1, r)*difference(j, x or r, y or r, 0)
                for r in range(1, N+2))
        assert a > 0
        print(j, x, y, 0, a)


if __name__ == "__main__":
    print("degree x y i R(2)-R(1) in rational normalization")
    for j, N in [(3,59),(4,95)]:
        check(j, N)
