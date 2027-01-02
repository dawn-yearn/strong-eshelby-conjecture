"""Standalone replay and guarded, post-selection diagnostics. No floating acceptance."""
from fractions import Fraction as F
from collections import Counter
from math import factorial, prod
from exact import (CASES, basis, blocks, check, combine, dense, grade, inertia, level,
                   load, matrices, parse, rat, reference, values, verify)


def replay(case, result):
    check(case == result["case"] and case in CASES, "wrong case")
    kind = result["kind"]
    if kind == "undecided":
        check("certificate" not in result, "ambiguous conclusion")
        return {"status":"undecided"}
    P = basis(15)
    # Rebuild with 0071, lifting the search degree cap entirely.
    T = reference(load(71)[1], P, CASES[case])
    if kind == "flag":
        active = set(P)
        sizes = []
        for step in result["certificate"]:
            check(all(isinstance(r,list) and all(type(i) is int for i in r)
                      for r in step["removed"]), "bad flag labels")
            B = [tuple(r) for r in step["removed"]]
            check(B and len(set(B)) == len(B) and set(B) <= active, "bad partition layer")
            raw = step["weights"]
            verify([p for p in P if p in B], T, "primal", raw)
            W = {(tuple(h),i):parse(v) for h,i,v in raw}
            A = combine(T,W)
            for (p,q),v in A.items():
                if p in active and q in active and v:
                    check(p in B and q in B,"off-layer entry")
            active.difference_update(B)
            sizes.append(len(B))
        check(not active,"incomplete flag")
        return {"status":"certified_primal_existence","layers":sizes}
    report = verify(P,T,kind,result["certificate"])
    if kind == "dual" and case != "axial":
        check(report["Z_violation"] is not None, "contradicts product descent, review required")
        if case in ("ninth","eleventh"):
            check(any(sum(p)==15 and p==q and parse(v)>0 for p,q,v in result["certificate"]),
                  "conflict with the exact through-14 control")
    if kind == "dual":
        check(report["highest_grade"]<=11, "contradicts grading lemma")
    return {"status":"certified_"+kind, **report}


def singleton_margin(H):
    # Only the singleton energy is charged. Eliminate every other coordinate first.
    while len(H)>1:
        d = H[-1][-1]
        check(d>0,"bad Schur complement")
        H = [[v-r[-1]*s/d for v,s in zip(r[:-1],H[-1][:-1])] for r in H[:-1]]
    check(H[0][0] > 0,"nonpositive singleton margin")
    return H[0][0]


def product_bound(extension,rho,charge,scale):
    """A common-amplitude lower bound on the frozen test, through weight 18 only."""
    loss = {}
    for B,H in extension:
        normalized = [[a/rho for a in row] for row in H]
        normalized[0][0] -= charge
        if inertia(normalized,False) >= 0:
            continue
        for i,p in enumerate(B):
            k = len(p)
            # 2 |v_p v_q| <= scale^(len(q)-k)|v_p|² + its reciprocal times |v_q|².
            deficit = sum(abs(a)*scale**(len(B[j])-k)
                          for j,a in enumerate(normalized[i]) if j!=i)-normalized[i][i]
            count = factorial(k)//prod(factorial(v) for v in Counter(p).values())
            loss[k] = max(loss.get(k,F(0)),deficit/count)
    margin = charge-sum((b*F(1,4)**(k-1) for k,b in loss.items()),F(0))
    return {"target":rat(charge),"scale":rat(scale),"lower_over_rho":rat(margin),
            "positive":margin>0,"loss":{str(k):rat(v) for k,v in loss.items()}}


