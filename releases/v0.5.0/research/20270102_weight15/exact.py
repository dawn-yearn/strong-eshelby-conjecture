"""Exact archive, test matrices and certificate verifier. No optimizer imports."""
import gzip
import json
import math
import sys
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from itertools import combinations_with_replacement, product
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent / "20270101_office/inverse/results/office/el_01n_inverse/collected"
PIN = "1fefa223f3df541b0234c0aeab9531985046e67d121b1ec6a834a0361b5c6dc5"
CASES = {"ninth": F(1, 9), "eleventh": F(1, 11), "zero": F(0), "axial": None}
# Exact integers are hex in certificates. Allow long decimal integers in local logs only.
if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(100000)


def check(ok, detail):
    if not ok:
        raise ValueError(detail)


def digest(data):
    return sha256(data).hexdigest()


def freeze(obj):
    return (json.dumps(obj, sort_keys=True, separators=(",", ":"), allow_nan=False) + "\n").encode()


def rat(v):
    v = F(v)
    return [hex(v.numerator), hex(v.denominator)]


def parse(x):
    check(isinstance(x, list) and len(x) == 2, "fraction shape")
    v = F(int(x[0], 16), int(x[1], 16))
    check(rat(v) == x, "noncanonical fraction")
    return v


@lru_cache(None)
def archive():
    data = (ROOT / "output/result.json").read_bytes()
    check(digest(data) == PIN, "unexpected archive root")
    r = json.loads(data)
    check(r["accepted"] == len(r["receipts"]) == 1751, "wrong archived prefix")
    return r


@lru_cache(None)
def load(unit):
    r = archive()
    folder = f"science/{unit:04d}/"
    files = {}
    for f in ["result.json", "rows.gz", "complete.json"]:
        buf = (ROOT / (folder + f)).read_bytes()
        check(digest(buf) == r["inventory"][folder + f], (unit, f, "hash"))
        files[f] = buf
    doc = json.loads(files["result.json"])
    seal = json.loads(files["complete.json"])
    b = seal["body"]
    check(b["passed"] and digest(freeze(b)) == seal["sha256"], (unit, "seal"))
    check(all(digest(files[k]) == b["files"][k] for k in ("rows.gz", "result.json")),
          (unit, "files"))
    cfg = doc["config"]
    receipt = r["receipts"][unit]
    check(receipt["status"] == "recorded" and receipt["config_sha256"] == digest(freeze(cfg)),
          (unit, "receipt"))
    check(cfg["law"] == "raw" and doc["identity"] == b["identity"], (unit, "law"))
    if unit == 83:
        check(cfg["type"] == "family" and cfg["r"] == 3, "wrong family")
    else:
        check(cfg["type"] == "gram" and cfg["mass"] == {66:14, 71:15, 324:15, 408:18}[unit],
              (unit, "mass"))
    rows = iter(gzip.decompress(files["rows.gz"]).splitlines())
    h = json.loads(next(rows))
    check(h["identity"] == b["identity"] and h["version"] == 1 and not h["material"],
          (unit, "header"))
    table = {}
    for line in rows:
        word, den, v, _ = json.loads(line)
        key = tuple(word)
        scale = int(den, 16) * math.prod(math.factorial(k) for k in Counter(key).values())
        check(key not in table and scale > 0, (unit, key))
        table[key] = tuple(F((-1)**(len(key)+1)*int(t, 16), scale) for t in v)
    check(len(table) == b["nodes"], (unit, "row count"))
    return doc, table


def parts(m, lo=3):
    if not m:
        yield ()
    for i in range(lo, m+1):
        for rest in parts(m-i, i):
            yield (i,) + rest


def basis(N):
    return [p for m in range(3, N+1) for p in sorted(parts(m), key=lambda v: (len(v), v))]


def grade(p):
    return sum(p)-2*len(p)+2


def level(label):
    head, i = label
    return sum(head)+i-len(head)


def blocks(P):
    out = defaultdict(list)
    for p in P:
        out[sum(p)].append(p)
    return out


def pairs(P):
    return [a for b in blocks(P).values() for a in combinations_with_replacement(b, 2)]


