"""c-independent core S(e)=intersection_c W(e,c) (6-dim), h(e)=tr(H6|S(e)).
Since S(e) subset W(e,c) for all c and H6>=0, tr6(e,c) >= h(e).
If min_e h(e) > T14 this is an all-axis, all-c common-measure depth-6 bound.
Float exploration; exact certification to follow if promising."""
from fractions import Fraction as F
from math import sin, cos, pi, sqrt
from pathlib import Path
import sys, json
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import explore_trace as et
import common_measure as cm

def nullspace_intersection(rowsA, rowsB, tol=1e-9):
    """Intersection of row spaces via stacked nullspace: find vectors in both.
    Use: intersection = null([A;B]) complement... simpler: project."""
    # Build orthonormal bases (Euclidean) of each row space
    def orth(rows):
        B = []
        for r in rows:
            v = r[:]
            for b in B:
                d = sum(x*y for x,y in zip(v,b)); nb = sum(y*y for y in b)
                if nb>0: v = [x-d/nb*y for x,y in zip(v,b)]
            if sum(x*x for x in v) > tol:
                n = sqrt(sum(x*x for x in v)); B.append([x/n for x in v])
        return B
    A = orth(rowsA); B = orth(rowsB)
    # intersection: vectors w with w in span(A) and w in span(B).
    # Solve via: w = A^T alpha, require (I - B^T B) w = 0 -> nullspace.
    n = 14
    # projector onto span(B): PB = B^T B (B rows orthonormal)
    # M = A (I - PB) A^T ; nullspace of M gives alpha with A^T alpha in span(B)
    PB = [[sum(B[k][i]*B[k][j] for k in range(len(B))) for j in range(n)] for i in range(n)]
    # Arows as matrix len(A) x n
    M = [[sum(A[i][a]*( (1.0 if a==b else 0.0)-PB[a][b] )*A[j][b] for a in range(n) for b in range(n)) for j in range(len(A))] for i in range(len(A))]
    # nullspace of M (symmetric) via eigen-decomposition (Jacobi)
    import explore2 as e2
    # get eigenvectors: do Jacobi with vectors
    evals, evecs = jacobi_vec(M)
    inter = []
    for idx, ev in enumerate(evals):
        if abs(ev) < 1e-7:
            alpha = [evecs[k][idx] for k in range(len(A))]
            w = [sum(alpha[i]*A[i][j] for i in range(len(A))) for j in range(n)]
            inter.append(w)
    return inter

def jacobi_vec(Ain, tol=1e-13, maxsweep=200):
    n = len(Ain)
    M = [row[:] for row in Ain]
    V = [[1.0 if i==j else 0.0 for j in range(n)] for i in range(n)]
    for _ in range(maxsweep):
        off = max((abs(M[i][j]) for i in range(n) for j in range(i+1,n)), default=0)
        if off < tol: break
        for p in range(n):
            for q in range(p+1,n):
                if abs(M[p][q]) < 1e-16: continue
                theta = (M[q][q]-M[p][p])/(2*M[p][q])
                t = (1 if theta>=0 else -1)/(abs(theta)+sqrt(theta*theta+1))
                c = 1/sqrt(t*t+1); s = t*c
                for k in range(n):
                    mkp,mkq = M[k][p],M[k][q]
                    M[k][p]=c*mkp-s*mkq; M[k][q]=s*mkp+c*mkq
                for k in range(n):
                    mpk,mqk = M[p][k],M[q][k]
                    M[p][k]=c*mpk-s*mqk; M[q][k]=s*mpk+c*mqk
                for k in range(n):
                    vkp,vkq = V[k][p],V[k][q]
                    V[k][p]=c*vkp-s*vkq; V[k][q]=s*vkp+c*vkq
    return [M[i][i] for i in range(n)], V

def S_rows(e):
    # W(e,c) basis rows for c=0 and c=1 (float), intersect
    g0 = et.gens(e, 0.0); g1 = et.gens(e, 1.0)
    r0 = [et.meanzero(g) for g in g0]
    r1 = [et.meanzero(g) for g in g1]
    return nullspace_intersection(r0, r1)

def sub_trace_rows(H14, rows):
    B = []
    for r in rows:
        v = r[:]
        for b in B:
            d = sum(x*y for x,y in zip(v,b)); nb = sum(y*y for y in b)
            if nb>0: v=[x-d/nb*y for x,y in zip(v,b)]
        if sum(x*x for x in v) > 1e-12:
            nn=sqrt(sum(x*x for x in v)); B.append([x/nn for x in v])
    k=len(B)
    if k==0: return 0.0,0
    G=[[sum(B[i][a]*B[j][a]*et.NORMS[a] for a in range(14)) for j in range(k)] for i in range(k)]
    HW=[[sum(B[i][a]*H14[a][b]*B[j][b] for a in range(14) for b in range(14)) for j in range(k)] for i in range(k)]
    Gi=et.mat_inv(G)
    return sum(Gi[i][j]*HW[j][i] for i in range(k) for j in range(k)), k

def main():
    tasks=json.loads((et.RESEARCH/'20270102_polar/pilot_tasks.json').read_bytes())
    V,T,L=cm.central_inertia(tasks[2]); kl=cm.kappa_lower(V,L); T14=float(F(14)-6*kl)
    H,H14,rec=et.load_H(2,6)
    print('depth6 T14=',T14)
    e3=(0,0,1)
    h3,k3=sub_trace_rows(H14,S_rows(e3))
    print('S(e3) dim=%d  h(e3)=tr(H6|S(e3))=%.6f  >T14=%s'%(k3,h3,h3>T14))
    def e_of(th,ph): return (sin(th)*cos(ph),sin(th)*sin(ph),cos(th))
    best=(1e18,None)
    for thd in range(0,91,3):
        for phd in range(0,61,6):
            e=e_of(thd*pi/180,phd*pi/180)
            h,k=sub_trace_rows(H14,S_rows(e))
            if k>=6 and h<best[0]: best=(h,(thd,phd),k)
    print('min h(e) over scan = %.6f at %s dim=%d  >T14=%s'%(best[0],best[1],best[2],best[0]>T14))

if __name__=='__main__':
    main()