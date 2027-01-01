"""Polynomial chart of degree at most seven in the slope after cancellation."""
def polynomial(r,b,h,s,c):
    # n=(z,0,t), t=r*z, z^2=1/(1+r^2), a=1, f=h/z.
    d=1+r*r
    q=1-r*r*(1+b)
    dn=r*(1-2*s)
    dj=-2*r*s*h
    da=r*r-2+s*(q+2-2*r*r*(1-h*h*d))
    db=r*r*b+s*(q*b-2*h*h*d-2*r*r*(b*b-h*h*d))
    df=(r*r-1)*h+s*(q*h+2*h-2*r*r*(1+b)*h)
    def slot(j):
        n,x,y=(r,-1,0) if not j else (1,r,j)
        m=dn*x-d*dj*y
        w=(dn-d*h*dj)*x-d*(h*dn+b*dj)*y
        return n,x,y,m,w
    slots={j:slot(j) for j in (0,1,-1)}
    def pair(i,j):
        n,x,y,_,w=slots[i]
        u,v,k,_,o=slots[j]
        S=x*v-d*h*(x*k+y*v)-d*b*y*k
        T=da*x*v-d*df*(x*k+y*v)-d*db*y*k-n*o-u*w
        return S,T
    def project(j):
        ii=[1 if j>0 else -1]*abs(j)+[0]*(3-abs(j))
        a,b1,c1=[slots[i][0] for i in ii]
        X=(1+b)*a*b1*c1
        B=(da+db)*a*b1*c1
        for _ in range(3):
            u,v,w=ii
            n,_,_,m,_=slots[u]
            J,T=pair(v,w)
            X=X-n*J
            B=B+(1+b)*m*slots[v][0]*slots[w][0]-m*J-n*T
            ii=ii[1:]+ii[:1]
        return d*X,B-2*c*d*X
    A,B=zip(*(project(j) for j in range(-3,4)))
    return (*A[1:6],*B)

from sympy.polys.rings import ring
from sympy.polys.domains import ZZ

def slots(mode):
    S,r,b,h,s,c=ring('r,b,h,s,c',ZZ)
    U=polynomial(r,b,h,s,c if mode=='free' else S.zero)
    return U

def test():
    from pathlib import Path
    import sys
    sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
    import kernel as K
    H,t,z,b,f,s,c=ring('t,z,b,f,s,c',ZZ)
    p=t*t+z*z-1
    X,Y=K.chart(t,z,H.one,b,f,s,c,p,False)
    U=slots('free')
    for i,(A,P) in enumerate(zip((*X[1:6],*Y),U)):
        assert max(j[0] for j in P)<=7
        Q=sum(k*t**r*z**(7-r+h)*b**y*f**h*s**u*c**v for (r,y,h,u,v),k in P.items())
        # U = z^(-5) physical chart, multiply by z^7
        assert (Q-z**2*A)%p==0
        assert all(y+h<=1+u and u+v<=int(i>=5) for r,y,h,u,v in P)
        print(i,len(P),P.degrees(),sum(abs(w) for w in P.values()))
    print('all 12 normalized slots checked over Z')

if __name__=='__main__':test()
