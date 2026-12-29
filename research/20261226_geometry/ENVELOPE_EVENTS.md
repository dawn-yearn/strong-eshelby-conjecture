# Vertical envelopes with splitting intervals

> Selected AI-assisted working note. Not an independently verified proof. Unreleased dependencies are explicitly marked; the selection is not a complete proof archive. Original source SHA-256: `CC500009B3967DDB2A2208E6343E7D614E1D920FFD1C87C0436D21426640A683` (before public link formatting).

26 December 2026. This is a technical companion to the
envelope calculation *(unreleased working reference: `research/20261226_principal/envelope.md`)*. The argument
below allows more than one vertical gap. The parameter increases in the
direction in which gaps shrink and split. It gives energy and level
identities, not a sign for the remaining tilt term.

## 1. Setup and results

Write $x=(p,z)\in\mathbb R^2\times\mathbb R$, $e=e_3$,
$N=N\chi_\Omega$, $F=N_z$, $a=F_z|_\Omega$, $V=|\Omega|$ and
$J=\int_\Omega xx^\top$ at the volume centroid. Assume the first field
condition only, with the Lipschitz and connectedness hypotheses of
[the question](../../RESEARCH_PROGRESS.md). We use the vertical lemma *(unreleased working reference: `research/20261226_bifurcation/vertical.md`)*.
In particular $F$ is globally Lipschitz, $F_z\le a$ weakly with
$0<a<1$, the closed vertical sections of $\overline\Omega$ are intervals
when nonempty, and $F$ is affine in $\Omega$. The Newtonian potential is
$C^1$ with bounded first derivatives by its locally integrable gradient
kernel. It is real analytic off $\partial\Omega$.

For $0<t\le a$ let
$$
 u_t=\operatorname{conc}_z(N-t z^2/2)+t z^2/2,\qquad
 F_t=\partial_z u_t,\qquad D_t=\{u_t>N\},\qquad \rho_t=\Delta u_t .
$$
Here $\operatorname{conc}_z$ takes the least concave majorant on each
vertical line. A gap means a connected interval $(l,r)$ in the section of
$D_t$. Put $m=(l+r)/2$, $h=(r-l)/2$, and $P_t=(h^2-(z-m)^2)/2$ there,
zero off all gaps. Let
$$
 I(t)=\int P_t\,dx,\qquad S(t)=2\int_t^a I(s)\,ds .
$$

For a polynomial $\phi(p,z)$ choose $H$ polynomial with $\partial_z H=\phi$.
Let $\bar H_t$ denote the average of $H(p,\cdot)$ on the gap containing
$z$, and put $\bar H_t=H$ at points outside the gaps. Define
$$
 G^\phi_{[u,v]}=\int_u^v (H-\bar H_t)\,dt,\qquad 0<u<v\le a.
$$
The notation $u,v$ for numerical endpoints of an interval is independent
of the envelope $u_t$. Thus $G^1_{[u,v]}=F_v-F_u$, and the three linear
tests $\phi=x_i$ give exactly the proposed affine trial increments.

We prove the following formulas. The layer measure $\rho_t$ is
nonnegative and compactly supported, with
$$
 \int d\rho_t=V,\quad \int x\,d\rho_t=0,\quad
 \int xx^\top d\rho_t=J_t=J+S(t)I_3. \tag{1}
$$
Disjoint increments of the affine tests, including constants, are mutually
orthogonal in the homogeneous Dirichlet inner product. In particular
$\langle F_t,F_s\rangle=\min(t,s)V$.
There is a positive event measure $d\mathfrak M=dt\,d\mathfrak M_t$
on the level, horizontal point and triples $l\le b\le r$, $l<r$.
Here $b$ denotes a splitting or erosion location, unrelated to $c$.
Associate to each triple the triangular probability $\lambda_{lbr}$ on
$[l,r]$ with mode $b$, allowing a mode at an endpoint. Its mean and variance
are
$$
 B_z=(l+b+r)/3,\qquad
 \sigma^2=\frac{(r-l)^2+(b-l)^2+(r-b)^2}{36},\qquad B=(p,B_z).
