> **Release v0.3.0 note.** Candidate proof note: static affine energy via bounded variation on nested gaps. Internally checked.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# Static affine energy by temporal regularization on nested gaps

30 December 2026. This proves the affine energy inputs to
[SECTOR_AUDIT §§1–2](sector_audit.md) by a different route.
Use only §§1–3 of the [physical flow](flow_square.md)
and the elementary envelope and increment properties in
[ENVELOPE_EVENTS §§2–3](../notes/envelope_events.md).
This argument requires no differentiable motion of the endpoints,
analytic count of intervals, regular split graphs, or speed law.
It allows a general refinement of a parent interval, even into
arbitrarily many children and a remaining closed contact set.

## 1. Inputs and conclusion

Use increasing inward time \(0<t<a\), \(x=(p,z)\), gap set \(D_t\),
envelope \(U_t\), \(F_t=\partial_z U_t\), \(\rho_t=\Delta U_t\).
Let \(N\) be the physical Newtonian potential and \(F=N_z\).
For the containing gap \(I=(l,r)\) of midpoint m and half-width h put
\[
 V_t=z-m,\qquad P_t=\tfrac12(h^2-(z-m)^2),\qquad
 D_t^\phi=H(p,z)-\overline H_I,\qquad \partial_z H=\phi.
\]
Here H and \(\phi\) are polynomials, and the bar is a vertical
average. Outside use the singleton \(\{z\}\), making all three
fields zero. Set
\(G^\phi_{[u,v]}=\int_u^v D_t^\phi\,dt\). The conclusions are
\[
 \begin{split}
 [G^{x_i}_{[u,v]},G^{x_j}_{[u,v]}]
   &=\int_u^v (J_{s(t)})_{ij}\,dt
      -\tfrac13 e_i e_j\big(A(v)-A(u)\big),\\
 A(t)&=\|\nabla U_t\|_2^2,\qquad
 J_{s(t)}=\int xx^\top\,d\rho_t.
 \end{split}                                                   \tag{1}
\]
Here e is the vertical unit vector and brackets denote the
homogeneous Dirichlet pairing. Disjoint affine increments are
orthogonal by the elementary increment argument. Consequently
(1) gives exactly the stopped static energies used in the audit
by step approximation and passage to the endpoints.

For precision the needed elementary facts are as follows.
On each compact positive time window strictly below a the gaps
lie in a fixed ball. Both \(U_t,F_t\) are uniformly Lipschitz in
space and time there, and \(\partial_t U_t=-P_t,\ \partial_t F_t=V_t\)
a.e. Underlying these facts are the differentiable tangent
chord, the uniform Lipschitz bound on F, and the nesting of
the gaps. The energy fields \(F_t\) and \(G^\phi_{[u,t]}\)
are weakly continuous in t, and
\[
 [F_v-F_u,G^\phi_{[u,v]}]=(v-u)\int\phi\,d\rho_v .              \tag{2}
\]
Indeed an earlier increment has vertical derivative
\((v-u)\phi\) in the surviving gaps. Mollify and use strict
nesting for a later measure, then pass by weak continuity.
Pairing against \(F_u\) gives zero by zero means of the later
increment and its derivatives on the earlier gaps. The same
argument gives orthogonality of disjoint affine increments
since the vertical primitive of an affine function can be
chosen with constant Laplacian. For regularity, the time
integrand is a polynomial in \(x,V_t,P_t\) since
\(m=z-V_t,\ h^2=V_t^2+2P_t\). The latter two fields have
uniformly bounded variation in t by nesting. Integration by
parts in time with the Lipschitz potentials then bounds spatial
differences of the integral by a constant times displacement.
These points are detailed in the cited §§2–3.

## 2. Bounded variation of first derivatives

In this proof write
\(\mathbf a_t=\nabla F_t,\ \mathbf b_t=\nabla U_t\).
Choose versions on almost every vertical line as follows.
On each gap
\[
  \mathbf b_t(z)=\nabla N(p,l)+(z-l)\mathbf a_t(z),\qquad
  \mathbf a_t(z)=\frac1{r-l}\int_l^r\nabla F(p,y)\,dy .          \tag{3}
\]
Use the physical fields on singletons. In fact at a spatial
differentiability point of \(U_t\), freeze the weight and the
length of its maximizing chord and translate both endpoints
with x. The translated competitor touches from below and so
has the same gradient there. It gives the linear interpolation
of the endpoint gradients in (3). Off gaps use equality with
the original function and the same touching argument. Since
\(\partial_z\nabla N=\nabla F\) is bounded, \(\nabla N\) is
absolutely continuous along almost every such line. Differentiating
the interpolation vertically gives the second part of (3).
On the contact set the derivative agrees a.e. with the original
derivative. These choices give a uniformly Lipschitz function of z
for \(\mathbf b_t\), including across gaps, with derivative
\(\mathbf a_t\) a.e. The construction is valid as a representative
at each fixed t and also jointly almost everywhere.

