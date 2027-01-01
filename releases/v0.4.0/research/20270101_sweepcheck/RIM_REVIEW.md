# Referee check on alternating contacts and the tilted trace

1 January 2027. I read the principal notes
[alternation](../20270101_principal/rim/alternation.md)
and [tilted review](../20270101_principal/gram/tilted_review.md).
This check takes the smooth common flux identities and the physical
core laws as inputs. It does not assume they follow for every Lipschitz
solution.

## Alternating ears

The proof works for vertices in strictly convex position. This is
sufficient for the inscribed polygon application. An ear of both
triangulations forces a common interior diagonal even for four
vertices. If no cyclically alternating quadruple occurs the cyclic
subsequence of ears has just two monochromatic runs. Distribute
all intervening non-ears into contiguous blocks accordingly.

In the first triangulation a shortest diagonal with endpoints in B
and the B-side triangle on it would give an ear in B. Indeed neither
of the other two sides of the triangle skips a vertex by minimality.
In following mixed edges, each new third vertex lies beyond the
corresponding index in the remaining subpolygon. A j-step in this
first triangulation is therefore of length one. If it were first or
last, the B vertex at the path endpoint would have just the two
polygon sides in its only incident triangle. The dual statement
holds for the second triangulation. These implications justify both
endpoint signs, including in the smallest polygons where the two
endpoint sign requirements may already contradict each other.

With integer path time s the coordinate difference is integral and
changes by at most one at each unit increment. During a drop from
one to zero the first path goes in j and the second in i. Both
steps have length one, hence both paths have a vertex at the meeting.
The meeting is at an intermediate s. The corresponding mixed edge
is an interior diagonal, since the only mixed sides are the initial
and final edges. This handles potential long-step crossings.

## Limits and sign

The hull eventually has full dimension since the open condition
of affine independence persists for vertices near four independent
lifted trace points. For every point over the open projected polygon
there is a positive-length vertical section by taking convex hull
with a small interior ball. Every projected triangle is therefore
in a supporting face of the corresponding height envelope and the
two subdivisions cannot share an interior diagonal even if faces
were triangulated arbitrarily.

For neighboring arclength parameters \(s_-<s_0<s_+\) tending to
one point, the first and second divided differences of the position
converge to the tangent and half the curvature vector by the scalar
mean value theorem on each component. This needs no mesh ratio
bound. The same applies to height. Invertibility gives bounded
slopes, and value matching gives a bounded intercept. The limit
plane supports the entire trace by mesh convergence. The assumed
maximum principle then extends support to the closure in the
hole-free case. The limiting equations yield second-order contact,
with
\[
 0=(g-L)''=D^2g[j,j]-\kappa\partial_u(g-L).
\]
The upper sign is positive by the strict outward derivative and
the lower sign is negative. Adjacent contacts of opposite sign
cannot merge, and merging nonadjacent cyclic contacts would also
merge adjacent ones. The stated holes argument uses just a single
support. Its sign is correct since a strictly negative inner
curvature forces a strictly positive second derivative at an
alleged inner maximum when \(R_g\ge0\).

## Common flux and generators

Writing \(q=|y|^2/2\), the operator in radial multiplicity m is
\(\Delta_p+2q\partial_{qq}+m\partial_q\). Thus
\(P=U_q\) is harmonic in multiplicity five and
\(\Delta_7(U-W)=2P\). The Euler derivative and infinitesimal
rotation preserve harmonicity. For the coordinate lifts,
\(\Delta_7(p_iP)=2P_i\), so subtraction of \((U-W)_i\)
has the right sign. On the face with \(v=Dh\), independent
substitution gives
\[
 W_{qq}=P_q-2P^2,\qquad
 \nabla_pW_q=-P_qv-2P^2D^2h\,v .
\]
Here partial derivatives are evaluated on the face after
differentiation. For \(g=(Jp)\cdot v\), contraction against v
eliminates \(v\cdot Jv\). All five types of extension satisfy
\((T/P)_q=2P\,v\cdot Dg\) there. Applying
\(\sqrt P(-v,y)\cdot\nabla\) to the quotient yields
\(\sqrt P\,v\cdot Dg=-n_p\cdot Dg\), including the sign.
The decaying difference \((\max g)P-T\) is nonnegative in the
exterior. Its strict derivative into that exterior at any zero
gives the claimed Hopf sign. At interior base extrema \(Dg=0\),
so a nonconstant extremum there is impossible.