$$
Then
$$
 \begin{aligned}
 dt\,d\rho_t(p,z)&=\int d\lambda_{lbr}(z)\,d\mathfrak M(t,p,l,b,r),\\
 L(t)&=\int B B^\top d\mathfrak M_t=J_t-C(t)ee^\top,\qquad
 C(t)=\int\sigma^2d\mathfrak M_t,\\
 \langle G^{x_i}_{[u,v]},G^{x_j}_{[u,v]}\rangle
 &=\int_u^v L_{ij}(t)\,dt . \tag{2}
 \end{aligned}
$$
The first line is an identity against tests in $(t,p,z)$, integrating
out all latent event variables. A vector $Z$ on the events satisfies
$$
 \int Z B^\top d\mathfrak M_t=I(t) I_3,\qquad
 |Z|^2 d\mathfrak M\ \text{projected to the time axis}\ \le -dI(t). \tag{3}
$$
Here $I(t)$ is nonincreasing and $-dI$ is its nonnegative Stieltjes
measure. In particular $L(t)>0$ for a.e. $0<t<a$ and
$$
 d(1/I)\ \ge\ \operatorname{tr}L^{-1}\,dt.
$$
On the absolutely continuous part the excess is at least
$I(t)^{-2}\int|Z-I(t)L^{-1}B|^2\,d\mathfrak M_t$.
The nonnegative singular part of the speed loss must be retained if any.
With no splits $C=2D/3$ in the notation of the smooth calculation.
In general the correct effective replacement for $D$ in that algebra is
$3C/2$. Nothing here asserts $3C/2$ equals the conditional variance
$(e^\top J_t^{-1}e)^{-1}$.

## 2. Elementary properties and strict nesting

The envelope is the supremum of
$$
 (1-\theta)N(x-\theta d e)+\theta N(x+(1-\theta)d e)
             -t\theta(1-\theta)d^2/2,\quad 0\le\theta\le1,\quad d\ge0 .
 \tag{4}
$$
The formula follows by taking convex combinations on a line with fixed
barycenter. Three or more distinct atoms can be reduced to two without
decreasing the value, by varying weights subject to the two affine
constraints. The original function minus the quadratic tends to minus
infinity quadratically, so at a strict gap a maximal chord exists. In
fact the endpoints of any strictly improving maximizing sequence of
values bounded away from the contact value stay bounded: an escaping
endpoint forces the other to approach $x$, or the quadratic penalty diverges.
On each gap the majorant of the subtracted function is affine, with endpoint
contacts and tangencies. At every contact differentiability follows by placing
the differentiable original function below the concave majorant. This also
gives $C^1$ regularity on the line. The entire construction is continuous in
space by the uniform spatial Lipschitz bound in (4).

Each competitor in (4) is subharmonic on $\mathbb R^3$. The continuous
supremum is subharmonic by the submean inequality, so $\rho_t$ is a positive
measure even where a maximizing chord changes. Since $N_{zz}\le a$,
$u_a=N$. For $t<a$ the gap set contains $\Omega$ because the subtracted
function is strictly convex on short interior vertical segments.
The support of $\rho_t$ lies in $\overline D_t$ for $t<a$.

All gaps for $t\ge t_0>0$ lie in a fixed ball. More precisely,
$D_t\subset B(0,Ct^{-1/3})$ after increasing the constant as needed.
Indeed on a gap of length $d$ the interpolation at a point in its middle
half with $|z|\ge d/4$ gives $-N\ge c_0 t d^2$ there, since $N\le0$.
The bound $|N(x)|\le C/(1+|x|)$ gives $d\le Ct^{-1/3}$.
A gap contains a point where the weak second vertical derivative exceeds
$t$ on a set of positive line measure, since otherwise the subtracted
function would be concave throughout the gap. On distant lines one has
$|N_{zz}|\le C|x|^{-3}$. This proves the radius bound. In particular
$u_t-N$ is compactly supported and $S(t)\le Ct^{-2/3}$ by (4),
$0\ge u_t\ge N$ and (1) once the time derivative below is used.

For $0<s<t<a$ one has
$$
 \overline D_t\subset D_s\quad\text{except possibly on a fixed
 $\mathcal H^2$-null subset of $\partial\Omega$}. \tag{5}
