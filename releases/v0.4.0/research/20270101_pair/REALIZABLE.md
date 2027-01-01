# Smooth bodies that fool finite pair tests with their true angular data

1 January 2027. This strengthens [PAIR §2](PAIR.md) beyond scalar
inertia. It uses the chord integral of an **actual indicator**,
including the full displacement law, and the positive signs on
angular data in rotations (working reference not included: research/20261226_principal/rotations.md)
and MIXED_ROTATIONS (working reference not included: research/20261226_uniaxial/MIXED_ROTATIONS.md).
The conditional distribution of midpoints in the corrected pair
measure is artificial. These examples are not solutions of either
interior law.

## 1. Result with quantifiers

Fix the centered volume inertia and the loading axis
\[
       J=\operatorname{diag}(1,33,\gamma),\quad
       1/2\le\gamma\le3/2,\qquad e=(1,\sqrt6,0)^\top/\sqrt7 .
\]
Choose B containing the closed comparison ellipsoid with inertia
J in its interior and \(T\ge\operatorname{diam}B\). For this
geometry there is a \(c_*>0\) such that, for every \(|c|<c_*\)
and **any fixed finite orders** of the polynomial two-law tests
and factorization equations in the proposal (working reference not included: INDEPENDENT_REVIEW/20270101_neon/PAIR_TESTS.md),
there are feasible points with strictly positive deficit arbitrarily
close to zero. They have the following properties.

* The one-point measure is the true unit-density volume of a
  smooth strictly convex centrally symmetric nonellipsoid with
  exactly J. These bodies approach the comparison ellipsoid.
* The common pair measure is exchange symmetric with the proposed
  **pointwise box reference domination**, and keeps the entire true
  marginal in \((t,n)\), hence the true covariogram. The coefficients
  satisfy the exact trace and symmetry constraints. The usual finite
  positive energy matrices in PAIR §2 persist for their applicable
  load signs.
* At \(c=0\) the four-by-four **angular right-hand side** of the
  mixed rotation identity is positive definite. It passes the
  rotation sign tests. No equality to the actual Fourier Gram of
  this body is asserted. The basic scalar bounds
  \(-c A_\perp<Z_{11}+Z_{22}<(1-c)A_\perp\) in the frame with
  e vertical persist for all sufficiently small \(|c|\).
* The first-law comparison signs \(h(0)>0,\int h>0\) and positivity
  of the upper budget for \(pQ_0\) from CLOCK (2) (working reference not included: research/20270101_pair/CLOCK.md)
  also hold on the true angular input. These are tests on formulas
  from the laws, without requiring the existence of the associated
  stopped fields.

All finite orders here can be arbitrarily large. The bodies and
pair measures may depend on the order, and the argument gives
no uniform positive lower bound on the surviving deficit.
More explicitly, fix the geometry, box and radial bound first.
Then there is a \(0<c_*<1/2\) such that for each load in this
interval about zero, each finite list of the specified tests and
each \(\eta_0>0\), some \((\Omega,\nu)\) passes that list with
\(0<{\cal D}<\eta_0\). The choice of large harmonic degrees and
the disk of amplitudes can precede the list. The small shape
parameter and midpoint transfers can depend on all of it.
The true displacement marginal refers to \(\nu\) with the
weight \(1/(8\pi t)\) as in PAIR. It determines the ordinary
covariogram by undoing that known weight off the diagonal and
using continuity at the origin. It does not fix the endpoint
marginals of \(8\pi t\nu\) as full measures.

## 2. A three-direction limit

Use \(H=J^{-1}\), \(q(n)=n^\top Hn\), \(d=e\cdot n\),
\(p=e^\top H e,\ m=e^\top H^2e/p\). Rotate coordinates as in
ROTATION_CONE §2 (working reference not included: research/20270101_pair/ROTATION_CONE.md), so \(e=e_3\) and
\[
        H=\frac1{231}\begin{pmatrix}199&0&32\sqrt6\\
                     0&231/\gamma&0\\32\sqrt6&0&39\end{pmatrix}.
\]
Enforce reflection in the second coordinate. Define three symmetric
direction measures \(\mu_i\) by equal weights at
\[
       n=(\sqrt6 x,\pm\sqrt{1-6x^2-z^2},z)
       \quad\text{and their antipodes},\qquad
       (100x,100z)=(-40,17),(15,67),(15,92).
\]
At zero load put
\[
 \begin{split}
   f&=1-3d^2,\qquad u=Hn,\\
   T(n)&=f q(n),\qquad
   S(n)=\{f(d u_1-n_1u_3)+2d u_1\}/\sqrt6 .
 \end{split}
\]
These are the trace and sole remaining skew integrands for
\((g-\delta)/q\), by SKEW (1) (working reference not included: research/20270101_pair/SKEW.md). Replacing \(\delta\)
by \(g-\delta\) is legitimate since the constant parts integrate
to zero. The two other skew equations vanish by reflection.

