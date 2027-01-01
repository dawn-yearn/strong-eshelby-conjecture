"""Sparse integer shift of the two-positive two-negative top response."""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "20270101_principal" / "inverse"))
import formal


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def shift(a, s):
    return (a[0]+s,) + a[1:]


def times(t, a):
    return tuple(t*x for x in a)


def d(a, b):
    return (2, (a, b), (shift(times(2, add(a, b)), -1),))


def J(a, b):
    return (4, (a, shift(a, -1), b, shift(b, -1)),
            tuple(shift(times(2, add(a, b)), -i) for i in (3, 5)))


def mul(a, b, scale=1):
    return (scale*a[0]*b[0], a[1]+b[1], a[2]+b[2])


def terms(base):
    p, q, r, s = [(base,)+tuple(int(i == k) for i in range(4)) for k in range(4)]
    A, B = add(p, q), add(r, s)
    unit = (1, (), ())
    yield mul(d(p, r), d(q, s))
    yield mul(d(p, s), d(q, r))
    for i in (p, q):
        for j in (r, s):
            yield mul(d(i, j), d(shift(A, -1), shift(j, -1)))
            yield mul(d(i, j), d(shift(i, -1), shift(B, -1)))
            yield mul(d(i, j), d(shift(A, -1), shift(B, -1)), -2)
    for j in (r, s):
        yield mul(unit, J(A, j), -1)
    for i in (p, q):
        yield mul(unit, J(i, B), -1)
    yield mul(unit, J(A, B), 3)


def expanded(base):
    rows = list(terms(base))
    den = Counter()
    for _, _, factors in rows:
        den |= Counter(factors)
    out = Counter()
    for scalar, num, factors in rows:
        row = {0: scalar}
        for f in num + tuple((den - Counter(factors)).elements()):
            acc = Counter()
            for idx, value in enumerate(f):
                if value:
                    inc = 0 if idx == 0 else 32**(idx-1)
                    for key, coeff in row.items():
                        acc[key+inc] += coeff*value
            row = acc
        out.update(row)
    return den, out


def evaluate(values):
    def product(factors):
        n = 1
        for f in factors:
            n *= sum(x*y for x, y in zip(f, (1,)+values))
        return n
    return sum(F(scalar*product(num), product(den)) for scalar, num, den in terms(0))


def check(values):
    p, q, r, s = values
    labels = Counter((p, q, -r, -s))
    modes = [(abs(t), t) for t in labels]
    idx = tuple(labels.values())
    v = -formal.solve(modes, idx, 4)[1][idx][-3]
    if v*(1+(p == q))*(1+(r == s)) != 8*evaluate(values):
        raise ValueError((values, v))
    print(values, v)


if __name__ == "__main__":
    for x in ((2, 2, 2, 2), (2, 3, 2, 4), (3, 3, 3, 3),
              (3, 4, 5, 5), (3, 8, 4, 7), (6, 4, 5, 9), (7, 7, 8, 10)):
        check(x)
    den, out = expanded(2)
    print("factors", sum(den.values()), "coefficients", len(out),
          "min", min(out.values()), "max", max(out.values()), "constant", out[0])
    print("negative", sum(v < 0 for v in out.values()), "zero", sum(v == 0 for v in out.values()))
    if sum(den.values())+2 >= 32 or min(out.values()) < 0 or out[0] <= 0:
        raise ValueError("check failed")
    print("PASS")
