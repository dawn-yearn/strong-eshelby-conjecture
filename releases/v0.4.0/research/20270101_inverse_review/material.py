"""Exact one-opposite material action, checked by two coordinate transfers."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from math import prod

from check import W, splits


def gamma(m):
    return F(2*(m+1)*(2*m+1), (2*m+3)*(2*m+5))


def inside(I, q, k):
    return len(I)-1 <= k <= min(sum(I)-1, q-1)


def steps(I, q, k):
    for J, U in splits(I):
        d = sum(J)
        m = q-d
        if J and U and m >= 3 and inside(U, m, k-d):
            yield J, U, d, m


@cache
def raw_transfer(I, q, k, x=None):
    """x=None means c=0. Solve the anti-input equation from the raw derivative."""
    if not inside(I, q, k):
        return F(0)
    y = W(I, 0, q, 0)[k]
    for J, U, d, m in steps(I, q, k):
        lam = F(1) if x is None else F(x, x+2*m+3)
        y -= lam*gamma(m)*W(J, 0, q, 0)[d-1]*raw_transfer(U, m, k-d, x)
    return y


@cache
def chain(I, q, k):
    """Transfer out of the c=0 solution, leaving distinct feedback shifts."""
    z = Counter({(): raw_transfer(I, q, k)})
    for J, U, d, m in steps(I, q, k):
        y = gamma(m)*raw_transfer(J, q, d-1)
        for path, v in chain(U, m, k-d).items():
            z[(m,)+path] += y*v
    return z


def value(z, x):
    return sum(v*prod(F(2*m+3, x+2*m+3) for m in path) for path, v in z.items())


def residue(z, m):
    return sum(v*(2*m+3)*prod(F(2*j+3, 2*(j-m)) for j in path if j != m)
               for path, v in z.items() if m in path)


if __name__ == "__main__":
    groups = ((2,), (3,), (2, 2), (2, 4), (3, 5), (2, 2, 2),
              (2, 3, 4), (3, 3, 4), (2, 2, 2, 2), (2, 2, 3, 3))
    count = 0
    seen = Counter()
    for I in groups:
        for q in (2, 3, 5, 7, 9, 11, 14):
            for k in range(len(I)-1, min(sum(I), q)):
                z = chain(I, q, k)
                if min(z.values()) <= 0:
                    raise ValueError(("sign", I, q, k))
                if any(not all(i > j for i, j in zip(path, path[1:])) for path in z):
                    raise ValueError(("order", I, q, k))
                for x in (-8, -1, 0, 3, 29):
                    if value(z, x) != raw_transfer(I, q, k, x):
                        raise ValueError(("agreement", I, q, k, x))
                modes = {m for path in z for m in path}
                if modes and residue(z, min(modes)) <= 0:
                    raise ValueError(("first pole", I, q, k))
                for m in modes:
                    v = residue(z, m)
                    seen[(v > 0)-(v < 0)] += 1
                count += 1
    print("nonzero coefficients", count, "point comparisons", 5*count)
    print("residue signs", sorted(seen.items()))
    z = chain((3, 3, 3), 10, 7)
    for path in sorted(z):
        print("forbidden (2,3) path", path, z[path])
    if residue(z, 4) != F(79626240, 66079) or residue(z, 7) != F(-557383680, 1834963):
        raise ValueError("residue")
    print("residues at -11 and -17", residue(z, 4), residue(z, 7))
    print("PASS")