$$
At a point in the closure take limits of its witnessing gap chords.
A limiting chord of positive length gives strict improvement at the lower
level at all its interior points. Even its endpoints become strict gaps:
at the lower level the secant and the derivative at an endpoint no longer
agree, impossible at a contact of a differentiable function with its
concave majorant lying above this secant. If the chord lengths collapse at
a point off $\overline\Omega$, the secant equality for $F$ gives
$F_z=t$ there, so at $s$ there is strict local convexity. In $\Omega$ the
claim is immediate. Finally at any boundary point where the Lipschitz
graph is differentiable, either a vertical ray enters $\Omega$ on a short
segment or the vertical direction is tangent. In the first case affine
equality of $F$ on the segment gives the strictly wrong one-sided tangent
inequality for a contact at $s<a$. In the second case points displaced
vertically by $\delta$ have distance $o(|\delta|)$ to $\overline\Omega$,
so the Lipschitz bound for $F$ gives the vertical expansion with derivative
$a$ at the point. Again contact is impossible. This proves (5) and also
the same inclusion with $\overline\Omega$ on its left for every $s<a$.
By testing $\rho_t=\Delta u_t$ on cutoffs in twice a ball, the uniform
Lipschitz estimate gives $\rho_t(B(x,d))\le C d^2$. Thus the exceptional
set is $\rho_t$-null and its horizontal projection has zero area.

On a gap the vertical slope of the majorant is the secant slope.
More generally the slope of a least concave majorant of a differentiable
function $f$ at $z$ is
$$
 \inf_{\alpha\le z}\sup_{\beta\ge z}
 \frac{f(\beta)-f(\alpha)}{\beta-\alpha},
$$
using the derivative for a zero interval. To see this, choose $\alpha$
equal to the left contact and use the supporting line for the upper bound.
Choosing $\beta$ equal to the right contact gives the lower bound for every
$\alpha$. At a contact take both choices equal to $z$. The formula gives
uniform horizontal Lipschitz continuity of $F_t$ from that of $F$.
Vertically $F_t$ has the same Lipschitz bound enlarged by $a$ since it
agrees with $F$ on the contacts and is affine of slope $t$ on each gap.

The envelope and its slope are locally Lipschitz in $t$ uniformly in space.
For the slope estimate, compare the supporting chord with left endpoint at
one level and right endpoint at the other in the minimax formula. On the
common bounded support the slopes of the subtracted parabolas differ by at
most a constant times the level difference. The same support bound and
(4) apply to the function itself. At almost every time for fixed $x$,
$$
 \dot u_t=-P_t,\qquad \dot F_t=z-m
 \quad\text{on gaps},\qquad
 \dot u_t=\dot F_t=0\quad\text{off gaps}. \tag{6}
$$
For the first identity use the maximum of affine functions of $t$ in (4).
For the second, on any compact subinterval of a gap at time $t$ the
subtracted majorant is affine for nearby levels. One can differentiate
its slope by taking differences of values at two points in that subinterval.
Apply the first identity there, using a countable dense family of test
points, and note that at a contact both functions stay fixed for later times.
Equation (1) now follows by distributional integration by parts against
$1,X_i,X_iX_j$ with cutoffs and $u_t-N=\int_t^a P_s ds$.

## 3. Test regularity and pairings

On every compact positive level window the two time functions
$v=\dot F_t$ and $\xi=\dot u_t$ have uniformly bounded variation for fixed
$x$, using (6) as representatives. The containing intervals are nested
and their endpoints monotone, with the singleton $\{z\}$ after exit.
The quantities $m=z-v$ and $h^2=v^2-2\xi$ determine every polynomial
average $\bar H_t$ by polynomial expressions in $p,m,h^2$.
Thus $G^\phi_{[u,v]}$ is compactly supported and Lipschitz in space,
uniformly for endpoints in the window. Indeed, subtract the polynomial
expressions at two nearby points. The difference is a sum of coordinate
differences times bounded functions and differences of $\dot F_t$ and
$\dot u_t$ times functions uniformly bounded in variation. Integrate by
parts in time in the latter terms and use the spatial Lipschitz estimates
on $F_t,u_t$. The argument is local in bounded space, with the support
bound taking care of infinity. The fields are weakly continuous in their
time endpoints in the Dirichlet space by the uniform bounds and continuity
of the time integrals.

