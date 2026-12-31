> **Release v0.3.0 note.** Technical companion on event energies of splitting intervals.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# Moving affine trials through a splitting level

26 December 2026. This note uses the notation and event construction of
[the weak envelope argument](envelope_events.md) and verifies the energy
of the moving trials. The sign
of the resulting estimate is a separate issue.

Let $\zeta$ be smooth, with $\zeta$ and the smooth two-vector $L'$ compactly
supported in $(0,a)$, and set $L(0)=0$. On a gap $I=(l,r)$ write
$$
 \beta_t=F_t-tz,\qquad v_I=z-m,\qquad
 \Theta_I=\tfrac12((z-m)^2-h^2/3),\qquad
 A_t=\zeta'(t)\beta_t+L'(t)\cdot p.
$$
Here the subscript $t$ on $\beta_t$ is the level, not a derivative.
The intercept is constant on the gap. Set $v_I,\Theta_I$ to zero off the
gaps and put
$$
 g_t=\int_0^t\big(\zeta(s)\Theta_{I_s}+A_s v_{I_s}\big)\,ds .
$$
Then $g_a$ is a compactly supported energy function with
$$
 \partial_z g_a=L(a)\cdot p+z\int_0^a\zeta(s)\,ds\quad\text{in }\Omega
$$
and
$$
 \boxed{\quad
 \|g_a\|_{\dot H^1}^2
 =\int_0^a\left(\int A_t^2\,d\rho_t+\tfrac12 C(t)\zeta(t)^2\right)\,dt,
 \qquad C(t)=\int\sigma^2\,d\mathfrak M_t.
 \quad} \tag{1}
$$
Thus the smooth-sheet cost $D\zeta^2/3$ becomes the event variance cost
$C\zeta^2/2$, with no additional interfacial energy term.

## Derivatives and the off-diagonal term

The integrand has mean zero on each gap. Its polynomial dependence on
$\dot F_s,\dot u_s$, and the Lipschitz functions $F_s,x$ gives the same
spatial Lipschitz and time-variation bounds as in Sections 3 and 5 of
the weak envelope proof. In fact $\Theta_I=(\dot F_s^2+\dot u_s)/3$,
and $\beta_s$ is locally Lipschitz in space and time. Its spatial derivative
is bounded and has no singular term in the ordinary time integral.

For $x\in D_t$ the relevant intervals persist at all earlier levels.
Using $\partial_s\beta_s=-m$ in the integral gives
$$
 \partial_z g_t=\zeta(t)\beta_t+L(t)\cdot p+z\int_0^t\zeta(s)\,ds .
$$
It follows that $\partial_z(g_t-\zeta(t)u_t)$ is affine in $D_t$.
As in Section 3 of the weak envelope argument, any later increment of
$g$ has zero mean on each such interval and pairs to zero with a function
whose vertical derivative is affine there. Thus
$$
 \langle g_t,g_{t+\epsilon}-g_t\rangle
 =-\zeta(t)\int(g_{t+\epsilon}-g_t)\,d\rho_t. \tag{2}
$$
One first takes the later increment separated from the level $t$, then
lets its starting time decrease to $t$ by weak continuity. Testing
$\Delta u_t$ against a compact Lipschitz function is justified by
mollification.

## Bracket on the two types of events

At an endpoint erosion the jump of the time integrand from its earlier
value to zero has factors $b-m$ for $v_I$ and $h^2/3$ for $\Theta_I$,
where $b=l$ or $r$. Thus relative to the unit mass in $d\mathfrak M$,
the squared factors in the bracket are $1,\sigma^2/2$, respectively.
The cross factor is $(b-m)/3=\int(z-m)\,d\lambda_{lbr}$, the integral
being taken with the right-time interval average (unchanged for all
interior points of this interval at an ordinary event).

At a split, $F_t$ is continuous and $A_t$ is common to all children,
as is $\zeta(t)$. Denote a child by $J$, its midpoint by $m_J$, and put
$v_{\rm new}=z-m_J$, $\Theta_{\rm new}=\Theta_J$ on the child.
For a binary split $l<b<r$ put $d=b-l$, $e=r-b$ and
$W=de(d+e)/4$. The earlier minus later changes of $v$ and $\Theta$
on the child $J$ are respectively
$$
 m_J-m,\qquad (m_J-m)\big(z-m_J+(d-e)/6\big).
