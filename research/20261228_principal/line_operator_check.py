"""Exact checks on the spherical line-operator identities.

Use the variables (s,u,y) after rotating a line to direction (a,0,t).
All test gradients are axisymmetric. The affine solenoidal check is
independent of the gradient checks. Normalize by physical volume.
"""
from functools import lru_cache
import sympy as sm

if not __debug__:
    raise RuntimeError("enable checks")
s, u, y, a, t, c, b, h, r2, z = sm.symbols("s u y a t c b h r2 z")
x, Z = a*s+t*u, t*s-a*u
rad = s*s+u*u+y*y
R2 = 1-u*u-y*y
df = sm.factorial2


@lru_cache(None)
def moment(i, j, k, ball):
    if i % 2 or j % 2 or k % 2:
        return sm.S.Zero
    l = i+j+k
    m = df(i-1)*df(j-1)*df(k-1)/df(l+1)
    return 3*m/(l+3) if ball else m


def average(expr, var=(s, u, y), ball=True):
    return sm.expand(sum(q*moment(*index, ball)
                         for index, q in sm.Poly(expr, *var).terms()))


def av(expr):
    # azimuth already absent, a = sqrt(1-t^2)
    out = 0
    for (i,j), q in sm.Poly(expr, a, t).terms():
        if j%2:
            continue
        assert i%2 == 0
        out += q*sum((-1)**k*sm.binomial(i//2,k)/(j+2*k+1)
                     for k in range(i//2+1))
    return sm.factor(out)


def line(f):
    out = 0
    for (j,), q in sm.Poly(f, s).terms():
        for k in range(1,j+1):
            out += q*s**(j-k)*(s**k-(R2**(k//2) if k%2 == 0 else 0))/k
    return average(f*out)


def check(label, F, wnorm=0, wez=0, t_minus_axial=0):
    fx, fy, fz = [sm.expand(q) for q in F]
    ff = a*fx+t*fz
    E = line(ff)-average(ff**2)
    f2 = av(average(fx**2+fy**2+fz**2))
    fe2 = av(average(fz**2))
    L = av(line(fx)+line(fy)+line(fz))
    Le = av(line(fz))
    # On the unit ball a_field=1/3, C = (I+2ee)/15 - cI/3
    lhs0 = 3*av(E)
    rhs0 = L-f2/3-wnorm
    lhs1 = 3*av((5*t*t-1+2*c)*E)
    rhs1 = (2*Le+2*c*L+(-sm.Rational(1,5)-2*c/3)*f2
            +(-sm.Rational(1,15))*fe2-2*wez-2*c*wnorm+t_minus_axial)
    print(label, sm.factor(lhs0), sm.factor(lhs1))
    assert sm.expand(lhs0-rhs0) == 0
    assert sm.expand(lhs1-rhs1) == 0
    return sm.factor(lhs0)


def grad(q):
    B = (1-r2)*q
    def sub(expr):
        return expr.subs({z: Z, r2: rad})
    U = 2*sub(sm.diff(B,r2))
    return [U*x, U*y, U*Z+sub(sm.diff(B,z))]


def affine():
    # f=P X with P=diag(-1,-1,2). The whole-space gradient
    # projection is grad(X.PX/5) inside, grad(X.PX/(5|X|^5)) outside.
    num = -s*s-u*u+2*y*y
    ez_in = average((6*y/5)**2)
    ez_out = sm.Rational(3,5)*average((4*y/5-y*num)**2, ball=False)
    w2 = sm.Rational(3,5)*average(s*s+u*u+4*y*y)
    return [-x, -y, 2*Z], w2, ez_in+ez_out


if __name__ == "__main__":
    assert check("roof", grad(sm.Integer(1))) == 0
    for q in [z, r2, z**2, z**2-r2/3]:
        assert check(str(q), grad(q)) > 0
    P, w2, ez2 = affine()
    # T X=(I+2ee)X/5 at c=0 on B_1. The correction is <f,Tf>-||f_z||^2.
    diff = average((s*s+u*u+12*y*y)/5-4*y*y)
    assert check("affine", P, w2, ez2, diff) < 0
    check("mixed", [B+b*p for B,p in zip(grad(z*z), P)], b*b*w2, b*b*ez2,
          b*b*diff+2*b*average((2*sm.Rational(2,5)*y-2*y)*sm.diff((1-rad)*y*y, y)))
    print("all exact tests passed")
