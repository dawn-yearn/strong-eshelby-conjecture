# Independent audit of the polynomial pressure argument

30 December 2026. The reviewed [statement](../20261230_hyper/POLYNOMIAL_PRESSURE.md)
has SHA-256 4943AD03E838E80A63BC3F5070745092EBEC675F6A2DA77A9B5A3906C5A9E24E.
Line ranges refer to the original files listed in [versions.txt](versions.txt), before publication edits.

**Assessment.** I found no blocking defect in the implication for a single
polynomial squared roof on a bounded positive component with regular zero rim,
under both potential laws for one fixed real $c$. The arguments below
make explicit some qualifications needed when assembling the notes. I use
the compact projective family only after checking its branch crossings.
The small-isotropic-multiplicity lemma also covers multiplicity zero, so
the independent entire-extension argument can be omitted from this proof.
No argument here implies a global polynomial roof, reflection or regular
fold from the original hypotheses. This is a mathematical
review of a restricted candidate, with no formal verification.

## 1. Real data and small degrees

On the physical slice the real reflection gives $N_z=az$.
The midplane formula for $a$ has integrand
$\sqrt P/(2\pi B^{3/2})$ with $B=P+|q-p|^2$, hence $a>0$.
Transferring a vertical derivative of $-|x-q|/(8\pi)$ to the two
graphs gives $H_{zz}=-\int_D\sqrt P/(4\pi\sqrt B)$ there. The second
horizontal derivative is $a/2-3F/2$, with $F$ exactly as in
[the main note, lines 55–86](../20261230_hyper/POLYNOMIAL_PRESSURE.md).
The rim poses no differentiation problem with an interior pole. The
distance has a strictly positive lower bound on the whole real boundary.
Consequently $F(0)>0$, and its germ is constant for $c=0$.
For $c\ne0$, Section 2 below gives a polynomial germ whenever required.

A bounded positive component of a quadratic forces strict negativity of
the quadratic part in every direction by looking along lines through an
interior point. In degree three I checked [ODD_SPHERE, lines 32–138](../20261230_hyper/ODD_SPHERE.md)
and [QUARTIC_SPHERE, lines 57–82](../20261230_hyper/QUARTIC_SPHERE.md).
At a translated and normalized positive maximum, in each unoriented
horizontal direction let $a_3=|C_3(\theta)|$. The positive half-ray
forces $Q_2>0$ and $Q_2\ge\inf_{u>0}(u^2+a_3/u)$, including
the case $a_3=0$. At $0<r<1$ take $Q=Q_2+r/(1-r)$.
Choose $\rho^2+a_3/\rho<Q$. Rouché on that circle leaves exactly
one inner root of $u^3-Qu+a_3$, and there is one real outer root
on each side. The reciprocal of the positive outer root bounds both
physical rays from above in the scaled radial variable. This envelope
is continuous in direction, has nonpositive defining polynomial on both
sides and encloses the origin. Thus no later interval in the same
component contributes. Directions with $r=0,1$ have zero area.
The fourth power sum is $2Q^2$. The inner contribution has positive
series coefficients from $[u^{-4}]\, (u^2+a_3/u)^k$, strictly positive
at $k=4$ if $a_3>0$. Their weighted sum is bounded by
$2(1-r)^2 Q^2$, sufficient for integration against
$r^{-1/2}P_6(\sqrt r)$. The three integrations by parts give the
negative factor $-k(k+1)(k+2)/6$ on each $Q^{-k}$ term. The
sixth zonal moment would be strictly positive for a nonzero cubic,
contrary to the axial potential law.

## 2. Compact odd periods and the derivative at infinity

