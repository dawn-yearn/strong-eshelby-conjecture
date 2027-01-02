"""Exact c-independent core S(e)=W(e,0)∩W(e,1) and h(e)=tr(H6|S(e)).
Structural bound: S(e) ⊂ W(e,c) for every c, H6>=0 => tr6(e,c) >= h(e).
Compute h(e3) exactly; probe h(e) at exact rational sphere points to test
whether e3 is the global minimiser (then min_e h > T14 certifies all (e,c)).
"""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import sys, json
HERE = Path(__file__).resolve().parent
RESEARCH = HERE.parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "G_audit"))
sys.path.insert(0, str(RESEARCH / "20270102_polar"))
import audit_math as am
import audit_algebra as aa
import audit_cert as ac
import common_measure as cm
import dip_certificate as dc

KEYS = dc.KEYS; KEYS_ALL = dc.KEYS_ALL; NORMS = dc.NORMS

def mz(poly):
    cc = aa.harmonic_coords(poly)
    return [cc[KEYS_ALL.index(k)] for k in KEYS]

def phys_rows(e, c):
    ex, ey, ez = e
    E = {(1,0,0):ex,(0,1,0):ey,(0,0,1):ez}
    coords = [{(1,0,0):F(1)},{(0,1,0):F(1)},{(0,0,1):F(1)}]
    gens = [am.pmul(E,v) for v in coords]
    E2 = am.pmul(E,E); R2 = {(2,0,0):F(1),(0,2,0):F(1),(0,0,2):F(1)}
    q = am.padd(E2, R2, -c)
    for i in range(3):
        for j in range(i,3):
            gens.append(am.pmul(q, am.pmul(coords[i],coords[j])))
    return [mz(g) for g in gens]

def nullspace_frac(M):
    """Nullspace basis of M (list of rows), exact Fraction RREF."""
    A = [[F(x) for x in row] for row in M]
    m = len(A); n = len(A[0]) if m else 0
    piv = []; r = 0
    for col in range(n):
        p = next((i for i in range(r,m) if A[i][col]), None)
        if p is None: continue
        A[r],A[p] = A[p],A[r]
        pv = A[r][col]; A[r] = [x/pv for x in A[r]]
        for i in range(m):
            if i!=r and A[i][col]:
                f=A[i][col]; A[i]=[a-f*b for a,b in zip(A[i],A[r])]
        piv.append(col); r+=1
        if r==m: break
    free = [j for j in range(n) if j not in piv]
    basis = []
    for f in free:
        v = [F(0)]*n; v[f]=F(1)
        for i,col in enumerate(piv):
            v[col] = -A[i][f]
        basis.append(v)
    return basis

def inv_frac(M):
    n=len(M)
    A=[row[:]+[F(int(i==j)) for j in range(n)] for i,row in enumerate(M)]
    for c in range(n):
        p=next(i for i in range(c,n) if A[i][c]); A[c],A[p]=A[p],A[c]
        pv=A[c][c]; A[c]=[x/pv for x in A[c]]
        for i in range(n):
            if i!=c and A[i][c]:
                f=A[i][c]; A[i]=[a-f*b for a,b in zip(A[i],A[c])]
    return [row[n:] for row in A]

def core_S(e):
    A = phys_rows(e, F(0))   # 9 x 14 (rank 8)
    B = phys_rows(e, F(1))
    # reduce to independent rows
    def indep(rows):
        out=[]
        for r in rows:
            if aa.rank_fraction(out+[r])>len(out): out.append(r)
        return out
    A=indep(A); B=indep(B)  # 8 x 14
    # P_B = B^T (B B^T)^-1 B  (Euclidean); M = A (I-P_B) A^T ; null(M) -> w=A^T alpha
    BBt=[[sum(B[i][k]*B[j][k] for k in range(14)) for j in range(8)] for i in range(8)]
    BBi=inv_frac(BBt)
    # P_B[a][b] = sum_i,j B[i][a] BBi[i][j] B[j][b]
    PB=[[sum(B[i][a]*BBi[i][j]*B[j][b] for i in range(8) for j in range(8)) for b in range(14)] for a in range(14)]
    Iminus=[[F(int(a==b))-PB[a][b] for b in range(14)] for a in range(14)]
    # M = A Iminus A^T (8x8)
    M=[[sum(A[i][a]*Iminus[a][b]*A[j][b] for a in range(14) for b in range(14)) for j in range(8)] for i in range(8)]
    ns=nullspace_frac(M)
    S=[]
    for alpha in ns:
        w=[sum(alpha[i]*A[i][j] for i in range(8)) for j in range(14)]
        if any(w): S.append(w)
    S=indep(S)
    return S

def trace_rows(H14, rows):
    r=len(rows)
    if r==0: return F(0)
    G=[[sum(rows[i][k]*rows[j][k]*NORMS[k] for k in range(14)) for j in range(r)] for i in range(r)]
    HW=[[sum(rows[i][a]*H14[a][b]*rows[j][b] for a in range(14) for b in range(14)) for j in range(r)] for i in range(r)]
    Gi=inv_frac(G)
    return sum(Gi[i][j]*HW[j][i] for i in range(r) for j in range(r))

def load_H14(k):
    base=RESEARCH/'20270102_office/prepared/el_02a_pilot/results/office/el_02a_pilot/collected'
    u=json.loads((base/'units'/'00000002.json').read_bytes())
    rec=next(r for r in u['result']['results'] if r['k']==k)
    H=ac.get_matrix(rec)
    return [[H[i+1][j+1] for j in range(14)] for i in range(14)]

def main():
    tasks=json.loads((RESEARCH/'20270102_polar/pilot_tasks.json').read_bytes())
    V,T,L=cm.central_inertia(tasks[2]); kl=cm.kappa_lower(V,L); T14=F(14)-6*kl
    H14=load_H14(6)
    e3=(F(0),F(0),F(1))
    S3=core_S(e3); h3=trace_rows(H14,S3)
    print('dim S(e3) =',len(S3))
    print('h(e3) = tr(H6_lo|S(e3)) exact =',h3)
    print('       = %.10f   T14 = %.10f   h(e3)>T14 = %s'%(float(h3),float(T14),h3>T14))
    if not h3>T14: raise AssertionError('h(e3) must exceed T14')
    # probe rational sphere points
    pts=[(F(0),F(0),F(1)),(F(3,13),F(4,13),F(12,13)),(F(1,3),F(2,3),F(2,3)),
         (F(5,13),F(0),F(12,13)),(F(1,5),F(2,5),F(2,5)),(F(0),F(3,5),F(4,5)),
         (F(8,17),F(0),F(15,17)),(F(1,9),F(4,9),F(8,9)),(F(0),F(1,3),F(2,3))]
    # need unit: check
    print('\nh(e) at exact rational sphere points (must satisfy |e|=1):')
    for e in pts:
        if sum(x*x for x in e)!=1:
            print('  skip non-unit',e); continue
        S=core_S(e); h=trace_rows(H14,S)
        print('  e=%s dim=%d h=%.8f  h-h(e3)=%.8f >=0:%s'%(e,len(S),float(h),float(h-h3),h>=h3))

if __name__=='__main__':
    main()