On each gap of $D_v$ the function $G^\phi_{[u,v]}-(v-u)H$ is constant
in $z$. On that open set its horizontal derivatives are likewise constant
along the interval, in the a.e. sense by local rectangles. A subsequent
increment $G^\psi_{[s,t]}$, $v<s<t$, has zero integral on each such gap,
by nesting and the definition by averages. The same is true for each of
its first spatial derivatives, for a.e. $p$. In fact by (5) the endpoints
of the earlier gap are off $\overline D_s$ for a.e. $p$, so there are
neighborhoods where the subsequent increment vanishes. On a small
horizontal neighborhood one can integrate the subsequent increment
between the two fixed endpoint heights and obtain zero there, since only
whole later gaps contribute. Differentiate this identity in $p$. One
can equally use rational cuts in the two zero neighborhoods, so the
exceptional horizontal sets in the differentiation form a countable union
of null sets. Integration of the vertical derivative is immediate.

Consequently for affine $\phi$, the Dirichlet pairing of the earlier
increment with the later one vanishes. The constant-in-$z$ correction
to its gradient pairs to zero, and the remaining part is handled by
integrating $\nabla H$ by parts, since $\Delta H$ is constant if the
standard primitive is chosen. The same orthogonality holds with $F_v$
in the earlier position for arbitrary polynomial $\psi$, since its gradient
is constant on each vertical gap. Weak continuity removes strict separation
of the time intervals. For affine $\phi$ this orthogonality also implies
strong continuity by expressing the squared norm of any initial segment
as its inner product with the entire increment on a fixed window.

For $v<s$ one has
$$
 \langle F_s,G^\phi_{[u,v]}\rangle=(v-u)\int\phi\,d\rho_s . \tag{7}
$$
Indeed $\Delta F_s=\partial_z\rho_s$ and the vertical derivative of the
test is $(v-u)\phi$ on $D_v$. Mollify that test: its vertical derivatives
are uniformly bounded and converge to the stated continuous function
on the open set $D_v$, which carries the measure by (5). This proves
(7), including $s=a$ using $\rho_a=\chi_\Omega$. Weak continuity at the
upper endpoint yields (7) also at $s=v$. In particular
$$
 \langle F_v-F_u,G^\phi_{[u,v]}\rangle
 =(v-u)\int\phi\,d\rho_v . \tag{8}
$$
The same testing with $F_u$ gives $\langle F_s,F_u\rangle=uV$ for $s>u$,
and by weak continuity also for $s=u$.

## 4. Geometry on almost every vertical line

We give details of time differentiation to account for hidden contributions
when a previously single gap splits. Work first on a closed window
$[u,v]\subset(0,a)$, slightly enlarged within $(0,a)$ when needed.

Write $\tau(x)=\sup\{t:x\in D_t\}$ with zero for the empty set.
One has $D_t=\{\tau>t\}$. The threshold is the positive part of
$$
 \sup_{d_-,d_+>0}\frac{2}{d_-+d_+}
 \left(\frac{N(x+d_+e)-N(x)}{d_+}
      -\frac{N(x)-N(x-d_-e)}{d_-}\right).
$$
It is locally Lipschitz on the exterior. For short intervals use the
smoothness of $F$ there. If the full length is bounded below, each
individual secant slope is a vertical average of the globally Lipschitz
$F$, giving a common bound for the Lipschitz constants. For almost every
$p$ the compact line portion under consideration has all points of
$\overline\Omega$ in the gap set at the upper end of the enlarged window,
by (5). Openness, compactness and the radius bound therefore imply, near
that $p$, uniform Lipschitz continuity of $\tau$ clipped to the enlarged
window, including in $p$. Here the clipped function is constant near all
the relevant points of $\overline\Omega$.