Fix a compact interior time window and \(x\notin\partial\Omega\)
on a good line. Write \(d_x=\min(1,\operatorname{dist}
(x,\partial\Omega))\). On a containing interval of length L
the essential oscillation of \(\nabla F\) is at most
\(C\min(1,L/d_x)\). For \(L<d_x/2\) use the harmonic interior
estimate on the bounded gradient in the exterior or affinity in
the body. Otherwise use boundedness. Upon refinement to a nested
interval of length \(L'\le L\) this bounds the change of its
average by \(C(L-L')/\max(L,d_x)\), including the singleton
case at such x. Summing gives
\[
   {\rm Var}_t\mathbf a_t(x)\le C(1+|\log d_x|).
\]
For \(\mathbf b_t\), the displacement of l costs at most
\(C(L-L')\) in (3), as does the change of the average after
multiplication by the remaining length. Hence its variation is
bounded. Changes occur only in a fixed ball. The logarithmic
majorant is square integrable by the linear volume bound for
thin boundary layers of a bounded Lipschitz domain.
The fields \(V_t,P_t\) have bounded variation for the same
nested partitions directly from their formulas. No endpoint
velocity estimate has entered.

All representatives have left and right time limits at every
interior level on these lines. For positive limiting length use
the limiting endpoints, and for zero length use continuity
of the physical gradient at x. Off a spatial null set these
give all the indicated traces. In particular the limiting
profiles of \(\mathbf b_t\) are still locally Lipschitz in z
and their vertical derivatives are the corresponding traces of
\(\mathbf a_t\) by dominated convergence. Likewise the traces
of \(P_t\) have vertical derivatives the negatives of the
corresponding traces of \(V_t\). The latter assertion uses
continuity across the endpoints of each parabola. Write
\(\Delta f=f^+-f^-\) for a time jump below.

## 3. A jump constraint without parametrizing the interface

The key relations as space-time distributions are
\[
      \nabla V=d_t\mathbf a,\qquad \nabla P=-d_t\mathbf b .
                                                               \tag{4}
\]
On the right the measures in time are integrated against dx.
For almost every x, simultaneously at all time jumps,
\[
             \Delta P\,\Delta\mathbf a+
                         \Delta V\,\Delta\mathbf b=0 .           \tag{5}
\]
Here is a regularization proof. Work on a slightly larger compact
interior time window. Smooth V in the future using a nonnegative
unit mass kernel supported on displacements
\((\epsilon,2\epsilon)\), and P in the past on
\((-2\epsilon,-\epsilon)\). Denote these two values by
\(V_\epsilon^+,P_\epsilon^-\). Both are spatially Lipschitz for
fixed \(\epsilon\) by their expressions as time derivatives of
Lipschitz potentials after convolution. Compute the spatial
gradient of their product using (4). Its distributional limit is
\[
         P^-\,d_t\mathbf a-V^+\,d_t\mathbf b .
\]
Indeed in the term with a measure at time r from \(d_t\mathbf a\),
the test time is in \((r-2\epsilon,r-\epsilon)\), so P is
sampled strictly before r. In the other term V is sampled strictly
after r. Boundedness and the variation bounds justify dominated
convergence against each time measure and then over x. Reversing
the choices gives \(P^+\,d_t\mathbf a-V^-\,d_t\mathbf b\).
Both products tend locally in \(L^1\) to VP. Thus the measures
are equal. Disintegrating in x gives equality as time measures
for almost every x, by a countable dense family of continuous
tests. Their atoms give (5).

For \(D^\phi=\mathcal D(x,V,P)\) the polynomial from §1,
the gradient in space is a time measure with square integrable
bound on its total variation in x. The time primitive
\(\mathbf g^\phi_t=\nabla G^\phi_{[u,t]}\) therefore has
pointwise bounded variation in time with the same type of
bound. Its jumps satisfy
\[
 \Delta\mathbf g^\phi=
    \int_0^1
       \big(\mathcal D_V(x,V_\theta,P_\theta)\Delta\mathbf a
          -\mathcal D_P(x,V_\theta,P_\theta)\Delta\mathbf b\big)
       \,d\theta ,                                            \tag{6}
\]
where \((V_\theta,P_\theta)=(V^-,P^-)+
\theta(\Delta V,\Delta P)\).

To see this smooth both arguments in time by the **same** smooth
nonnegative kernel \(\kappa_\epsilon\) of unit mass supported
on \((-\epsilon,\epsilon)\). Apply the ordinary chain rule in
space. The explicit derivative in x is bounded and contributes
no time atoms. The other two terms are
\(\mathcal D_V(\kappa_\epsilon*d_t\mathbf a)-
\mathcal D_P(\kappa_\epsilon*d_t\mathbf b)\), with the
derivatives of the polynomial evaluated on the smoothed
arguments. Against a time measure at r write the test time as
\(r+\epsilon y\), with weight \(\kappa(y)dy\).
The smoothed arguments converge pointwise to the interpolated
values with \(\theta=\int_{-\infty}^y\kappa\), pushing this
weight forward to \(d\theta\). Dominated convergence uses
§2, and proves (6) including the variation bound. The primitive
of the resulting measure, right continuous in time at almost
every x, has the claimed gradient as a distribution after a
time constant is fixed. In fact it is right continuous into
\(L^2(dx)\) by the variation bound. Weak continuity of the
actual gradients of the increments then gives agreement at
every fixed time and excludes atoms at fixed times in \(L^2\).
One may equally subtract the right-continuous primitive at u
and use the zero increment there. A countable collection of
polynomials can be treated on the same full-measure set, as
needed for the measure argument in §5.

## 4. All jumps on a fixed line

At any jump with nondegenerate old interval where z is an
endpoint, the new interval is a singleton. Indeed a surviving
point in an open gap has a neighborhood contained in all earlier
gaps. In this endpoint case \(\Delta P=0\), \(\Delta V\ne0\)
and \(\Delta\mathbf b=0\). Set
\(w=\Delta\mathbf a/\Delta V\). If instead z is interior to its
old limiting interval I, every point in I has the same old
limiting interval by nesting. The right partition is the one
at the level itself, by persistence of compact subintervals
inside open gaps. If the partition did not change on I there
is no jump. If it changed, each new interval inside I is a
proper subinterval or singleton. Thus \(P^--P^+>0\) throughout
the interior of I.

At such a genuine refinement the function
\(\Delta\mathbf b/\Delta P\) is locally Lipschitz on I.
By (5) its vertical derivative is zero a.e., since the numerator
of that derivative is
\(\Delta\mathbf a\,\Delta P+\Delta\mathbf b\,\Delta V\).
Consequently a **single vector** w on this entire parent satisfies
\[
       \Delta\mathbf b=-w\Delta P,\qquad
       \Delta\mathbf a=w\Delta V.
\]
These statements concern almost every line, with all its time
jumps covered. The null set for (5) is independent of time.
For a fixed line there are at most countably many genuine
refinements of old open intervals. Each separates a pair of
rational heights connected in one gap at every sufficiently
close earlier level and disconnected at this level. This can
happen at most once to each pair. Endpoints of these parent
intervals are immaterial for the vertical integrals. With old
interval of zero length there is no jump off the previously
excluded spatial null set.

In both cases (6) now reduces to the ordinary finite difference
\[
               \Delta\mathbf g^\phi=w\Delta D^\phi .           \tag{7}
\]
In particular the horizontal affine jumps are \(p_i\Delta\mathbf a\).
The proof allows a change of the gap configuration at a fixed
time on many lines without assigning it a regular horizontal
normal.

## 5. Recovering the measure needed for the energy derivative

For any fixed compact interior window \([u,v]\), products of
increments of two pointwise gradient paths summed along
partitions of mesh tending to zero converge after spatial
integration to the integrated sum of products of their jumps.
For a scalar pair this follows by integrating against the
product of their finite variation measures the indicator
that the two time arguments belong to the same partition
interval. It tends to the diagonal indicator, with the
half-open interval convention. The square integrable variation
bound permits integration in x.

In particular (2), summed over partitions and using weak
continuity of the source measures, gives
\[
   \int dx\sum_{r\in(u,v]}
       \Delta\mathbf a_r\cdot\Delta\mathbf g^\phi_r
          =\int_u^v\int\phi\,d\rho_t\,dt .                      \tag{8}
\]
The same proof permits any polynomial \(\phi\), and only a
countable family of monomials is needed. Define the positive
measure \(\nu(dt\,dp\,dz)=dp\,dz\sum_r|\Delta\mathbf a_r|^2
\delta_r(dt)\). Measurability follows, for instance, from the
representation \(\sum_j\Delta\mathbf a_j\,d_t\mathbf a_j\)
using measurable one-sided limits and the variation kernels.
At each endpoint jump assign the probability \(\lambda\) on
the old interval I with triangular density having its mode at
the exiting endpoint z. Its defining formula is
\[
  \int\phi(p,y)\,d\lambda(y)
     =\frac{H(p,z)-\overline H_I}{z-m}.
\]
This follows by integrating \(\phi=\partial_z H\) along I.
At a refinement of a parent I assign instead the probability
on that parent with density proportional to
\(P^-(p,y)-P^+(p,y)\). This is the same probability for all
interior points of a given refined parent. These are measurable
kernels since limiting endpoints are obtained by one-sided
limits of the gaps of open sections, and normalization uses
integration over the limiting interval.

To see that these probabilities disintegrate the pairing in
(8), use (7) directly at an endpoint. On a refined parent use
\[
 \int_I \Delta V\,\Delta D^\phi\,dz
       =\int_I(P^--P^+)\phi\,dz,\qquad
 \int_I(\Delta V)^2dz=\int_I(P^--P^+)\,dz .                    \tag{9}
\]
Indeed \(V^\pm,D^{\phi,\pm}\) are the residuals of z and H
after orthogonal averaging on the old and new partitions.
The two averaging projections are nested. Thus the product
of the jumps integrates to the loss of the residual pairing.
On each interval \(\int V D^\phi=\int P\phi\) by vertical
integration by parts. This also works on countably many
children and a closed remainder where the new residual is zero.
Since w is constant on the parent, (9) gives exactly the
pairing against \(\nu\) followed by \(\lambda\). By polynomial
density on the compact spatial support and (8) on every time
interval this proves the identity of measures
\[
     dt\,d\rho_t(p,y)
       =\int d\lambda_{t,p,z}(y)\,d\nu(t,p,z).                 \tag{10}
\]
The right side retains t and p, integrating out z. In particular
it is legitimate to use bounded Borel functions of the two
one-sided interval limits against this identity. No assumption
on a density of \(\rho_t\) is involved.

## 6. The vertical energy

Write \(W=D^z,\ T=D^{z^2}\), the interval residuals of
\(z^2/2,z^3/3\). On each interval of midpoint m and radius h,
direct integration or centering yields
\[
      \int_I(V T-W^2)\,dz=\tfrac13\int_I P^2\,dz.
\]
In centered coordinates \(r=z-m\) the terms with m cancel in
the integral. The remaining left side is \(4h^5/45\).
Taking differences of old and new residual pairings gives
\[
 \int_I\big(\Delta V\,\Delta T-(\Delta W)^2\big)\,dz
      =\tfrac13\int_I\big((P^-)^2-(P^+)^2\big)\,dz.             \tag{11}
\]
By (7), the contribution of a refined parent to the jump sum
for \(\mathbf a,\mathbf g^{z^2}\) minus the jump square of
\(\mathbf g^z\) is (11) times \(|w|^2\). By (9)–(10) this
is exactly a third of the integral of \(P^-+P^+\) against
the corresponding piece of \(dt\,d\rho_t\).

At an endpoint the jump defect divided by its mass
\(|\Delta\mathbf a|^2\) is the variance of height under
the endpoint triangle, \(2h^2/9\). The mean of P there is
\(h^2/3\), by direct integration. Except for endpoints of
refined parents, already negligible, the old and new parabolas
agree in the interior of that interval. Thus this case gives
the same formula. No division is needed on zero mass events.
Summing over partitions, disjoint affine orthogonality gives
\[
 \int_u^v\int z^2\,d\rho_t\,dt
       -\|G^z_{[u,v]}\|^2
      =\tfrac13\int_u^v\int(P^-+P^+)\,d\rho_t\,dt .            \tag{12}
\]
For any horizontal coordinate one instead uses the jump factor
\(p_i\) in (7), so the remaining entries in (1) follow directly
from (8)–(10).

Finally compare two times in the Newtonian energy using
\[
 A(t+\epsilon)-A(t)=
      \int(U_t-U_{t+\epsilon})(d\rho_t+d\rho_{t+\epsilon}).
\]
The right side is \(O(\epsilon)\) on compact interior windows,
so A is locally absolutely continuous. Divide by \(\epsilon\),
integrate against a compactly supported continuous time test
and shift time in the second term. The one-sided averages of
the parabolas converge to the indicated right and left limits.
This holds pointwise on the relevant measure, since the
envelope formula gives \(U_t-U_{t+\epsilon}
=\int_t^{t+\epsilon}P_q\,dq\) for each fixed x by the
one-dimensional maximizing chord argument. The parabolas are
bounded on the window, so dominated convergence gives
\(A'(t)=\int(P^-+P^+)\,d\rho_t\) a.e. Inserting in (12)
proves (1).

Strong continuity of the affine increments at the physical
top follows from weak continuity and orthogonality on compact
positive windows including the top. At zero use
\(\operatorname{tr}J_{s(t)}=O(t^{-2/3})\), the nonnegative
correction in (1), and \(A(t)\to0\). Thus no endpoint cost is
lost. This proof supplies the static energy for the sector
calculation. It makes no assertion about speed or the full
moving trial bracket.
