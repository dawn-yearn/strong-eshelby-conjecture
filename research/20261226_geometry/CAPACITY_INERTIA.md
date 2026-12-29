# Capacitary inertia, polarization, and the reflected branch for nonpositive loading parameter

> Selected AI-assisted working note. Not an independently verified proof. Unreleased dependencies are explicitly marked; the selection is not a complete proof archive. Original source SHA-256: `2812266A8105A830A2213E87706B2C3B590C9BD72171F80361F6BA2E06ACEC77` (before public link formatting).

26 December 2026. The theorem and proofs below are derived here. No priority
claim is intended. The scalar product and surface normal are Euclidean.
See [the project question](../../RESEARCH_PROGRESS.md), [the potential equivalence](../../knowledge/EQUIVALENCE.md),
and the lifting identities *(unreleased working reference: `research/20261226_principal/lifting.md`)*.

**Partial conclusion.** The implication in the repeated branch holds if
$c\le0$ and $\nabla F$ is parallel to $e_3$. The latter condition on the
response is additional. In particular this result does not settle general
tilt. For $c=0$ the argument provides a second proof independent of the
ellipsoid-matching step in the contact proof *(unreleased working reference: `research/20261226_geometry/ALIGNED_ZERO.md`)*.

## 1. Statement of the potential inequality

Let $D$ be a nonempty bounded Lipschitz domain in $\mathbb R^n$, $n\ge3$,
with connected open exterior. Let $V=|D|$. Work in $\dot H^1(\mathbb R^n)$
with its $L^{2n/(n-2)}$ representative and inner product
$\langle f,h\rangle=\int_{\mathbb R^n}\nabla f\cdot\nabla h$.
Let $U$ minimize this energy subject to $U=1$ a.e. on $D$ and set
$\mu=-\Delta U$. Use the capacitary centroid as origin, so
$\int Y\,d\mu(Y)=0$. Define
$$
 P=\int Y\otimes Y\,d\mu(Y).
$$
Let $Z_i$ be the minimum energy extension of the coordinate $X_i$ on $D$ to
all of $\mathbb R^n$. Define
$$
 E_{ij}=\langle Z_i,Z_j\rangle.
$$
This is the full-space polarization energy, including its interior term
$V I$. The following inequalities have opposite directions:
$$
 \boxed{\operatorname{tr}(P E^{-1})\ \ge\ n-2,\qquad
        V\operatorname{tr} E^{-1}\ \le\ 1.} \tag{1}
$$
Equality in the first forces $D$ to be an ellipsoid. The proof of that
inequality works with an arbitrary fixed origin, provided the coordinates
for $P$ and $E$ use that same origin.

Here and below $S$ is the positive Newtonian single layer, whose kernel is
$1/((n-2)|\mathbb S^{n-1}|\,|X|^{n-2})$. In particular $-\Delta S\gamma=\gamma$.
The following consequence will be used:

**Signed moment rigidity.** Suppose $\mu$ has $L^2$ surface density and
for a constant $\gamma\le0$, an $n\times n$ matrix $M$ and a vector $b$,
$$
 SY\mu+\gamma\,\nu\,dS *(unreleased working reference: `research/20261226_geometry/X`)*=M X+b\quad\text{in }D, \tag{2}
$$
where $\nu$ is the outer normal to $D$. Then $D$ is an ellipsoid.
No definiteness or nonsingularity of $M$ is required.

## 2. Preliminaries

The affine constraint sets defining $U,Z_i$ are nonempty closed affine
subsets of the energy space. They admit the asserted unique minimizers,
orthogonal to every energy function vanishing a.e. in $D$.
In particular $E$ is positive definite, since $E\ge V I$.
Truncation gives $0\le U\le1$. For nonnegative
$\psi\in C_c^\infty$ use $\min(U+h\psi,1)$ with $h>0$ as competitor to
obtain $\langle U,\psi\rangle\ge0$. Hence $\mu$ is a positive measure.
It is supported on $\partial D$ by the Euler equation and constancy inside.
It is finite by compactness and nonzero by nontriviality of $U$ and the
energy condition. The equality $U=S\mu$ follows by uniqueness of the
fundamental solution representation. Explicitly the difference is entire
harmonic, and its large-ball averages vanish by the Sobolev integrability of
$U$ and the decay and local integrability of $S\mu$.