At fixed such $p$ all gap endpoints in the window stay in compact subsets
of the smooth exterior. On each exterior ray of the line $F_z$ is analytic
and nonconstant. Constancy would give zero by decay, then $N$ would vanish
on a tail, impossible. Thus the zeros of $F_{zz}$ on compact exterior
portions are finite. The vertical line meets $\overline\Omega$ in at most
one closed interval. If it does, place this interval in a slightly longer
open interval with closure still in a single gap at the upper end of the
enlarged window. On the remaining compact portions there are finitely
many monotonicity intervals of $F_z$. Every gap at every time in the
window contains one of a fixed finite set of witnesses. Use one point in
the protected interval, and on the remaining monotonicity intervals use
their endpoints where the maximum of $F_z$ is attained. In fact a gap
disjoint from the protected interval contains some point with $F_z>t$,
and moving toward the corresponding maximizing endpoint stays in
$\{F_z>t\}\subset D_t$ (or reaches the protected gap). Endpoints outside
the large support ball cannot be needed.

The nested gap partition can therefore split and lose intervals only
finitely many times on this line in the window. No positive-length part
can be lost at once. Otherwise the limiting majorizing secant on an old
interval would contact the original subtracted function on a segment or
on infinitely many points with accumulation on the compact exterior
contact set. Analyticity excludes this, as it would make $F_z$ constant
there. The old gap thus splits into finitely many subintervals covering
it apart from finitely many contacts, or shrinks continuously to a point.

Away from these events, the gap endpoints vary continuously and are smooth
except at finitely many additional times on the line. Indeed, at a
contact of $N-tz^2/2$ with a supporting line, $F_z\le t$. Equality forces
$F_{zz}=0$ by the upper contact, giving only finitely many exceptional
values. At strict endpoints the tangent secant equations have invertible
endpoint Jacobian: differentiating the secant slope with respect to
either endpoint gives zero at a tangent chord. Implicit differentiation
on a persisting interval gives, for $j=l,r$,
$$
 \dot l=\frac{h}{t-F_z(l)},\quad
 \dot r=-\frac{h}{t-F_z(r)},\qquad
 \nabla_p j=\frac{\nabla_p F(j)-\overline{\nabla_p F}}{t-F_z(j)} . \tag{9}
$$
Here and below omitted arguments are $p$, and all bars refer to the
current interval. Persistence under small horizontal changes follows by
squeezing the perturbed gap between those at nearby levels on the original
line, using the clipped threshold bound. In particular, at regular times
$$
 \nabla F_t=\overline{\nabla F}
$$
on each gap, by differentiating the secant formula, and it is $\nabla F$
off the gaps up to null sets. Thus this gradient is a conditional average
on nested vertical interval partitions.

At a split time $s=\sigma(p)$, choose rational heights in two distinct
children. The threshold at which they separate locally is the minimum of
the clipped $\tau$ between the heights. These threshold functions are
locally Lipschitz in $p$. At a.e. $p$ all of them are differentiable,
and any two having the same value have the same differential there.
This uses only countably many rational pairs and that the differential
of a Lipschitz function vanishes a.e. on its zero set. One may use a
countable cover of the good horizontal neighborhoods and rational
clipping endpoints. Thus simultaneous separations share one horizontal
time gradient $w=(\nabla_p\sigma,0)$, including the case $w=0$.

## 5. Why the gradient variation is given by jumps

For fixed $x$ outside a null set, consider $A^\phi_t(x)=
\nabla G^\phi_{[u,t]}(x)$. Its paths have representatives of bounded
variation in $t$. At ordinary times the derivative is obtained by
differentiating $H-\bar H_t$ in space, using (9). At an event the jump
(later minus earlier) is
$$
 \Delta A^\phi=(\bar H_{\rm new}-\bar H_{\rm old})\,w, \tag{10}
$$
where $w=\nabla\tau(x)$ at a regular exit from a shrinking interval,
and $w=(\nabla_p\sigma,0)$ at a split. The new average at an exit is
$H(x)$. A point in a child at a split uses that child's average.
For a.e. $z$ only regular exits and interior points of children need
to be considered. The excluded heights are the finitely many event
contacts, endpoints at degenerate levels, and collapsed intervals on
the line.

