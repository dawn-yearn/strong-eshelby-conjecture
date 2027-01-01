# Local patches determine a bounded first-law body

1 January 2027. This gives a local-to-global result in the original
Lipschitz class using \(N_e\) affine alone. It also sharpens the
[two quartic criterion](rim.md). No smoothness is needed away
from a specified patch.

## 1. Continuation principle

Let the bounded connected Lipschitz body have \(F=N_e=L\) in the
body for a single affine L. Set \(V=L-F\). The [vertical lemma](../../../../v0.3.0/notes/vertical_first_law.md)
gives the connected open exterior, global Lipschitz continuity of V,
and
\[
      P:=V_e-|\nabla V|^2>0\quad\text{in the exterior}.
\]
We also have \(V=0\) on the closed body and
\(\Delta V=(n\cdot e)dS\) in distributions, with n the outward
normal. The first two statements below do not use the analytic
regularity theorem for the unknown boundary.

Let S be a connected embedded real analytic surface without boundary,
possibly incomplete. At every point assume either

* \(t=n_S\cdot e\ne0\), or
* \(t=0\) and \(e\cdot (dn_S)e\ne0\).

Either local orientation of S is allowed. If a nonempty open patch
of S coincides locally with the boundary of the body, **every point**
of S does so.

Indeed the coincidence set is relatively open. Consider a limit
point X in S of that set. The boundary of the body is closed, hence
contains X. Near X let \(V_*\) be the real analytic Cauchy solution
of
\[
       \Delta V_*=0,\qquad V_*|_S=0,\qquad
       \partial_{n_S}V_*|_S=t .
\]
It exists by Cauchy–Kowalevski since S is analytic and noncharacteristic
for the Laplacian. These data do not depend on orientation.
Take a small Lipschitz graph box at X contained in this neighborhood,
with connected exterior part. On a smaller coincidence patch the
exterior V equals \(V_*\). For example extend \(V_*\) by zero on the
body side there. The distributional Laplacians agree, so the
difference is harmonic across the patch and vanishes on the open
body side. Interior uniqueness extends the equality through the
connected exterior part of the box. In particular on the entire
boundary in the box \(V_*=0\). Its tangential gradient is zero a.e.,
and its normal derivative is \(n\cdot e\) a.e. by the distributional
jump and integration by parts on the Lipschitz graph. Thus
\[
                    P_*=(V_*)_e-|\nabla V_*|^2=0
\]
everywhere on that boundary by continuity. These are also the two
zero traces on S. If \(t\ne0\), \(V_*\) is a defining function of S
near X. If \(t=0\), differentiate \(\nabla V_*=t n_S\) along e on S.
Since \(\nabla V_*(X)=0\),
\[
                      \partial_{n_S}P_*(X)=e\cdot(d n_S)e .
\]
So \(P_*\) is a defining function in the second case. The Lipschitz
surface lies in this regular zero set, and coincides locally with it
by invariance of domain in two-dimensional charts. This proves
relative closedness. In particular a connected analytic graph in
the e-direction sharing a patch cannot be unbounded in physical
space, **even if there are no assumptions on the proposed graph
beyond that patch and its analytic continuation as a graph**.

## 2. Quadrics, rational heights and developable patches

**Quadric theorem.** If any nonempty relatively open patch of the
boundary lies on the zero set of a nonzero real polynomial of
total degree at most two, the body is an ellipsoid.

First pass to a regular open piece of a factor. A quadratic singular
on a whole surface patch is a multiple of a square of an affine
factor, and can be replaced by that factor. At a regular point,
containment implies local equality by invariance of domain. There
must be transverse points on the piece, otherwise \(n\cdot e=0\)
on an open patch and the distributional Laplacian makes V harmonic
across it. The zero inside would contradict \(P>0\) outside.
Write the polynomial in \(x=(p,z)\), \(z=x\cdot e\), as
\[
                   A z^2+2l(p)z+f(p)
\]
with A constant, l affine and f quadratic or lower. If \(A=0\),
the resulting graph continues on a whole half-plane or plane.
This violates §1. If \(A\ne0\), a graph branch continues above a
whole connected component of \(\{l^2-A f>0\}\). Hence that component
is bounded. A quadratic having a bounded positivity component has
negative definite quadratic part. Otherwise, from a point of the
component move along a direction of nonnegative second derivative
with the initial first derivative nonnegative, obtaining a full ray.
Completing the square now gives a nonsingular ellipsoid. It satisfies
the two continuation alternatives at every point, so §1 applies to
the entire ellipsoid, including its vertical rim. Connectedness of
the body and of the open exterior gives exactly the interior of this
ellipsoid. In detail the open exterior avoids the ellipsoid and
lies on its unbounded side. The body locally occupies the other
side, hence lies inside by connectedness. A missing interior point
would give open exterior points inside by the Lipschitz property.