def values(table, p, q, c):
    w = tuple(sorted(p + tuple(-i for i in q)))
    key = min(w, tuple(-j for j in reversed(w)))
    v = table[key]
    if len(w) == 1 and c is not None:
        m = abs(w[0])
        check(len(v) == 1, "pure linear support")
        return v + ((1-(2*m+3)*c) * F((2*m+3)*(2*m+5), 2*(m+1)*(2*m+1)),)
    return v


@lru_cache(None)
def cuts(p):
    counts = Counter(p)
    out = []
    for js in product(*(range(n+1) for n in counts.values())):
        if sum(js):
            word = tuple(k for k, n in zip(counts, js) for _ in range(n))
            tail = tuple(k for k, j in zip(counts, js) for _ in range(counts[k]-j))
            out.append((word, tail))
    return out


def matrices(table, P, c, cap=4):
    """Build by all unique submultisets. Matrices store the upper triangle only."""
    tests = defaultdict(dict)
    for p, q in pairs(P):
        d = defaultdict(F)
        for i, v in enumerate(values(table, p, q, c)):
            if i >= 3 and v:
                d[(), i] += v
        for a, b in ((p, q), (q, p)):
            for word, tail in cuts(a):
                if len(word) > cap:
                    continue
                for i, v in enumerate(values(table, b, tail, c)):
                    if i >= (2 if c is None else 1) and v:
                        d[word, i] += v
        for label, v in d.items():
            if v:
                check(2*level(label) <= grade(p)+grade(q), ("filtration", p, q, label))
                tests[label][p, q] = v
    return dict(tests)


def reference(table, P, c):
    """Replay by head removal, no search cap. Use the harmonic norm for the slope."""
    def get(a, b):
        w = tuple(sorted(tuple(-v for v in a)+b))
        key = min(w, tuple(sorted(-v for v in w)))
        z = table[key]
        if len(w) == 1 and c is not None:
            m = abs(w[0])
            norm = F(4*(m+1), (2*m+3)**2*(2*m+5))
            z = z + (((1-2*c)*F(2*m+3, 2*m+1)-1)/((2*m+3)*norm),)
        return z

    tests = defaultdict(dict)
    for p, q in pairs(P):
        for i, u in enumerate(get(p, q)):
            if i >= 3 and u:
                tests[(), i][p, q] = u
        for head in P:
            if sum(head) > sum(p):
                break
            row = defaultdict(F)
            for a, b in ((p, q), (q, p)):
                rem = list(a)
                for letter in head:
                    if letter not in rem:
                        break
                    rem.remove(letter)
                else:
                    for i, v in enumerate(get(tuple(rem), b)):
                        if i >= (2 if c is None else 1) and v:
                            row[i] += v
            for i, v in row.items():
                if v:
                    tests[head, i][p, q] = v
    return dict(tests)


def combine(tests, weights):
    out = defaultdict(F)
    for key, a in weights.items():
        for edge, v in tests[key].items():
            out[edge] += a*v
    return dict(out)


def dense(B, A):
    return [[A.get((p, q), A.get((q, p), F(0))) for q in B] for p in B]


def inertia(H, strict):
    """Exact congruence. A PSD zero diagonal must have a zero residual row."""
    pos = 0
    while H:
        d = H[0][0]
        if d < 0 or (not d and (strict or any(H[0]))):
            return -1
        if d:
            pos += 1
            H = [[a - row[0]*b/d for a, b in zip(row[1:], H[0][1:])] for row in H[1:]]
        else:
            H = [r[1:] for r in H[1:]]
    return pos


def positive(P, A):
    return all(inertia(dense(B, A), True) == len(B) for B in blocks(P).values())


def trace(A, D):
    return sum(((1 if p == q else 2)*v*D.get((p, q), F(0)) for (p, q), v in A.items()), F(0))


def pack_primal(w):
    return [[list(k), i, rat(v)] for (k, i), v in sorted(w.items()) if v]


def pack_dual(D):
    return [[list(p), list(q), rat(v)] for (p, q), v in sorted(D.items()) if v]


def first_violation(P, D):
    zero = [r for r in P if not D.get((r, r))]
    for (p, q), v in sorted(D.items()):
        if v and len(p)+len(q) >= 3:
            for r in zero:
                if set(r) <= set(p+q):
                    return {"R": r, "P": p, "Q": q, "value": rat(v)}
    return None


