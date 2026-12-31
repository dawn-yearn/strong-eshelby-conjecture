> **Release v0.3.0 note.** Internal audit of the inertia criterion and the reduction of the scalar test to static affine increments.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# Audit of the oblique inertia criterion

30 December 2026. I checked [oblique_sector.md](archived_inertia_criterion.md),
SHA-256 prefix C436CBE2, against the physical flow D209B463 and
the earlier envelope proofs. The sign, constants, interpolation at the
spectral endpoint and the two-endpoint extension hold under the stated
first-law assumptions. The two occurrences of the second law are
the identification of the physical trace and the final use of the
chord inequality. The strictly positive trace conclusion itself
needs only the first law. My check of the flow, including the
time-dependent projections, is in [ENVELOPE_VARIANCE §5](../notes/envelope_variance.md).

Below I give a reduction of the scalar test to **static affine**
increments. This avoids the stopped energy, moving coefficient
bracket, moving trial cutoff and interpolated trial assumptions.
The proof here initially uses the static event measure in
[ENVELOPE_EVENTS (2)](../notes/envelope_events.md),
CC500009. The distinction matters for a split of a gap into two
or more children.

An independent proof of exactly the needed energy identity is now
in [STATIC_BV](static_bv_energy.md). It replaces the event argument below
through \(\int_0^t C=A(t)/3\), without assuming any parametrization
of the split sets.

## 1. The needed static result