$$
Integration over the parent gives squared changes $W$ and
$W(d^2+de+e^2)/36=W\sigma^2/2$. For simultaneous splits the sums of
these two squares still telescope on successive binary partitions.
Indeed the increments of $v$ are constant on children and their later
changes have zero mean, and the increments of $\Theta$ are affine on
children and their later changes have both zero mean and zero first
moment there.

The mixed bracket on a single parent, including a multiple split, is
$$
 \int_I(\Theta_I-\Theta_{\rm new})(v_I-v_{\rm new})\,dz
 =\int_I v_{\rm new}(P_I-P_{\rm new})\,dz. \tag{3}
$$
For verification take $m=0$, write $d_J$ for each child length, and use
$\int_I z\,dz=\int_I z^3\,dz=0$. Both sides equal
$-\sum_J m_J d_J^3/12$. The measure $P_I-P_{\rm new}$ times $dz$ is
precisely the sum of the triangular probabilities weighted by $W$ over
the binary refinement. For one split this follows by evaluating the
piecewise linear difference at $l,b,r$; the general statement follows by
telescoping. On every child this density is affine, so
$$
 \int_I \Theta_{\rm new}(P_I-P_{\rm new})\,dz=0 .
$$
At an ordinary erosion the corresponding integral of $\Theta_I$ against
its triangular probability is zero for the same reason.

## Passage to the energy

For clarity one can use continuous moving differences rather than
partitions sampled at the split times. For every compact interior level
window, the measures
$$
 \epsilon^{-1}\|\nabla(g_{t+\epsilon}-g_t)\|_2^2\,dt
$$
converge weakly there to the integrated squared jumps of the gradient
paths. This follows first for step paths, then for bounded variation
paths by the estimate
$\epsilon^{-1}\int |f(t+\epsilon)-f(t)|^2dt\le
\sup_t|f(t+\epsilon)-f(t)|\,\operatorname{Var}(f)$ and separation of
large jumps. The square integrable variation bound of the weak envelope
proof permits integration in space. At a split the spatial gradient jump
comes from the earlier minus later integrands multiplied by
$(\nabla_p\sigma,0)$, with $\sigma$ here denoting the split time.
At erosion the corresponding multiplier is $\nabla\tau$. The preceding
calculations and the event representation of $dt\,d\rho_t$ therefore
give the integrated bracket
$$
 \int_0^a\left[\int(A_t^2+2\zeta A_t v_{\rm new})\,d\rho_t
                  +\tfrac12 C(t)\zeta(t)^2\right]dt.
$$
The right-time representative $v_{\rm new}$ here means the post-split
partition at a splitting event. At all events the intercept is common
on the parent. The first term uses the mixture identity against $A_t^2$,
which is legitimate by equality of measures, not just polynomial moments.

Finally integrate the difference quotient of $\|g_t\|_{\dot H^1}^2$ in
time. The squared-difference contribution is the bracket just computed.
The remaining contribution is twice (2) divided by $\epsilon$.
The time integrands of $g$ are uniformly bounded and have right limits at
the relevant events. Dominated convergence against $dt\,d\rho_t$, with
the vanishing integrals of $\Theta_{\rm new}$, gives exactly the negative
of the mixed term of the bracket. The coefficients vanish near the two
end levels, so the integrated difference quotient is the final energy
minus the zero initial energy. This proves (1).

The regression version in the principal note now follows by completing
the square at each time using the horizontal block of $J_t$ and the
measure $\rho_t$ on the full space.

## Regression dynamics without differentiating a free surface

Use $D=3C/2$ throughout this section, so that $D$ is a number depending
on time. Denote the horizontal block of $J_t$ by $H$, its cross column by
$q=J_{hz}$ (fixed), $\ell=H^{-1}q$ and $d=(J_t)_{zz}-q^\top\ell$.
Put
$$
 b=H^{-1}\int p\,\beta_t\,d\rho_t,\qquad
 R=\int(\beta_t-b\cdot p)^2d\rho_t,\qquad
 u=\int P_t(\nabla_p F_t-b)\,dx,\qquad
 \Sigma=\int P_t|\nabla_p F_t-b|^2dx .
