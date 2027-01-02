"""Independent exact audit of certificates, inertia and stored pilot payloads.

Standard-library only.  Does not import science.py for the inertia routines.
"""
from fractions import Fraction as F
from pathlib import Path
import json, hashlib, sys, random

ROOT = Path(__file__).resolve().parents[2]
COLLECTED = ROOT / "20270102_office" / "prepared" / "el_02a_pilot" / "results" / "office" / "el_02a_pilot" / "collected"
POLAR = ROOT / "20270102_polar"
sys.path.insert(0, str(POLAR))
import science as sci

# ---------- independent exact inertia ----------
def inertia_fraction(A_in):
    """Number of negative eigenvalues, exact Fraction congruence."""
    A = [[F(x) for x in row] for row in A_in]
    neg = 0
    while A:
        n = len(A)
        # Find a nonzero diagonal pivot.
        i = next((j for j in range(n) if A[j][j] != 0), None)
        if i is None:
            # Find a nonzero off-diagonal entry, make a nonzero diagonal by congruence.
            pair = next(((j, k) for j in range(n) for k in range(j+1, n)
                         if A[j][k] != 0), None)
            if pair is None:
                break
            j, k = pair
            # row j <- row j + row k, col j <- col j + col k
            A[j] = [a+b for a, b in zip(A[j], A[k])]
            for row in A:
                row[j] += row[k]
            i = j
            if A[i][i] == 0:
                raise AssertionError("congruence failed to create pivot")
        d = A[i][i]
        if i != 0:
            A[0], A[i] = A[i], A[0]
            for row in A:
                row[0], row[i] = row[i], row[0]
        d = A[0][0]
        neg += int(d < 0)
        B = [[A[r][c] - A[r][0]*A[0][c]/d for c in range(1, n)] for r in range(1, n)]
        A = B
    return neg

def psd_exact(A):
    # A symmetric Fractions; PSD iff all pivots nonnegative with zero handling.
    A = [[F(x) for x in row] for row in A]
    # PSD: symmetric LDL; if pivot zero, entire row/col must be zero.
    n = len(A)
    inds = list(range(n))
    while inds:
        m = len(inds)
        diag = next((idx for idx, i in enumerate(inds) if A[i][i] != 0), None)
        if diag is None:
            for i in inds:
                for j in inds:
                    if A[i][j] != 0:
                        return False
            return True
        ii = inds[diag]
        if A[ii][ii] < 0:
            return False
        # eliminate ii
        d = A[ii][ii]
        rest = [i for i in inds if i != ii]
        for i in rest:
            for j in rest:
                A[i][j] -= A[i][ii]*A[ii][j]/d
        inds = rest
    return True

