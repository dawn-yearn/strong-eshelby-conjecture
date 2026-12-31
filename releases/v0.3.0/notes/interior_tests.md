> **Release v0.3.0 note.** Supporting note: shell formulas of interior tests.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# Two interior balls and the nonlinear obstruction for individual bodies

27 December 2026. Principal. This note uses the
grade notation and the boundary comparison.
Here the estimates are obtained directly from the fields on two
interior balls. No derivatives of a moving domain and no limiting
curve of solutions are required.

## 1. Shells at arbitrary radii

Consider an arbitrary bounded density $f$ with bounded support and
its plane integrals $g_f(\theta,s)$. Let $f_R(x)=f(Rx)$. For even
bounded $a$ the plane Plancherel identity in the graded model
and integration by parts give
$$
 J_j((T_a f)(R\,\cdot)|_B)=-3\Pi_{j-2}(a\,G_j(R)),\qquad
 G_j(R)=\frac{2j+1}{4\pi}\int_{-1}^1 P_j(s)g_{f_R}(\theta,s)\,ds .
                                                                    \tag{1}
$$
Indeed the difference of the two Legendre polynomials
$P_{j-1}-P_{j+1}$ vanishes at the endpoints and its derivative
is $-(2j+1)P_j$. The constant before the derivative is $3/(4\pi)$
from the divided grades. This uses zero extension of the *test*
on the unit ball. No restriction of $f$ before applying $T_a$ is
intended. For any fixed interior ball, all the equations
$\Pi_{j-2}(aG_j(R))=0$ for $j\ge3$ are equivalent to uniformity
there by telescoping.

Set
$$
 b_{jl}(x)=\frac{2j+1}2\int_{-1}^1 P_j(s)P_l(xs)\,ds .
$$
For $0\le x\le1$ only $l\ge j$ of the same parity occur, and the
identities in the shell note give
$$
 b_{jl}(1)=1_{l=j},\qquad
 b_{jl}'(1)=j1_{l=j}+(2j+1)1_{l>j}
$$
in that parity. A signed radial shell outside $B_R$ has $G_j(R)$
equal to
$$
   \sum_{l\ge j,\ l=j\bmod 2}\int_R^\infty
       \frac{r}{R^2} b_{jl}(R/r) E_l[f(r\,\cdot)]\,dr .           \tag{2}
$$
This follows by averaging an angular harmonic on the latitude
with axial coordinate $Rs/r$ in the plane integral.
In particular the part of the density at $r<R$ is immaterial to
the shell formula used below because we apply it to the signed
difference from the unit ball, supported entirely outside $B_R$.
For smooth angular tests the series after pairing converges
absolutely. Formula (2) also works without smooth angular data in
the shell by approximation, since angular projection is orthogonal
and $|P_l|\le1$ on the relevant interval.

## 2. A uniform second-order estimate

Take $f=1_{D_h}-1_B$, $\delta=\|h\|_\infty<1/4$. At
$R=1-\delta,1-2\delta$ the response to this $f$ is constant in the
open ball of radius $R$ whenever the observed field is uniform in
$D_h$. Assume $\delta>0$. Fix $j\ge3$ and an angular test
$F=\sum_\alpha a_\alpha p_\alpha$ with measured symbols and
$p_\alpha\in\mathcal P_{j-2}$. Take uniformly bounded coefficients,
smooth symbols varying in a compact smooth family. From (1)–(2)
we have zero for both radii upon integrating over the sphere
$$
  \int_1^{1+h(\omega)}
   \sum_{l\ge j,\ l=j\bmod 2}
       \frac r{R^2}b_{jl}(R/r)(E_lF)(\omega)\,dr .
$$
All derivatives in $r,R$ through order two of the summed integrand
are uniformly bounded for $R\le r$ near one by rapid decrease of
the harmonic coefficients and polynomial derivative bounds for
$P_l$ on $[-1,1]$. Taylor expansion from $(r,R)=(1,1)$ stays
inside that half-plane. Take twice the first integral minus the
second to cancel the term linear in $R-1$. The value, and the
$r$ derivative, yield
$$
 \left|\int h\,E_j F
  -\frac12\int h^2\left[(j-1) E_j F+
                     (2j+1)(I-\Pi_j)F\right]\right|
                                  \le C_j\delta^2 E.           \tag{3}
