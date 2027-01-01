"""Monopole derivative of the cubic Jacobian, at every positive azimuthal weight."""
from mixed import mixed
import sympy as S
l,m,c,q,j,k=S.symbols('l m c q j k')
L=l+1+k
W=2*c*(q+1)-q+4
A1=2*W**2;A2=4*c**2*(q+1)**2 +c*(-6*q**2+8*q+14)+2*q**2-q+22
B1=4*c*(q+1)**2-2*q**2 -19*q+8
B2=2*c*(q+1)**2-q**2-7*q+14
K1=L*(L+1);K2=-2*(k-1)*L;K3=(3*k**2+m**2)-12*k+8
D=S.expand(B1*K1+B2*K2+5*K3)
A=S.expand((A1-2*B1)*K1+(A2-B2)*K2-(k-m+2*c)*D)

r1=-(k**2-m**2)/((k+l-1)*(k+l))
r2=r1*r1.subs(k,k-2)
def poly(f):
 return S.cancel((f.coeff(q,0)+r1*f.coeff(q,1).subs(k,k-2)+r2*f.coeff(q,2).subs(k,k-4))*(l+k)*(l+k-1)*(l+k-2)).expand()
F=poly(D);G=poly(A)

def check():
    s=S.Symbol('s')
    v=[2-3*s*s,s*(4-s*s),5*s*s,5*s**3]
    w=[(7*s*s/(1+s*s)-3-2*c)*a-s*a.diff(s) for a in v]
    X=S.symbols('x:5');Y=S.symbols('y:7')
    R=mixed(X,Y)
    u=dict(zip(X+Y,[v[abs(i)] for i in range(-2,3)]+[w[abs(i)] for i in range(-3,4)]))
    for r,(x,y) in enumerate(zip([A1,A2,0],[B1,B2,S.Integer(5)]),1):
        for i,Z,P in ((2,X,x),(3,Y,y)):
            if i<r:continue
            assert S.cancel(R.diff(Z[i-r]).subs(u)+8*s**r*S.sympify(P).subs(q,s*s))==0
            assert S.cancel(R.diff(Z[i+r]).subs(u)-8*s**r*S.sympify(P).subs(q,s*s))==0
    assert S.cancel(R.diff(X[2]).subs(u))==S.cancel(R.diff(Y[3]).subs(u))==0
    assert S.degree(F,k)==S.degree(G,k)==3
    for e in [1,2]:
        a=1 if e==1 else 0
        b=2-a
        expected=2*(2*c-1)*(l+3)*((l-e)**2-m**2)*((l+2-e)**2-m**2)
        assert (F.subs(k,e-l)-expected).expand()==0
        assert (G.subs(k,e-l)-(l+m+1-e)*expected).expand()==0
    for i in (0,1,2):
        p=S.factor((G-(2*l-(0 if i==0 else 2))*F).subs(m,l-i))
        print("m=l-%d:"%i,p)
        if i==1:assert S.factor(p.subs(k,-l))!=0
    print("OK")
if __name__=='__main__':check()
