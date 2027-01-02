"""Exact off-diagonal/dual separation and a fixed-loading physical trace test.

All arithmetic is Fraction; floats only for display.
"""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import json, sys

HERE = Path(__file__).resolve().parent
RESEARCH = HERE.parents[1]
sys.path.insert(0, str(HERE))
import matrix_search as ms
import audit_cert as ac
import common_measure as cm

def inv_frac(M):
    n=len(M)
    A=[[M[i][j] for j in range(n)]+[F(int(i==j)) for j in range(n)] for i in range(n)]
    for c in range(n):
        piv=next(i for i in range(c,n) if A[i][c])
        A[c],A[piv]=A[piv],A[c]
        p=A[c][c]
        A[c]=[x/p for x in A[c]]
        for i in range(n):
            if i!=c and A[i][c]:
                f=A[i][c]
                A[i]=[x-f*y for x,y in zip(A[i],A[c])]
    return [row[n:] for row in A]

def trace_physical_exact(H15,e,c):
    B=ms.physical_basis(e,c)
    H2=[[H15[i+1][j+1] for j in range(14)] for i in range(14)]
    N=[F(factorial(l+abs(m)),(1 if m==0 else 2)*(2*l+1)*factorial(l-abs(m)))
       for l,m in ms.KEYS]
    G=[[sum(B[i][k]*B[j][k]*N[k] for k in range(14)) for j in range(8)] for i in range(8)]
    HW=[[sum(B[i][a]*H2[a][b]*B[j][b] for a in range(14) for b in range(14))
         for j in range(8)] for i in range(8)]
    Gi=inv_frac(G)
    return sum(Gi[i][j]*HW[j][i] for i in range(8) for j in range(8))

def synthetic_separation():
    # phi = sqrt(15)*x*z is unit in L2(probability sphere) and belongs to W(e3,c)
    # for every c because x*z=(e.v)v_1 is in the first list.
    # Pointwise sup phi^2 = 15/4; H=5 |phi><phi| has rank one.
    kappa=F(3,4)
    upper_candidate=kappa + (1-kappa)*F(15,4)   # 27/16
    out={
      'kappa':kappa,
      'H(phi,phi)':F(5),
      'max_phi2':F(15,4),
      'mu_upper_for_phi2':upper_candidate,
      'trace_H_on_W':F(5),
      'T14':F(14)-6*kappa,
      'full_space_sum8_smallest':F(0),
      'rank_one_dual_passes':F(5)<=upper_candidate,
      'strengthened_trace_passes':F(5)<=(F(14)-6*kappa),
    }
    if out['rank_one_dual_passes'] or not out['strengthened_trace_passes']:
        raise AssertionError(out)
    return out

def unit2_fixed_loading():
    tasks=json.loads((RESEARCH/'20270102_polar/pilot_tasks.json').read_bytes())
    base=(RESEARCH/'20270102_office/prepared/el_02a_pilot/results/office/el_02a_pilot/collected')
    u=json.loads((base/'units'/'00000002.json').read_bytes())
    rec=next(r for r in u['result']['results'] if r['k']==4)
    H=ac.get_matrix(rec)
    V,T,L=cm.central_inertia(tasks[2])
    kl=cm.kappa_lower(V,L)
    T14=F(14)-6*kl
    tr=trace_physical_exact(H,(F(0),F(0),F(1)),F(0))
    return {'unit':2,'depth':4,'axis':'(0,0,1)','c':0,
            'trace':tr,'trace_float':float(tr),'T14_float':float(T14),
            'excluded_at_this_loading':tr>T14}

if __name__=='__main__':
    s=synthetic_separation()
    print('Synthetic off-diagonal separation (exact):')
    for k,v in s.items(): print(' ',k,v)
    u=unit2_fixed_loading()
    print('Unit 2 depth 4 fixed-loading exact trace test:')
    for k,v in u.items(): print(' ',k,v)