def verify(P, tests, kind, raw):
    """Verify one full tuple or one common multiplier on all blocks."""
    check(isinstance(raw,list) and raw, "empty or malformed certificate")
    for a,b,v in raw:
        check(isinstance(a,list) and all(type(i) is int for i in a), "integer first label")
        if kind == "primal":
            check(type(b) is int, "integer index")
        else:
            check(isinstance(b,list) and all(type(i) is int for i in b), "integer second label")
    if kind == "primal":
        W = {(tuple(h), i): parse(v) for h, i, v in raw}
        check(len(W) == len(raw) and set(W) <= tests.keys(), "bad weights")
        check(positive(P, combine(tests, W)), "primal is not PD")
        return {"strict_pivots": len(P), "terms": len(W)}
    check(kind == "dual", "bad kind")
    D = {(tuple(p), tuple(q)): parse(v) for p, q, v in raw}
    check(len(D) == len(raw) and set(D) <= set(pairs(P)), "bad dual support")
    check(sum(D.get((p, p), 0) for p in P) == 1, "dual trace")
    ranks = [inertia(dense(B, D), False) for B in blocks(P).values()]
    check(min(ranks) >= 0, "dual not PSD")
    check(all(trace(A, D) == 0 for A in tests.values()), "dual is not orthogonal")
    return {"ranks": ranks, "tests": len(tests), "Z_violation": first_violation(P, D),
            "highest_grade": max(grade(p) for p in P if D.get((p, p)))}


def controls():
    """Known true primal, singular zonal dual, negative controls and review checks."""
    for unit in (66, 71, 83, 324):
        load(unit)
    table = load(324)[1]
    check(table == load(71)[1], "0324 vs 0071 support or coefficient mismatch")
    check(all(table[k] == v for k, v in load(66)[1].items()), "0066 mismatch")
    from audit_review import audit
    out = {"archive": PIN, "review": audit(ROOT), "controls": {}}
    P = basis(15)
    check(len(P) == 74 and sum(grade(p) <= 11 for p in P) == 60, "basis")
    for case, c in CASES.items():
        T = reference(load(71)[1], P, c)
        check(matrices(table, P, c, 5) == T, ("independent construction", case))
        for k in T:
            if len(k[0]) == 5:
                check(k == ((3,)*5, 1) and set(T[k]) == set(T[((3,)*4, 3)])
                      and len(T[k]) == 1, "fifth head not redundant")
        out["controls"][case] = {"reference_labels": len(T)}
    for case in ("ninth", "eleventh"):
        c = CASES[case]
        g, = [g for g in load(66)[0]["search"] if g["proved"] and F(g["c"]) == c]
        w = {(tuple(h), i): F(int(v, 16)) for h, i, v in g["witness"]}
        B = basis(14)
        T = reference(load(66)[1], B, c)
        out["controls"][case]["known_14"] = verify(B, T, "primal", pack_primal(w))
        reject(B, T, "primal", pack_primal({k:-v for k,v in w.items()}))
    zonal = {k:A for k,A in matrices(table, P, None, 0).items() if not k[0]}
    v = dict(zip([(3,8), (4,7), (5,6)], (3,-8,5)))
    D = {(p,q): F(v[p]*v[q]) for p,q in pairs(list(v))}
    for m in range(9, 2, -1):
        z = -trace(zonal[(), m], D)/2
        check(z > 0, "known dual pivot")
        D[(m,), (m,)] = z
    tr = sum(D.get((p, p), 0) for p in P)
    D = {e:a/tr for e,a in D.items()}
    out["controls"]["zonal"] = verify(P, zonal, "dual", pack_dual(D))
    reject(P, zonal, "dual", pack_dual({((3,), (3,)): F(1)}))
    reject(P, zonal, "dual", pack_dual({((3,), (3,)): F(1), ((6,), (3,3)): F(1)}))
    check(inertia([[F(0), F(1)], [F(1), F(1)]], False) == -1, "zero pivot test")
    return out


def reject(P, T, k, data):
    try:
        verify(P, T, k, data)
    except ValueError:
        return
    raise ValueError("adverse control accepted")
