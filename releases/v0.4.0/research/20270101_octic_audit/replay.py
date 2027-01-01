"""Independent reconstruction of the octic witness. Only the JSON is input.

Derive surviving labels from k=1. Use Rodrigues and double factorial integrals.
Keep both conjugates in a formal polynomial for twice the real expression.
"""
from collections import Counter, defaultdict
from functools import cache
from hashlib import sha256
from itertools import combinations_with_replacement
from math import factorial, gcd, prod
from pathlib import Path
import gzip
import json


def require(b):
    if not b:
        raise ArithmeticError("certificate check failed")


@cache
def harmonic(n, m):
    # Derive (1/(2^n n!)) d^(n+m)/dt^(n+m) (t^2-1)^n.
    # Drop 2^-n. t^a has a=n-m-2p, p factors of -1.
    c = [0]*(n-m+1)
    for p in range((n-m)//2+1):
        a = n-m-2*p
        b = factorial(2*(n-p))
        d = factorial(n-p)*factorial(p)*factorial(a)
        require(b%d == 0)
        c[a] = (-1)**p * (b//d)
    g = gcd(*c)
    require(g and c[-1]>0)
    return tuple((i,x//g) for i,x in enumerate(c) if x)


@cache
def mo(a, g):
    # 65!! * mean t^a (1-t^2)^g on [-1,1].
    require(a%2 == 0 and a+2*g <= 64)
    return prod(range(1,a,2))*prod(range(2,2*g+1,2))*prod(range(a+2*g+3,66,2))


@cache
def poly(components):
    if not components:
        return ((0,1),)
    p = Counter()
    for i,c in harmonic(*components[0]):
        for j,b in poly(components[1:]):
            p[i+j] += c*b
    return tuple(sorted(p.items()))


@cache
def moment(parts, m, test):
    g2 = m + sum(z for _,z in parts)
    require(g2%2 == 0)
    return sum(c*b*mo(i+j,g2//2)
               for i,c in poly(parts) for j,b in test)


def spin(A):
    return sum(m for _,m in A)


def neg(A):
    return tuple(sorted((l,-m) for l,m in A))


def defect(A):
    return sum(l>=4 for l,_ in A)


def words(V,k):
    out = defaultdict(list)
    for w in combinations_with_replacement(V,k):
        out[spin(w)].append(w)
    return out


def equations(k,m,source):
    j = 2*k+2
    tests = [((0,9),(2,-11*(2*j+1)))] if m == j else [harmonic(n,m) for n in (j,j+2)]
    for test in tests:
        row = {}
        for w in source:
            h = tuple(sorted((l,abs(a)) for l,a in w))
            c = moment(h,m,test)
            if c:
                row[w] = c*(factorial(k)//prod(factorial(b) for b in Counter(w).values()))
        if row:
            g = gcd(*row.values())
            yield {w:c//g for w,c in row.items()}


def surviving():
    V = [(l,m) for l in range(0,9,2) for m in range(-l,l+1)]
    elim = set()
    for m in range(5):
        for row in equations(1,m,words(V,1)[m]):
            require(len(row) == 1)
            ((l,a),), = row
            elim.update(((l,a),(l,-a)))
    print('Eliminated',sorted(elim))
    out = [v for v in V if v not in elim]
    require(len(out) == 29)
    return out


def main():
    path = Path(__file__).resolve().parents[1]/"20270101_principal/angular_sos/certificate/resonance.json.gz"
    raw = path.read_bytes()
    print('SHA-256',sha256(raw).hexdigest())
    def no_float(x):
        raise ArithmeticError(x)
    data = json.loads(gzip.decompress(raw), parse_float=no_float, parse_constant=no_float)
    require(data['kind']=='resonance')
    V = surviving()
    S = dict(zip(V,data['scales'],strict=True))
    require(all(s == S[l,-a] and s>0 and type(s)==int for (l,a),s in S.items()))
    print('Scale range',min(S.values()),max(S.values()))
    P = defaultdict(int)
    v = iter(data['coefficients'])
    nrows = 0
    for k in range(2,7):
        J = words(V,6-k)
        W = defaultdict(list)
        for w in combinations_with_replacement(V,k):
            m = spin(w)
            if 0 <= m <= 2*k+2 and -m in J:
                W[m].append(w)
        for m in sorted(W):
            rows = list(equations(k,m,W[m]))
            for u in J[-m]:
                if m==0 and neg(u)<u:
                    continue
                for row in rows:
                    a = next(v)
                    require(type(a)==int)
                    nrows += 1
                    for w,c in row.items():
                        word = tuple(sorted(u+w))
                        P[word] += a*c
        print('k, cumulative rows',k,nrows,flush=True)
    require(list(v)==[])
    # Twice Re, both conjugates held separately, no quotient by orbits.
    T = defaultdict(int)
    for A,c in P.items():
        t = c*prod(S[i] for i in A)
        T[A] += t
        T[neg(A)] += t
    require(all(c==0 or defect(A)>=2 for A,c in T.items()))
    D = data['divisor']
    require(type(D)==int and D>0)
    cubes = words(V,3)
    bound = []
    spins = [r for r in sorted(cubes) if r>=0 and any(map(defect,cubes[r]))]
    for r,(s,L,d) in zip(spins,data['blocks'],strict=True):
        B = [z for z in cubes[r] if defect(z)]
        n = len(B)
        require(r==s and type(s)==int and n==len(L)==len(d))
        require(all(type(x)==int and x>0 for x in d))
        require(all(len(row)==i+1 and all(type(x)==int for x in row) for i,row in enumerate(L)))
        bound.extend(D*x for x in d)
        # Sum outer products column by column on all ordered pairs.
        H = [[0]*n for _ in range(n)]
        for t in range(n):
            H[t][t] = d[t]+H[t][t]
            for i in range(t,n):
                for j in range(t,n):
                    H[i][j] += L[i][t]*L[j][t]
        for i,a in enumerate(B):
            left = neg(a)
            for j,b in enumerate(B):
                T[tuple(sorted(left+b))] -= 2*D*H[i][j]
    print('Gram blocks, total size',len(spins),len(bound))
    norm = 0
    count = 0
    for A,c in T.items():
        if c:
            require(spin(A)==0 and len(A)==6 and c==T[neg(A)])
            k = next(i for i,(l,m) in enumerate(A) if l>=4)
            require(k<=4)
            # Assign one defect to each triple, choosing first two available extras.
            rest = A[:k]+A[k+2:]
            for z in (tuple(sorted((A[k],)+rest[:2])),tuple(sorted((A[k+1],)+rest[2:]))):
                if spin(z)<0:
                    z=neg(z)
                require(z in cubes[spin(z)] and spin(z) in spins and defect(z)>0)
            norm += abs(c)
            count += 1
    require(norm%2==0 and norm<2*min(bound))
    print('Nonzero ordered-conjugate residual terms',count)
    print('E',norm//2)
    print('D min d',min(bound))
    print('Floor ratio',2*min(bound)//norm if norm else 'exact')
    print('PASS')


if __name__ == "__main__":
    main()
