"""Exact endpoint partition polynomials and inertia of small limiting blocks."""
from functools import cache
from fractions import Fraction as F


@cache
def coeff(S):
    if len(S) == 1:
        return (1,)
    c = [0]*len(S)
    for mask in range((1 << (len(S)-1))-1):
        J = (S[0],)+tuple(x for j, x in enumerate(S[1:]) if mask >> j & 1)
        T = tuple(x for j, x in enumerate(S[1:]) if not (mask >> j & 1))
        g = coeff(J)[0]
        if g:
            for i, y in enumerate(coeff(T), 1):
                c[i] += g*y
    h = min(sum(max(x, 0) for x in S), sum(max(-x, 0) for x in S))
    c[0] = -sum(x*h**j for j, x in enumerate(c))
    return tuple(c)


def kernel(P, Q):
    M = sum(P)
    if M != sum(Q):
        raise ValueError("different totals")
    S = tuple(sorted(P+tuple(-x for x in Q)))
    c = coeff(S)
    return F(sum(j*x*M**(j-1) for j, x in enumerate(c) if j), M**(len(S)-2))


def parts(N, length, lo=1):
    if length == 1:
        if N >= lo:
            yield (N,)
        return
    for i in range(lo, N//length+1):
        for R in parts(N-i, length-1, i):
            yield (i,)+R


def pivots(matrix):
    a = [list(map(F, row)) for row in matrix]
    signs = []
    while a:
        j = next((i for i in range(len(a)) if a[i][i]), None)
        if j is None:
            if not any(any(row) for row in a):
                signs.extend('0'*len(a))
                break
            i, j = next((i, j) for i, row in enumerate(a) for j, x in enumerate(row) if x)
            a[i] = [x+y for x, y in zip(a[i], a[j])]
            for row in a:
                row[i] += row[j]
            j = i
        a[j], a[0] = a[0], a[j]
        for row in a:
            row[j], row[0] = row[0], row[j]
        p = a[0][0]
        signs.append('+' if p>0 else '-')
        a = [[x-row[0]*y/p for x, y in zip(row[1:], a[0][1:])] for row in a[1:]]
    return ''.join(signs)


def block(P):
    return [[kernel(x, y) for x in P] for y in P]


@cache
def trees(S):
    """Integrate by the last vertex of a trivalent flow tree, using sorted labels."""
    if len(S) == 2:
        return F(1, abs(S[0]))
    ans = F(0)
    for i, j in enumerate(S):
        if j >= 0:
            continue
        R = S[:i]+S[i+1:]
        for h in range(i):
            w = S[h]+j
            ans += -w*trees(tuple(sorted(R[:h]+R[h+1:]+(w,))))
        for k in range((1 << (len(R)-1))-1):
            T = R[:1]+tuple(a for e, a in enumerate(R[1:]) if k >> e & 1)
            U = tuple(a for e, a in enumerate(R[1:]) if not (k >> e & 1))
            x, y = sum(T), sum(U)
            if min(x, y) > 0:
                ans += x*y*trees(tuple(sorted(T+(-x,))))*trees(tuple(sorted(U+(-y,))))
    return ans/(len(S)-2)


if __name__ == '__main__':
    for M in range(5, 11):
        P = []
        for n in range(1, 5):
            Q = list(parts(M, n))
            P += Q
            A = block(Q)
            if n == 2:
                if any(A[i][j] != 1-F(min(x[0],y[0]), M)
                       for i,x in enumerate(Q) for j,y in enumerate(Q)):
                    raise ValueError("pair formula")
            print("M", M, "length", n, "alone", pivots(A))
        A = block(P)
        for i, x in enumerate(P):
            for j, y in enumerate(P):
                T = tuple(sorted(x+tuple(-a for a in y)))
                if A[i][j]*F(M)**(len(T)-3) != trees(T):
                    raise ValueError(("tree", x, y))
        print("combined", pivots(A), "tree comparisons", len(P)**2, "PASS")
        coeff.cache_clear()
        trees.cache_clear()
