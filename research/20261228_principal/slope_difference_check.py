"""Exact checks of the mixed primitive formula, with the physical volume normalization."""
import sympy as sk
from line_operator_check import s, u, y, t, a, Z, x, rad, R2, av, average, line

if not __debug__:
    raise RuntimeError("run with assertions enabled")


def ball():
    # B=z(1-|X|^2). Compare the LHS using the line operator with a direct
    # integration of the paired primitive polynomials in an ordered triangle.
    fe=1-rad-2*Z**2
    B=Z*(1-rad)
    g=x*x+y*y
    lhs=av((line(fe+g)-line(fe)-line(g))/2-average(fe*g)/3)
    r,R=sk.symbols('r R',real=True)
    def diff(pol):
        der=sk.diff(pol,s)
        return 2*(pol-pol.subs(s,r))-(s-r)*(der+der.subs(s,r))
    prod=sk.factor(diff(B)*diff(sk.integrate(g,s))/(s-r)**3)
    chord=sk.integrate(prod,(r,-R,s),(s,-R,R))/2
    # Integrate transverse offsets over the disk, using R dR for area
    # after integrating the polar angle. Normalize by ball volume.
    assert not chord.has(u,y)
    rhs=3*av(t*sk.integrate(chord*R,(R,0,1))*sk.Rational(3,2))
    print('ball RHS',rhs,'operator',lhs)
    assert lhs == rhs == -sk.Rational(4,175)


def disconnected():
    # F vanishes at all four ends. G does not. Its additive constant may
    # differ across components, as would happen with an arbitrary gap fill.
    r,h,k=sk.symbols('r h k')
    blocks=[(0,1,s*(1-s)*(1+3*s)),(2,4,(s-2)*(4-s)*(s-3))]
    G=s**3/3-s**2+2*s
    def der(poly,z):
        return sk.diff(poly,s).subs(s,z)
    def integ(expr, i, j):
        A,B,_=blocks[i]
        if i==j:
            return sk.integrate(sk.cancel(expr),(r,A,s),(s,A,B))
        # s in [2,4] and r in [0,1]. Split in the line distance h=s-r.
        v=sk.expand(expr.subs(r,s-h))
        return sum(sk.integrate(sk.integrate(v,(s,l,u)),(h,p,q))
                   for p,q,l,u in [(1,2,2,h+1),(2,3,h,h+1),(3,4,h,4)])
    delta=0
    for i,j in [(0,0),(1,1),(1,0)]:
        A,B,F=blocks[i]
        H=blocks[j][2]
        df=der(F,s)-der(H,r)
        dg=der(G,s)-der(G,r)
        P=2*(F-H.subs(s,r))-(s-r)*(der(F,s)+der(H,r))
        U=2*(G-G.subs(s,r)+k*(i-j))-(s-r)*(der(G,s)+der(G,r))
        lhs=integ(df*dg/(s-r),i,j)/2
        if i==j:
            lhs-=sk.integrate(der(F,s)*der(G,s),(s,A,B))
        rhs=integ(P*U/(s-r)**3,i,j)/2
        assert sk.simplify(sk.expand_log(lhs-rhs,force=True))==0
        assert sk.simplify(sk.diff(rhs,k))==0
        if i!=j:
            assert sk.simplify(rhs)!=0
            delta=rhs
        print('pair',i,j,sk.simplify(sk.expand_log(rhs,force=True)))
    print('dropping cross block would change the answer by',delta.evalf(12))


if __name__=='__main__':
    ball()
    disconnected()
    print('all mixed tests passed')