The support of $\mu$ cannot lie in a hyperplane: otherwise $U$ is harmonic
on each open half-space and at least one contains a ball in $D$, contrary
to unique continuation and decay. Thus $P>0$. Also $0<U<1$ in the exterior
by the strong maximum principle and connectedness. The potential is continuous
up to $\partial D$. One elementary check uses $u=1-U$, a bounded nonnegative
subharmonic function which vanishes a.e. in $D$. There is uniform positive
interior volume density at all small boundary scales by the Lipschitz charts.
For a boundary point $p$ and $X\in B(p,r)$, the ball $B(X,2r)$ contains
$B(p,r)$ and lies in $B(p,3r)$. The submean inequality therefore gives
$$
 \operatorname*{ess\,sup}_{B(p,r)}u
 \le(1-\delta)\operatorname*{ess\,sup}_{B(p,3r)}u
$$
with $\delta>0$ independent of small $r$. Iteration and exterior continuity
give the claimed boundary value.

## 3. The level-set identities

For $0<t<1$ set
$$
 D_t=\{U>t\},\quad V_t=|D_t|,\quad
 s(t)=2\int_t^1 V_r\,dr=2\int_{\mathbb R^n}(U-t)_+ .
$$
Every such superlevel set is bounded. Regular levels form a set of full
measure by Sard's theorem, applied on the smooth exterior. For each such
level, write $\Gamma_t=\partial D_t=\{U=t\}$,
$g=|\nabla U|$ on $\Gamma_t$, and $\nu_t=-\nabla U/g$ there.
The critical set in the exterior has volume zero, since $U$ is nonconstant
and real analytic there. For example any nontrivial partial derivative has
a measure-zero zero set. On every compact interval in $(0,1)$ the coarea
formula on the enclosing compact exterior region thus gives local absolute
continuity of $V_t$ and
$$
 -V'_t=\int_{\Gamma_t}\frac{dS}{g}\quad\text{a.e.}
$$
In distributions $\Delta(U-t)_+=-\mu+g\,dS|_{\Gamma_t}$. This follows by
localization near the regular level and near $\overline D$, which are
separated for fixed $t<1$. Pairing with $X_i X_j$ using a compactly
supported cutoff equal to one on $\overline{D_t}$ yields
$$
 G_t:=\int_{\Gamma_t}X\otimes X\,g\,dS=P+s(t)I. \tag{3}
$$
In particular its derivative in the volume parameter is isotropic, even
when no level is known to be an ellipsoid. Use the right-hand side to
define $G_t$ also at exceptional levels.

The divergence theorem gives $\int_{\Gamma_t}\nu_t\otimes X\,dS=V_t I$.
Expanding a square proves
$$
 \begin{aligned}
 -V'_t -V_t^2\operatorname{tr}G_t^{-1}
 &=\int_{\Gamma_t}
 \left|\frac{\nu_t}{\sqrt g}-V_t\sqrt g\,G_t^{-1}X\right|^2dS
 \ \ge\ 0.
 \end{aligned} \tag{4}
$$
Since $s'=-2V_t$, for $0<\alpha<\beta<1$ we have
$$
 \int_\alpha^\beta s(t)\operatorname{tr}G_t^{-1}\,dt
 \le \int_\alpha^\beta s(t)(1/V_t)'\,dt
 =2(\beta-\alpha)+\frac{s(\beta)}{V_\beta}-\frac{s(\alpha)}{V_\alpha}.
$$
Monotonicity of $V_t$ gives $0\le s(\beta)/V_\beta\le2(1-\beta)$.
First let $\beta\uparrow1$, then $\alpha\downarrow0$, to obtain
$$
 \int_0^1 s(t)\operatorname{tr}G_t^{-1}\,dt\le 2. \tag{5}