$$
Here $F$ has parity $j$. All integrals are against $d\sigma$.
The bound follows by integrating $O(\delta^2)$ on the signed shell.
For a Lipschitz function on the two-dimensional sphere a cap of
radius $\delta/(2L)$ has $|h|\ge\delta/2$, where $L$ is the full
Lipschitz norm. Its area gives $\delta^2\le C LE$. Thus the
right side is $O_j(LE^2)$. In particular
$$
 E_j F=0\qquad\Longrightarrow\qquad
       \left|\int h^2 (I-\Pi_j)F\right|\le C_j LE^2 .           \tag{4}
$$
This is useful with changing tests, provided their norms of each
fixed order stay bounded. It is also a direct derivation of the
quadratic test for $j=4$, including the sign and higher modes.

## 3. Lipschitz local rigidity for small loading parameter

For every fixed nondegenerate ellipsoid, all exact solutions in
a sufficiently small **Lipschitz radial neighborhood** with $|c|$
sufficiently small are ellipsoids. The neighborhood and the interval
are uniform in the unit loading axis by compactness. The hypotheses
of this local assertion still include the full premise in GOAL.

Here and below fit the low degrees by a nearby reference ellipsoid
so $h_0=h_1=h_2=0$. For clarity this fitting does not differentiate
a Lipschitz function. Start with $1+g$ in reference coordinates,
and try translations $v$ and matrices $I+M$ with $M$ symmetric
near zero. On a ray solve
$$
   |y|=1+g(y/|y|),\qquad y=v+(I+M)r\theta .
$$
For $r$ in a fixed annulus about one the left side increases at
rate bounded below, while the right side has arbitrarily small
Lipschitz constant there. Other radii on the ray are strictly
inside or outside. The unique root is continuous in the parameters.
Its difference from one has Lipschitz norm at most
$C(\|g\|_{\rm Lip}+|v|+|M|)$ by the same lower bound and the
angular variation at fixed $r$. Its projection on degrees $0,1,2$
is that of $g-v\cdot\theta-\theta^\top M\theta$ up to
$O((|v|+|M|)^2+\|g\|_{\rm Lip}(|v|+|M|))$. This follows by Taylor
expansion of the smooth left side only and the Lipschitz bound on
the right. The linear map on the nine parameters is invertible.
A continuous fixed point on a ball of radius $C\|g\|_{\rm Lip}$
after applying that inverse gives the fit by Brouwer's theorem.

Use $m=(P^2-cZ)/Z^2$. The second term of (1) of the
boundary comparison, tested against $h_j$
and summed, gives
$$
 \sum_{j\ge3}\|P h_j\|_2^2\le C(L+|c|)E^2,\qquad
                      \|P h\|_2^2\le C(L+|c|)E^2 .              \tag{5}
$$
The last step uses the two possible input degrees to each output
under linear multiplication. At $c=0$ the compression of $m$ on
$\mathcal P_4$ is strictly positive as a quadratic form. For small
$|c|$ it therefore has a uniformly bounded inverse over the compact
parameters. Choose $p_4$ with $\Pi_4(m p_4)=1$. This $F=m p_4$
is allowed in (4) for $j=4$ by splitting the quartic into
$\theta_i\theta_k$ times quadratics. We find
$$
       E^2\le C\big( LE^2+\|P h\|_2^2+|c|E^2\big).
$$
This proves $E=0$ by taking the two small parameters sufficiently
small. The test design agrees with the
earlier small-parameter proof.
The boundary comparison and two inner balls supply the lower
regularity here.

## 4. Nonzero limits and the finite-dimensional obstruction