def frozen(case, result, table):
    """Never use weights above 15 to select a certificate."""
    P = basis(15)
    w = {(tuple(h), i):parse(v) for h,i,v in result["certificate"]}
    c = CASES[case]
    T = matrices(load(324)[1],P,c)
    A = combine(T,w)
    margins = {str(m):singleton_margin(dense(B,A)) for m,B in blocks(P).items()}
    rho = min(margins.values())
    out = {"rho":rat(rho),"normalized_max_multiplier":rat(max(map(abs,w.values()))/rho),
           "singleton_margins":{m:rat(v) for m,v in margins.items()}, "later":{}}
    extension = []
    for mass,B in blocks([p for p in basis(18) if sum(p)>15]).items():
        ext = matrices(table,B,c)
        # A nonzero frozen weight can multiply an identically zero test at this mass.
        H = dense(B,combine(ext,{k:v for k,v in w.items() if k in ext}))
        extension.append((B,H))
        absbound = max(sum(map(abs,row)) for row in H)/rho
        adverse = max(F(0), max(sum(map(abs,row))-abs(row[i])-row[i]
                                for i,row in enumerate(H)))/rho
        pd = inertia(H,False) >= 0
        out["later"][str(mass)] = {
            "normalized_op_upper": rat(absbound),
            "normalized_negative_upper":rat(F(0) if pd else adverse),
            "PSD":pd,
            "normalized_op_upper_over_M":rat(absbound/mass)}
    out["bounded_products_18"] = [product_bound(extension,rho,a,b)
                                   for a in (F(1),F(1,2),F(1,8))
                                   for b in (F(1),F(1,2))]
    return out


def nullspace(A):
    """Rational row reduction for the small one-opposite tables."""
    mat = [list(row) for row in A]
    n = len(mat[0])
    piv = []
    for j in range(n):
        r = len(piv)
        s = next((i for i in range(r,len(mat)) if mat[i][j]), None)
        if s is None:
            continue
        mat[r],mat[s] = mat[s],mat[r]
        mat[r] = [x/mat[r][j] for x in mat[r]]
        for i,row in enumerate(mat):
            if i!=r and row[j]:
                mat[i] = [x-row[j]*y for x,y in zip(row,mat[r])]
        piv.append(j)
    K = []
    for j in range(n):
        if j not in piv:
            v = [F(0)]*n
            v[j] = F(1)
            for i,p in enumerate(piv):
                v[p] = -mat[i][j]
            check(all(sum(a*b for a,b in zip(row,v))==0 for row in A),"nullspace")
            K.append(v)
    return K


def kernel_readback(table):
    """Leading triple rows only. A kernel here is not a free dual certificate."""
    out = {}
    for M in (15,16,17,18):
        P = [p for p in basis(M) if sum(p)==M and len(p)==3]
        for name,c in (("material",F(0)),("axial",None)):
            ts = list(range(3 if c is not None else 4,M-5))
            E = [[values(table,p,(t,),c)[t-2] for p in P] for t in ts]
            K = nullspace(E)
            checks = []
            if K:
                for label, A in matrices(table,P,c,2).items():
                    if level(label) != M-4:
                        continue
                    H = dense(P,A)
                    C = [[sum(u[i]*v[j]*H[i][j] for i in range(len(P)) for j in range(len(P)))
                          for v in K] for u in K]
                    if len(label[0])==2:
                        check(all(not x for row in C for x in row),"two-letter leakage")
                    else:
                        checks.append({"head":label[0],"index":label[1],
                                       "matrix":[[rat(x) for x in row] for row in C],
                                       "positive_definite":inertia(C,True)==len(K),
                                       "negative_definite":inertia([[-x for x in row] for row in C],
                                                                    True)==len(K)})
            out[f"{M}_{name}"] = {"P":P,"t":ts,"rank":len(P)-len(K),
                                    "kernel":[[rat(v) for v in row] for row in K],
                                    "restrictions":checks}
    return out


def post(results):
    """Only the final replay stage can read 0408."""
    table = load(408)[1]
    check(all(table[k] == v for k,v in load(324)[1].items()),"0408 overlap")
    return {"kernel":kernel_readback(table),
            "extension":{case:frozen(case,r,table) for case,r in results.items()
                         if r["kind"]=="primal"}}