Use t increasing inward to a, and s increasing outward from zero,
related by \(s=2\int_t^a I\). Unless subscripted all potentials
and intervals are at t. Write \(J_s=J+s\,\mathrm{Id}\),
\(j_s=(J_s)_{zz}\), \(H=(J_s)_{hh}\), \(q=J_{hz}\),
\(\ell=H^{-1}q\), \(d=j_s-q^\top\ell\), \(v=J_s^{-1}e\).
Let \(U,F,\rho,P,V,I,A,K,b,Y,W,R\) have the meanings in
[oblique_flow](flow_square.md).
Define
\[
 \begin{gathered}
 T_*=t j_s+K=\int_0^t j_{s(u)}du,\qquad
 Q_h=\int_0^t\ell(u)\cdot q\,du,\\
 Z(t)=\int_0^t\frac{z^2-m^2-h^2/3}{2}\,du,\qquad
 L(t)=\int_0^t\ell(u)\cdot p\,V_u\,du.
 \end{gathered}
\]
The integrand of Z is zero off the gaps and the gap data in it
are at u. The equality for \(T_*\) follows from \(K'=2tI\).
Use the real homogeneous Dirichlet pairing. Orthogonality of
static increments and the three affine brackets in (2) above yield
\[
  \|Z\|^2=T_*-\int_0^t C,\qquad
  [Z,L]=\|L\|^2=Q_h .                                      \tag{1}
\]
The bounded continuous coefficient \(\ell\) can be approximated
by step functions. At the lower end \(s=O(t^{-2/3})\) by the
radius bound, so the energies converge also at zero. The resulting
energy fields agree with the pointwise integral representatives
locally in distributions by the same radius bound. They are
strongly continuous in t. The lower-end estimates used below
are justified in [ENVELOPE_VARIANCE §3](../notes/envelope_variance.md).

The remaining scalar identity \(A'=3C\) can be extracted entirely
from the **static** event representation, as in the regression
paragraph in [MOVING_EVENTS](../notes/moving_events.md).
For completeness, \(A(t+\epsilon)-A(t)=
\int(U_t-U_{t+\epsilon})(d\rho_t+d\rho_{t+\epsilon})\).
In distribution in t, shift the second term and use bounded
one-sided difference quotients on positive windows. Since
\(U'=-P\), the two terms give the sum of new and old parabolas
against \(dt\,d\rho_t\). During endpoint erosion both parabolas
agree in the interior, and \(2\int P\,d\lambda=3\sigma^2\)
for the endpoint triangle. At a split the triangle weighted by
the binary event mass is \((P_{\rm old}-P_{\rm new})|w|^2 dz\).
For a simultaneous split these differences telescope with the
same splitting gradient w. Thus the sum of the two parabolas
gives the loss of \(\int P^2 dz\), times \(|w|^2\). As the
integral on a gap of length r is \(r^5/120\), the binary loss
is \(3W_{\rm split}\sigma^2\), also additive across a
simultaneous split. The compact-window bounds justify the time
shift by dominated convergence. Hence \(\int_0^t C=A(t)/3\),
using \(A(0)=0\). Neither speed nor boundary velocity estimates
are needed once the static representation is known.

## 2. The stopped field derived from three static pairings

Put \(P_*=zF+U=Y_z+2(\nabla\Delta^{-1}F)_z\). The following
relations hold with no event calculations beyond (1).
\[
    \|P_*\|^2=T_*+A,\qquad [P_*,Z]=T_*,\qquad [P_*,L]=Q_h .
                                                               \tag{2}
\]
In fact \([Y_z,zF]=t j_s+b_z\), \([Y_z,U]=b_z=A/2-K\)
by the physical flow calculation. Also
\(\int F\partial_z P_* = 3K/2\) by integration by parts with
a cutoff at infinity. This proves the first pairing.

For the other two, testing first with increments strictly earlier
than t gives \([Y_z,Z]=t j_s\) and \([Y_z,L]=Q_h\).
Indeed the derivatives on the later gaps are respectively z
and \(\ell\cdot p\) times the increments of level. Use step
coefficients, mollification and strict nesting, then pass by the
energy convergence. The remaining terms require
\(\int F_t\partial_z Z(t)=K/2\) and
\(\int F_t\partial_z L(t)=0\). Since
\(F_t=\int_0^t V_u du\) in \(L^2\) with
\(\|V_u\|_2=O(u^{-5/6})\), it suffices to pair with \(V_u\).
The pairing with either vertical derivative of a later increment
is zero. First separate times strictly. The increment is supported
away from earlier endpoints on almost every line by strict
nesting and has zero integral on each earlier gap. Integration by
parts there uses \(\partial_z V_u=1\). Then pass by continuity in
energy. On \(D_u\) the earlier derivatives of Z and L stopped
at u are \(uz\) and \(\int_0^u\ell\cdot p\), respectively.
Thus the pairings against \(V_u\) are \(uI(u)\) and zero.
Integration in u proves (2).

On each gap the identity
\[
      zV-P=\tfrac32(z^2-m^2-h^2/3)-2mV
\]
gives the **actual** scalar trial in the principal proof,
\[
   \psi_t=\frac{P_*-3Z}{2}+L
           =\int_0^t(\ell\cdot p-m)V\,du .
\]
Here we used \(U_0=F_0=0\) as local distributional limits.
Expansion of its energy using (1)–(2) gives
\[
 \begin{aligned}
 Q&=\tfrac14(T_*+A)+\tfrac94(T_*-A/3)
         -\tfrac32 T_*+Q_h-3Q_h+Q_h\\
  &=T_*-A/2-Q_h=\int_0^t d\,du-A/2 .                         \tag{3}
 \end{aligned}
\]
For \([R_t,\psi_t]=[R_t,U_t]\) stop at \(r<t\). The vertical
derivative of \(U_r-\psi_r\) is \(rz-\int_0^r\ell\cdot p\)
on \(D_r\), by the formula in terms of \(P_*,Z,L\).
If Z and L are cut off near zero and approximated by finite
static increments, this derivative remains affine with possibly
changed coefficients. The approximants are Lipschitz on compact
windows by the static regularity estimate. Multiply by a cutoff
equal to one on the earlier gap set and mollify, using strict
nesting exactly as for \([Y_z,Z]\). The cutoff cost vanishes
at infinity since \(zF,U=O(|x|^{-1})\) there. Remove the static
approximations in energy and pass \(r\uparrow t\) by weak energy
continuity. This proves the required pairing through every
positive t. No differentiability at a newly formed contact is
assumed.

## 3. Directional inequality and equality

Put \(G=[R,U]\), \(\lambda=J_s^{-1}b\),
\(\widehat\lambda=\lambda+dG_z v\),
\(\gamma=\widehat\lambda_h+\int_0^t\ell\,du\), \(y=-q^\top\gamma\).
By \(b_z=A/2-K\), (3) is exactly \(Q=y+dG_z\).
Outward differentiation, denoted by a dot, gives
\(H\dot\gamma=\omega_h-\widehat\lambda_h\), since
\(\dot b_h=\omega_h\) and \(H\ell=q\) cancel the two terms
involving \(\dot t\). Thus for
\(f=J_s^{-1}(H\gamma,0)=(\gamma,0)+yv\),
\[
      J_s\dot f=G-v Q,\qquad e^\top J_s f=0.
\]
Consequently the integrand of the physical square has the
decomposition, on \(Q>0\),
\[
 \|R\|^2+2v\cdot G
    =\|R-G\psi/Q\|^2+
      (|J_s\dot f|/\sqrt Q-\sqrt3 |v|\sqrt Q)^2
       +2\sqrt3|v|\,|J_s\dot f|+4\dot f_z .                    \tag{4}
\]
At zero Q use \(G=J_s\dot f=0\), retaining \(\|R\|^2\).
All terms are integrable since Q is bounded,
\(R,J_s^{-1}\in L^2(ds)\) and \(|G|^2\le Q\|R\|^2\).
At infinity \(f\to0\) by the moment estimates. At zero
\(G\to0\) by the physical limit of \(P,\rho\) and the
energy convergence of F. Thus \(f_z(0)=Q(0)/d(0)\).

Diagonalize J and set \(u_i=e_i f_i(0)\). Cauchy and the
triangle inequality give
\(\int |v|\,|J_s\dot f|\ge\sum|u_i|\).
Since \(\sum j_i u_i=0\), one has
\(\sum u_i\le (j_+-j_-)\sum|u_i|/(j_++j_-)\),
using only eigenvalues whose eigenspace has nonzero e projection.
The coefficient is at most \(\sqrt3/2\) precisely for
\(j_+/j_-\le(2+\sqrt3)^2\). The last two terms of (4)
therefore have nonnegative integral. At equality and \(Q(0)>0\)
the second square forces \(|G|\ge(\sqrt3-1)|v|Q\) a.e.,
impossible by the physical endpoint limits. At \(Q(0)=0\)
the integrated total variation term and both squares force
\(J_s\dot f=Q=G=0\), then \(R=0\) a.e. The limiting parabola
argument in the physical flow applies.

I also checked principal (7)–(8). The constant multiplier
\(k=e-\alpha Je\) obeys \(k\cdot f(0)=f_z(0)\).
If \(|J_s^{-1}k|\le\sqrt3 |v|/2\) for every s, integration of
\(-k\cdot\dot f\) proves the same estimate with the same equality
argument. At zero and infinity one obtains exactly the two
quadratics in (8). Their simultaneous feasibility requires
\(\alpha>0\). The secant of \(x/(1+s\sqrt{x})^2\) at the two
inverse squared roots of \((1-\alpha j)^2-3/4\) has nonnegative
slope and intercept. Concavity puts the secant below the graph
between the two roots, precisely where this quadratic is negative,
and above outside. Multiplication by the quadratic and summation
thus justify the intermediate levels without any monotonicity of
the quotient.

## 4. Scope relative to earlier tests

I found no equivalent all-orientation bound in the local research
chain or the milestone log. The earlier two-law unrestricted
orientation criteria include
CAP_SPLIT at ratio 2 and the
CUMULATIVE_CAP
candidate at ratio \(7/3\). The ratio of covariance eigenvalues
is identical to the ratio of J eigenvalues. Results requiring
small perturbations at each fixed ratio have an extra hypothesis.

For a direct comparison of envelope criteria, let J have
eigenvalues \(1,10,3\) with e equally supported on the first two
directions. In a horizontal basis choosing the sign of the first
axis one has
\[
 H_0=\operatorname{diag}(11/2,3),\quad q=(9/2,0),\quad
 \ell_0=(9/11,0),\quad
 \kappa=q^\top\ell_0=81/22,\quad d_0=20/11,\quad
 \tau_0=81/202.
\]
Thus [WEAK_TILT](../notes/weak_tilt.md) fails
even the sign requirement on its right side. The entire
PROJECTED_TILT
family (1) is excluded by \(\kappa>d_0\), as shown in its last
paragraph. The COMMUTATOR_METRIC
test (1) has a strictly negative final diagonal for \(\alpha>0\)
because \(\tau_0>1/3\). For \(\alpha=0\) positivity would force
\(e+2Re=0\), impossible by skew symmetry. The new all-orientation
criterion covers this matrix. These are comparisons of sufficient
tests only. They do not show that all other directional tests are
subsumed by the new one.

The later §6 of the principal note also checks out for the stated
reduced path class. For its cutoff \(y=h(s/\epsilon)\) the term
\(\dot y^2/Q\) differs from \(-\dot y/b_*\) by at most \(y/b_*^2\),
while \(y|\dot y|/Q\le y/b_*\), \(y^2/Q\le y\). The integral
errors are \(O(\epsilon)\), and the stated threshold
\(|\ell_0|^2>3\) is exact for negativity of that family in the
small-width limit. This does not prove any obstruction for
genuine potentials or for adding new spatial estimates.
