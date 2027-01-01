# What a finite pair hierarchy can see

1 January 2027. Companion to the Neon proposal (working reference not included: INDEPENDENT_REVIEW/20270101_neon/PAIR_TESTS.md).
For the physical setting see [GOAL](../../GOAL.md). The three findings are a rank
theorem, a finite-order obstruction even with exact polynomial factorization,
and an indicator repair at the missing zero load. A separate note (working reference not included: research/20270101_pair/SKEW.md)
uses the low angular equalities with genuine geometric positivity to prove a
partial rigidity result. None answers the unrestricted problem.
The [high-harmonic extension](REALIZABLE.md) supplies a stronger
finite obstruction with the true displacement law at an adverse
tilt, including a small interval of nonzero loads.

## 1. Every exact row dependence at every finite degree

Fix the unnormalized volume measure \(m\), centroid 0, volume \(V\), second
moment \(J\), and unit axis \(e=e_3\). Use \(z=e\cdot x\), \(d=e\cdot n\),
\(A=1-2c\), \(f=A-3d^2\), \(g=A-d^2\) and suppose \(A\ne0\). The exceptional
case \(c=1/2\) already follows from [chords](../../../v0.3.0/notes/chords.md).
Let \(u=(x+y)/2,\ x=u+tn/2,\ y=u-tn/2\) and \(D\phi=(\phi(x)-\phi(y))/t\).
On \(|n|=1,\ t>0\) the pair test for scalar, vector and scalar polynomials
\(\phi,\psi,b\) is
\[
  R=dD\phi+f\,n\cdot D\psi+g(b(x)+b(y)).
\]
Its integral against \(\nu\) must be
\[
  \int [\phi\ell+2\psi\cdot(\nabla Q-e\ell)-2bQ]\,dm.             \tag{1}
\]
The sign normalization is that of the proposal, \(F=\partial_eN=\ell\),
\(K=H_{ee}-cN=Q\) on the material. All these rows are polynomials
in \(u,t,n\).

**Classification.** If \(R\) is independent of \(u\), even just on an
open patch of the pair graph, then it is independent of \(t\) too, and
the complete list is
\[
 \begin{aligned}
 \phi&=\phi_0+p\cdot x+\kappa z^2,\\
 \psi&=\psi_0+B x+\kappa(zx-|x|^2 e/2),\\
 b&=b_0-\kappa z/2 .
 \end{aligned}                                                   \tag{2}
\]
Here \(B\) is arbitrary. The term in \(\kappa\) gives \(R=0\) identically.

Indeed the vanishing \(u\)-derivatives are polynomial identities on the
whole graph by analytic continuation. Compare diagonal limits \(t=0\)
at any two midpoints. Writing \(\Delta\) for their difference and
\(E\psi=\operatorname{sym}\nabla\psi\), the identity is
\[
 d\,n\cdot\Delta\nabla\phi+f\,n^\top(\Delta E\psi)n+2g\Delta b=0 .
\]
Homogenize to degree four in \(n\). All terms except
\(-3d^2 n^\top(\Delta E\psi)n\) are divisible by \(n\cdot n\).
This irreducible real polynomial is relatively prime to \(d\).
Hence \(\Delta E\psi=\lambda I\). Evaluate horizontally and then in
all directions to get \(2\Delta b=-\lambda\) and
\(\Delta\nabla\phi=2\lambda e\). With one midpoint fixed at 0,
\(\lambda(0)=0\). Commutation of derivatives of \(\phi\) makes
\(\lambda\) a function only of z. The compatibility identity
\(\partial_{33}(E\psi)_{11}+\partial_{11}(E\psi)_{33}
-2\partial_{13}(E\psi)_{13}=0\) gives \(\lambda''=0\).
Subtract the quadratic in (2), whose symmetric derivative is
\(\kappa zI\). A field of constant symmetric derivative is affine,
as follows by differentiating and cycling indices. Finally
\(D(z^2)=2u_z d\) and
\(n\cdot D(zx-|x|^2 e/2)=u_z\), proving the converse.

**Factorization.** The involution \((t,n)\mapsto(-t,-n)\) fixes \(x,y\).
The \(R\) rows are even. Every product test \(t\,p(x)q(y)\) is odd.
Polynomial continuation applies before using this involution, even
though the original graph only has positive t. The two spans are
therefore disjoint, including modulo functions independent of \(u\).
After exchange symmetrization the product rows have full symmetric
tensor rank, since \(x,y\) run through an open subset of \(\mathbb R^6\).

