"""Exact tangent checks on both complex rays. All contractions bilinear."""
import sympy as s
e=s.Matrix([0,0,1])
p=s.Matrix([1,s.I,0]); h=p.conjugate()
u=s.Symbol('u')
I=s.eye(3)
def d(a,b):return (a.T*b)[0].expand()
def sym(a,b):return a*b.T+b*a.T
def val(r,n,S,w,D):
    f=[h]*r+[e]*(3-r)
    l=[d(t,n) for t in f];k=[d(t,w) for t in f]
    a=S.trace()*s.prod(l); b=D.trace()*s.prod(l)
    for i in range(3):
        j=(i+1)%3;t=(i+2)%3
        y=d(f[j],S*f[t]);z=d(f[j],D*f[t])
        a-=l[i]*y
        b+=k[i]*(S.trace()*l[j]*l[t]-y)-l[i]*z
    return a.expand(),b.expand()

def tangents(axis):
    n=e+u*axis/2; P=I-n*n.T; t=d(e,n)
    v=e-t*n; S=P
    def pair(x,y,z):
        return x, y-sym(n,S*x), z-y.trace()/2
    f=P*p;g=P*h
    for name,(x,y,z) in zip(('a','r','u','w','b','g'),
            (pair(s.zeros(3,1),P,0),pair(s.zeros(3,1),s.zeros(3),1),
             pair(f/2,s.zeros(3),0),pair(g/2,s.zeros(3),0),
             pair(s.zeros(3,1),f*f.T/4-(d(f,f)/8)*P,0),
             pair(s.zeros(3,1),g*g.T/4-(d(g,g)/8)*P,0))):
        # params: dn, dS, dell. Use a Jacobian-vector product in rational formulas.
        assert d(x,n)==0 and (y*n+x).applyfunc(s.expand).is_zero_matrix
        assert (z+y.trace()/2-int(name=='r')).expand()==0
        dt=d(e,x); dv=-dt*n-t*x
        w=-t*v+2*t*S*v
        dw=-dt*v-t*dv+2*((z*t+dt)*S*v+t*y*v+t*S*dv)
        V=v*v.T; W=sym(dv,v)
        q=d(v,S*v)-t*t*S.trace()
        dq=2*d(dv,S*v)+d(v,y*v)-2*t*dt*S.trace()-t*t*y.trace()
        T=q*S+2*(S*V*S-t*t*S*S)
        dT=dq*S+q*y+2*(y*V*S+S*W*S+S*V*y-2*t*dt*S*S-t*t*(S*y+y*S))
        D=t*t*S-V*S-S*V+T-sym(n,S*w)
        dD=2*t*dt*S+t*t*y-W*S-V*y-y*V-S*W+z*T+dT-sym(x,S*w)-sym(n,y*w+S*dw)
        eps=s.Symbol('eps')
        def j(r):
            a,b=val(r,n+eps*x,S+eps*y,w+eps*dw,D+eps*dD)
            return a.coeff(eps),b.coeff(eps)
        A,B=zip(*(j(r) for r in range(4)))
        yield name,A,B

def check():
    for name,x,y in tangents(p):
        if name in ('g','w'):continue
        print('xi0', name,x,y)
        for r in range(4):
            assert s.expand(y[r]+(3+r)*x[r]+(8,24,42,56)[r]*u**r*int(name=='r'))==0
        assert s.expand(4*x[3]-10*u**3*x[0]+15*u**2*x[1]-12*u*x[2])==0
    for name,x,y in tangents(h):
        print('eta0', name,x,y)
        assert x[3]==y[3]==0
        assert s.expand(y[2]+5*x[2])==0
        assert s.expand(y[1]+4*x[1]-6*u*x[2])==0
    L=s.Symbol('L')
    for m in (0,1):
        j0=[2**r*s.factorial(r)*(-1)**(3-r)*s.rf(L+2*(r-m),3-r)
              *(-1)**(r-m)*s.rf(L,2*(r-m))/(4**(r-m)*s.factorial(r-m)*s.rf(m+1,r-m))
              if r>=m else 0 for r in range(4)]
        r=s.factor((4*j0[3]-10*j0[0]+15*j0[1]-12*j0[2])/j0[m])
        print(m,r)
        assert s.expand(r-((L-1)*(L-2)*(L-3)/12 if m==0 else (L-3)*(L-4)/2))==0
    print("verified")
if __name__=='__main__':check()
