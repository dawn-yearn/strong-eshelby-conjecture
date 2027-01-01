# Alternating support contacts and a stronger scalar rim obstruction

Principal, 1 January 2027. This checks and strengthens
[OpenCode's scalar criterion](../../opencode_astra/rim/chords.md).
The conclusions in Sections 3–4 use the smooth aligned common
flux hypotheses there. No sign or convexity is inferred from
the physical equations alone.

## 1. A combinatorial observation

Let a convex polygon with at least four vertices have two
triangulations with no common **interior diagonal**. Then one
can find four distinct vertices in cyclic order which are ears
alternately of the first and the second triangulation. Here an
ear vertex has no interior diagonal incident to it.

To prove it, each triangulation has at least two ears (use the
leaves of the triangle adjacency tree), and an ear cannot belong
to both triangulations, since they would share the chord cutting
it off. If there were no four alternating ears we could split
the vertices into two consecutive blocks A and B, with all
first ears in A and all second ears in B. In boundary order
write them as
\[
         A_1,\ldots,A_k,B_l,\ldots,B_1 .
\]
There cannot be any B–B diagonal of the first triangulation.
The arc between its endpoints in B would contain a strictly
intermediate ear, by cutting down to a shortest such diagonal
and using the triangle on the B side. Likewise there is no
A–A diagonal of the second triangulation.

Follow the triangles from the side \(A_1 B_1\) to \(A_k B_l\).
After entering by \(A_iB_j\), take the other mixed edge, thus
advancing i or j to the index of the third vertex. Indeed the
remaining polygon has only \(A_i,\ldots,A_k,B_l,\ldots,B_j\).
We obtain two increasing grid paths from \((1,1)\) to \((k,l)\)
with axis-parallel steps. In the first, steps in j have length
one. In the second, steps in i have length one. The first
starts and ends with i-steps, since a j-step at either end
would give a B ear. The second starts and ends with j-steps.

Parameterize linearly by \(s=i+j\) and subtract the second
i-coordinate from the first. At integer s the difference is
an integer, initially 1 after the start and finally \(-1\)
before the end. When it first drops from 1 to 0 the first path
is taking a unit j-step and the other a unit i-step. Their
meeting is therefore a vertex of both paths, even though in
other crossings one might jump past a vertex. This is a common
interior diagonal, a contradiction.

## 2. A continuous version for a maximum principle

Let K be a closed planar convex disk with \(C^2\) boundary of
strictly positive curvature. Suppose g is \(C^2\) on a domain
with outer rim \(\Gamma=\partial K\), up to its closure. Assume
that for every affine L every outer maximum of \(g-L\) over
the whole closure has strictly positive outward derivative,
and every outer minimum strictly negative, unless \(g-L\) is
constant. Assume also that neither extremum can be in the
interior unless constant. First suppose there are no holes.
For a nonaffine g the continuous scalar
\[
                       R_g=D^2g[j,j]                             \tag{1}
\]
takes strictly alternating signs at four cyclically ordered
points of the rim. Here j is a unit tangent and the Hessian
is Cartesian.

The rim trace is nonaffine, since otherwise subtraction of an
affine extension and the maximum principle force equality
throughout. Inscribe polygons with mesh tending to zero. The
convex hull of their lifted vertices \((p_i,g(p_i))\) has full
dimension eventually, using any four affinely independent
points of the lifted curve. Project its upper and lower
boundaries to the polygon and triangulate every polygonal
face arbitrarily. The two triangulations have no common
diagonal, since a vertical line above an interior point
meets the hull in a segment of strictly positive length.
Indeed combine a small interior ball with a point above the
continuation of the ray from its projected center.

Every upper ear has a supporting affine plane agreeing with
the data at its endpoint and both neighbors. On any sequence
of such ears with limit p, the planes have bounded slopes.
For an arclength parametrization take first and second divided
differences at these three points. The two limiting coefficient
vectors are the tangent and half the curvature vector, which
are independent. Thus a subsequential limit L majorizes the
whole trace by the mesh condition and has contact to second
order in arclength at p. In particular the maximum principle
gives
\[
   0=(g-L)''_{\Gamma}(p)=R_g(p)-\kappa(p)\partial_u(g-L)(p),
       \qquad R_g(p)>0 ,
\]
with u outward normal. Every lower ear limit similarly gives
strictly negative sign. Pass to a joint convergent subsequence
of alternating quadruples. Neighbors cannot coalesce by the
strict opposite signs. Nonneighbor coalescence on the circle
would also force neighbor coalescence. This proves (1)'s
alternation, with no analyticity or genericity assumption.

For holes one still obtains the single-sign implication in
the source note. For example take \(R_g\le0\) on the outer
curve and \(R_g\ge0\) on inner curves with strictly negative
signed curvature, and assume the same strict principle there.
At an inner maximum of \(g-L\) the arclength second derivative
would be strictly positive. This excludes any such maximum.
An upper contact as above is now impossible unless g is
affine. If the outer trace itself is affine, use its own
affine extension for the contact. In that case outer maxima
have strictly positive normal derivative unless constant,
which again contradicts the second derivative formula.
This argument gives no general alternating quadruple on an
outer boundary in the presence of holes.

## 3. Application to the common flux

Let \(D=\{h>0\}\) denote the projected positive roof with
\(\Omega=\{p\in D,\ z^2<2h(p)\}\), \(v=Dh\). Assume the smooth
two-lift setting of the support calculation (working reference not included: research/opencode_astra/rim/support.md)
including smoothness to the rim, with \(Dh\ne0\) there. In
the next applications D has one positively curved boundary
unless indicated. Write
\[
        G=2h-p\cdot v,\quad Jp=(-p_2,p_1),\quad
        k=|v|,\quad j=Ju,\quad r=D^3h[\,\cdot\,,j,j].
\]
The maximum principle used in Section 2 holds for every member
of the linear span
\[
                 1,\ p_i,\ v_i,\ G,\ (Jp)\cdot v.               \tag{2}
\]
I checked the two lifted operators in the support calculation.
In radial coordinate \(q=|y|^2/2\), the grounded harmonics U,W
in radial multiplicities three and five have \(U_q=W_q=P\)
on the face, where \(P=U_q\) throughout the exterior and its
face value is \((2h+|v|^2)^{-1}\). In radial multiplicity five,
\(P\) is harmonic and \(\Delta(U-W)=2P\). Thus P is positive
and the decaying harmonic extensions of P times the first four
types in (2) are respectively
\[
    P,\ p_i P-\partial_i(U-W),\ -\partial_i W,\
                    p\cdot\nabla_p W+2q W_q .
\]
For the last type use \(-(Jp)\cdot\nabla_p W\). The boundary
identity for each extension T is
\[
       T_q=P_q g+2P^2v\cdot Dg,\qquad
            \partial_n(T/P)=-n_p\cdot Dg .
\]
For example \(D^2(U-W)=2P n\otimes n\) in spatial variables
on the face gives \(W_{qq}=P_q-2P^2\) and
\(D_p W_q=D(P|_\Gamma)-W_{qq} v\) on the graph, where
\(D(P|_\Gamma)=-2P^2(I+D^2 h)v\) denotes the derivative along
the graph in the base coordinates. Substitution gives the
display, with \(v\cdot Jv=0\) for the rotation. The normal
into the exterior is \(\sqrt P(-v,y)\). At a maximum use Hopf
on \((\max g)P-T\) in the connected exterior and at a minimum
reverse the sign. A nonconstant extremizer is impossible in
the open base and satisfies precisely the required strict
normal derivative at the rim. This also checks the simultaneous
use of affine functions in the original support argument.

For any constants \(a\in\mathbb R^2,\ b,\ell\in\mathbb R\)
the Cartesian tangential Hessian of \(a\cdot v+bG+\ell(Jp)\cdot v\)
is
\[
         (a-bp+\ell Jp)\cdot r+2\ell\, k'.                      \tag{3}
\]
Indeed \(D^2h[u,j]=-k'\) on the curve. Hence (3) has at least
four alternating signs whenever its generating function is
nonaffine. Below we remove this last proviso when \(\ell=0\).

## 4. Dilation as well as translation

For a nonellipsoidal solution with a single strictly positively
curved rim,
\[
       \boxed{\quad (a-bp)\cdot r\text{ has at least four
       alternating signs for every }(a,b)\ne0 .\quad}          \tag{4}
\]
If \(b=0\), an affine component of v forces a quadratic h.
Indeed rotate to \(h_x=Ax+By+C\), so \(h_y-Bx\) is a function
of y only by convexity. Subtract its affine interpolant at the
two y-extremes. A nonzero extremum would occur on an interior
horizontal section and thus also in the open base, impossible
by (2). This also validates the one-component argument in the
source note. With holes allowed as there, integrating \(h_x\)
on each section gives a quadratic positive between two zeros
and hence \(A<0\). Its midpoint is fixed by y, precluding two
disjoint components.

If \(b\ne0\), normalize and translate the origin so that
\(2h-p\cdot v\) is affine. Subtract an affine polynomial from
h to obtain \(\tilde h\) with \(p\cdot D\tilde h=2\tilde h\).
If the origin belongs to the closed disk, every open ray
segment from it into D gives the quadratic Taylor solution
by homogeneity and \(C^2\) regularity at the origin. Otherwise
choose rigid coordinates \(x,y\) with \(x>0\) on the closed
disk. The slopes \(s=y/x\) vary over a closed interval, and
on every ray the two components of \(D\tilde h/x\) are constant,
since the derivatives are homogeneous of degree one there.
They define continuous functions of s including the endpoints
(by compactness and strict convexity). Subtract the affine
interpolant of either function at the endpoint slopes. If
anything remains, a nonzero extremum occurs at an intermediate
slope. Subtract its value as well and multiply by x. We obtain
a component of \(D\tilde h\) minus an affine function having
one weak sign and vanishing on an **interior** ray. This
contradicts the maximum principle. Thus v is affine throughout.
In both cases a quadratic h on the bounded positive region
with regular oval boundary gives an ellipsoid. This proves (4).

Finally along the rim,
\[
 r=H_1 u-\mathcal A j,\qquad H_1=D^3 h[u,j,j],\qquad
             \mathcal A=k^{-2}(k^3\kappa)' .
\]
Differentiate \(D^2h[j,j]=-k\kappa\) to check the coefficient.
If \(\mathcal A=0\) everywhere, or equivalently on an open arc
under analyticity, then positive total turning gives strict
positive curvature in the one-rim case. For a nonellipsoid
**\(H_1\) must change sign at least six times**. In fact choose
\(a=0,b=1\) with the origin inside the disk to see first that
it changes sign at least four times. If there are just four
strict sign runs in cyclic order, choose one point in each
separating closed zero gap (possibly a single point). Such
gaps exist by continuity, grouping consecutive nonzero values
of the same sign and taking the closed interval from the last
limit of one sign to the first of the next. Choose two of
these four points whose tangent lines are nonparallel and
take their intersection P. This exterior point has exactly
two tangent lines to the strictly convex oval, namely the
two limiting rays of the cone of the oval from P. At both
contacts \((P-p)\cdot u\) has a simple zero by nonzero
curvature, and these are its only zeros. Consequently
\((P-p)\cdot r\) would change sign only twice, contrary to (4).
This argument, sharpened in independent review, counts alternating
strict values and does not require isolated zeros. Analyticity
is used only to propagate an arc identity when needed.

The alternating contacts strengthen the two conditional
criteria of the source note. Its additional star-shaped-hole
conclusion uses only an outer support plane, since the dilation
about a point in that hole is nonpositive on the inner curve
and strictly positive on the outer curve. I find this consistent
with the same maximum principle. These arguments do not prove
that the rim has positive curvature in general, nor that one
of the functions in (4) fails to oscillate for a physical body.
