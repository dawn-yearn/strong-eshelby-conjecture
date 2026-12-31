"""Exact coefficient matching for three coupled potential identities.

Run from the workspace root in pinn_torch. All equalities are polynomial
or rational after clearing the listed positive denominators. There is no
discretization of domains or numerical inference in this script.
"""
import hashlib
from pathlib import Path
import sys
import sympy as sy

print("python", sys.version.split()[0], "sympy", sy.__version__)
print("script-sha256", hashlib.sha256(Path(__file__).read_bytes()).hexdigest())


def exact(expr):
    num = sy.fraction(sy.cancel(sy.together(expr)))[0]
    assert sy.expand(num) == 0, sy.factor(num)


def match(expr, variables, unknowns):
    pol = sy.Poly(sy.together(expr).as_numer_denom()[0], *variables)
    sol = sy.solve(pol.coeffs(), unknowns, dict=True)
    assert len(sol) == 1 and set(sol[0]) == set(unknowns), sol
    sol = {k: sy.factor(v) for k, v in sol[0].items()}
    exact(expr.subs(sol))
    return sol


# In the normalized frame M=1. The column equation for tau>0 gives
# the three Gram entries of t-S in terms of h2, E and the bulk norm U.
t, tau, h2, E, U = sy.symbols("t tau h2 E U")
N = 1 - tau
lhh, lhf, lff = t*h2 - (N + 2*t*E + t*t*U), N+t*E, tau
a, b, d = sy.symbols("a b d")
want = tau*t*h2 - N - 2*t*E
# Seek an exact replacement of the indefinite linear pairing.
ansatz = a*(lhh - 2*b*lhf + b*b*lff) + d*t*t*U
coef = match(ansatz - want, [h2, E, U], [a, b, d])
print("bulk column (tau>0)", coef)
for key, value in ((a, tau), (b, N/tau), (d, tau)):
    exact(coef[key] - value)

# The same bulk column, now in the original energy normalization.
# Histories of f do not enter. Constants must stay in C for this test.
c, nd, pd, kd, a0, a1 = sy.symbols("c n d k a0 a1")
schur = nd*(a0 + a1*c)**2 - 2*kd*(a0 + a1*c) + pd
physical = nd*(1 - 2*c)**2 - 2*kd*(1 - 2*c) + pd
print("physical coefficient", match(schur-physical, [nd, kd, c], [a0, a1]))
exact(nd*physical - ((nd*(1 - 2*c)-kd)**2 + nd*pd - kd**2))

# In the eigenframe, impose cancellation for every s>0, eigenvalue j
# and test derivative df. Beta is free because (Je).f vanishes at both ends.
j, s, ei, df, Q, rr, beta = sy.symbols("j s e_i df Q rr beta")
v = ei/(j+s)
G = (j+s)*df + v*Q
z = (a0 + a1*j)*v
g0, g1, g2 = sy.symbols("g0 g1 g2")
g = (g0 + g1*j + g2*j*j)*v*v
T = rr + 2*v*G
D = rr - 2*z*G + z*z*Q
coef = match(T-D+g*Q-2*beta*ei*j*df, [ei, j, s, df, Q],
             [a0, a1, g0, g1, g2])
print("all-time diagonal cancellation", coef)
exact(z.subs(coef) - (beta*j-1)*v)
exact(g.subs(coef) - (1 - 4*beta*j + beta**2*j*j)*v*v)
l = G + 2*v*Q
aa = (1 + beta*j)*v
# Nested square with a current-level test, before minimizing in r.
exact(rr + 4*v*G + 4*v*v*Q - 2*aa*l + aa*aa*Q - D.subs(coef))

# The uniform endpoint, parametrized by the ratio K of the two moments.
K = sy.Symbol("K")
theta = (K-1)/(K+1)
lam = (K+1)**2/(4*K)
exact((theta**2 - sy.Rational(3,4))*4*(K+1)**2 - (K*K - 14*K + 1))
exact((lam-4)*4*K - (K*K - 14*K + 1))
roots = sy.solve(K*K - 14*K + 1, K)
print("uniform inertia roots", roots)
exact(roots[-1] - (7 + 4*sy.sqrt(3)))

# A symbolic check that allowing arbitrary constant additions along e
# cannot fix the large-Lambda plateau. The terminal term is -2 alpha p Q0,
# hence alpha <=0 in the monotone minimum argument.
alpha, bb, La = sy.symbols("alpha b Lambda")
poly = (1-alpha)**2 - (4-2*alpha)*bb + La*bb**2
exact(La*poly - ((La*bb-(2-alpha))**2 + La*(1-alpha)**2 - (2-alpha)**2))
exact((La*(1-alpha)**2 - (2-alpha)**2).subs(La,4) - alpha*(3*alpha-4))
print("endpoint obstruction", sy.factor(sy.discriminant(poly, bb)))

# Spherical cap remainder. R is squared projection, U squared width.
R, W = sy.symbols("R W", positive=True)
cap = (R-W)*W**(-sy.Rational(3,2))
exact(-10*sy.diff(cap, W)-5*(3*R-W)*W**(-sy.Rational(5,2)))
print("outward clock active derivative checked")

# Recover the clock-shifted multiplier kernel in the general frame.
p, h, B, Bp, Z, A0, A1, A2 = sy.symbols("p h b bprime zeta A0 A1 A2")
v2 = p**2 + h
a2 = (1+B)**2*v2 + 2*(1+B)*(Z-Bp)*p + (Z-Bp)**2
H = 6*B*v2 - 6*Bp*p + 4*Z*p
candidate = A0*(Bp*p-B*v2) + A1*(1-B)**2*h + A2*(Z-Bp-(1-B)*p)**2
sq = match(a2-H-candidate, [p, h, B, Bp, Z], [A0, A1, A2])
print("moving multiplier derivative and two remainders", sq)
assert sq == {A0: 2, A1: 1, A2: 1}
exact((a2-H).subs({B:-beta*s, Bp:-beta}) -
      (v2-4*beta*(p-s*v2)+beta**2*(1-2*s*p+s*s*v2)
       +Z**2-2*Z*(p-beta*(1-s*p))))
x, u = sy.symbols("x u")
sec = (x+u*beta**2)/(1+4*beta*u+beta**2*u**2)
exact(sec - x/(1+u*x) -
      u*(x*x-4*beta*x+beta**2)/((1+u*x)*(1+4*beta*u+beta**2*u**2)))
witness = sy.Rational(127**4,16*131*129**2)
assert witness > 4
print("obstruction L=128, s=1, lower bound", witness)
print("PASS")