Define a matrix \({\cal Z}(n)\) by
\[
 \begin{split}
  G&=-f n-2d e,\\
  B_2&=3(1-5d^2)nn^\top-fI-2ee^\top+6d(en^\top+ne^\top),\\
  2 r^\top{\cal Z}(n)r
   &=(R Hn)^\top B_2(R Hn)+G^\top(RH)^2 n,\quad R x=r\times x .
 \end{split}
\]
By rotations (2) (working reference not included: research/20261226_principal/rotations.md),
\(\int (g-\delta){\cal Z}/q\) is the angular value for Z.
All integrations with no indicated measure are against probability
sphere area.

There are unique weights \(a_1,a_2,a_3\) such that the measure
\(\mu=\sum a_i\mu_i\) integrates \(1,T,S\) to \(1,0,0\).
On the **entire** inactive interval above these satisfy
\[
 \begin{gathered}
 a_i>1/5,\quad \int{\cal Z}\,d\mu\succ I/200,\\
 \int d u_3\,d\mu>1/15,\qquad \int (1-d^2)d\mu>1/3,\qquad
 \int (m-p+d u_3-m d^2)d\mu>2/5 .                              \tag{1}
 \end{gathered}
\]
The [exact checker](realizable.py) forms the three columns by
direct matrix multiplication. After reflection the off-diagonal
13 entry of \(\cal Z\) divided by \(\sqrt6\) is rational in
\(\eta=1/\gamma\). The determinant of the three-column matrix
for \(1,T,S\) is affine with fixed nonzero sign in \(\eta\).
Multiply all tests by its absolute value, using the adjugate.
Positivity of all Bernstein coefficients on \([2/3,2]\) proves
the assertions, including the shifted 13 block determinant after
clearing the denominator squared. The [log](realizable.log)
records degrees and signs. [Sampled calculations](realizable_probe.py)
motivated the directions and do not certify them.

## 3. Shape variations and their exact second-order limit

