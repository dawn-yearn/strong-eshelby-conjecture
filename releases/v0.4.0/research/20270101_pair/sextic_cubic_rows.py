"""Check the contracted Fourier rows by the original signed-root power sums."""
import sympy as sp
W,t,u,A,R,B,F,L,a,b,C,Cc,d,dc,H,J,E,D=sp.symbols(
    "W t u A R B F L a b C Cc d dc H J E D")
X,Y,T,Z=sp.symbols("X Y T Z")
def root_sum(P,S,j):
    Q=S-P**2/2
    f,g=2,P
    for _ in range(j-3):
        f,g=g,P*g+Q*f
    return sp.expand(g)

def check():
    P=t*L+B*W+F*u/W+A*W**3+R*u**3/W**3
    # Negative orders below minus two cannot reach nonnegative order in P*S.
    S=(a+b*t*t+C*W*t+Cc*u*t/W+d*W**2+dc*u**2/W**2+
       W**4*(H+J*t*t)+W**5*t*E+W**6*D)
    G=root_sum(P,S,5)/3
    assert sp.expand(G.coeff(W,0)+A*R*L*t*u**3-
                     ((B*Cc+C*F-B*L*F)*t*u-L**3*t**3/6+L*a*t+L*b*t**3))==0
    G=G.subs(L,0)
    assert sp.expand(G.coeff(W,1)-(
        A*(dc-F**2/2)*u**2+R*(H-A*B+J*t*t)*u**3+
        B*(a+b*t*t)-B**2*F*u/2+F*d*u))==0
    assert sp.expand(G.coeff(W,2)-t*(A*Cc*u+E*R*u**3+B*C))==0
    assert sp.expand(G.coeff(W,3)-(
        b*A*t**2+F*(H-A*B+J*t*t)*u+R*(D-A**2/2)*u**3+
        A*a-B**3/6+B*d))==0
    assert sp.expand(G.coeff(W,5)-(
        A*(d-B**2/2)+B*(H+J*t*t)+F*(D-A**2/2)*u))==0
    print('j=5 rows 0,1,2,3,5 passed')
    P=W+u/W+A*(W**3+u**3/W**3)
    S=(a+b*(1-u)+(sp.Rational(1,2)+T*A)*(W**2+u**2/W**2)+
       A*(1+X+Y*(1-u))*(W**4+u**4/W**4)+
       (Z+A**2/2)*(W**6+u**6/W**6))
    F6=root_sum(P,S,6)
    tail=(A**3*T+A*b*Y+A*T*Z-A*Y+Z)*u**2+A*(A**2*(X+Y)+Z)*u**3-A**3*Y*u**4
    assert sp.Poly(F6.coeff(W,4)-4*tail,u).degree()<=1
    print('j=6 order 4 modulo affine in u passed')
    P=A*W**3+R*u**3/W**3
    S=a+(A**2*W**6+R**2*u**6/W**6)/2
    assert sp.expand(root_sum(P,S,6).coeff(W,0)-2*a*a-4*a*A*R*u**3)==0
    print('j=6 zonal for B=0 passed')

if __name__=='__main__':check()
