> **Release v0.3.0 note.** Candidate proof note: exterior paths and exterior balls for nonpositive load at arbitrary tilt.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# Universal exterior John paths for nonpositive load

30 December 2026. Assume the two full laws on a bounded connected
Lipschitz body and \(c\le0\). This uses the [linear estimate](lipschitz_gap.md).
No regularity of the projected rim or sign of the obstacle is
assumed. The constants are independent of the body, its Lipschitz
character, tilt and load.

## 1. Statement

Let \(E=\mathbb R^3\setminus\bar\Omega\) and
\(\delta(X)=\mathrm{dist}(X,\bar\Omega)\). There is a numerical
\(\kappa>0\) such that from **every** \(X_0\in\overline E\)
there is a 1-Lipschitz path \(X:[0,\infty)\to\mathbb R^3\)
with
\[
   X(0)=X_0,\qquad
   \delta(X(t))\ge\kappa(\delta(X_0)+t)\quad(t\ge0).            \tag{1}
\]
It goes to infinity in \(E\) and its clearance is at least
\(\kappa\) times the length traveled. In particular every
\(B(X_0,r)\) contains an exterior ball of radius \(\kappa r/2\).

For example, let \(\Lambda\) be a bounded open planar set whose
entire side \(\partial\Lambda\times[l-h,l+h]\) lies in \(\Omega\).
If \(\Lambda\times\{l\}\) meets \(\overline E\), then
\[
 \boxed{\quad h\le\kappa^{-1}
       \sup_{p\in\Lambda}\operatorname{dist}(p,\partial\Lambda)
       \le\kappa^{-1}\sqrt{|\Lambda|/\pi}.\quad}                \tag{2}
\]
Indeed start (1) in this midsection. Until time \(h\) the path
cannot reach the top or bottom, and it cannot cross the material
side. Its clearance is at most the planar distance to that side.
Let \(t\uparrow h\). This application works for any orientation
relative to the load. For loops enclosing a projected hole it
strengthens the [long loop bound](long_loop.md).

## 2. Harmonic weight and quadratic growth

In centroid coordinates write
\[
 \begin{gathered}
 V=A\cdot X-N_e,\quad P=V_e,\quad q=P-|\nabla V|^2,\quad
 \gamma=-c,\quad d=P+\gamma,\\
 \Phi=Q-\mathcal H_{ee}+cN,\qquad U=\Phi-V^2/2 .
 \end{gathered}
\]
In \(E\), \(V,d\) are harmonic, \(P>0\), \(|\nabla V|^2\le P\),
\(\Delta\Phi=d\) and \(0<\Delta U=q+\gamma\le d\).
We need the bound
\[
             |\Phi|\le C_0\,\delta^2d \qquad\text{in } E .      \tag{3}
\]
Here are details to avoid any boundary trace assumption on \(P\).
For \(\varepsilon>0\) maximize
\((\pm V-\varepsilon)/(\delta\sqrt P)\) in \(E\). The limsup
at infinity is at most one by \(|A|^2<a=P(\infty)\).
Near the body the numerator is negative. At a positive attained
maximum \(M\), fix a nearest point \(Y\) and replace \(\delta\)
locally by \(r=|X-Y|\). The smooth majorant \(M r\sqrt P\)
touches \(\pm V-\varepsilon\) from above.
With \(n=\nabla r,\ b=(r/2)\nabla\log P\), gradient and
Laplacian comparison give
\[
          M|n+b|\le1,\qquad 2+2n\cdot b-|b|^2\ge0 .
\]
Hence \(|b-n|\le\sqrt3\), so \(M\le2+\sqrt3\).
Passing to zero gives
\[
                   |V|\le(2+\sqrt3)\delta\sqrt P .              \tag{4}
\]