Let \(B_1\) be the unit ball, \(j_0=4\pi/15\).
Choose symmetric positive A so \(E=A B_1\) has volume inertia J.
Explicitly set \(A_0=(J/j_0)^{1/2}\) and
\(A=(\det A_0)^{-1/5}A_0\). A preserves the second-coordinate
reflection. Use a real even sum of spherical harmonics
\(F=\sum F_l\) of even degrees \(l\ge4\), invariant under the
same reflection. Form the radial body \(B_\epsilon\) with radius
\(1+\epsilon F\). If its inertia is \(J_\epsilon'\), put
\[
  K_\epsilon=\sqrt{j_0}\,(J_\epsilon')^{-1/2},\qquad
  \Omega_\epsilon=A(\det K_\epsilon)^{-1/5}K_\epsilon B_\epsilon .
\]
The centroid is zero, \(J(\Omega_\epsilon)=J\) exactly, and
\(K_\epsilon=I+O(\epsilon^2)\) by orthogonality. For fixed degrees
and bounded amplitudes the domains are smooth strictly convex for
small \(\epsilon\), uniformly by \(C^2\) convergence.
Writing \(V=|\Omega_\epsilon|,\ V_0=|E|\), direct radial integration
gives
\[
 \frac{V}{V_0}=1-3\epsilon^2\int F^2+O(\epsilon^3),\qquad
 g=1-(V/V_0)^{5/2}=\tfrac{15}2\epsilon^2\int F^2+O(\epsilon^3).
                                                                    \tag{2}
\]
Indeed \(J_\epsilon'/j_0=I+30\epsilon^2\int F^2nn^\top+O(\epsilon^3)\).
The linear correction multiplies the raw volume ratio
\(1+3\epsilon^2\int F^2+O(\epsilon^3)\) by
\((\det K_\epsilon)^{2/5}\). The equal covariance reference has
volume \(V_0(V_0/V)^{3/2}\), which explains the exponent in g.

Use \(W={\cal F}[(g-\delta)/q]\) as in MATRIX_CONE (working reference not included: research/20270101_pair/MATRIX_CONE.md).
Put \(h_n=|A n|,\ n'=A n/h_n\). As measures, for fixed degrees,
\[
       W(n)=\frac{2\pi(\det A)^2\epsilon^2}{h_n}
                     \sum_l\frac{F_l(n')^2}{2l+1}
                      +o(\epsilon^2).                          \tag{3}
\]
This expansion is uniform in a compact family of amplitudes for
integration against fixed continuous tests.

Here are details of the limit. Let \(A_n(s)\) denote the area of
the section \(n\cdot x=s\) and let \(\bar A_n\) be the section
of the equal-covariance reference with its density \(1-g\).
The great-circle identity (working reference not included: research/20261229_mechanics/bounded/CHORD_MATRIX.md),
in the present volume scale, gives
\[
     4\pi W=\int_{\mathbb R}(A_n^2-\bar A_n^2)\,ds .
\]
By equal mass and variance the right side is
\(\int(A_n-\bar A_n)^2\,ds+O(\epsilon^3)\). Indeed use the full
quadratic continuation of the reference section in the cross
term. The discrepancy is supported in \(O(\epsilon)\)-wide
regions near the ends of the reference interval, where the
section and the continuation are both \(O(\epsilon)\). The body
lies between two dilates of E by factors \(1\pm C\epsilon\),
which also gives a uniform \(O(\epsilon)\) bound for the whole
section difference.

For \(|s|<h_n\) the first variation of the section is
\[
   \frac{2\pi\det A}{h_n}\sum_l P_l(s/h_n)F_l(n'),
\]
where \(P_l(1)=1\) are Legendre polynomials. One may cut in
the ball coordinates at height \(s/h_n\). The planar radial
boundary has squared radius \(1-(s/h_n)^2+2\epsilon F+o(\epsilon)\)
at the original circle, by the implicit equation there. The
inertia correction contributes only at second order. The mean
of a spherical harmonic on the circle is \(P_l(s/h_n)F_l(n')\)
by rotational averaging about \(n'\). The exterior variation
vanishes off the closed interval. The reference also has zero
first variation by (2). Dominated convergence and
\(\int_{-1}^1P_lP_j=2\,1_{l=j}/(2l+1)\) give (3). Uniformity
follows by the same argument along converging amplitude sequences.

## 4. Choosing the harmonics and forcing exact equality

For each atom group choose one vector \(n_i\) with positive
second coordinate and put \(k_i=A^{-1}n_i/|A^{-1}n_i|\).
For a large even L choose three distinct degrees \(l_i=L+2i\).
Use unit \(L^2(d\omega)\) real spherical harmonics \(Y_i\) of
degree \(l_i\) whose squares converge weakly, as L increases,
to the average of the probability great circles perpendicular to
\(k_i\) and its reflection. Require the harmonics themselves to
be reflection invariant.

For construction take the real part of
\(((a+\mathrm i b)\cdot n')^{l_i}\) for an orthonormal frame
\(a,b\) of \(k_i^\perp\). This is harmonic by the null square of
\(a+\mathrm i b\). Its square is
\((1-(n'\cdot k_i)^2)^{l_i}\cos^2(l_i\phi)\) in polar coordinates.
After normalization the latitude concentrates at zero and the
oscillating azimuthal term integrates to zero in the limit.
Add the reflected harmonic and normalize again. The two limiting
circles are distinct, intersecting at two null points. The mixed
product tends weakly to zero by Cauchy–Schwarz on disjoint
neighborhoods of their arcs away from the intersections, and
then by shrinking the remaining neighborhoods. This proves the
construction.

For positive coefficients \(u_i\) near the weights of §2 with
\(\sum u_i=1\), set
\[
 F_{l_i}=
 \sqrt{\frac{(2l_i+1)u_i}{(2L+1)|A^{-1}n_i|}}\,Y_i,\qquad
       \tau=2\pi(\det A)^2\epsilon^2/(2L+1).
\]
By (3), first taking \(\epsilon\to0\) at fixed L, then letting
L increase, the measures \(W/\tau\) converge weakly to
\({\cal F}(\sum u_i\mu_i)\), uniformly on a compact coefficient
neighborhood. To see the normalization, change variables to
\(n'\) on the sphere. The measure \(d\omega(n)/h_n\) becomes
\((\det A)^{-1}|A^{-1}n'|^{-2}d\omega(n')\). On the circle
\(k_i^\perp\), the map \(n'\mapsto A^{-1}n'/|A^{-1}n'|\)
has arc length Jacobian
\((\det A)^{-1}|A k_i|\,|A^{-1}n'|^{-2}\).
The extra weight is thus \(1/|A k_i|=|A^{-1}n_i|\), as required.
Equivalently for every fixed even polynomial P,
\[
 \lim_{L\to\infty}\lim_{\epsilon\to0}
           \frac1\tau\int\frac{g-\delta}{q}P
          =\sum u_i\int P\,d\mu_i.                              \tag{4}
\]
This follows by testing W against the even polynomial
\({\cal F}^{-1}P\) as justified in MATRIX_CONE §5.

At zero load the map of the two free coefficients to the trace
and skew residuals divided by \(\tau\) therefore approaches the
invertible affine map \(\sum u_i\int(T,S)\,d\mu_i\). Choose a
closed disk in coefficient space centered at its zero, small
enough that all the strict margins of (1) remain positive there.
For large **fixed** L and then small \(\epsilon\), the exact
scaled residual map differs uniformly from that affine map by
less than the disk radius divided by the norm of the inverse
linear part. The functions are continuous in the coefficients by
the section formula or by translation continuity. Subtracting the
inverse linear part applied to the residual from the coefficient
vector sends the disk into itself. Brouwer's fixed point theorem
gives an exact zero in the disk.

This also works on a sufficiently small load interval at this
fixed L. For trace use the actual equation
\(\int(1-2c-3d^2)\delta=0\), with the sign chosen to agree with
the zero-load map, and for skew use SKEW (1) (working reference not included: research/20270101_pair/SKEW.md).
After division by \(\tau\), the changes are \(O_L(|c|)\)
uniformly for small \(\epsilon\) since \(\delta\le2g\) and
\(g=O_L(\epsilon^2)\). The unused skew conditions still vanish
by reflection. Thus \(c_*>0\) can be chosen before specifying
the finite tests. No explicit lower bound on \(c_*\) is given.

## 5. Remaining tests and the finite correction

At \(c=0\) the rotation block divided by \(\tau\) stays uniformly
positive definite by (1) and (4). The mixed column is \(O(\tau)\)
and \(A_\perp=gp+O(\tau)\), uniformly for large L and sufficiently
small \(\epsilon\) depending on L. Indeed the angular expressions
in ROTATION_CONE §3 (working reference not included: research/20270101_pair/ROTATION_CONE.md) all use fixed polynomial
integrands against \((g-\delta)/q\) after subtraction of the
constant profile. For the differentiated symbol terms take the
Funk average of a polynomial on the unit sphere, again a polynomial.
The scalar \(g/\tau\) grows at least linearly in L in the indicated
iterated limit by (2) and the orthogonality of the normalized
harmonics. Thus taking L large first gives a strictly positive
Schur complement, and the scalar rotation bounds are also strict.
The scalar inequalities persist after reducing \(c_*\), since
the variation of the right-hand side of rotations (2) is bounded
by \(O(|c|g)\).

The other three signs in (1) imply respectively \(h(0)>0\),
\(\int h>0\) and a positive upper budget for \(pQ_0\) by
CLOCK §1. Even if one asks for a relaxed nonnegative h with
those endpoint and integral data and \(Q_0>0\), it can be
chosen. Concentrate the h mass near zero as in MATRIX_CONE §3
so that the loss \(p\int [(1/p_s)'|_{s=0}-(1/p_s)']h(s)\,ds\)
is arbitrarily small relative to \(\tau\). Use fixed smooth
profiles times coefficients of order \(\tau\), obtaining a
decreasing total clock for sufficiently small \(\epsilon\).

Finally use the exact coefficients in [PAIR (3)](PAIR.md) from
the true angular data. Symmetry and trace now hold and central
symmetry gives the cubic condition. All finite residuals tend to
zero at the limiting ellipsoid. Apply the one-sided lens
correction of PAIR §2 in the midpoint variable, preserving the
true displacement marginal at every step. Ellipsoid lenses have
the required transverse corners by an invertible linear change of
variables. This proves §1. One may also include any finite number
of the complementary-pair moment equations in PAIR §4 on compatible
charts by imposing enough product degrees and using the actual
complementary measure. No correction here preserves arbitrary
all-order support coupling to m.

## Limits of the example

The shape profiles are used to fit a finite list of **integrated**
angular identities and signs. Computing the actual field residual
on the constructed bodies is a different test. In particular
the positive rotation right-hand side does not establish the
corresponding Fourier identity for the true density. The proof
does not address a fixed positive deficit cutoff, a support
constraint coupling each endpoint pointwise to m, or exact
factorization of the full pair measure.