I audited [HIGH_PERIOD](../20261230_hyper/HIGH_PERIOD.md) against
[the original invariant-cycle proof, Sections 2, 4–6](../20261229_principal/invariant_period.md).
The precise external inputs are [Deligne, Théorie de Hodge II, Theorem
4.1.1(ii), p. 40](https://www.numdam.org/article/PMIHES_1971__40__5_0.pdf#page=37)
for the restriction from a smooth compactification, and [Proposition
4.2.5 and Theorem 4.2.6, pp. 44–45](https://www.numdam.org/article/PMIHES_1971__40__5_0.pdf#page=41)
for rational semisimplicity. Both apply over the connected Zariski-open
complex $y$-line after the exclusions in the proof. Applying these
theorems directly to a nonproper complement would leave a gap.

**Family and poles, lines 43–205.** A smooth projective graph resolution
can be obtained by closing the graph over the nonsingular affine surface,
resolving its closure and principalizing the boundary. At infinity the
order $b$ of the projective homogenizing coordinate is positive and
$b\le e_E\le 2b$, since at least one numerator of $u,v,z$ is
a unit there. At a zero of the moving section at infinity simultaneous
vanishing of all three parameter derivatives would kill the four possibly
nonzero graph coordinates. At an affine point it would put the pole on
the surface. Incidence on each compact smooth intersection and proper
projection of its critical locus give a Zariski-open good parameter set.
This also takes care of the inverse image of affine singularities.
Over a generic line the strict moving branch and the fixed odd pole
components have pairwise crossings at disjoint finite étale centers.
Blowing them up gives even order on each exceptional line. After removal
of square factors the local normalized double cover has either no branch
or the square root of a single regular coordinate. These are smooth
relative models, and projectivity follows from the blowups and finite
normalization. Each crossing line has connected preimage of genus zero,
branched at its two distinct intersections.

In the order estimate a derivative pair contributes $1/Q$, an unpaired
derivative $(B+b_j A)/Q$. No term loses order at a pole. If one
horizontal coordinate has maximal pole order $e_E$, its projective
direction lies in $P_d=0$ because $z^2$ costs at most $2e_E$.
For each such direction $[\alpha:\beta]$ with $\alpha\ne0$,
use many copies of $b_j=-\beta/\alpha$. Among $M$ copies at least
$M/2$ factors improve the order, counting pairs once. Keep a pure
$\partial_x$ to eliminate the pure $\partial_y^n$ term. Where
both horizontal orders are smaller all factors already improve.

For $[0:1]$, $h=1/v,\ w=u/v$ give
$\operatorname{ord}(h^d W)\ge(d-1)e_E$.
Subtracting the nearest Puiseux branch from $w$ in the wedge with
$dh/h$ gives order at least $(d-1)e_E/m_0$. The Jacobian costs
$2e_E$, the vertical factor costs at most $e_E$, and the kernel
gains $e_E/2$. Thus the positive log order in (3) is correct. For
even poles the integral order is at least one, which pays for changing
from log to ordinary differentials at a generic point. Divisorial
regularity on the smooth cover then suffices away from the deleted
curves. With a high real direction, reality forces
$2m_0<(d+2)/3$, enough for $m_0<2(d-1)/5$ for $d\ge4$.

**Odd restriction and support, lines 207–306.** Removing finitely many
intersection points preserves $H^2$ by real codimension four.
For the disjoint punctured curves the neighboring Thom groups are
$H^0,H^1$, with preserved normal orientation. On each exceptional
$\mathbb P^1$ the two punctures are fixed individually, so the action
on $H^1(\mathbb C^*)$ is the identity. This detail matters because
an involution swapping them would act by minus one. Thus the odd open
class extends uniquely to compact cohomology. Period constancy in $y$
on the initial polydisk follows from the vanishing of mixed orders and
the fixed second law. Local freezing of compact cycles away from the
branch continues that equality along loops. The rational span of the
odd compact cycle's orbit has an invariant functional, which vanishes
on each nontrivial simple summand. Poincaré duality identifies the
remaining fixed homology with fixed cohomology.

Closing the blowup centers over all $y$ preserves the product over
the smooth affine part with $u\ne x$, because all centers project
to infinity. The total quadratic extension is irreducible there by
solving for $y$, and the product chart is dense. Its union with the
projective family is contained in the smooth locus. After using Deligne
one can project the restriction to this locus to its odd part. The
product includes the bad values of $y$, so the homotopy in $r$
really is allowed. The fixed odd fiber class vanishes on that chart
and is a linear combination of divisor classes by the Thom sequence.
An exchanged pair over a boundary curve requires splitting, hence no
transverse branch intersection. Such a pair also misses the crossing
exceptionals by absence of triple points. Its period vanishes since a
holomorphic two-form restricts to zero on a complex curve. Other boundary
divisors are invariant. A regular real rim supplies a multiplicity-one
factor depending on $v$, since finitely many $u$-constant factors
cannot cover the rim. This yields a simple root after generic
specialization and irreducibility of $z^2=P(x,v)$, even with other
repeated factors.

**Rulings and trace, lines 308–394.** The homogeneous root $H r$
is integral, giving the global direction map off an observation on the
surface. The homogeneous quadratic vanishes on every odd fixed pole
because $2b-e_E>0$ there. Every blown-up branch crossing lies above
one of these poles. Consequently the unit sphere in the root chart
misses all deletions upon pullback. Its class spans the odd line by
the antipodal action and a transverse single intersection with one
ruling. The two lines pull back to the two strict lifts of $u=x$
with multiplicity one modulo boundary classes. Positive-dimensional
fibers of a generically finite map of irreducible projective surfaces
have only finitely many images. A small transverse perturbation of the
sphere avoids them and the singular points of the discriminant. The
change of variables on the other sheets omits only finitely many
points on the compact lifted sphere.

The inverse-distance derivative contributes $H^{n+1}$, its vertical
factor $H^{-1}$, and the horizontal wedge $H^{-3}$ times the
bracket in (4). The trace has $L=\sum H^{n-2}$, homogeneous of
degree $n-2$ by the leading coefficient at the observation. The
Euler identity in the note follows by expanding the two wedges
containing $dL$. On the unperturbed sphere its angular factor is
a degree-$n$ spherical harmonic against $C L_C$ of degree at
most $n-2$. The trace extends across the discriminant before undoing
the perturbation. The pairing is therefore zero. The derivative list
is independent of the observation, so vanishing on generic observations
and real conjugation indeed imply a polynomial interior potential.

## 3. Proper transport to the large pole

I checked [REPEATED_PERIOD, lines 39–193](../20261230_hyper/REPEATED_PERIOD.md)
with [PERIOD_TRANSPORT, lines 10–162](../20261230_hyper/PERIOD_TRANSPORT.md).
Finite paths avoid the discriminant. At the endpoint one needs a controlled
choice of radial maps.

* Near the real rim take the flow of $\nabla P/|\nabla P|^2$ with the
  real denominator extended holomorphically. In a uniform collar of the
  compact rim write $q=\Phi_{z^2}(q_0)$ with $P(q_0)=0$. Replace $z$
  by $z+i\eta\chi(z)$ and the flow time by its square, with $\chi=1$
  at zero. This gives a smooth homotopy of closed cycles on the surface.
  The root of $P+uv$ stays regular because its initial value is positive.
  The two sheets with opposite graph orientations add. The final projected
  cycle avoids $P=0$ and $P+uv=0$ and carries both roots.
* Use [Włodarczyk, Theorems 1.0.1–1.0.3](https://arxiv.org/pdf/math/0401401#page=2)
  on the product of the fixed divisor ideals and the two base ideals
  for $R,J$, including the two end fibers. An invertible product
  of nonzero ideals in a domain makes each factor invertible by multiplying
  by the others and the inverse product. Locally a generator of either
  numerator-denominator pair can be cancelled, leaving at least one unit.
  This resolves the rational sections in local frames and makes their
  divisors monomial. No change is needed on the chosen complement.
* At a pole of $R$, $Q/R$ is a unit. At $H=0$ and $J$ infinite
  with finite $R$, $Q/W=1-(XV+YU-XYH)/J$ is a unit. For finite
  $J$ the remaining section after extracting $H$ has nonzero
  parameter differential $(-V,-U)$ there. In the finite chart a
  simultaneous critical parameter derivative at a zero requires $R=0$
  and $(U,V)=(X,Y)$, excluded at the central fiber by $P_d(X,Y)\ne0$.
  Incidence on each central stratum gives one good generic pair, and
  compactness gives a neighborhood of the fiber. No vertical component
  is contained in the remaining section.
* A separate resolution including $Q$ on the punctured line suffices
  for finite continuation. Remove images of constant strata and critical
  values on all smooth closed intersections. These images are finite by
  algebraicity and generic smoothness over a curve. Tangent lifts in the
  proper family preserve the affine complement. At a small allowed circle
  switch to the central resolution via the common complement. This avoids
  imposing any additional requirement that a resolution preserve an
  already simple normal crossing locus. Freezing the compact projected
  cycle locally, lifting its roots and using homotopy gives holomorphic
  continuation. The same applies to the zero derivative period used for
  the correction. At fixed $s$, differentiation in $X$ gives
  $3(V-Y)/(2Q)$ times the original axial integrand.

For the radial maps **freeze the weights at the initial point**. Log
coordinate transitions for a contraction of $z_i$ differ from the
diagonal constants by terms containing $z_i$ or its conjugate, retained
under each first log derivative. The transport note gives
$A'\le-B/\max m_i+C A B$ and displacement at most $C\int B$.
For each fixed initial point its active set is constant along the path.
Thus $\int_0^\infty B\le2(\max m_i)A(0)$ for small enough $A(0)$.
This keeps the trajectory in all active charts and controls the logarithm
of every horizontal norm. The variation in one chart with margin has
coefficient $O(B)$ and forcing $O(1)$ from the initial weights.
Grönwall gives $O(1+\tau)$. At a vanishing weight the derivative of
the smooth nonnegative weight is zero, so a change of active set across
initial points does not affect this estimate.

Lift a single interval $[0,2\pi]$ on a fixed small circle. Its images
and initial derivatives form a compact family with a common positive
minimum of the horizontal norms, regardless of endpoint monodromy.
The relative log quotient by $ds/s$ is locally free. Positive orders
along every vertical prime imply product divisibility after clearing
root powers. The smooth multipliers in Section 4 are applied after this
estimate. The period is uniformly $O(|s|^\delta(1+|\log|s||)^2)$
for some $\delta>0$. This uniformity suffices for Liouville.

## 4. Divisor computations

The Puiseux input can be seen directly. Isolate a cluster of multiplicity
$m$ by a small circle in $w$. Factor the polynomial over
$\mathbb C(\rho)$ with multiplicities. The square-free part has
nonzero discriminant, so distinct roots do not collide in a small
punctured disk. The clustered roots are bounded. Every monodromy orbit
of length $l\le m$ becomes single-valued on $\rho=q^l$ and extends
by removability. Polynomial division by the cluster product leaves an
analytic unit near the root. This proves convergence and the conjugate
coefficient counts even with repeated factors. A local root cover at a
generic divisor scales orders by the ramification index and preserves
log frames.

In [REPEATED_PERIOD, lines 195–303](../20261230_hyper/REPEATED_PERIOD.md)
finite $R$ in the affine chart forces the image of a vertical prime
into $P_d=0$. Tangential rank at most one and a log normal factor give
positive wedge order. At a pole of $R$ the quotient alone gains order,
also with the pressure factor. At infinity $V=1$ the ordinary Jacobian
is $h^{-3}$ and the kernel contributes $h^2$. Subtracting a branch
depending only on $s h$ leaves $dw\wedge dh/h$ unchanged on the fiber.
The largest contact bounds its order from below. Inserting
$0\le\operatorname{ord}Q\le b=\operatorname{ord}h$ gives the stated
thresholds $2(d-1)/3$ for the axial form and $2(d-1)/5$ for pressure.

**Exceptional real direction.** In [TRANSVERSE_ORDERS, lines 28–225](../20261230_hyper/TRANSVERSE_ORDERS.md)
normalize by the order of $s h$, writing $a=\nu(w+1)$,
$\sigma=\nu(h)$, $\tau=\nu(Q)\le\sigma<1$ and $t$ for the largest
contact. I obtain the following checks.

1. If $a\ge\tau$, then $t>\tau/2$ suffices without correction.
   For $t\le a<\tau$, $m<d$ is impossible, while for $d\ge6$
   the worst limiting margin of $3t-5\tau/2$ is $1/2-3/d$.
   In a failing low degree every root displacement has order at least
   $d-2+\tau-(d-1)5\tau/6$. This is strictly above $1/2$ in degree
   four and $2/3$ in degree five. The candidate $3/4$ in degree
   five would force four contacts at most $3/4$ and a last one below
   $\tau$, insufficient. This leaves the affine-derivative cases below.
2. If $t>a$ and $a=p/q<\tau$, at most $\lfloor m/q\rfloor$
   contacts can exceed $a$. For $m<d$ the limiting margin
   $(3-q)a+q(d-1)/m-5/2$ is nonnegative. For $m=d,\ q\ge3$
   it is at least $3/2-3/q-q/d$, concave in $q$ with nonnegative
   endpoints for $d\ge6$. These replacements require a positive
   numerator $d-2+\tau-ma$. Otherwise $3a$ already suffices in
   that range. In degrees four and five with $m=d$ use exactly one
   higher contact and either sign of the numerator. The limiting
   margin is $d-7/2-(d-3)a$. The only failures are $2/3,3/4$ for
   four and $4/5$ for five. All but at most one root lie in the
   conjugate group, and a remaining root has integral exponents.
3. For $m=d,\ q=2$, only full groups of $n=\lfloor d/2\rfloor$
   matching and opposite coefficients can require correction. The same
   $C^2$ works globally. If $a<1/2$ the contact sum is too small.
   For $a>1/2$ even degrees allow only $d=4,\tau=0$, while an odd
   last root contributes at least $n-1+\tau$. A nonmatching coefficient
   at $a=1/2$ likewise gives only the harmless even endpoint. On matching,
   set $M=3/2-(2-\tau)/n$. Then $t\ge M\ge(1+\tau)/2$. The cross
   terms of orders $1/2+\sigma,2\sigma,1+\sigma$ suffice. The residual
   square has order $1/2+a'$, with $a'>1/2$ the next contact. If
   $a'<\min(1,M)$, conjugation fixing the first root coefficient leaves
   at most $n/2$ contacts above $a'$, giving $t\ge2M-a'$. The
   resulting margin is at least $3(1-\tau)/2>0$. For $a'\ge M$
   use the same inequality for $t+a'$, and for $a'\ge1$ the bound
   $t\ge(1+\tau)/2$ suffices.

**Second direction.** [SECOND_DIRECTION, lines 10–195](../20261230_hyper/SECOND_DIRECTION.md)
uses $m>2(d-1)/5$ together with a different root above $2(d-1)/3$.
Their sum excludes $d\ge16$. Rounding both strict thresholds in
degrees 4–15 gives only $(5,2),(8,3)$. Failure of $t>5\tau/2$
forces all displacements from one another to have orders respectively
above $3/2,2$. The truncation is integral by conjugation. The next
possible exponents are $K=2,7/3$. In $\xi=w-w_c$ the operator
acts by $V_*\xi=K\xi$, $V_*\rho=\rho$. Subtracting the identity
on $W=\rho^{2-d}F$ kills weight $d-1$ in $F$. When
$\nu(\xi)<K$ the monomial $\xi^m$ uniquely minimizes order and
the surviving terms gain at least $1/m$. When $\nu(\xi)\ge K$
they give order at least $1+1/m$ in $W$. This yields the gain
$\min(\tau,1/m)$ for the exact subtraction at $\tau>0$. At
$\tau=1$ the lower bounds would be $0,1/6$, improving strictly
as $\tau$ decreases in that range.

The revised lines 170–176 now address the transition at **finite
nonzero $h$**. A vertical component meeting the cutoff has finite
$R$ and constant $w=w_1$ there, after shrinking to exclude other
roots. When $h$ has order zero, $s h$ still vanishes, $\tau=0$
generically, and the preceding argument for $W$ applies unchanged.
Hence $V_*R,V_*Q$ have nonnegative orders and $V_*w$ vanishes.
The contraction has factor $(V_*w)\,dh/h-dw$ of strictly positive
log order. At $h=0$ any component with positive $\tau$ lies in the
inner box since $W=0$ there. Thus $d\chi$ meets only the unit-$Q$
components away from horizontal divisors. Bounded $W$ excludes poles
of $R$ on the support, and $R,\mathcal N$ are units by the choice
of box. The operation is exact on each lifted fiber, with $d$ the
ordinary real exterior derivative for the smooth cutoff. Its primitive
need not be bounded as $s\to0$.

## 5. Closing the affine-derivative exception

In the low-degree failures above the displacements are all of order at
least $a_0=2/3$ or $4/5$. Symmetric polynomials in the roots force
every term $(u+v)^i v^j$ of $P+uv$ to satisfy
$j\le (1-a_0)(d-i)$. Thus $j\le1$ and $i\le1$ when $j=1$.
Consequently $P_{p_2}$ is affine. I checked the argument with
[DILATION_SUPPORT, lines 30–77](../20261230_hyper/DILATION_SUPPORT.md)
and [the affine envelope, lines 25–59](../20261227_foundations/03_affine_envelope.md).
Only its translation-speed case is necessary.

Write $N_j$ for the Newtonian potential with $\Delta N_j=1_{\Omega_j}$
in total dimension $j$, and put $T=\partial_t,\ t=|Y|^2/2$.
The radial identities are $\Delta_{j+2}T=T\Delta_j$ and
$\Delta_{j+2}=\Delta_j+2T$. Hence $2TH=N_3-N_5$ by decay and
the whole-space Laplacian in dimension five. There is no hidden rim mass.
Each lifted boundary is smooth by the regular rim condition. The potentials
are $C^1$ across it and smooth to either side. For a direct justification
one can match the source to arbitrary order in signed distance $d_+$
inside by a sum $\sum_{j=2}^M a_j d_+^j$ with smooth normal extensions.
The Laplacian determines each next coefficient by the nonzero diagonal
$j(j-1)$. The remainder has arbitrarily high finite regularity by
interior elliptic regularity. The same construction with $\Delta H=N_3$
begins at order four after removing a smooth term. At the axis one can
take even smooth one-sided extensions by averaging over the radial group.
Then $T$ acts smoothly up to each side, and $TH$ is $C^1$ across
the lifted interface. Equivalently the distributional identities off
the axis extend across it by bounded first derivatives and codimension
at least three in the five-dimensional calculation.

If $H_{zz}=g(p)+kt$ inside, then $A=TH$ solves $A+2tA_t=g+kt$.
Regularity at zero gives $A=g+kt/3$, so $TN_5=b=a-2k/3$ there.
The exterior fields $U=a-TN_3,\ V=b-TN_5$ in dimensions five and
seven vanish on the generating boundary. The jump of the Hessian of
each $N_j$ from inside to outside is $-n\otimes n$, by continuity
of its gradient, tangential differentiation and the Laplacian jump.
Both exterior fields therefore have outward derivative
$\psi=(2l+|\nabla l|^2)^{-1/2}$, $l=P/2$, first away from the axis,
then up to it. The lifted exteriors are connected by increasing the radius.

For completeness, with $F_0=-\nabla l$, $p=\psi^2$, the seven-dimensional
harmonic representatives for $1,(F_0)_i,x_i$ are respectively
$K=TU,\ V_i,\ V_i+x_i K-U_i$. Their traces are $p f$.
Taking one normal derivative gives
$-\partial_n G=\psi(\operatorname{div}(F_0 p f)+3p f)$ for each
representative $G$, by the boundary radial Laplacian calculation in
the affine envelope. The mixed term $x_i K-U_i$ cancels at leading
order at infinity, and $K$ has a strictly positive monopole from
the mass of the three-dimensional body. By positivity and Kelvin
inversion $G/K$ obeys the maximum principle including infinity.
Its boundary normal derivative is $-\psi F_0\cdot\nabla f$, so a
nonconstant trace cannot attain a global extremum at an interior
projected point by Hopf's lemma. In coordinates where $l_x$ is
affine, the polynomial itself has the form
$l=A x^2/2+(B y+C)x+J(y)$. Subtract from $l_y$ the affine
term $Bx$ and the chord of $J'$ on the projected interval.
Any nonzero remainder gives just such a forbidden extremum. Thus the
roof is quadratic, impossible in the exceptional degrees.

This completes the degree split. In the nonexceptional high-multiplicity
case the entire $F(tX,tY)$ tends uniformly to zero at infinity by
Sections 3–4, contradicting $F(0)>0$. In the lower-multiplicity case
the same transport already contradicts the constant $a>0$.

## 6. Adversarial local tests and limits

The [exact script](check.py) and [output](check.log) use single-threaded
SymPy 1.14.0 in the existing pinn_torch environment. For the tests
$P=W_{\rm phys}-|p|^2$, $\epsilon=10^{-8}$, and $(X,Y)=(2,3)$.
Each has a regular bounded positive component near the unit disk, by
the negative radial derivative between radii $1/2$ and $2$ and
the strict opposite signs at these radii. They test the necessity of
local cancellations. They are not claimed to satisfy either physical law.

| Degree | $W_{\rm phys}$ | Local substitution | Raw log order | Corrected |
|---|---|---|---:|---:|
| 4 | $1+\epsilon(p_1^2-2p_2)^2$ | $s=t^2,\ h=t^{198}H^2,\ w=-1+2(1+i)t^{100}H+t^{199}Z$ | −96 | 2 |
| 5 | $1+\epsilon p_1^3 p_2^2$ | $s=t^2,\ h=t^{200}H,\ w=1+t^{403}Z$ | −97 | 103 |
| 8 | $1+\epsilon p_1^5 p_2^3$ | $s=t,\ h=t^{102}H,\ w=1+t^{240}Z$ | −15 | 87 |

Here $t$ is the local parameter of the tests, and $H,Z$ are free
chart variables. Take the relative wedge before evaluating the scalar
factors at $H=Z=1$. In the first case its order is 199 since the
order-100 term depends only on $H$ at fixed $t$. In the other cases
it is 403 and 240. The Lie correction is checked directly from the
vector field before substitution. The finite arithmetic check through
degree 300 is only a regression test. The all-degree conclusions above
use the inequalities, without extrapolation.

For reuse, preserve compact rather than open monodromy in Section 2,
the fixed-weight radial construction, the two cutoff regimes, and the
global polynomial identity in the branch calculation. The argument
does not automatically transfer to a rational or implicit roof with
additional singularities or to general Lipschitz geometry.