$$
These are the regression variables of the principal note. The following
hold distributionally in $0<t<a$ with the stated event correction:
$$
 b'=-\ell-2H^{-1}u,\qquad d-D=R''/2+\Sigma'+2\ell\cdot u. \tag{4}
$$

For the proof introduce
$$
 A=\int |\nabla u_t|^2,\qquad
 K=\int x F_t\,d\rho_t,\qquad M=\int F_t^2\,d\rho_t.
$$
These three letters are local to this calculation. Integration by parts
and $\partial_z\nabla u_t=\nabla F_t$ give
$$
 K=eA/2-\int F_t\nabla u_t,\qquad M=\int (F_t)_z|\nabla u_t|^2.
$$
All integrations at infinity use the unchanged Newtonian tails of $u_t$,
and testing with the indicated Lipschitz functions can first be done
with cutoffs and smooth approximations. In particular the two moment
formulas hold even if $\rho_t$ has a singular part.

One has $A'=3C=2D$. In fact
$$
 A(t+\epsilon)-A(t)=\int(u_t-u_{t+\epsilon})(d\rho_t+d\rho_{t+\epsilon}).
$$
Divide by $\epsilon$, test in time and shift the second term. The limit
uses $P_{\rm new}+P_{\rm old}$ against the event mixture of $\rho_t$.
On ordinary erosion their common value is $P_I$ and
$2\int P_I\,d\lambda=3\sigma^2$. At a split the product
$(P_{\rm old}+P_{\rm new})(P_{\rm old}-P_{\rm new})$ telescopes. Since
$\int_I P_I^2\,dz=(r-l)^5/120$, the loss at one binary split is
$3W\sigma^2$. This proves the derivative as a locally integrable density.
The bounded time derivatives of $u_t,F_t$ on compact windows and
distributional integration by parts give
$$
 K_h'=-2\int P_t\nabla_p F_t,\qquad K_z'=D-2t I.
$$
For instance the derivative of $\int F_t\nabla u_t$ is
$2\int\dot F_t\nabla u_t=2\int P_t\nabla F_t$, since
$\dot F_t=\partial_z\dot u_t$ and $\dot u_t=-P_t$. Equivalently, use
the symmetry of the bilinear form $\int\partial_z u\,\partial_i v$
in $u,v$, then take time differences and integrate by parts before
passing to the limit. The latter method only needs the bounded
space-time derivatives of $F_t$ and the compact support of the differences.

To differentiate $M$ write
$$
 M=tA+\int_{\mathbb R^3\setminus D_t}(F_z-t)|\nabla N|^2dx.
$$
The moving-limit contribution of the last term is just the ordinary
erosion term $-h|\nabla N(p,b)|^2$ per endpoint, by (9) of the event
note. No length is lost at a split or a collapse. This differentiation is
legitimate on almost every line by the finite-interval proof there.
The endpoint sum is dominated by a constant times the total interval
length on the line, so one may integrate in $p,t$. On each interval
$\nabla u_t$ interpolates the two endpoint gradients linearly and has
vertical derivative $\nabla F_t$. The integral of its squared norm
minus $h$ times the sum of the two squared endpoint values is
$-2\int_I P_t|\nabla F_t|^2dz$. Thus
$$
 M'=2tD-2\int P_t|\nabla F_t|^2 dx .
$$
Since $Hb=K_h-tq$ and
$R=M-2tK_z+t^2(J_t)_{zz}-b^\top H b$, differentiation yields the first
formula in (4) and
$$
 R'/2=-\Sigma-K_z+t(J_t)_{zz}+b\cdot q .
$$
One more distributional derivative proves the second formula in (4).

## End levels for the proposed moving test

The vector coefficient $\zeta=3 J_t^{-1}e$ in the principal note is admissible
by approximation at both ends. The following estimates explain the endpoint
cost $R|\zeta'|^2$. Constants below can depend on the given domain.

As $t\downarrow0$, equation (4) of the event note with symmetric chords
of length comparable to $t^{-1/3}$ gives $-Ct^{1/3}\le u_t\le0$ on
all space. For instance use the Newtonian tail bound outside a ball of
radius $t^{-1/3}$ and endpoints with vertical displacements
$\pm 3 t^{-1/3}$ inside that ball. Vertical semiconcavity with constant
$t$ then gives $|F_t|\le Ct^{2/3}$ by testing the upper supporting
parabola at its minimum. Each contact point satisfies
$|x|\ge c_0 t^{-1/3}$ by the lower bound $-N(x)\ge c_1/(1+|x|)$.
Together with the support bound this gives
$$
 S(t)\asymp t^{-2/3},\qquad I(t)=O(t^{-5/3}),\qquad
 |\nabla_p F_t|\le Ct\text{ on gaps}.
