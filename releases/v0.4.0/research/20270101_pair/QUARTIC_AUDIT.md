# Quartic shell conversion and a shorter rank reduction

1 January 2027. Checked [quartic.md](../20270101_principal/song/quartic.md).
I found no error in its bridge from the two affine fields
to the one-degree angular exclusions. The proof uses exact
rank information from earlier papers in this project. I did
not replay the large determinant enumerations. The four
upstream source hashes agree with the
principal audit (working reference not included: research/20261228_principal/oblique_review.md).

## Conversion and aligned case

The Jacobian of the volume substitution is absorbed in
the chart multipliers by Fourier substitution. With the
forward exponential \(e^{-ix\cdot\xi}\), inversion of an
even degree \(-2\) multiplier uses the pair of radial half-lines
and gives \(1/(8\pi^2)\) times the plane delta integral.
Integrating a unit spherical harmonic over this delta gives
the factor \(2\pi L_k\), with no remaining circle-length
factor. The two positive radii are bounded above and below
by compactness and \(Q>0\). Thus subtraction of the unit
ball really does give an analytic difference at the origin.
The radial weight and parity then give
\(-1/(8\pi(j-2))\) as stated. Centering the chart at a
centroid is unnecessary. Affine data near the origin suffice.

Under \(u=C\omega/|C\omega|\), the net exponent of
\(|C\omega|\) in either test is
\(-j-(j-1)+1-3=-2j-1\). The two projective formulations
therefore agree. The powers in the paired-root recurrence
are \(j-2\), including the sign of the odd term. At
\(j=3,4\) each arriving highest grade is pure once the
preceding one was removed. In the aligned proof with two
grades, the case \(L=0,\epsilon=1\) indeed gets D and s
after clearing denominators. These span the two required
classes. At \(j=4\) the mixed linear and cubic term has
degree at most four, and at \(j=6\) the mixed \(P^2Q\)
has degree at most six after the cubic step. The indicated
zonal terms are therefore the unique surviving contributions
to the top projections. The two-law conclusion holds for all
real c. It does not require a one-law extension.

## Boundary faces of the existing determinant

The needed input can be shortened. Use the notation of
HIGHER_OBLIQUE (working reference not included: research/20261228_independent/HIGHER_OBLIQUE.md)
for \(j=3,4\), with semiaxes
\(u=(1+x+y,1+y,1)\), masses \(m=(m_0,m_1,m_2)\)
and \(v_i=\ell_i^2\). Its polynomial
\(R=(-1)^{j-1}\mathcal D/(\ell_2\mathcal U)\) has two
properties stronger than interior positivity.

* Every coefficient of a monomial involving a positive
  power of \(v_2\) is nonnegative.
* The entire remaining polynomial is nonnegative on the
  closed nonnegative orthant by the same arithmetic-geometric
  mean debits, or by continuity from the positive orthant.

These are properties of the coefficient lower bounds in
§7 there, hence also of the exact coefficients or polynomial,
respectively. The following very small additional computation
forces strict positivity on the needed faces.
At \(m=(1,1,1)\) put
\[
 \Delta_i(x,y)=R(u,m,v(2))-R(u,m,v(1)),
 \quad \ell(t)=(1-i,i,t),\quad v_k(t)=\ell_k(t)^2 .
\]
For both j the [rational check](quartic_faces.py) gives
strictly positive values for
\[
 \Delta_0(1,1),\quad \Delta_1(1,1),\quad
 \Delta_0(0,1),\quad \Delta_0(1,0).
\]
See its [log](quartic_faces.log). The computation uses
the direct harmonic matrix in
high_exact.py (working reference not included: research/20261228_independent/high_exact.py).
Its moments are multiplied by its returned common denominator,
which is removed to power \(2j+1\). It omits the common
positive factor L of §4 in HIGHER_OBLIQUE, independent of
all variables. To evaluate a repeated-axis face, extrapolate
the polynomial from the first \(N+1\) positive integers in
the vanishing variable with \(N=59,95\). The formula
\[
 F(0)=\sum_{r=1}^{N+1}(-1)^{r-1}\binom{N+1}{r} F(r)
\]
is exact by the degree bound. This avoids any evaluation of
moment recurrences with repeated-axis division.

In each difference the entire part with zero \(v_2\)
exponent cancels. Strict positivity at the displayed point
guarantees at least one positive monomial surviving on that
face, and hence strict positivity of R for **every** positive
choice of its free variables. For repeated axes the moment
identity extends by continuity in the physical axes. The
physical masses remain strictly positive. Indeed the sign in
the density ratio proof of (6) in HIGHER_OBLIQUE remains
strict even with coincident axes, since
\[
 \frac1{z+t_1}-\frac1{z+t_2}-\frac1{z+t_0}<0
 \qquad(t_0\ge t_1\ge t_2>0).
\]
With repeated axes one may rotate inside the repeated plane
to put an oblique direction in the \(0,2\) plane.

This proves the needed rank for both triaxial principal planes
containing the shortest axis off their coordinate axes and
for oblique spheroids. It dispenses with the separate
short-plane, intermediate-plane, odd cubic, and oblique
spheroid arguments for this application. The still-needed
cases are aligned loadings with unequal transverse axes
by aligned_lame (working reference not included: research/20261226_bifurcation/aligned_lame.md),
and the remaining triaxial plane by
LONG_PLANE (working reference not included: research/20261226_resonance/LONG_PLANE.md)
and extra_moments (working reference not included: research/20261226_principal/extra_moments.md).
The aligned spheroid exception is handled by the quartic
argument itself. No conclusion at \(\ell_2=0\) can be drawn
merely by dividing out the factor \(\ell_2\) in \(\mathcal D\).

## Shorter shifted real-arc calculation in the remaining plane

No complex continuation of the arcs is needed here. In the
notation of extra_moments use \(m=j+2\), U the local ambient
extension of the real-arc propagator of degree m, P its
homogeneous harmonic representative on the null cone,
\(V=V_D\) at \(t=0\), and \(r^2\) the complex bilinear square.
The simple endpoints allow a local analytic homogeneous
extension about each actual observation. Write
\(U-P=r^2 Z\) with Z homogeneous of degree j. By the real
arc separation, \(2\partial_tP=\Lambda^e_m P\), and the
ambient identities are \((2\partial_t-V)U=\Delta_D U=0\).
The Green identity (3) of extra_moments therefore gives
\[
 \begin{aligned}
 0&=J[(2\partial_t-V)P]+\tfrac12 M[\Delta_D P]\\
  &=2J[DZ]-M[(2\partial_t+V+\operatorname{tr}\mathsf D) Z].
 \end{aligned}
\]
These are local jets at the two observation points as in
that note. The last expression depends only on Z modulo
\(r^2\). Indeed changing Z by \(r^2 Z_1\) adds
\(2J[Dr^2 Z_1]-2M[D Z_1]=0\).
Thus replace Z by \(\Delta U/(4m-2)\) using \(\Delta P=0\).
On \(\Delta U\) the ambient identity
\(2\partial_t\Delta U=V\Delta U\) holds by direct
differentiation of the integral at the moving endpoints,
since \(q^\top(A+tI)q=q^\top A q\) for the input null vector q.
This gives (4) there and hence the two extra degrees needed
for the sign-change argument on the short positive arc.
There is no need to compute the fourth-order correction to
the ambient harmonic representative.