**Physical consequences.** Odd kernels give \(\ell=a\cdot x\) and
\(Q=Q_0+x^\top Cx/2\), \(C=C^\top\). For angular marginal \(d\alpha\)
of \(\nu\) put \(M=\int nn^\top d\alpha,\ L=\int f nn^\top d\alpha\).
The only compatibility conditions for the even rows modulo the
angular variables are
\[
   a=J^{-1}Me,\qquad C=e a^\top+\tfrac12LJ^{-1},\qquad
   VQ_0=-\int g\,d\alpha-\tfrac12 C:J,                          \tag{3}
\]
and one scalar cubic
\[
   \boxed{\int[(|x|^2-z^2)\ell+5z Q-|x|^2Q_z]\,dm=0.}           \tag{4}
\]
The latter is (1) applied to the \(\kappa\) row. The term
\(-4zQ_0\) integrates to zero by centering. This is an extra
condition on nonsymmetric data. It vanishes for central symmetry.
One must also impose physical symmetry of C and the trace
\(\operatorname{tr} C=e\cdot a-c\). They are not consequences of
positivity of free pair variables. Neither (2) nor (4) classifies
positivity constraints, higher derivatives of the laws or nonlinear
relations involving more than the tested pairs.

For degrees through \(D\ge2\) put \(N_D=\binom{D+3}{3}\). In (2)
there are 18 parameters. Their image consists of
\(d\,p\cdot n+f n^\top Bn+2g b_0\), of rank nine. Indeed a zero
image forces the symmetric part of B scalar by the same quartic
argument. The skew part is free, and \(b_0,p\) are then fixed by
the scalar. The raw pair rank is \(5N_D-9\), and it is
\(5N_D-18\) modulo angular rows. Adding the six \(M\) tests to the
raw rank gains exactly two, since only four independent pure
quadratics are already present. Product tests through D separately
in x and y gain \(N_D(N_D+1)/2\) more. The
[exact checker](pair_pilot.py) uses independent sparse rational
elimination on the diagonal and the [log](pair_pilot.log) gives
all degrees 2 through 6 at \(c=-9/10,0,1/4\). The diagonal ranks
are lower bounds, made exact by (2). No modular rank inference is used.

## 2. A finite-degree impostor preserving the actual covariogram

Use any fixed finite family of (1) and factorization equations,
with **pointwise** box reference domination of both measures,
at **c=0**. The order need not agree across families. Even if one
requires the true entire displacement marginal of the pair law, the
finite tests have feasible points with \(\mathcal D>0\). In fact
the one-point input is the actual volume of a connected, smooth,
centrally symmetric nonellipsoid which can be chosen arbitrarily
close to a ball.

Take \(D_\epsilon=\{x:|x|^2+\epsilon\sum_i x_i^4<1\}\) for
\(\epsilon>0\) small, and \(m_\epsilon=1_{D_\epsilon}dx\). A common
dilation may fix the trace normalization. These strictly convex
domains have all signed coordinate permutations, and are not balls
since the radial function differs on an axis and a space diagonal.
The same permutation symmetries would force any ellipsoid to be a
ball. Let \(\nu_\epsilon^0\) be the true pair law, including the
factor \(1/(8\pi t)\). Keep its full \((t,n)\) marginal. In (3),
J and M are scalar, L is diagonal with trace zero by permutation
symmetry, and (4) holds. Thus using (3) for the fields, symmetry and
trace are exact. The genuine chord deficit
\(\mathcal D=1-\operatorname{tr}(MJ^{-1})\) is strictly positive.

The remaining finitely many row errors tend to zero as
\(\epsilon\downarrow0\). Indeed the reference body at zero is the ball,
and (3) fixes its true coefficients. Integrability of the polar
reference bound gives convergence of all the indicated moments.
Take a fixed closed box B containing the limiting ball in its
interior and \(T\ge\operatorname{diam}B\). In midpoint coordinates
on \(x,y\in B\), the full reference is
\[
                  d\nu_{\rm ref}=\tfrac12 t\,du\,dt\,d\omega(n).
\]

### A one-sided correction at the corner of a lens

Collect the left sides to be corrected into the vector of
exchange-symmetrized polynomial rows \(R(u,t,n)\), including products.
Write E for the orthogonal complement, in the finite row coordinate
space, of the vectors l such that \(l\cdot R\) is independent of u.
All required changes are in E. Indeed by parity the pair and product
parts of any combination independent of u are separately independent
of u. The products already have their exact values, while (2)–(4)
give precisely the necessary compatibilities for the other part.