Let fitted nonzero $h^{(i)}$ tend to zero in Lipschitz norm,
$C_i\to C$, $e_i\to e$ and $c_i\to c\ne0$ with exact uniformity.
Put $u^{(i)}=h^{(i)}/E^{(i)}$. A subsequence converges **strongly**
in $L^2$ to a unit vector $u$ in the direct sum of the linear
kernels. These have only finitely many possible degrees. In fact
for any solid harmonic $H$ of degree $j$ with restriction $q$,
writing $b=C_i^{-1}e_i$, $P=b\cdot\theta$, the identity
$$
 \int (Pq/Z)\partial_b H =
 (j+\tfrac12)\int P^2 q^2/Z-\tfrac{|b|^2}2\int q^2/Z
          +\int P\, b^\top C_i^{-1}C_i^{-T}\theta\, q^2/Z^2
$$
follows by spherical integration by parts. Since
$\|\partial_b H\|_2\le Cj\|q\|_2$ this bounds $\|Pq\|_2^2$ by
$C\|\Pi_{j-1}(Pq/Z)\|_2\|q\|_2+Cj^{-1}\|q\|_2^2$.
Testing the other compressed symbol against $q$ now gives
$$
 |c_i|\|q\|_2^2\le C\left(
  \|\Pi_{j-1}(Pq/Z)\|_2+\|\Pi_j(mq)\|_2\right)\|q\|_2
                                  + C j^{-1}\|q\|_2^2 .
$$
Beyond a fixed degree the last term is absorbed. By (1) of the
boundary comparison the entire normalized tail has norm $O(L_i)$.
This proves strong compactness and the kernel assertion. A negative
limit is impossible by the sign of $m$.

Let $m_0\ge3$ be the highest degree of $u$ and put $j=2m_0-2$.
For fixed parameters the necessary condition (6) of the
shell calculation holds with $h_{m_0}=u_{m_0}$,
even though the sequence need not be a smooth branch.
Indeed (4) implies $\int (u_{m_0}^2)_{2m_0} F=0$ whenever
$E_j F=0$, since only the top harmonic survives the removal of
degrees through $j$. In finite dimensions the functional on tests
therefore factors through $E_j F$, proving the existence of the
harmonic $z$ in that condition. The same reasoning holds when the
rank of the map from the fixed list of coefficient polynomials to
$E_j F$ is locally constant at the limit, because then all limiting
kernel tests have bounded continuations. In particular this holds
if the degree $j$ first-order kernel is zero. In general one must
use the limit of the allowed spaces along the sequence. A rank drop
cannot simply be ignored.

## 5. Aligned spheroids, including resonances

For a limiting spheroid aligned with the limiting axis, including
a sphere, take a convergent subsequence of the reference rotations
placing $P$ along the third coordinate, and divide $Z$ by its mean
horizontal coefficient. There $Z_0=1+(\kappa-1)s^2$, $s=\theta_3$.
The case $c=0$ is covered in Section 3. Otherwise the unit limit
in Section 4 lies in the sectoral modes by the first condition,
as proved in the common-field note.
The joint measured span includes $s\theta_i/Z$ and $s^3\theta_i/Z^2$
by contracting the second symbols with $b$ and adding the first.
Use the bounded $j=4$ tests constructed in Sections 3 and 4 of
that note, which continue through nearby arbitrary tilts. Its $\Pi_4$ denotes exact degree $E_4$ in our notation. Their
$E_4F$ vanishes exactly, and $(I-\Pi_4)F$ converges uniformly to
the zonal function $W_\kappa(s^2)$ in that note. Its pairing with
$u^2$ is strictly negative: distinct sectoral degrees are orthogonal
for a zonal weight, and each nonzero squared mode pairs negatively
by the three-root interpolation argument there. This contradicts
(4). Thus a Lipschitz radial neighborhood suffices for local exact
rigidity near aligned spheroids for the whole bounded parameter
range, allowing nearby inclinations. The global outer range already
follows from the [chord identity](chords.md).

These are local results. They do not establish that a general
candidate lies in a fitted Lipschitz neighborhood.