Here is a justification of differentiation across the events. On a
regular open time piece use the smooth endpoint derivatives. At a
regular exit the implicit endpoint formulas give the smooth time graph
$t=\tau(p,z)$ locally, so differentiation of the time integral gives
(10). The vertical derivative can also be read directly: before exit it
is $(t-u)\phi$ if the point starts in a gap, and after exit it is frozen
with the endpoint term in (10). At splits, the time does not depend on
the height inside a child.

For the horizontal derivative at a split, take the difference quotient
at $p+\epsilon d$ with $\epsilon>0$ and $d$ a coordinate direction.
The gap containing the fixed height is squeezed between the original
gaps at $t\pm C\epsilon$, using singleton conventions when necessary.
Consequently the absolute change of the integrand is bounded by
$C'\epsilon$ plus $C'$ times the variation of the two endpoints on
$[t-C\epsilon,t+C\epsilon]$. Off the $C\epsilon$-windows of the finitely
many jump times this bound permits passage to the differentiated integral.
More explicitly, first omit fixed small neighborhoods of all exceptional
times, where the formulas are smooth on the remaining compact pieces.
In the omitted neighborhoods, apart from the jump windows themselves, the
integral of the quotient is bounded by a constant times their lengths and
the non-atomic endpoint variations on slightly larger neighborhoods.
These bounds tend to zero with the neighborhood lengths.

Inside a split window write $t=s+\epsilon\lambda$. For
$\lambda\ne \nabla_p\sigma\cdot d$ the limiting perturbed interval is
the old interval if $\lambda<\nabla_p\sigma\cdot d$ and the new child
if $\lambda>\nabla_p\sigma\cdot d$. Indeed every compact interval inside
a child persists, and the connections between rational heights in different
children are decided by the differentiable separation thresholds just
described, all with the same first-order shift. The squeeze bound prevents
extension outside the limiting parent. Dominated convergence in the bounded
$\lambda$ window now yields the term
$(\bar H_{\rm new}-\bar H_{\rm old})\nabla_p\sigma\cdot d$.
The same argument applies at ordinary exits with their own time gradient.
This proves (10) and accounts for all variation. The pointwise argument
may first be applied at countably many fixed window endpoints and times
used for partitions. If a split occurs at such a fixed time on a set of
positive horizontal area, its time gradient is zero a.e. there and its
jump term consequently vanishes. Endpoints on an exiting graph have zero
volume at a fixed time.

For use under integrals the total variation has a square integrable bound
on the common bounded support. Write
$d_x=\min(1,\operatorname{dist}(x,\partial\Omega))>0$
and let $L=r-l$ be the length of the current interval. The oscillation
of $\nabla F$ along that interval is at most
$C\min(1,L/d_x)$ in the essential sense. For $L<d_x/2$ this is the
interior estimate on the bounded harmonic gradient in the exterior, or
constancy in $\Omega$. For larger lengths use boundedness.
From (9), $|\nabla_p j|\le C|\dot j|/\max(L,d_x)$.
Spatial derivatives of an interval average of a smooth function are bounded
by a constant times $1+|\nabla_p l|+|\nabla_p r|$ on the window.
At a split, take $\phi=1$ in (10) and compare the two limiting averages
of $\nabla F$ given by (9). There is an extreme child whose midpoint
differs from that of the parent by at least $L/4$. It follows that
$|w|\le C/\max(L,d_x)$, using the oscillation bound on the entire parent
containing $x$. For the child containing $x$, the difference of averages
of $H$ is bounded by $C(L_{\rm old}-L_{\rm new})$. The exit jump is
bounded by a constant using the same midpoint calculation with the singleton.
Thus the total variation is bounded by
$$
 C\left(1+\int_0^{L_{\max}}\frac{dL}{\max(L,d_x)}\right)
 \le C'\big(1+|\log d_x|\big).
$$
Here $L_{\max}$ is the fixed window bound on gap lengths, and constants
may depend on the polynomial and window. The square is integrable by the
$O(\delta)$ boundary layer volume of a bounded Lipschitz domain.

For partitions of a fixed compact window with mesh tending to zero, the
sum of products of increments of two such gradient paths therefore
converges after space integration to the integral of the sum of products
of their jumps. Pointwise this is the elementary quadratic variation
formula for functions of bounded variation, obtained by separating jumps
from continuous variation. The preceding bound gives dominated convergence.