With \(j=Ju,\ j'=-\kappa u,\ v=-ku\), differentiation yields
\[
 D^2h[u,j]=-k',\qquad
 D^3h[j,j,j]=-3\kappa k'-k\kappa'.
\]
The extra rotation term is \(2D^2h[Jj,j]=2k'\).

## Dilation and translations

For one affine component \(h_x\), integrating over sections gives
the claimed one-variable remainder for \(h_y\). The affine
interpolant at the two extreme y-levels then excludes a nonzero
remainder. For holes, on every nonempty open section interval
the positive quadratic between two zero endpoints has strictly
negative quadratic coefficient. Its midpoint is fixed by the affine
derivative \(h_x\), ruling out two such disjoint intervals.

For dilation the affine subtraction is legitimate since
\(2-p\cdot D\) acts by 2 and 1 in degrees zero and one. When
the center lies in the closed disk, every segment to an interior
point is interior except possibly at the center. Homogeneity and
Taylor expansion give the quadratic there. Outside the disk,
strict separation gives \(x>0\) on the entire closure. Convexity
makes each radial section connected, and each end ray has just
one contact by strict convexity. Compactness gives continuity
of the two functions of slope at these ends. If one component
\(h_i/x\) after the affine subtraction differs from its linear
interpolant in slope, an extreme value of the difference occurs
at an intermediate slope. Multiplying the difference minus this
extreme value by positive x is a component \(h_i\) minus an
affine function with a global extremum along an interior ray.
This violates the proved Hopf consequence. Hence the dilation
argument is valid even for a center far outside the disk.

## Six strict alternating values without isolated zeros

If \(\mathcal A=0\) on the entire rim, \(k^3\kappa\) is constant.
The total turning makes it positive. Take the origin inside to
obtain four strict alternating values of \(H_1\). If there are no
six, between any neighboring opposite values of this quadruple
the nonzero signs cannot reverse twice more, since that would
insert two extra alternating points. Consequently there is a
closed zero gap (possibly one point) separating the two sign
runs in each of the four open intervals. Choose one point of
each such gap. At least two of the four tangents are nonparallel
since a given tangent direction occurs only twice on a strictly
positively curved oval. Their intersection P is exterior. Its
two supporting tangent contacts are precisely the two chosen
points by convexity of the cone of rays from P. At a contact,
\[
 \frac{d}{ds}((P-p)\cdot u)=\kappa(P-p)\cdot j\ne0 .
\]
Thus the scalar factor switches signs in exactly two of the
four separating gaps and nowhere else. The product has at most
two strict sign alternations, contradicting the dilation and
translation test. This proves the six-value statement for a
continuous \(H_1\). Analyticity is still useful for inferring
\(\mathcal A\equiv0\) from vanishing on an open subarc.

## Tilted trace, especially Section 2

For a harmonic exterior function decaying as \(O(R^{-l-1})\),
glue the interior harmonic extension of its trace. The jump
density in spherical coordinates annihilates every harmonic
polynomial of degree \(m<l\) by Green's formula, since the
outer flux is \(O(R^{m-l})\). The glued potential is the layer
of that density by uniqueness. Using symmetry of S, pair the
density with S applied to a test polynomial on the sphere.
Degree preservation and the interior polynomial extension
prove the claimed trace orthogonality.

For one input \(Y_j\), the derivatives of \(h_Y\) and \(h_K\)
decay respectively as \(O(R^{-j-2})\) and \(O(R^{-j-1})\)
because K begins in degree \(j-1\). The coordinate factor in
\(Z\nabla h_Y\) costs one degree. Thus the trace of every
component of \(\nabla T_Y\) is orthogonal through degree \(j-1\).
It equals \(C^{-1}\omega W_Y\), since its tangential part
vanishes and its pairing with \(C\omega\) is \(W_Y\).
In fact this proves orthogonality of \(W_Y\) through degree
**j** immediately. Every positive-degree monomial through j
factors through some \(\omega_i\) times a monomial through
\(j-1\), and \(\sum_i\omega_i^2=1\) handles constants.

Confocal differentiation yields \(2\partial_t T_Y=qW_Y\).
The derivative of \(Z(C_t\omega)\) is linear in \(\omega\),
so only the two claimed degrees survive. The surface Jacobian
is \(\det C\sqrt q\), and the radial projection on the unit
normal is \(1/\sqrt q\). The negative Newtonian kernel therefore
gives exterior minus interior radial derivative
\((aY-K)/(q\det C)\). The interior polynomial has degree at
most \(j+1\) and vanishes on the ellipsoid, so its radial
derivative there is twice a polynomial of degree at most
\(j-1\). This verifies the projection formula with all factors.

The leading-block injectivity proof is consistent. The two-band
statement kills \(\int qW^2\) on the alleged kernel. Exterior
biharmonic integration by parts has zero inner terms and vanishing
outer terms by decay. Constancy of \(h_Y\) along every unbounded
vertical ray gives zero by decay. For a finite sum, higher
degrees cannot affect the first nonzero leading block. Subtracting
at most \(2(J-3)+2(J-1)\) scalar constraints from
\((J+1)^2-16\) gives the stated lower bound.

In Section 1 the analytic continuation is correctly applied to
the flux on the smaller core. The polynomial calculation at
\(t=0\) precedes that continuation. In particular no continuation
of the unknown U and V beyond their projected domain is needed.
These checks establish the conditional tests only. They do not
establish a globally signed test on an arbitrary body.
