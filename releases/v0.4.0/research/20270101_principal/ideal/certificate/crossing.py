"""The real intersection test for the two projected trace-free matrices."""
import json
from collections import defaultdict
from itertools import chain
from verify import K,here
from chart import slots
import sympy as S
def forms(m):
    return [{tuple(I):w for I,w in row}
            for row in json.loads((here/f'axial8s{m}.json').read_bytes())['forms']]

def rev(D):
    return {tuple(sorted(int(K.FLIP[j]) for j in I)):w for I,w in D.items()}

def mirror(D):
    out=defaultdict(int)
    for I,w in D.items():
        J=tuple(sorted(max(i,int(K.FLIP[i])) for i in I))
        out[J]+=w
    assert not any(out.values())

def odd(D):
    E=rev(D)
    return {k:D.get(k,0)-E.get(k,0) for k in set(D)|set(E) if D.get(k,0)!=E.get(k,0)}

def gradients(P,X,T):
    a=[0]*12
    k=[0]*12
    for I,l in P.items():
        for i0,i in enumerate(I):
            u=l
            v=0
            for j0,j in enumerate(I):
                if i0!=j0:
                    u,v=u*X[j],v*X[j]+u*T[j]
            a[i]+=u
            k[i]+=v
    return a,k

def test(ri,bi,wi):
    U=slots('axial')
    r,b,h,w,c=U[0].ring.gens
    def ev(q):
        return int(q.subs(r,ri).subs(b,bi).subs(h,0).subs(w,wi).as_expr())
    vals=[ev(x) for x in U]
    T=[ev(x.diff(h)) for x in U]
    ind=[0,1,2,3,4,6,7,8,9,10]
    eq=[2,3,4,8,9,10]
    A=S.Matrix([[ev(q) for q in (x,x.diff(r),x.diff(b),x.diff(w),x.diff(h),v*x)]
                for x,v in zip(U,K.SPIN)]).extract(ind,range(6))
    E=S.Matrix([[int(j==i or j==K.FLIP[i]) for i in eq] for j in ind])
    L=E.row_join(A[:,5:])
    X=A.row_join(E)
    assert A.rank()==6 and L.rank()==7 and X.rank()==8
    G=[];H=[]
    for P in forms(0)[:3]+forms(1):
        a,k=gradients(odd(P),vals,T)
        G.append([a[i] for i in ind])
        H.append([k[i] for i in ind])
    G,H=map(S.Matrix,[G,H])
    assert G*X==S.zeros(4,12)
    B=G.row_join(H*E)
    assert G.rank()==2 and B.rank()==4
    # Test on odd directions e_-2 - e_2, e_-1 - e_1 and on X_0, X_1 + X_-1.
    W=S.Matrix([[int(i==j)-int(i==K.FLIP[j]) for j in (0,1)] for i in ind])
    assert X.row_join(W).rank()==10
    assert A.row_join(E[:,:2]).row_join(W).rank()==10
    minor=(G*W).row_join(H*E[:,:2]).det()
    assert minor
    print('r,b,s',ri,bi,wi,'ranks M,W,sum,linear,augmented',A.rank(),L.rank(),X.rank(),G.rank(),B.rank())
    print('nonzero minor',minor)
    print('factors',S.factorint(abs(minor),limit=5000))

if __name__=='__main__':
    F=forms(0)+forms(1)+forms(2)+list(map(rev,forms(1)+forms(2)))
    for D in F:mirror(D)
    print('all',len(F),'vanish on fixed meridian')
    test(1,1,1)
    test(2,3,0)