## 6. Evaluating the variations

At an ordinary endpoint $b=l$ or $r$ let $w=\nabla\tau(p,b)$ and assign
the event mass
$$
 d\mathfrak M=h^2|w|^2|\dot b|\,dp\,dt
 =h(t-F_z(b))(1+|\nabla_p b|^2)\,dp\,dt . \tag{11}
$$
Indeed $w=(-\nabla_p b,1)/\dot b$ by (9), and the height integration at
exits is $dz=|\dot b|dt$ along the strictly monotone endpoint branches.
At a binary split of $(l,r)$ at $b$ assign
$$
 W(l,b,r)=\frac{(b-l)(r-b)(r-l)}4,\qquad
 d\mathfrak M=W(l,b,r)|w|^2\,dp\,\delta_{\sigma(p)}(dt). \tag{12}
$$
For a simultaneous split into several intervals, resolve it into successive
binary splits from left to right, all with the same $w$ and time. All
event data may be taken measurable. For example ordinary interval endpoints
are obtained by threshold tests on rational compact subintervals of the
open section, and jump times can be enumerated without repetition by the
countable rational-pair thresholds of Section 4 followed by their left
and right partitions. Integrands at exceptional horizontal points are
irrelevant.

The multiplier of an event for $\phi$ is
$$
 b_\phi=
 \frac{\bar H_{(b,r)}-\bar H_{(l,b)}}{(r-l)/2}
 =\int_l^r\phi(p,z)\,d\lambda_{lbr}(z).
$$
To verify the formula write $H$ as a vertical primitive. The resulting
probability density is
$2(z-l)/((r-l)(b-l))$ on $(l,b)$ and
$2(r-z)/((r-l)(r-b))$ on $(b,r)$.
At $b=l$ or $r$ omit the empty piece and take the limiting ratio.
In particular $b_1=1$ and $b_{x_i}=B_i$ as defined in Section 1.
The second moment gives the stated variance by elementary integration.
For an endpoint exit, (10) is $(b-m)b_\phi w$. For a binary split the
jump on either child is its midpoint change times $b_\phi w$.
The sum of child lengths times the squared changes of midpoint is $W$ in
(12). At a multiple split the changes of the conditional averages on
successive binary refinements are orthogonal in the vertical integral:
each has mean zero on the parent where the preceding ones are constant.
Thus for every pair of polynomials $\phi,\psi$, the integrated jump
products are exactly
$$
                 \int b_\phi b_\psi\,d\mathfrak M . \tag{13}
$$

Use $\phi=\psi=1$ in (13), and the norm and orthogonality of the
increments of $F_t$, to obtain the time marginal $Vdt$. Thus the
conditional measures of (2) exist. With one test equal to one and the
other arbitrary, equation (8) summed over partitions gives
$$
 \int_{u}^{v}\int b_\phi\,d\mathfrak M_t\,dt
   =\int_u^v\int\phi\,d\rho_t\,dt.
$$
The right-corner Riemann sums converge since $\rho_t$ varies weakly
continuously on the bounded support, by (4), positivity and fixed mass.
On a compact level window polynomials determine finite measures by uniform
approximation. This proves the first line of (2) in the indicated weak
sense. For two affine tests, orthogonality makes the sum of covariations
equal to the Dirichlet product of the full increments. Formula (13) and
the variance formula therefore give the other lines of (2).

## 7. The speed identity and the end levels

At all events with $w\ne0$ put $Z=-w/|w|^2$. Zero-gradient splits carry
no event mass. On each line
$\int P_t dz$ is the sum of $(r-l)^3/12$ over the current intervals.
For ordinary erosion its decline per endpoint is $h^2|\dot b|dt$.
At a binary split the loss is $W(l,b,r)$ by the difference of the three
cubes. These account for all decline on each good line, because there are
only finitely many exceptional times and the endpoints are monotone and
piecewise smooth there, with the continuous pieces matched by taking
limits. This proves the speed inequality in (3) by (11)–(12), omitting
only the possible losses when $w=0$. In particular $Z$ is locally square
integrable in the event measure.