**Rational graphs.** No nonempty boundary patch can be the graph
\(z=P(p)/Q(p)\) of a rational function of the two horizontal
coordinates. Take relatively prime numerator and denominator.
The graph continues above the whole connected component of
\(\{Q\ne0\}\) meeting the patch. That component must be bounded.
At each of its infinitely many boundary points, Q vanishes and P
must vanish too by boundedness of the graph. Two relatively prime
plane polynomials have only finitely many common zeros. For example,
elimination over each coordinate's rational function field gives
nonzero polynomials in each separate coordinate in the ideal, by
clearing denominators. This contradiction applies to the actual
height. It says nothing by itself about a rational **squared**
half-height.

**Developable patches.** No nonempty real analytic surface patch
of the boundary can have identically zero Gaussian curvature.
Take a transverse subpatch \(z=g(p)\). A planar piece has already
been excluded. At a rank-one point of the Hessian take local analytic
coordinates with \(s\) one component of \(Dg\) of nonzero differential.
By constant rank, \(Dg=b(s)\) with \(b'(s)\ne0\), and
\(g-b(s)\cdot p=h(s)\) since it is constant along s levels. Then
\[
 b'(s)\cdot p+h'(s)=0,\qquad
 b'(s)+(b''(s)\cdot p+h''(s))Ds=0 .
\]
On the line of the first equation at \(s=s_0\), the implicit
derivative \(b''(s_0)\cdot p+h''(s_0)\) is affine and nonzero at the
chosen point. It stays nonzero along at least one infinite ray.
The implicit solution \(s(p)\) and the analytic graph
\(g=b(s(p))\cdot p+h(s(p))\) therefore continue along that ray.
One may use a chain of disks along any finite initial segment.
The local solutions agree on successive overlaps around the line
by implicit uniqueness, and §1 propagates coincidence through
each disk. This contradicts boundedness.

## 3. Local application to the two measurements

For two laws, at a smooth transverse point with \(0<|t|<1\) let the
rank test mean that the two real rows in (1) of [rim.md](rim.md)
acting on graph cubics have rank two, as computed in
pick.py (working reference not included: research/20270101_principal/ideal/pick.py). This uses only the normal, the second fundamental
form and c. A sufficient condition is \(D\ne0\) for the displayed
minor in that note.

Assume a nonempty **local real analytic patch** on which both real
traces vanish, with rank two somewhere on that patch. Shrink to the
rank-two set and remove points of zero Gaussian curvature using §2.
On the remainder the cubic is a product with the shape form by
dimension. The elementary integration of (4) in [rim.md](rim.md)
gives a quadric patch. The quadric theorem here gives the entire body.

One can further use just a smooth rim neighborhood where both
traces vanish. A classical \(C^\infty\) neighborhood suffices. By Hopf
and the exact determinants (2) and (3) of [rim.md](rim.md) the rank
test holds on a transverse open subpatch. The first-law sheets there
are analytic as in the tilted sheet argument, §3 (working reference not included: research/20261227_common_global/TILTED_RAY_TEST.md).
For that step one needs analyticity only at ordinary smooth points
of the classical obstacle, since a fixed adjacent interior height
is available at a transverse point. In particular this version uses
no global rim analyticity at **any** c, including c=0. The project
also has a longer candidate analyticity proof at zero (working reference not included: research/20261227_global_obstacle/UNIAXIAL_ANALYTIC.md).
Its dependencies are not used in the local proof.

None of these criteria prove that the two normal derivatives vanish
on a patch of an arbitrary solution. Nor do they assert that a
general analytic boundary contains a quadric or rational patch.