At any fixed \(0<t<2\) and direction n, the limiting occupied
midpoints form the lens \(|u\pm tn/2|<1\). Allow a move **only**
from \(u_-\) strictly in this lens to \(u_+\) where at least one of
the two points is strictly outside the unit ball, with both points
still in the interior of B. Consider the set of changes
\[
                   R(u_+,t,n)-R(u_-,t,n) \in E.
\]
As t, n and the midpoints vary, their convex hull contains a
neighborhood of zero in E. To prove this it suffices to rule out
a nonzero linear functional l in E nonnegative on every such
change. At fixed t,n this would separate the occupied and vacant
midpoints by a level of the polynomial \(l\cdot R\). At a point
of the common circle of the two unit spheres, their normals are
independent. In local analytic coordinates
\(r_1=|u+tn/2|^2-1,\ r_2=|u-tn/2|^2-1\) and a third coordinate,
the polynomial minus its separating level is nonpositive in the
negative-negative quadrant and nonnegative in the other three.

An analytic function with these signs is identically zero locally.
It vanishes on a half of each coordinate plane, so on both full
planes by analyticity. Divide by \(r_1r_2\). The quotient has the
same pattern with a single exceptional quadrant, up to moving
that quadrant and reversing signs. Repeat indefinitely. Every
Taylor coefficient vanishes. Consequently \(l\cdot R\) is constant
in u for that displacement, and hence independent of u globally
by polynomial continuation. This contradicts \(0\ne l\in E\).

If E is nonzero, compactness of its unit sphere gives a finite
list of these changes whose convex hull still contains a ball
about zero. For example take the open sets of functionals strictly
negative on each change and a finite subcover. Replace each change
by a smooth transfer of the same mass between small compactly
supported midpoint bumps around \(u_-\) and \(u_+\), both of
integral one. Multiply the difference by a common nonnegative
bump in \((t,n)\) normalized against \(\tfrac12 t\,dt\,d\omega\).
Symmetrize in n. The resulting signed density against
\(\nu_{\rm ref}\) has zero midpoint integral at each displacement.
The changes of the row vector are arbitrarily close to the finite
list, so their convex hull still contains a ball in E.
If E is zero there is nothing to correct.

For all sufficiently small \(\epsilon>0\) the negative supports
are entirely occupied and the positive ones entirely vacant for
\(D_\epsilon\), by strictness and finiteness. Express the required
change as a nonnegative linear combination of the smooth transfers
with sum of coefficients tending to zero, using the contained
ball. Add the combined density to the true one. The correction
is uniformly \(o(1)\). It only subtracts where the original density
against the reference is one and only adds where it is zero.
Thus the final measure satisfies **pointwise** reference domination
and exchange symmetry, keeps the exact full \((t,n)\) marginal,
and restores every requested equality including finite product
constraints with their **exact** right sides. In particular all
the reference-difference and support matrices in the proposal hold
even at unlimited order.

The usual finite Newtonian and \(-K\) energy matrices at zero also persist,
since at the ball each quadratic form is strictly positive for every
nonzero polynomial input by the positive almost everywhere symbols.
The univariate correction in §3 is immaterial for this example since
the covariogram is exact.

This uses the box reference of the proposal. The corrected measure
can charge pairs with an endpoint outside the true body. In particular
the proof does not include pointwise domination by the **unknown**
one-body density at each endpoint, exact all-order endpoint marginals
of \(8\pi t\nu\), or factorization at all orders. When m is a
fixed indicator, requiring that exact endpoint support in addition
to the box domination and the product mass would already force the
true pair measure by saturation. An arbitrarily small
positive defect does not contradict exclusion above a fixed positive
cutoff. A positivity test saturated at the ball need not persist and
could change the conclusion. In particular the extra rotation
inequalities of rotations (working reference not included: research/20261226_principal/rotations.md)
already exclude scalar inertia for physical bodies at \(c=0\).

### All intermediate loads without the true angular marginal

For any \(-1<c<1/2\) use an ellipsoid with J diagonal in a frame
containing e. Start with its true pair density. Its angular marginal
is \(d\omega/q,\ q=n^\top J^{-1}n\). Prescribe the angular moments of
\((1-\epsilon h)d\omega/q\), where h is positive, bounded, even in d
and satisfies \(\int h\,d\omega=1,\ \int d^2 h\,d\omega=A/3\).
For instance use a normalized exponential of a scalar times \(d^2\),
whose mean ranges continuously from zero to one in the limiting
parameter directions. Then \(\int f h\,d\omega=0\), and (3)
gives symmetric C with the correct trace. Equation (4) is automatic.
The deficit is \(\epsilon\).

