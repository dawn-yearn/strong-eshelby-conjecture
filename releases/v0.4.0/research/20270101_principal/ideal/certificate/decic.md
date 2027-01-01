# Four degree-ten criteria with a stationary value on the whole face family

Principal, 1 January 2027. Exact conditional results. These are
consequences of the [Office signal](normal.md). The proofs do not
require the observed ranks to be correct in characteristic zero.

Use the ten real slots of the axial pair from [the crossing
theorem](crossing.md). For every c the same pair is measured in the
exterior. Write \(D=(D_1,\ldots,D_4)\) for the four polynomials in
[axial10s0.json](axial10s0.json), divided by i on the real form.
Each is homogeneous of degree ten and spin zero. They are odd under
reflection, so this division makes them real. The SHA256 of the
coefficient file in this run is
80BF41EEE10728785D38D40BC1F6940DCA6454B2EA30682DF1CD9D75798C0EF8.

## 1. Statements

* \(D\) vanishes on the exterior model. \(D\) and its **entire ambient
  differential** vanish on the face model. Thus along a classical
  smooth two-law face the actual exterior \(D(x)\) vanishes together
  with its first derivatives.
* Under the first law, vanishing of D on any nonempty exterior open
  set implies ellipsoidal or axial symmetry as in [crossing](crossing.md),
  hence ellipsoidal shape under both laws.
* At a generic strictly curved smooth two-law face the straight second
  normal derivative of D is zero exactly when the local graph cubic is
  a multiple of the quadratic by a linear form. At fixed such face
  parameters its norm controls the **square** of the quotient norm
  of the cubic modulo those products. This statement is about the full
  second derivative. Terms depending on the graph quartic disappear.
  Vanishing on an open patch of these generic points therefore implies
  an ellipsoid under the hypotheses of [patch](../patch.md), using
  the local quadric argument of [rim](../rim.md).

Here generic excludes the zeros of finitely many nonzero polynomials in
the chart parameters. No assertion that an arbitrary domain has such
a patch follows from these tests. Nor do we know that either extra
vanishing hypothesis holds.

## 2. Algebraic verification and the crossing

Use the normalized integer chart, indexing and homogeneous spin action
of [README](README.md). [decic_verify.py](decic_verify.py) checks the
whole substitution of each form, then the six independent derivatives
in slots 0, 1, 2, 6, 7, 8 on the chart with the confocal parameter
set to zero. Reflection interchanges the other slots and preserves the
family, so the remaining derivatives also vanish there. The script
checks reflection and the mirror locus by grouping terms. See
[output](decic_verify.log). Every model calculation uses the exact
mixed-radix exponents with the same bounds as before. The width for the
confocal parameter need not be narrowed at the face. The coefficient
arithmetic in reduce_mpz.cpp (working reference not included: research/20270101_principal/ideal/certificate/reduce_mpz.cpp) uses GMP integers and
signed multiplication by the individual small chart coefficients. A
single-monomial perturbation of size \(2^{256}\) is detected.

The same script checks the mixed four-column determinant of Section 1
of [crossing](crossing.md) at \(r=1,2\), both nonzero. Precisely these
columns are needed since the model and the mirror family and the two
complements U, iW are unchanged. The analytic division and far-cone
argument there now apply verbatim with D. This also proves linear
independence of these four relations. None of their nonzero combinations
is a span of the known eight octics times quadratics. Indeed the
weight-zero products, 74 in total, have full rank 74 even on the face
gradient test modulo 1009 in generate10.py (working reference not included: research/20270101_principal/ideal/certificate/generate10.py) and
log (working reference not included: research/20270101_principal/ideal/certificate/generate10.log). This lower bound lifts by a nonzero minor.
Other weights cannot contribute by projecting onto weight zero.

## 3. How much information survives the vanishing gradient?

Write \(Z\) for the ten-slot exterior field and fix a face, with the
normal and second fundamental form held fixed. The tangent space to
the face family has dimension five generically. A sixth vector L
differentiates the model in the confocal parameter. By [jets](../jets.md)
and comparison to an ellipsoid at that face, the normal derivative
\(Z_n\) modulo the first five vectors is
\[
                        wL+xU+yV ,
\]
where U,V are any two independent principal cubic variations modulo
the six columns. The two coefficients \(x,y\) give an isomorphism from
the quotient of the graph cubics by the quadratic times linears.
This follows from rank eight through order one and the two-dimensional
space of quadric contact variations. No formula for w is required.
Positive definite S suffices for comparison and the rank computation
extends algebraically wherever S is nonsingular and the minors used
below are nonzero. In the latter extension the lower terms in \(Z_n\)
are polynomial in S by differentiating the face Cauchy identities
in an orthonormal frame. Membership in the tangent span for the zero
graph cubic is the vanishing of augmented minors. These extend from
positive definite S.

For each component of D its ambient Hessian annihilates every face
tangent as a first input, by differentiating the zero gradient.
Its value on \((L,L)\) vanishes by differentiating along the full
model twice. The chain rule therefore gives
\[
 \partial_n^2 D= A(2wx,2wy,x^2,2xy,y^2)^t,
\quad
 A=[D''(L,U),D''(L,V),D''(U,U),D''(U,V),D''(V,V)] .
\]
Here and only here \(D''\) is ambient. For generic parameters A has
rank four and its kernel line v has \(4v_3 v_5\ne v_4^2\), in
one-based indexing. Indeed [decic_edge.py](decic_edge.py) computes both
conditions over the rationals at the complexified parameters
\(u=2,a=7,b=13,f=11\) and at a second point, using the columns
of symbol_rank.py (working reference not included: research/20270101_principal/ideal/symbol_rank.py). See [log](decic_edge.log).
The common factor i on the equations and common nonzero rescalings of
the field and columns are immaterial. These minor and discriminant
tests are polynomial after clearing denominators. Nonzero on the
complexification implies nonzero on a dense open subset of the physical
real form. In a mirror example the rank drops to two.

Since the last three coordinates of the vector in the display always
lie on the discriminant cone, its image has norm at least a fixed
positive multiple of its norm, by compactness on the unit sphere of
that closed cone times the unrestricted first two coordinates, at
each fixed good face. This proves the assertion including the lower
bound. Constants can be chosen uniform on compact subsets of good
parameters. It also shows a limitation. Generic formal Cauchy data
have a nonzero second normal derivative even though the value and
first derivative vanish. Local analytic Cauchy theory permits such
data. A universal nonsingular homogeneous second-order continuation
equation with unique zero Cauchy solution is excluded.

## 4. Reproducibility

In this directory compile with
`g++ -O3 -std=c++17 reduce_mpz.cpp -lgmp -o reduce_mpz.exe`.
Run `decic_verify.py` and `decic_edge.py` with the project interpreter.
They use only the listed integer coefficient file and the local
chart code. The two independent tests of the octic span and rank
require the earlier scripts linked above.

To reproduce the discovery, decic.py (working reference not included: research/20270101_principal/ideal/certificate/decic.py) splits the 5956
columns by reflection and works in the odd sector of dimension 2789.
Direct pivot-by-pivot rational reconstruction with ten primes failed.
[lift_decic.py](lift_decic.py) combines 23 primes and six sample slots
with the four pivot slots to find small integer combinations by
SymPy's ordinary integer basis reduction. For this invocation its
floor on rationals uses exact division in memory. One row needed a
factor two in 176 of its 5956 positions. Clearing that denominator
gave coefficient heights 132, 135, 132 and 133 bits. Twelve other
primes agreed as [held-out checks](lift_decic.log). No asserted
minimality, uniqueness, or reliability of the discovery step enters
the integer proof.
