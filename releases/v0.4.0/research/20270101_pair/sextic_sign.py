"""Exact coefficient test for the axially spheroidal sextic denominator.

This verifies all polynomial signs in SEXTIC.md. Only QQ arithmetic
and standard Legendre polynomials are needed.
"""
from sympy.polys.rings import ring
from sympy import QQ,Poly,Symbol,diff,legendre
t=Symbol("t")
R,y,q=ring('y q', QQ)

def integral(p):
    return sum(2*c/(i+1) for (i,),c in Poly(p,t).terms() if not i%2)

def rows(m,p):
    # Input is (u1+i*u2)^m p(t). The common azimuthal factor is removed.
    z=1-t*t
    B=0
    for k in (6,8,10,12):
        L=legendre(k,t)
        v=diff(L,t,m)
        B+=L.expand().coeff(t,6)*v*integral(p*z**m*v)/integral(z**m*v*v)
    return [Poly(z**m*t**(6-m)*B,t), Poly(z**m*t**(8-m)*B,t)]

def scaled_moments(N):
    d=1-y
    b=1+y
    f=4*y
    # t^(2r) integrated against (1+rho t^2)^{-1}, times rho^r*d^(2r)*(1+y).
    v=[d*(b*sum((-y)**i*QQ(1,2*i+1) for i in range(N))+
            (-y)**N*(1+y*q)*QQ(1,2*N+1))]
    for i in range(1,11):
        v.append((b*f**(i-1)*QQ(1,2*i-1)-v[-1])*d**2)
    V=[p*f**(10-i)*b for i,p in enumerate(v)]
    W=[(f**10*d**2+(1-2*i)*V[i])*QQ(1,2) for i in range(11)]
    return V,W

def maps(N):
    V,W=scaled_moments(N)
    def transform(m,p):
        a,b=rows(m,p)
        result=[]
        for r,M in [(a,V),(b,W)]:
            assert all(i%2==0 and i<=20 for (i,),c in r.terms())
            result.append(sum(QQ.convert(c)*M[i//2] for (i,),c in r.terms()))
        return result
    return transform

def det(a,b):return a[0]*b[1]-b[0]*a[1]
def tests(N):
    f=maps(N)
    z=1-t*t
    a,b,c,d=[f(2,z**k*t**r) for k in [2,4] for r in [0,2]]
    u,v,w=[f(0,z**4*t**r) for r in [0,2,4]]
    A,B,C=det(a,c),det(a,d)+det(b,c),det(b,d)
    U,V,W=det(v,w),det(w,u),det(u,v)
    return [4*A*C-B*B, W*(U+V+W), V*V-4*U*W]

def signs(P,a,b):
    n=P.degree(y);m=P.degree(q)
    U=[(a[0]+b[0]*y)**i*(a[1]+b[1]*y)**(n-i) for i in range(n+1)]
    V=[q**i*(1+q)**(m-i) for i in range(m+1)]
    G=sum(sum(c*V[j] for (i,j),c in P.items() if i==h)*r for h,r in enumerate(U))
    assert all(c>0 for c in G.values())
    assert G.get((0,0),0)>0 if a[0]!=-1 else len(G)>0
    assert G.get((n,0),0)>0 if b[0]!=b[1] else len(G)>0
    return len(G)

def run(N):
    tests1=tests(N)
    for i,P in enumerate(tests1):
        n=min(h for (h,j),c in P.items())
        assert n==40
        P=P.exquo(y**n)
        print('test',i,'degrees',P.degree(y),P.degree(q))
        for a,b in ([((-1,1),(0,1)),((0,1),(4,7))] if i<2 else [((4,7),(1,1))]):
            print(a,b,'positive coefficients',signs(P,a,b))
    print("All signs passed.")

if __name__=="__main__":
    run(12)