Start with the scaled density \((1-\epsilon h)\nu^0\). Restore all
product and law rows through any fixed orders by the same one-sided
argument. Now allow transfers at the **same n** between different
midpoints and different t. The two translated ellipsoids meet
transversely whenever \(0<t\) is less than the diameter in direction
n, by a linear change of coordinates. A separating level at fixed n
would make the row combination independent of both u and t by the
same corner argument, since the level is common to every t.
Its product part then vanishes by parity and its factor t.
The pair part reduces to (2). For the smooth transfers normalize
each of the two \((u,t)\) bumps against \(\tfrac12 t\,du\,dt\);
the common angular bump preserves the exact n marginal. The finite
errors are \(O(\epsilon)\) and the scaled occupied density still
exceeds \(1/2\) for small \(\epsilon\). This example keeps a genuine
nonnegative angular deficit but deliberately loses its relation to
the **actual** covariogram, so upper bounds forcing zero deficit at
full ellipsoid filling can reject it. It gives no full physical
relaxation obstruction beyond the conditions specified.

## 3. Recovering unit density at zero load on a perimeter box

At all orders, polynomial density and the reference bounds in the
proposal recover \(m=\rho\,dx,\ 0\le\rho\le1\) and the true weighted
product pair law. Indeed the push-forward of \(8\pi t\nu\) is fixed on
all tensor polynomials and the reference measure leaves no mass at
\(t=0\). The proposed nonzero-load trace argument is valid. The
Sobolev derivatives of \(F-\ell\) and the first two derivatives
of \(K-Q\) vanish almost everywhere on the charged set, by the
level-set property applied successively. Thus
\(c(1-\rho)=0\) there. At zero load every
\(\rho=\lambda 1_E,\ 0<\lambda<1\), with E an ellipsoid, passes all
those laws with its fields scaled by \(\lambda\), exact product,
pointwise domination and deficit \(1-\lambda\). A separate input
is necessary.

Fix \(P\) bounding the surface area of the Lipschitz body. Only this
quantitative extra parameter is needed for the density issue. Define
\[
 C(t)=\int_{S^2}\int\rho(x)\rho(x-tn)\,dx\,d\omega(n).
\]
For an actual indicator, \(V-C(t)\) is half the mean \(L^1\) distance
to its translates. The directional translation bound by
\(t\int_{\partial\Omega}|n\cdot\nu_x|\,dS(x)\) follows by mollifying
the indicator, integrating its gradient along segments and passing
in \(L^1\). The spherical mean of the absolute cosine is \(1/2\).
Therefore \(V-C(t)\le Pt/4\). Use the single scalar pair inequality
per level \(k\ge0\)
\[
  2\int (1-t/T)^k\,d\nu
  \ \ge\ \frac{VT^2}{(k+1)(k+2)}
        -\frac{PT^3}{2(k+1)(k+2)(k+3)} .                       \tag{5}
\]
It follows by integrating \(C(t)\) against \(t(1-t/T)^k\).
With the exact product law in the infinite-order limit, divide by
the mass of this radial weight. Since \(C(t)\le C(0)=\int\rho^2\)
by Cauchy, each such inequality gives the quantitative bound
\[
                   \int\rho(1-\rho)\le PT/[2(k+3)] .
\]
Consequently the limit is an indicator for **all** c. For the unit
ball with \(T=2,\ P=4\pi\), the exact checker uses
\(C(t)/\pi=4/3-t+t^3/12\), obtained by adding two spherical caps.
At half density the first rejected k is 7. At density \(99/100\)
it is 10. These are tests on the genuine product law, with the same
explicit perimeter bound. With a larger T, the bound is weaker.

The perimeter parameter can be exhausted by positive integers for
Lipschitz domains. This argument addresses indicator recovery only.
Connectedness or boundary regularity of a limit does not follow from
the scalar BV constraint. An exhaustion and compactness argument does
not by itself give a uniform finite certificate.

## 4. A compact hierarchy with exactly the original domain class

Here is an alternative to (5) if the issue is which limits are
allowed, including regularity and connectedness. It uses a finite
geometric specification followed by polynomial moment tests. It
needs no quantitative perimeter estimate and no analytic regularity
beyond Lipschitz charts.