# ---------- stored matrix helpers ----------
def get_matrix(rec):
    """Stored lower Loewner form H_lo as exact Fractions."""
    C = rec["matrix"]
    bits = rec["bits"]
    n = 15
    def entry(i, j):
        a, b = max(i, j), min(i, j)
        return F(int(C[a*(a+1)//2 + b], 16), 1 << bits)
    return [[entry(i, j) for j in range(n)] for i in range(n)]

# norms of the 15 science SYMS basis functions under probability sphere
def norms():
    from math import factorial as fact
    m = [(0, 0)] + [(l, j) for l in (2, 4) for j in range(-l, l+1)]
    return [F(fact(l+abs(j)), (1 if j == 0 else 2)*(2*l+1)*fact(l-abs(j))) for l, j in m]

def threshold_inertia(Hmat, n, t, bits=None):
    ns = norms()
    A = [[F(int(i == j))*t*ns[i] - Hmat[i][j] for j in range(1, n+1)] for i in range(1, n+1)]
    return inertia_fraction(A)

def our_small_sum(Hmat, n, r):
    """Independent lower Riemann sum for 8 * sum of r smallest eigenvalues."""
    # Hmat is exact Fraction matrix corresponding to the stored scaled integer H.
    ns = norms()
    th = [1, 2, 4, 6, 8, 10, 12, 14, 16, 20, 24, 32, 40, 48, 64, 80, 96, 112]
    cap = n * 8
    last = 0
    total = 0
    for t8 in th:
        if t8 > cap:
            break
        A = [[F(int(i == j)) * (F(t8, 8))*ns[i] - Hmat[i][j]
              for j in range(1, n+1)] for i in range(1, n+1)]
        cnt = inertia_fraction(A)
        left = cnt - (n - r)
        if left <= 0:
            break
        total += (t8 - last) * left
        last = t8
    return total

# ---------- checks ----------
def check_random_bounds():
    """Check outward Loewner bounds on random rational matrices."""
    rng = random.Random(20270102)
    count = 0
    for n in range(1, 6):
        for s in range(1, 5):
            for trial in range(4):
                # positive definite G: A^T A + small diagonal
                A = [[F(rng.randint(-7, 7), rng.randint(1, 7)) for _ in range(n)] for _ in range(n)]
                G = [[sum(A[k][i]*A[k][j] for k in range(n)) for j in range(i+1)] for i in range(n)]
                for i in range(n):
                    G[i][i] += F(1, rng.randint(1, 20))
                L = [[F(rng.randint(-9, 9), rng.randint(1, 9)) for _ in range(s)] for _ in range(n)]
                V = F(rng.randint(1, 11), rng.randint(1, 11))
                bits = [64, 96, 128][trial % 3]
                lo_int = sci.bounds(G, L, V, bits, 1)
                hi_int = sci.bounds(G, L, V, bits, -1)
                if lo_int is None or hi_int is None:
                    raise AssertionError(("bounds returned None", n, s, bits))
                lo = [[F(lo_int[i][j], 1 << bits) for j in range(s)] for i in range(s)]
                hi = [[F(hi_int[i][j], 1 << bits) for j in range(s)] for i in range(s)]
                # exact H via Fraction Gaussian solve: H = L^T G^{-1} L / V
                # use augmented elimination on G
                M = [[G[i][j] if j <= i else G[j][i] for j in range(n)] for i in range(n)]
                # Solve M X = L column by column
                aug = [M[i] + L[i] for i in range(n)]
                for c in range(n):
                    piv = aug[c][c]
                    if piv == 0:
                        raise AssertionError("random G singular")
                    for r in range(n):
                        if r == c: continue
                        f = aug[r][c] / piv
                        if f:
                            for k in range(c, n+s):
                                aug[r][k] -= f*aug[c][k]
                # back normalized
                X = [[aug[i][n+j]/aug[i][i] for j in range(s)] for i in range(n)]
                Hex = [[sum(L[i][a]*X[i][b] for i in range(n))/V for b in range(s)] for a in range(s)]
                # check lo <= Hex <= hi in Loewner order
                Dlo = [[Hex[i][j] - lo[i][j] for j in range(s)] for i in range(s)]
                Dhi = [[hi[i][j] - Hex[i][j] for j in range(s)] for i in range(s)]
                if not psd_exact(Dlo) or not psd_exact(Dhi):
                    raise AssertionError(("Loewner bound fail", n, s, bits, Dlo, Dhi))
                count += 1
    return count

def check_inertia_random():
    rng = random.Random(777)
    count = 0
    for n in range(1, 7):
        for trial in range(30):
            A = [[0]*n for _ in range(n)]
            for i in range(n):
                for j in range(i+1):
                    v = rng.randint(-4, 4)
                    if trial % 5 == 0 and i == j:
                        v = 0
                    A[i][j] = A[j][i] = v
            # introduce occasional zero rows/blocks
            if trial % 11 == 0:
                A[0] = [0]*n
                for row in A: row[0] = 0
            c1 = sci.neg([row[:] for row in A])
            c2 = inertia_fraction(A)
            if c1 != c2:
                raise AssertionError(("inertia mismatch", A, c1, c2))
            count += 1
    return count

def audit_pilot():
    report_path = COLLECTED / "output" / "result.json"
    report = json.loads(report_path.read_bytes())
    receipts = json.loads((COLLECTED / "receipts.json").read_bytes())
    units = {}
    for rec in receipts:
        idx = rec["index"]
        buf = (COLLECTED / "units" / f"{idx:08d}.json").read_bytes()
        if hashlib.sha256(buf).hexdigest() != rec["sha256"]:
            raise AssertionError(("digest", idx))
        unit = json.loads(buf)
        if unit["index"] != idx:
            raise AssertionError(("index", idx))
        units[idx] = unit
    if len(units) != report["completed"]:
        raise AssertionError(("coverage", len(units), report["completed"]))
    rows = []
    for idx in sorted(units):
        task = units[idx]["task"]
        for rec in units[idx]["result"]["results"]:
            if "matrix" not in rec:
                rows.append((idx, rec["k"], "unresolved"))
                continue
            H = get_matrix(rec)
            # exact threshold inertias at n=5,t=5; n=14,t=14; n=14,t=2
            got = [threshold_inertia(H, 5, 5),
                   threshold_inertia(H, 14, 14),
                   threshold_inertia(H, 14, 2)]
            if got != rec["lower_counts"]:
                raise AssertionError(("lower_counts mismatch", idx, rec["k"], got, rec["lower_counts"]))
            s8 = [our_small_sum(H, 5, 3), our_small_sum(H, 14, 8)]
            if s8 != rec["sums8"]:
                raise AssertionError(("sums8 mismatch", idx, rec["k"], s8, rec["sums8"]))
            rows.append((idx, rec["k"], rec["lower_counts"], s8,
                         rec["upper_counts"], rec["first_all"], rec["z_first"], rec["z_joint"]))
    return rows

def check_bounds_low_precision():
    """Stress outward bounds at deliberately low precision; valid whenever returned."""
    rng = random.Random(1)
    tested = none = bad = 0
    for n in range(1, 8):
        for s in range(1, 6):
            for trial in range(8):
                A = [[F(rng.randint(-20, 20), rng.randint(1, 5)) for _ in range(n)] for _ in range(n)]
                G = [[sum(A[k][i]*A[k][j] for k in range(n)) for j in range(i+1)] for i in range(n)]
                for i in range(n):
                    G[i][i] += F(1, 10**rng.randint(1, 8))
                L = [[F(rng.randint(-100, 100), rng.randint(1, 20)) for _ in range(s)] for _ in range(n)]
                V = F(rng.randint(1, 20), rng.randint(1, 20))
                bits = rng.choice([4, 8, 12, 16, 24, 32])
                lo = sci.bounds(G, L, V, bits, 1)
                hi = sci.bounds(G, L, V, bits, -1)
                if lo is None or hi is None:
                    none += 1
                    continue
                # exact H
                M = [[G[i][j] if j <= i else G[j][i] for j in range(n)] for i in range(n)]
                aug = [M[i] + L[i] for i in range(n)]
                ok = True
                for c in range(n):
                    piv = aug[c][c]
                    if piv == 0:
                        ok = False
                        break
                    for r in range(n):
                        if r == c:
                            continue
                        f = aug[r][c] / piv
                        if f:
                            for k in range(c, n+s):
                                aug[r][k] -= f*aug[c][k]
                if not ok:
                    continue
                X = [[aug[i][n+j]/aug[i][i] for j in range(s)] for i in range(n)]
                Hex = [[sum(L[i][a]*X[i][b] for i in range(n))/V for b in range(s)] for a in range(s)]
                lof = [[F(lo[i][j], 1 << bits) for j in range(s)] for i in range(s)]
                hif = [[F(hi[i][j], 1 << bits) for j in range(s)] for i in range(s)]
                Dlo = [[Hex[i][j]-lof[i][j] for j in range(s)] for i in range(s)]
                Dhi = [[hif[i][j]-Hex[i][j] for j in range(s)] for i in range(s)]
                if not psd_exact(Dlo) or not psd_exact(Dhi):
                    bad += 1
                tested += 1
    if bad:
        raise AssertionError(("low-precision invalid bounds", bad))
    return dict(tested=tested, none=none, bad=bad)

if __name__ == "__main__":
    print("random Loewner bound checks:", check_random_bounds())
    print("low precision bounds:", check_bounds_low_precision())
    print("random inertia checks:", check_inertia_random())
    rows = audit_pilot()
    nonunresolved = [r for r in rows if r[2] != "unresolved"]
    print("pilot records audited:", len(rows), "unresolved:", len(rows)-len(nonunresolved))
    print("threshold lower inertia and sums8 exactly replayed:", len(nonunresolved))
    # print interesting claims
    for r in rows:
        if r[2] == "unresolved": continue
        idx,k,lc,s8,uc,fa,zf,zj = r
        if (idx,k) in [(5,6),(8,10)] or (idx<2 and any(lc)):
            print("claim", r)