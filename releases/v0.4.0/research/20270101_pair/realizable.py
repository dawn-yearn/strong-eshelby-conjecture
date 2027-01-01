"""Rational interval check of three limiting directions in REALIZABLE.md."""
from fractions import Fraction
import sympy as s
from clock_check import bernstein_polynomial


def positive(label, expr):
    poly = s.Poly(s.expand(expr), eta, domain='QQ')
    coeffs = [Fraction(int(x.p),int(x.q)) for x in poly.all_coeffs()[::-1]]
    count = bernstein_polynomial(coeffs, Fraction(2,3), Fraction(2))
    print(label,"degree",poly.degree(),"positive intervals",count)


def rows(x,z):
    n = s.Matrix([root*x, s.sqrt(1-6*x*x-z*z), z])
    assert n[1] > 0 and n.dot(n) == 1
    f = 1-3*z*z
    u = H*n
    trace = f*n.dot(u)
    skew = (f*(z*u[0]-n[0]*u[2])+2*z*u[0])/root
    G = -f*n-2*z*e
    D = (3*(1-5*z*z)*n*n.T-f*s.eye(3)-2*e*e.T
         +6*z*(e*n.T+n*e.T))
    def value(r):
        a = r.cross(u)
        return (a.dot(D*a)+G.dot(r.cross(H*a)))/2
    rx,ry,rz = [s.eye(3)[:,i] for i in range(3)]
    # Reflection in y deletes the xy and yz terms.
    cross = (value(rx+rz)-value(rx-rz))/(4*root)
    diag = [value(r) for r in [rx,ry,rz]]
    return s.Matrix([1,trace,skew,z*u[2],1-z*z,m-p+z*u[2]-m*z*z,
                     *diag,cross]).applyfunc(s.expand)


if __name__ == '__main__':
    assert __debug__
    root = s.sqrt(6)
    e = s.Matrix([0,0,1])
    eta = s.Symbol('eta')
    H = s.Matrix([[199,0,32*root],[0,231*eta,0],[32*root,0,39]])/231
    p = e.dot(H*e)
    m = e.dot(H*H*e)/p
    pairs = [(-40,17),(15,67),(15,92)]
    B = s.Matrix.hstack(*[rows(s.Rational(x,100),s.Rational(z,100)) for x,z in pairs])
    A = B[:3,:]
    sign = s.sign(A.det().subs(eta,1))
    total = sign*A.det()
    positive("absolute determinant",total)
    u = sign*A.adjugate()[:,0]
    for j,w in enumerate(u):
        positive("weight "+str(j+1),w-total/5)
    result = (B*u).applyfunc(s.expand)
    assert result[0] == s.expand(total) and result[1] == result[2] == 0
    h0, duration, cap, X,Y,Z,L = result[3:]
    positive("h(0)",h0-total/15)
    positive("integral h",duration-total/3)
    positive("p Q0 cap",cap-2*total/5)
    edge = total/200
    positive("Z11",X-edge)
    positive("Z22",Y-edge)
    positive("Z13 block",(X-edge)*(Z-edge)-6*L*L)
    print("gamma=1 weights",[(w/total).subs(eta,1) for w in u])
