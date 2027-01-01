"""Certificate for the cubic term in SEXTIC_CUBIC.md.

The angular identities are checked by direct power sums in
sextic_cubic_rows.py. This script checks the ten sign assertions.
"""
from sextic_sign import t,y,q,R,QQ,legendre,diff,Poly,integral,scaled_moments,det
from math import comb,lcm
from functools import lru_cache

def matrices(n):
    values=scaled_moments(n)
    u=1-t*t
    @lru_cache(None)
    def T(j,m,p):
        B=0
        for k in range(j,13,2):
            P=legendre(k,t)
            v=diff(P,t,m)
            B+=P.expand().coeff(t,j)*v*integral(p*t**((j-m)%2)*u**m*v)/integral(u**m*v*v)
        out=[]
        for i,W in enumerate(values):
            H=Poly(u**m*t**(j-m+2*i)*B,t)
            assert all(k%2==0 and k<=20 for (k,),c in H.terms())
            v=sum(QQ.convert(c)*W[k//2] for (k,),c in H.terms())
            out.append(v.exquo(y**10))
        return out
    return T

def tests(n):
    T=matrices(n)
    u=1-t*t
    K=lambda j,p:det(T(3,3,1),T(j,j,p))
    k4,h4=K(4,1),K(4,t*t)
    k5,h5=K(5,1),K(5,t*t)
    M1=[T(5,1,p) for p in (u**2,u**3,u**3*t*t)]
    M2=[T(5,2,p) for p in (u,u**3)]
    M3=[T(5,3,p) for p in (t*t,u*t*t,u**3)]
    T0,X0,Y0=(det(M1[i],M1[(i+1)%3]) for i in [1,2,0])
    d=k4*X0+h4*Y0
    t0,x0,y0=(-k4*v for v in (T0,X0,Y0))
    d3=det(M3[0],M3[2])
    z0=-y0*det(M3[0],M3[1])
    b0=x0*d3-y0*det(M3[1],M3[2])
    v=t0*k5
    l=(x0+d)*k5+y0*h5
    m=z0*(k5-h5)
    F=[T(6,4,u**r) for r in range(1,5)]
    g,h,j=[det(F[0],f) for f in F[1:]]
    alpha=g*t0+h*(x0+y0)-j*y0
    beta=(b0-d*d3)*y0*g+t0*z0*g+d*h*z0
    return [det(*M2),d,d3,v,l,m,z0,g,alpha,beta]

def coefficients(P):
    M=P.degree(q)
    N=P.degree(y)
    D=lcm(*(int(c.denominator) for c in P.values()))
    G=[[0]*(M+1) for i in range(N+1)]
    for (i,j),c in P.items():
        z=int(c*D)
        for k in range(j,M+1):
            G[i][k]+=comb(M-j,k-j)*z
    return G

def signs(P,sign=1):
    G=coefficients(P)
    N=len(G)-1
    count=[]
    for direction in [-1,1]:
        bad=[]
        good=0
        for k,c in enumerate(zip(*G)):
            for r in range(N+1):
                a=sum(comb(N-i,r-i)*c[i]*direction**i for i in range(r+1))*sign
                if a<0:bad.append((r,k))
                if a>0:good+=1
        assert not bad and good>0 and G[0][0]*sign>0
        count.append(good)
    return count

def run(N=12):
    names=['D2','D1','D3','v','l','m','Z','g','alpha0','beta0']
    expected=[1,-1,-1,1,1,-1,-1,1,-1,-1]
    polys=tests(N)
    assert len(names)==len(expected)==len(polys)
    print('expression, y degree, q degree, sign, positive coefficient counts on (-1,0] and [0,1)')
    for name,P,sign in zip(names,polys,expected):
        print(name,P.degree(y),P.degree(q),sign,signs(P,sign),flush=True)
    print("All signs passed.")
if __name__=='__main__':run()
