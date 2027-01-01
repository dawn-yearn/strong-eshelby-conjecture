"""Coefficient checks for Z_QUARTIC_TILT, using holomorphic jets."""

import sympy as sp


a, b, k, l, m, dx, dz, j = sp.symbols("a b k l m dx dz j", real=True)
x, y, z = X = sp.symbols("x y z", real=True)
w = x+sp.I*y
wbar = x-sp.I*y
D = a+sp.I*b
B = k+l+sp.I*m
J = sp.Matrix([[a, b, k], [0, 0, 0], [l, m, -a]])
Xv = sp.Matrix(X)
d = sp.Matrix([dx, 0, dz])
r2 = Xv.dot(Xv)


def grad(p):
    return sp.Matrix([sp.diff(p, t) for t in X])


def R(p):
    return z*sp.diff(p, x)-x*sp.diff(p, z)


def arc(p):
    return 2*R(2*Xv.dot(grad(p))-p)


def affine(p):
    return 2*sum(q*t for q, t in zip(J, sp.hessian(p, X)))


F = sp.Function("F")
G = sp.Function("G")
U = sp.Function("U")
V = sp.Function("V")
f, g, u, v = F(w), G(w), U(w), V(w)
h = r2*g/2
phi = u+z*v
assert sp.expand(arc(h)-r2*R(3*g+2*w*sp.diff(g, x))) == 0
lhs = sp.expand((J*Xv+d).dot(grad(f))-affine(h)-arc(phi)-affine(phi))
UU = 4*w*sp.diff(u, x)-2*u
VV = 4*w*sp.diff(v, x)+2*v


def dp(f, n=1):
    return sp.diff(f, x, n)


# This comparison uses holomorphic representatives before taking real parts.
z2 = -D*dp(g, 2)-dp(VV)
z1 = k*dp(f)-2*B*dp(g)-dp(UU)-2*D*dp(v, 2)
z0 = ((sp.conjugate(D)*w+D*wbar)/2+dx)*dp(f)
z0 -= 2*(a*w+D*wbar)*dp(g)+D*w*wbar*dp(g, 2)
z0 += x*VV-2*D*dp(u, 2)-2*B*dp(v)
assert sp.expand(lhs-z2*z**2-z1*z-z0) == 0
new0 = w*(sp.conjugate(D)*dp(f)-(5*a+sp.I*b)*dp(g))/2
new0 += dx*dp(f)-2*D*dp(u, 2)-2*B*dp(v)
residual = x*(VV+D*dp(g))+D*wbar*(dp(f)-5*dp(g)-2*w*dp(g, 2))/2
assert sp.expand(z0-new0-residual) == 0
print("z^2, z, constant and mixed conjugate terms verified")


def operator(p, shift):
    return 4*w*dp(p)+shift*p


# Elimination of u, v from the three equations, allowing polynomial remainders.
source = new0+2*D*dp(u, 2)+2*B*dp(v)
expected = 4*D**3*dp(g, 4)+operator(2*D*k*dp(f, 2)-6*D*B*dp(g, 2), 14)
expected -= operator(operator(source, 6), 14)
combo = -operator(operator(new0, 6), 14)
combo += operator(2*D*dp(z1)+2*B*z2, 14)-4*D**2*dp(z2, 2)
assert sp.expand(combo-expected) == 0
print("Euler elimination identity verified")