For its last row, $\int Z B^\top d\mathfrak M_t$ receives contributions
only from ordinary erosion. The upper endpoint contributes
$h^2(p,m+h/3)^\top$ as a row, the lower endpoint contributes
$-h^2(p,m-h/3)^\top$. Their sum is $(0,0,2h^3/3)$.
For the first two rows write
$$
 I_p(t)=\int P_t(p,z)\,dz,\qquad J_p(t)=\int zP_t(p,z)\,dz .
$$
For one gap these are $2h^3/3$ and $2mh^3/3$. The horizontal event
rows for column $j=1,2$ equal $-p_j\nabla_p I_p$ in distributions in
$(p,t)$, and for column $3$ they equal $-\nabla_p J_p$.
For the ordinary pieces this follows directly from (11), since the sum
over the two endpoints gives
$$
 -2h^2\nabla_p h,\qquad
 -2h^2m\nabla_p h-\tfrac23 h^3\nabla_p m
$$
for the derivatives with minus sign. At a split, $I_p$ loses $W$ and
$J_p$ loses $WB_z$, again by direct subtraction. The horizontal event
rows from (12) insert $-W\nabla_p\sigma$ and $-WB_z\nabla_p\sigma$
with time mass at the split.

To justify that there are no additional distributional terms, use
$\nabla_p P_t=-\partial_t\nabla_p u_t$ as distributions.
On a gap $\nabla_p u_t$ interpolates the two endpoint values of
$\nabla_p N$, by the tangent secant formula, and off the gap it equals
$\nabla_p N$ a.e. Alternatively one obtains it by integrating
$\nabla_p F_t$ vertically from a fixed height outside the support.
The latter representation and Section 5 give locally integrable time
variation by Fubini, and show that there is no singular continuous part.
At ordinary exits the two traces of $\nabla_p u_t$ agree. At a split
the jump is $-(P_{\rm old}-P_{\rm new})\nabla_p\sigma$ on the parent.
Indeed its vertical derivative is the jump of $\nabla_p F_t$, given by
(10), and it vanishes at the lower endpoint. Integrating in height, with
weights one and $z$, gives exactly the terms just obtained, also at
multiple splits by telescoping. This proves the claimed distributional
identities. Integration by parts in $p$, using the bounded support on
the window, proves the first part of (3).

Since $I(t)>0$ for $0<t<a$, (3) implies positive definiteness of $L(t)$
a.e. by the cross matrix of full rank. Expanding the square of
$Z-I(t)L^{-1}B$ now proves the stated bound on the absolutely continuous
part of $d(1/I)$; on any compact interior window the ordinary derivative
of $1/I$ a.e. is $-I'/I^2$, and the singular part is nonnegative.

Finally $0\preceq L(t)\preceq J_t$ and (1) with the support bound give
$\operatorname{tr}J_t\le C(1+t^{-2/3})$. Thus all affine increments
have finite energy limits at zero by orthogonality. There is no energy
atom at $a$ by strong continuity from Section 3. The endpoint $F_0$ is
zero in energy since $\|F_t\|^2=tV$, and $u_t\to0$ locally uniformly
by (4), for example taking symmetric chords of length $t^{-1/3}$.
The trial projection in the principal note follows by pairing with
$\partial_z N[x_i\chi_\Omega]$: each increment of the $j$-th affine
test has pairing $(v-u)J_{ij}$ since $\Omega\subset D_t$ for every
$t<a$. Step-function coefficients and energy projection give
$$
 \mathcal E\succeq J\left(\int_0^a L(t)^{-1}dt\right) J .
$$
One can first optimize over bounded measurable coefficients on compact
windows where $L\ge\epsilon I_3$, by density of step functions in the
matrix-weighted norm; monotone exhaustion then gives the integral and
its finiteness.

## Remaining issue

The time bracket includes genuine pieces at separations of adjacent
vertical gaps. Neglecting these pieces is unwarranted without further
geometry. Even the corrected energy identities give no comparison between
the speed defect and the tilt term in the principal note. The assumptions
of the original problem do not specify the midpoints of the gaps.
