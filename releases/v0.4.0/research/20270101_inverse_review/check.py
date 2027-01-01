"""One polar direction, using the shell multiplication rule and exact rationals."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations_with_replacement, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "20270101_principal" / "inverse"))
import formal
import transform


def splits(I):
    keys = Counter(I)
    for counts in product(*(range(n+1) for n in keys.values())):
        yield (tuple(x for x, c in zip(keys, counts) for _ in range(c)),
               tuple(x for x, c in zip(keys, counts) for _ in range(keys[x]-c)))


@cache
def W(I, a, b, e):
    # Coefficients in order of increasing number k of contractions.
    if not I:
        return (F(1),)
    v = [F(0)] * (min(sum(I), b) + 1)
    for p in sorted(set(I)):
        j = I.index(p)
        for k, x in enumerate(power(p, I[:j]+I[j+1:], a, b, e)):
            v[k] += 2*x
    return tuple(v)


@cache
def power(p, I, a, b, e):
    if p == 0:
        return () if I else (F(1),)
    if len(I) > b:
        return ()
    v = [F(0)] * (min(sum(I)+p, b) + 1)
    for k, x in enumerate(power(p-1, I, a+1, b, e)):
        v[k] += x
    if b:
        for J, K in splits(I):
            if len(J) > b:
                continue
            for j, x in enumerate(W(J, a, b, e)):
                if not x or j == b:
                    continue
                c, d = a+sum(J)-j, b-j
                l = c + d + e
                lower = F(2*d*(2*d+2*e-1), (2*l-1)*(2*l+1))
                for k, y in enumerate(power(p-1, K, c, d-1, e)):
                    v[j+1+k] += x*lower*y
    return tuple(v)


def case(I, a, b, e):
    v = W(I, a, b, e)
    if any((x <= 0 if k >= len(I)-1 else x != 0) for k, x in enumerate(v)):
        raise ValueError(("support", I, a, b, e, v))
    return v + (F(0),)*(min(a+sum(I), b)+1-len(v))


def main():
    cases = [(I, q) for r in range(1, 5)
             for I in combinations_with_replacement(range(2, 6), r)
             for q in (2, 3, 5, 7)]
    nodes = transform.closure([(-q,)+I for I, q in cases])
    store = transform.solve(nodes)
    n = 0
    for I, q in cases:
        key = transform.canon((-q,)+I)
        values = transform.rational(key, store[key])
        signed = tuple((-1)**len(I)*x for x in reversed(values))
        if signed != case(I, 0, q, 0):
            raise ValueError(("transform", I, q, signed))
        n += len(signed)
    print("transform", len(cases), "nodes", len(nodes), "coefficients", n)
    count = 0
    n = 0
    for I in ((2,), (4,), (2, 3), (3, 3), (3, 4, 4), (2, 2, 3, 3)):
        for a, b, e in ((0, 1, 0), (0, 4, 0), (1, 1, 0), (2, 3, 0),
                        (0, 2, 1), (1, 0, 1), (2, 3, 1), (4, 1, 1)):
            C = Counter(I)
            modes = [(p, p) for p in C]+[(a+b+e, a-b)]
            index = tuple(C.values())+(1,)
            values = formal.solve(modes, index, len(I)+1)[1][index]
            signed = tuple((-1)**len(I)*x for x in reversed(values))
            if signed != case(I, a, b, e):
                raise ValueError(("formal", I, a, b, e, signed))
            count += 1
            n += len(signed)
    print("formal", count, "including odd transverse data, coefficients", n)
    for I, q in (((3,), 3), ((3, 3), 3), ((3, 3, 3), 3), ((3, 3, 3, 3), 3)):
        print(I, q, *map(str, case(I, 0, q, 0)))
    print("PASS")


if __name__ == "__main__":
    main()