For \(U\) apply the principal's distance comparison with the
harmonic majorant \(d\). The linear estimate gives
\(|\nabla U|\le C\delta(q+\gamma)\le C\delta d\).
At a positive attained maximum \(M\) of
\((\pm U-\varepsilon)/(\delta^2d)\) fix a nearest point as
before. Gradient and Laplacian comparison give
\[
 M(2d+r d_r)\le C d,\qquad
 -d\le\pm\Delta U\le M(6d+4r d_r)\le(4C-2M)d .
\]
This bounds \(M\). The limsup at infinity is at most \(C/2\)
by integrating the gradient bound along exterior rays, using
\(\delta(X)/|X|\to1\) and \(d(X)\to a+\gamma>0\) uniformly.
Near the body the numerator is negative by clamping.
Taking \(\varepsilon\) to zero gives \(|U|\le C'\delta^2d\).
Together with (4) this proves (3).

## 3. A geometric lemma

The remaining argument uses just a domain \(E\subsetneq\mathbb R^3\),
its distance \(\delta\) to the complement, a positive harmonic
function \(d\), and a smooth function \(\Phi\) with
\(\Delta\Phi=d\) and (3). The constants below depend only on \(C_0\).
The argument also explains why a hypothetical negative well does
not obstruct the construction.

First suppose \(\Phi(X)>0\) and put \(b=\Phi/d\).
Choose \(\sigma>0\) with \(\sigma\sqrt{C_0}\le1/2\).
At \(X\) take the sphere of radius
\(r=\sigma\sqrt{b(X)}\le\delta(X)/2\). Its normalized means satisfy
\[
     \fint_{\partial B(X,r)}d=d(X),\qquad
     \fint_{\partial B(X,r)}\Phi=\Phi(X)+r^2d(X)/6 .
\]
The second equality follows from the divergence theorem and
integration in the radius. Hence some \(X'\) on the sphere satisfies
\[
          b(X')\ge(1+\sigma^2/6)b(X).
\]
Iterate. The successive step lengths \(r_j\) grow by a factor
at least \(\lambda=\sqrt{1+\sigma^2/6}>1\). Along the segment
from \(X_j\) to \(X_{j+1}\), the clearance is at least \(r_j\),
and the arclength through that segment is at most
\(r_j/(1-\lambda^{-1})\). The resulting infinite polygonal path
has \(\delta(X(t))\ge (1-\lambda^{-1})t\) in arclength.
Together with \(\delta(X(t))\ge\delta(X_0)-t\) this gives (1)
with a smaller constant. Only vertices need have positive \(\Phi\).

## 4. Reaching a positive point uniformly

Fix now an arbitrary starting point in \(E\). By translation,
length scaling by its clearance, and division by the initial
value of \(d\), normalize it to \(0\) with
\(\delta(0)=d(0)=1\). Divide \(\Phi\) by the initial value of
\(d\) times the squared initial clearance, preserving (3) and
the equation. We claim that there are \(R>2\) and \(0<\eta<1/16\)
depending only on \(C_0\) for which the component of
\[
                  B_{R+1}\cap\{\delta>\eta\}
\]
containing zero has a point with \(\Phi>0\). Here and below
unmarked balls are centered at zero.

Suppose the contrary on this component for parameters to be
fixed below, so \(w=-\Phi\ge0,\ -\Delta w=d\), and \(w(0)\le C_0\).
For \(4\eta\le\epsilon\le1/8\) take the components containing zero
\[
          D=B_R\cap\{\delta>\epsilon\},\qquad
          D'=B_{R+1}\cap\{\delta>\epsilon/2\}.
\]
In this notation only the indicated components are retained.
They lie in the component under consideration and
\(\overline D\subset D'\). All their boundary points have exterior
tangent balls, using a nearest point of \(E^c\) at a distance
level. Thus the classical continuous Dirichlet problem is regular
there. Let \(H\) be harmonic on \(D\) with continuous boundary
data \(\max(0,2-\delta/\epsilon)\), valued in \([0,1]\).

### 4.1. A lower bound for the harmonic measure of the inner layer

By Harnack in \(B_1\), \(d\ge 2a_0>0\) on \(\overline B_{3/4}\)
for a numerical \(a_0\). On \(D\setminus\overline B_{1/2}\)
compare \(d\) with
\[
                a_0(|Y|^{-1}-R^{-1}-2H).
\]
On the inner sphere the expression is at most \(2a_0\).
At \(\delta=\epsilon\) it is nonpositive, as it is on the
outer sphere. This gives on \(D\cap B_{R/2}\)
\[
             d\ge a_0/R-2a_0 H .                              \tag{5}
\]
Put \(L=R/2\). The function \(S=(2L^2-|Y|^2)\sqrt H\) on
\(D\cap B_L\) satisfies
\[
 \begin{aligned}
 -\Delta S&=6\sqrt H+2Y\cdot\nabla H/\sqrt H
      +(2L^2-|Y|^2)|\nabla H|^2/(4H^{3/2})\\
 &\ge \left(6-\frac{4|Y|^2}{2L^2-|Y|^2}\right)\sqrt H
 \ge 2H.
 \end{aligned}
\]
This is completion of a square. If \(H\equiv0\) the final
inequality is immediate. Compare \(w\) there with
\[
             a_0(L^2-|Y|^2)/(6R)-a_0 S .
\]
The comparison function is nonpositive on the boundary, since
\(H=1\) at the inner distance level, and its negative Laplacian
is at most (5). Consequently
\[
       C_0\ge w(0)\ge a_0R/24-(a_0R^2/2)\sqrt{H(0)} .
\]
Fix \(R>2\) large enough that \(C_0\le a_0R/48\). Then for
every allowed \(\epsilon\) we have
\[
                        H(0)\ge 1/(24 R)^2 .                  \tag{6}
\]

### 4.2. The inner layer must occupy a fixed volume

Let \(G\) be the positive Dirichlet Green kernel of \(-\Delta\)
on \(D'\), symmetric in its two variables. On \(\partial B_{1/2}\)
we have \(w\ge c_1>0\) by comparison on \(B_{3/4}\) with
\((a_0/3)((3/4)^2-|Y|^2)\). The free-space upper bound
\(G(0,Y)\le1/(4\pi|Y|)\) and comparison on \(D'\setminus
\overline B_{1/2}\) imply
\[
                        w(Y)\ge c_2 G(0,Y) .                   \tag{7}
\]
All constants \(c_i>0\) in this paragraph are numerical.

Cover the portion of \(\partial D\) with
\(\epsilon\le\delta\le2\epsilon\) by balls of radius
\(\epsilon/16\) centered on a maximal \(\epsilon/16\)-separated
subset of this portion. Disjointize the cover into Borel patches.
Let \(N\) be their number, \(p_i\) their harmonic measures in
\(D\) seen from zero. Then \(H(0)\le\sum_i p_i\). By packing
disjoint balls of radius \(\epsilon/32\),
\[
  N\epsilon^3\le C\,
  \big|B_{R+1}\cap\{\epsilon/2<\delta<3\epsilon\}\big| .
                                                               \tag{8}
\]
Fix any \(Y\) in patch \(i\). The entire ball
\(B(Y,\epsilon/2)\) lies in \(D'\). Green comparison with this
ball gives \(G(Z,Y)\ge c_3/\epsilon\) throughout the patch
since its diameter is at most \(\epsilon/8\). Truncate this
kernel from above at \(c_3/\epsilon\). The resulting continuous
superharmonic function of \(Z\) dominates its harmonic extension
from \(\partial D\), giving \(G(0,Y)\ge c_3 p_i/\epsilon\).
Together with (3), (7) and \(\delta(Y)\le2\epsilon\), this yields
\[
            d(Y)\ge \frac{c_4 p_i}{C_0\epsilon^3}
                        \qquad(Y\text{ in patch }i).
\]
Integrate against harmonic measure and use \(d(0)=1\).
By Cauchy and (8),
\[
 H(0)^2\le N\sum_i p_i^2
    \le C C_0\,\big|B_{R+1}\cap\{\epsilon/2<\delta<3\epsilon\}\big|.
                                                               \tag{9}
\]

Choose \(\epsilon=8^{-j}\) for \(j=1,2,\ldots\) as long as
\(\epsilon\ge4\eta\). The layers in (9) are disjoint. By
(6)–(9) their number is at most \(C C_0 R^7\). Choose
\(\eta\) small enough that there are more than this many.
The contradiction proves uniform access to a positive point.

## 5. From access to paths

In the normalized component, join zero continuously to a positive
point. Cover the image by balls of radius \(\eta/8\) at a maximal
\(\eta/8\)-separated subset. The number of balls is bounded by
\(C(R/\eta)^3\) by packing. Connecting centers along a simple chain
of overlapping closed balls and adding the two endpoints gives
a polygonal path of length at most \(C R^3/\eta^2\), with clearance
at least \(\eta/2\). Concatenate the path of Section 3 from the
last point. On the initial part the clearance controls a fixed
multiple of one plus arclength. On the tail it controls a fixed
multiple of \(\eta/2\) plus the tail arclength, which also controls
a fixed multiple of one plus the total arclength. Undoing the
normalization proves (1) from all interior points of \(E\).

For boundary starts pass to a locally uniform limit of such paths
from exterior points converging to the desired point. The common
Lipschitz bound and continuity of \(\delta\) preserve (1).
In particular the limiting path stays in \(E\) for positive time.

## 6. Separating surfaces and limits

Here are consequences using only (1). The arguments also apply
to a compact set \(K\) whose complement has (1), with
\(\delta=\operatorname{dist}(\,\cdot\,,K)\).

* If a closed barrier in \(\{\delta\le r\}\) separates a point
  of \(E\) from infinity in \(E\), that point lies within
  \(r/\kappa\) of the barrier. Indeed the path hits it before
  time \(r/\kappa\). In particular every point of any bounded
  component of \(\{\delta>r\}\) lies in \(\{\delta\le r/\kappa\}\).
* In any bounded tube with sides in \(K\) and two open ends,
  take an exterior point inside and follow (1) to its first exit.
  The path exits at one of the ends. Every transverse planar
  section between the starting height and that end has a point
  of clearance at least \(\kappa\) times its height change,
  since this is a lower bound for \(\kappa t\) at the crossing.
  Here the ends are on parallel planes and sections are parallel
  to them. This gives a restriction along an entire direction
  of escape, even for tubes of varying cross section.
* A Hausdorff limit of nonempty compact bodies in a fixed ball
  with (1) has (1) on its exterior. Indeed distance functions
  converge uniformly. Each point of the limiting exterior is
  eventually exterior, so pass to a limit of paths there and
  use the boundary argument of Section 5. The complement of
  the limit is connected since each point escapes to the
  connected region outside a common large ball. If two such
  compact sets \(K_1,K_2\) have Hausdorff distance \(s>0\),
  their boundaries have Hausdorff distance at most \(2s/\kappa\)
  after decreasing \(\kappa\) to be at most one. Indeed a point
  of \(\partial K_1\) outside \(K_2\) is within \(s\) of its
  boundary. If it is in \(K_2\), start (1) for \(K_1\) there
  and reach distance \(2s\) from \(K_1\) by time \(2s/\kappa\),
  hence leave \(K_2\). Reverse the roles for the other direction.

There are universal \(C,\beta>0\) for which
\[
 \big|B(X,R)\cap\{\operatorname{dist}(\,\cdot\,,\partial K)<s\}\big|
        \le C R^3(s/R)^\beta,\qquad 0<s<R .                   \tag{10}
\]
To see this, subdivide a cube of side \(b\) into \(m^3\) equal
cubes for a fixed sufficiently large dyadic \(m\). If the central
half cube misses \(\partial K\), some closed child misses it.
Otherwise take a boundary point in that central cube. The ball
about it of radius \(b/4\) has an exterior ball of radius
\(\kappa b/8\) by (1), again containing an entire closed child.
Iterating leaves at most \((m^3-1)^j\) children touching the
boundary at depth \(j\). Start with a cube of side \(4R\) about
\(X\), stop at side comparable to \(s\), and enlarge the surviving
cubes by \(s\) to get (10) with
\(\beta=3-\log(m^3-1)/\log m\).

Consequently if \(K_1,K_2\) lie in a fixed ball of radius \(R\),
\[
      |K_1\mathbin{\triangle}K_2|\le C R^3 (s/R)^\beta .
\]
Indeed each point of the difference is outside one set and
within \(s\) of its boundary. In particular bounded sequences
of these bodies have subsequences converging both in Hausdorff
distance of closures and in \(L^1\) of indicators. For Hausdorff
compactness one can extract uniformly convergent distance
functions on a common larger ball and use nearest points to
identify the limiting zero set. Boundary volume vanishes
uniformly in the sense of (10), including for the limit.
This argument permits thin contacts of zero volume and does
not prove smoothness of the limit or simple connectivity.

## 7. Quantitative bounds for the fields

Return to the full laws and suppose the body lies in a ball
of radius \(R\). Put \(\rho_0=|\Omega|/R^3\). At each exterior
point we have, with universal \(c_*>0,\alpha>0\),
\[
        P\ge q\ge c_* \rho_0\min(1,\delta/R)^\alpha .           \tag{11}
\]
Indeed the normalized Fourier measure of the body is
\(|\widehat\chi(\xi)|^2 d\xi/|\Omega|\) in the unitary convention,
and \(A\) is the average of \(\theta_e\theta\) there, with
\(\theta=\xi/|\xi|\). Thus \(q_\infty=a-|A|^2\) is the average
of \(|\theta_e\theta-A|^2\). On \(|\xi|\le1/(2R)\) the Fourier
modulus is at least \(c_*|\Omega|\) by translating the containing
ball to the origin and taking real parts. The spherical mean of
\(|\theta_e\theta-A|^2\) is at least the spherical variance
\(1/3-1/9=2/9\). Hence \(q_\infty\ge c_*\rho_0\).
For \(\delta\ge C R\) the far kernel bound
\(|\nabla V-A|\le C'|\Omega|/\delta^3\) gives the same lower
bound for \(q\) up to constants, taking \(C\) sufficiently large.

At each exterior \(X\), \(q\) is touched from above by the
positive harmonic function of \(Y\)
\[
       P(Y)-2\nabla V(X)\cdot\nabla V(Y)+|\nabla V(X)|^2 .
\]
Consequently \(|\nabla\log q(X)|\le3/\delta(X)\) by the ball
gradient estimate. Integrate along (1) until time \(CR/\kappa\).
The total logarithmic loss is at most
\((3/\kappa)\log(1+CR/(\kappa\delta(X)))\), proving (11)
with \(\alpha=3/\kappa\).

There is also quantitative positivity near each exterior point.
For \(X\in E\) with \(r=\delta(X)\), some ball of radius \(c_*r\)
inside \(E\cap B(X,Cr)\) satisfies throughout
\[
                         \Phi\ge c_* r^2 d(X).                 \tag{12}
\]
Indeed the access path in Section 5 reaches a positive vertex
of clearance at least \(\eta r\). At this vertex apply the
spherical means in Section 3 at radius \(\eta r/2\), obtaining
a point with \(\Phi/d\ge\eta^2r^2/24\). Its clearance is at
least \(\eta r/2\). The concatenated access path and this
segment have length \(O(r)\) and clearance at least \(c_*r\),
so \(d\) there is comparable to \(d(X)\) by Harnack. In a
smaller ball about the last point, (3), Harnack and the interior
Poisson gradient estimate give \(|\nabla\Phi|\le Crd(X)\).
This proves (12). In particular (1) from any boundary point,
applied for a sufficiently small fixed multiple of a given scale,
then (11)–(12), produce positive balls inside every boundary ball,
with a uniform lower bound depending on scale and volume fraction.
The argument leaves the sign of \(\Phi\) elsewhere open.