Fix an interior box \(B_0\Subset B\) containing the support of m and
a finite open cover of \(B_0\) by balls \(U_i\Subset B\).
Choose an orthogonal frame and an open solid cone
\[
        C_i=\{(p,z):z>L_i|p|\},\qquad 0<L_i<\infty,
\]
in each chart. All ball, box and slope data may be rational, and the
axes may be taken parallel to rational vectors. A fixed bounded
Lipschitz domain admits such data: shrink each boundary chart, take
a slightly narrower cone pointing inward, cover the remaining compact
set by interior and exterior balls, and take a finite subcover.
Choosing nearby rational axes and rational balls works by the strict
shrinkage. In every chart the physical indicator then has
\[
       x\in\Omega\cap U_i,\quad y\in U_i,\quad y-x\in C_i
                    \quad\Longrightarrow\quad y\in\Omega.       \tag{6}
\]
In graph charts this follows just by the Lipschitz inequality.

Introduce the **complementary ordered pairs** on \(B^2\) as a
positive measure \(\lambda\). Require the moment identities
\[
   \int p(x,y)\,d\lambda
      = \iint p(x,y)\,dm(x)\,dy
                -8\pi\int t\,p(x,x-tn)\,d\nu                   \tag{7}
\]
for every polynomial p. Require its support to be in the compact set
\[
  K=B^2\setminus\bigcup_i
       \{(x,y)\in U_i^2:y-x\in C_i\}.
\]
This additional pair measure has linear moment equations, with
known coefficients from box moments. In particular no unknown
chart integrals over cones are required. At all orders the original
factorization gives
\(\lambda=m\otimes(dx|_B-m)\). Condition (6) proves necessity.

To see exactness, let \(M=\operatorname{supp}m,\ D=\operatorname{supp}
(dx|_B-m)\). The product support is \(M\times D\). Thus if \(x\in
M\cap U_i\), the entire translated cone \((x+C_i)\cap U_i\)
misses D. Likewise if \(y\in D\cap U_i\), \((y-C_i)\cap U_i\)
misses M. In particular for \(O=\operatorname{int} B\setminus D\)
one has \(\bar O=M\). At any \(x\in M\cap D\), a smaller upright
cylinder centered at x has its top disk inside O and bottom disk
outside M by the two cones. On each vertical line in it the
intersection with \(M\cap D\) is exactly one point: existence by
closedness of both sets and their covering the cylinder, uniqueness
by the cone property. Two such heights differ by at most \(L_i\)
times the horizontal separation, again by the cone property.
Above this graph the density is one and below it zero. The graph
has zero volume. Hence \(m=1_Odx\), and O has Lipschitz boundary
with the one-sided chart convention. This does not require \(c\ne0\).

For connectedness, impose a fixed finite Poincaré constant P through
\[
    V\int p^2dm-\left(\int p\,dm\right)^2
                      \le PV\int|\nabla p|^2dm                 \tag{8}
\]
for every real polynomial p, with V bounded below. A bounded connected
Lipschitz domain admits such a P. Conversely each point of \(\bar O\)
has a neighborhood whose intersection with O is connected, by the
local graph just proved or an interior ball. A finite such cover
shows that O has only finitely many components, with pairwise
disjoint compact closures. If disconnected, choose a smooth function
constant one on a neighborhood of one closure and zero near all the
others. Approximation on B in \(C^1\) by polynomials (for instance
by tensor Bernstein approximation of the smooth function) contradicts
(8). This proves connectedness without selecting an interior path.

**Implementation of limiting positivity.** K is a finite union of
compact basic semialgebraic sets: distribute the finite intersections
of the closed alternatives in the support condition, using
\(z\le0\) or \(z^2\le L_i^2|p|^2\) for the complement of a cone.
Split \(\lambda\) into positive pieces supported there. One can
dominate each piece by box Lebesgue measure and impose localizing
inequalities for each defining polynomial. The actual measure
admits such a split by assigning overlaps to the first eligible
piece. At all orders the box domination argument in the proposal
gives genuine measures, and localizing against squares followed
by continuous approximation implies the support claims. Fixed
moment bounds and subsequence extraction work as in the proposal.
An equivalent countable version tests
\(m(U)(|V'|-m(V'))=0\) for rational subballs \(U,V'\subset U_i\)
with \(V'-U\subset C_i\), using ball restrictions with null boundaries.

On each fixed such chart family, lower bounds on V and J, bounded
coefficient and parameter boxes and a **positive** deficit cutoff,
the infinite system therefore has exactly the physical limiting
bodies. Once (1) holds for all tests, continuity of the potential
and field gives the laws on all of O. Conversely every original
nonellipsoidal solution fits some member of this countable exhaustion.
If a fixed family has no solution, some finite level is infeasible
by diagonal compactness. This says neither which level nor whether
the family is empty. The number of pieces in the direct chart
construction can grow exponentially. No claim is made that the
obstructions of §2 persist with every strengthened support constraint.