$$
For the lower bound on $S=2\int(u_t-N)$ use a sufficiently small fixed
multiple of the ball of radius $t^{-1/3}$.
For the last estimate use the secant of the horizontal Newtonian gradients
at the two remote endpoints. If their separation is at least
$c_0t^{-1/3}/2$ use the first derivative tail bound, otherwise use the
second derivative bound along the chord. Consequently
$$
 |b|=O(t),\quad R=O(t^{4/3}),\quad \Sigma=O(t^{1/3}),\quad
 |u|=O(t^{-2/3}),\quad |b'|=O(1).
$$
Here $|b|$ follows by regression from $|\beta_t|=O(t^{2/3})$ on the
support and the estimate for $H^{-1}$.
Thus $\zeta=O(t^{2/3})$, $\zeta'=O(t^{-1/3})$.

At the other end use the affine continuation $L_0(x)=A_0\cdot x$ of $F$
from $\Omega$ and put $W=L_0-F$, $Q=W_z$. The vertical lemma gives
$0<Q\le1$, $|\nabla W|^2\le Q$ on the connected open exterior.
The function $Q$ is harmonic there. On any fixed bounded part of the
exterior there are $\gamma,c_2>0$ with
$Q(x)\ge c_2\operatorname{dist}(x,\partial\Omega)^\gamma$.
Indeed a finite Lipschitz atlas gives chains of overlapping interior balls
of the exterior along the outward graph direction. From distance $\delta$
to a fixed small scale these use $O(1+|\log\delta|)$ balls, since
distance to the graph is comparable to height above it and each step may
increase that height by a fixed factor. The points at fixed distance in
a bounded region have positive minimum by strict positivity. Iterating
the ball Harnack inequality proves the power bound.

Let $\delta$ be the distance at $x$ and $y$ a closest boundary point.
On the segment inside $B(x,\delta)$ at remaining distance $s$ from $y$,
the ball Harnack bound in dimension three gives
$Q\le \min(1,2\delta^2 Q(x)/s^2)$ by the Poisson kernel
(or by first using slightly smaller concentric balls).
Integrate the resulting bound for $|\nabla W|$ from $y$, where $W=0$,
to obtain
$$
 |W(x)|\le C\delta \sqrt{Q(x)}(1+|\log Q(x)|)
 \le C' Q(x)^{1/2+\eta}
$$
for some $0<\eta<1/2$. On any current gap the average of $Q$ is $a-t$
by endpoint slope equality, taking $Q=0$ inside. On almost every line
the boundary is null; alternatively a boundary point already supplies
$W=0$. The total change of the monotone $W$ over the gap is
$(a-t)(r-l)$. Therefore $W$ there is $O((a-t)^{1/2+\eta})$ uniformly,
and so is $L_0-F_t$, since its endpoint values agree with $W$ and it
is affine on the gap. The bound extends by continuity to the closure
support of $\rho_t$. Using the average formula for $\nabla F_t$ and
Cauchy–Schwarz with $|\nabla W|^2\le Q$ gives
$$
 R=O((a-t)^{1+2\eta}),\quad
 b=(A_0)_h+O((a-t)^{1/2+\eta}),\quad
 \Sigma=O(a-t),\quad b'=O(1).
$$
Here $H^{-1}$ and the gap lengths are bounded near $a$.
The coefficient $\zeta$ and its derivative are bounded there as well.

Multiplying $\zeta$ by ordinary smooth cutoffs over endpoint layers of
width $\epsilon$ therefore gives vanishing extra
$\int R|\zeta'|^2$ cost at each end. The other cost and pairing terms
converge by integrability. In the regression formulation one chooses
$L'=B_*-b\zeta'$ after cutoff. Local approximation by smooth coefficients
works since $b$ is locally absolutely continuous with bounded derivative
on compact interior windows and the coefficient weights are locally bounded.
The horizontal quadratic optimizer can also be cut off by integrability.
These statements give admissible limits of the trial bound, with no claim
of a sign for the full expression.