$$
If equality holds, the integrand in (4) vanishes a.e. in $t$. Indeed the
integral of the nonnegative defect after multiplication by $s/V_t^2$ is at
most $2-\int_0^1s\,\operatorname{tr}G_t^{-1}$, and $s>0$ on $(0,1)$.

## 4. Direct trial extensions

No derivative of a polarization tensor under shape change is needed.
Fix a vector $d$ and $0<\epsilon<1$. For a Lipschitz vector function
$b:[0,1]\to\mathbb R^n$ vanishing on $[0,\epsilon]$ with $b(1)=d$, the
trial function $f(X)=b(U(X))\cdot X$ belongs to the energy space, has
compact support and equals $d\cdot X$ on $D$. Its energy is exactly
$$
 \int|\nabla f|^2=\int_\epsilon^1 b'(t)^\top G_t b'(t)\,dt . \tag{6}
$$
In fact for the matrix
$L(s)=2\int_0^s b(t)\otimes b'(t)\,dt$, one has $\operatorname{tr}L=|b|^2$.
The terms $|b(U)|^2+2(b'(U)\cdot X)b(U)\cdot\nabla U$ in the expanded
energy are $\operatorname{div}(L(U)X)$ and integrate to zero.
Apply coarea to the remaining term $(b'(U)\cdot X)^2|\nabla U|^2$.
The Sobolev chain rule suffices, or one can approximate $b$ by smooth
functions with a slightly smaller zero interval.

Write $J_\epsilon=\int_\epsilon^1 G_t^{-1}\,dt$ and take
$b'(t)=G_t^{-1}J_\epsilon^{-1}d$ on $(\epsilon,1)$. Formula (3) and
$P>0$ guarantee the required Lipschitz bound. The variational definition
of $E$ gives $d^\top E d\le d^\top J_\epsilon^{-1}d$.
Consequently $E^{-1}\ge J_\epsilon$. Letting $\epsilon\downarrow0$ and
using (3) and (5) yields
$$
 \operatorname{tr}(P E^{-1})
 \ge\int_0^1\operatorname{tr}(P G_t^{-1})\,dt
 = n-\int_0^1 s(t)\operatorname{tr}G_t^{-1}\,dt
 \ge n-2 . \tag{7}
$$

If (7) is an equality, then for a.e. regular $t$, (4) and continuity give
$\nu_t=V_t g G_t^{-1}X$ everywhere on $\Gamma_t$. Every connected
component of $\Gamma_t$ therefore lies on a level of $X^\top G_t^{-1}X$.
That level is positive, since the normal never vanishes. The component is
both open and closed in the corresponding ellipsoid surface, by the equal
dimensions, smoothness, and compactness. Thus it is the entire surface.
There cannot be two such nested surfaces: the normal points outward from
the origin at every point, so along a radial ray every crossing leaves
$D_t$ and none enters it. A compact regular level has only finitely many
components by compactness and local charts. It follows that
$$
 D_t=\{X:X^\top G_t^{-1}X<R_t^2\},
 \qquad
 R_t^n=\frac{V_t}{|B_1|\sqrt{\det G_t}} .
$$
Choose such $t$ increasing to $1$. Then $G_t\to P$ and $V_t\to V$ since
$U<1$ in the open exterior and the boundary has zero volume.
The decreasing intersection of the closed ellipsoids is $\{U=1\}=\overline D$,
with the limiting axes given by the displayed formula. Taking interiors
gives equality of open sets because $D$ is Lipschitz.

## 5. The opposite inequality and the signed moment identity

Let $W_i=S[\nu_i\,dS]$. It equals $\partial_i N_n\chi_D$ for the negative
Newtonian potential $N_n$ in dimension $n$, by distributional integration
by parts. The functions are in the energy space by the trace inequality.
For $\nu_i\,dS$ and the signed densities in (2), the whole-space weak
solutions coincide with the single layers by the same uniqueness argument
as in Section 2. Plancherel applied to the Hessian multipliers of $N_n$
gives
$$
 \sum_i\|W_i\|_{\dot H^1}^2
 =\int\!\sum_{ij}|\partial_{ij}N_n\chi_D|^2=V.
$$
By the trace of $Z_j$ from $D$ and the divergence theorem,
$\langle W_i,Z_j\rangle=\int_{\partial D}\nu_i X_j\,dS=V\delta_{ij}$.
Projecting the $W_i$ onto the span of the $Z_j$ gives
$V\ge V^2\operatorname{tr}E^{-1}$, proving (1).

If (2) holds, pairing with $\mu$ and using symmetry of the energy pairing
shows $b=0$ at the chosen capacitary centroid: the trace of $U$ is one,
$\int Y\,d\mu=0$, and $\int\nu\,dS=0$. By differentiating inside,
$$
 \operatorname{tr} M=n-2+\gamma .
$$
Indeed $\operatorname{div} S(Y\mu)=(n-2)S\mu+X\cdot\nabla S\mu=n-2$
inside, and $\operatorname{div} W=\Delta N_n\chi_D=1$ there.
Pair the $i$-th density on the left of (2) against $Z_j$.
Orthogonality of $Z_j$ to every function vanishing on $D$ gives
$$
 M E=P+\gamma V I.
$$
Taking the trace after multiplying by $E^{-1}$ yields
$$
 \operatorname{tr}(P E^{-1})-(n-2)
 =\gamma\left(1-V\operatorname{tr}E^{-1}\right).
$$
For $\gamma\le0$ the left-hand side is nonnegative and the right-hand side
is nonpositive. Hence (7) is an equality and the signed moment claim follows.

## 6. Application to the aligned problem

Assume $c\le0$ and $\nabla F=a e_3$. The vertical result *(unreleased working reference: `research/20261226_bifurcation/vertical.md`)*
gives $0<a<1$, interval fibers and, after a translation, reflection about
$z=0$, with $F=az$. Let
$$
 D=\{(x',Z)\in\mathbb R^2\times\mathbb R^3:(x',|Z|)\in\Omega\}.
$$
The domain is Lipschitz and connected, as shown in the lifting discussion *(unreleased working reference: `research/20261226_geometry/ALIGNED_ZERO.md`)*.
The exterior is connected: the nonempty fibers of $D$ are balls centered
at $Z=0$. The closed fibers of $\overline D$ are likewise closed balls
when nonempty, by taking limits of points and of all their radial
contractions and rotations. Every point off $\overline D$ can therefore
escape along a ray with fixed $x'$ and increasing $|Z|$. If $Z=0$ outside
$\overline D$, use any ray. All these rays reach the same component at
infinity.

The radial identities *(unreleased working reference: `research/20261226_principal/lifting.md`)*, with
$d=1-2c>0$, give the measure
$$
 d\mu=\frac{\nu_r}{ar}\,dS_5,\qquad r=|Z|,\qquad S\mu=1\ \text{in }D.
$$
The $r^2$ Jacobian of the lifted surface makes its density $L^2$, including
near the axis. Its potential equals the energy minimizer $U$, since the
surface density pairs to zero against all energy functions vanishing in $D$.
The second polynomial condition yields (2) with
$$
                         \gamma=\frac{2c}{(1-2c)a}\le0.
$$
For clarity, write $V_*=H_z/r$ after radial identification. The global
relations $N_5=N_3-2V_*$ and $2\nabla V_*=X a S\mu-a S[Y\mu]$ show that
for $W_*=V_*-cN_3=dV_*-cN_5$ one has inside $D$
$$
 S[Y\mu+\gamma\,\nu\,dS_5]
 =X-\frac{2}{da}\nabla W_* .
$$
Here $W_*$ is quadratic: integrating $H_{zz}=K+cN_3$ along each vertical
fiber, using evenness of $H$, $K$ and $N_3$, and
$N_3=f(x')+a z^2/2$ yields the assertion directly. Thus $D$ is an
ellipsoid. Its section $Z=(z,0,0)$ is precisely $\Omega$ by reflection.

## Limits

When $0<c<1/2$ the signed coefficient is positive and the two sides of the
last identity in Section 5 can have the same sign. The inequalities alone
then give no rigidity. When $\nabla F$ is tilted, the reflected lift is not
available by the argument above. Neither issue is resolved by this note.
