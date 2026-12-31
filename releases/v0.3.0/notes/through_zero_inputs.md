> **Release v0.3.0 note.** Independent audit: isolation inputs to the open inertia criterion.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# Isolation inputs to the open inertia criterion

30 December 2026. This is an independent check of the part needed
by [OPEN_SECTOR](open_sector.md) and the
[global bridge](../proofs/global_bridge.md).
I reviewed the main argument of
[probability_gap](probability_gap.md)
56142E13, [positive_core](positive_core.md)
284F6D25 including the Lipschitz appendix,
[positive_annulus](positive_annulus.md)
5E273510, and the shell formulas of
[interior_tests](interior_tests.md)
B2D08CC1. I find no blocking problem for the bridge. This note
gives the checks and two reductions specific to the present use.

## 1. Exact range of the input

Center the actual volume probability \(\mu=\chi_\Omega/V\)
and normalize \(\operatorname{tr}(5J)=3\),
\(J=\operatorname{Cov}\mu\), on a compact positive definite
family. Assume both physical laws on bounded connected Lipschitz
domains, without a common Lipschitz constant. Suppose that
\(\mu\) tends in transport distance to the matched uniform
ellipsoid probability
\(\nu=\chi_E/V_E,\ E=(5J)^{1/2}B_1\), and that nonellipsoids
have either \(-1<c\le0\) or \(c>0,\ t=c/V\to0\).
Here t in this note is the parameter ratio, not a level.
The upper volume bound gives \(c\to0\) on the second branch.
Rotate to fix e and pass to a convergent sequence of covariances.
These are precisely the normalizations used there. The claim
needed is impossibility of such a sequence of nonellipsoids.

In fact the positive branch has the extra information \(t\to0\),
so the first two sections of the core proof can be shortened.
Use the support, slope and energy bounds of §1 of the open sector
review. Put \(B_0=\|\nabla(N_\mu-N_\nu)\|_2^2\) and
\(D=\|F_\mu-F_\nu\|_2^2\), \(F_\rho=\partial_e N_\rho\).
Write \(D_c=D-cB_0\). Use the signed polynomial gap
\[
 \Phi_\rho=-H_{\rho,ee}+cN_\rho
                    -(q_\rho-x^\top C_\rho x/2).
\]
The polynomial is for the corresponding body with its own
probability source. Thus for the positive-core notation this
equals its \(Q_\rho-K_\rho\). The two sections below use only
the elementary kernel, the vertical first-law bound, and
bounded intervals of normalized inertias.

## 2. The two branches up to the contact estimate

For \(c\le0\), the spectral weight
\(w=(e\cdot\theta)^2-c\) is nonnegative, and
\(D_c\to0\). For \(c>0,\ t\to0\) we instead have \(D\to0\).
Indeed on a frequency ball of radius M use
\(|\widehat\mu-\widehat\nu|\le |\xi|W_1(\mu,\nu)\)
and outside use the uniformly bounded integrals of
\(w|\widehat\rho|^2\) or \((e\cdot\theta)^2|\widehat\rho|^2\)
respectively. The upper bound is
\(C(M^3W_1^2+M^{-2})\) in the relevant energy.
The nonpositive case uses bounded \(\operatorname{tr} C_\rho\)
and the positive case only the bounded axial slopes.

Here is the sign check for the low-frequency loss. Let
\(l=J^{-1}e,\ U_\rho=\|\nabla N_\rho\|_2^2\).
The identity
\[
   (e\cdot l)U_\rho/2=a_\rho+\int F_\rho l\cdot\nabla N_\rho
\]
follows from the Newtonian stress. The second virial for the
signed potential, tested with a linear deformation L, has
Fourier weight
\((\operatorname{tr}L)k+(L^\top\xi)\cdot\nabla k\),
where \(k=w/|\xi|^2\), with overall factor \(1/2\).
The sign follows by symmetrizing \(-Lx\cdot\nabla W\)
and transforming the product with x. These multipliers are
locally integrable at zero, and for each body the densities
are in \(L^1\cap L^2\).

For bounded L the weight is bounded by
\(C(|e\cdot\theta|+|c|)/|\xi|^2\). The mixed Newtonian
stress term has weight bounded by \(C|e\cdot\theta|/|\xi|^2\).
Hence, by Cauchy on the difference of Fourier squares and the
bounded full energies, differences of C and of the mixed
stress term are \(O(\sqrt{D_c})\) at \(c\le0\) and
\(O(\sqrt D+c\sqrt{B_0})\) at \(c>0\). Here inverting the
linear deformation pairing uses the uniform inverse of J.
The axial slope difference adds \(c(V^{-1}-V_E^{-1})\)
to the trace difference. Since \(V\le V_E\) by comparison
with the centered ball in the reference coordinates, this
has the favorable sign for \(c\le0\). The ordinary Newtonian
obstacle of a uniform ellipsoid gives \(U_\mu-U_\nu\ge B_0\)
by expansion and matched moments. Therefore
\[
      B_0\le C\sqrt{D_c}\quad(c\le0),\qquad
      B_0\le C(\sqrt D+t)\quad(c>0).
\]
In particular \(B_0\to0\) on either branch. The affine slope
vectors converge to their matched counterparts by the vector
stress identity, and the quadratics do too. These arguments
avoid any need for a lower bound on V in the positive case.

The signed energy identity is
\(D_c=-\int\Phi_\mu\,d\nu-\int\Phi_\nu\,d\mu\).
The spherical slicing formula for a uniform ellipsoid gives
\(\Phi_\nu\ge0\) when \(c\le0\), and
\(\Phi_\nu\ge-Cc(1+|x|^2)\) when \(c>0\), since each
positive weight integrates the difference of a truncated
projection parabola and its polynomial extension. With weight
one this also proves the ordinary Newtonian obstacle just used.
In the positive case the limiting gap at c zero is strictly
positive off the limiting ellipsoid by an open cap of omitted
directions, where the axial weight is positive a.e.

For \(V_*=A_\mu\cdot x-F_\mu\), the vertical lemma gives
\(\partial_e V_*\ge0\) distributionally. Thus
\[
      \Delta\Phi_\mu=\partial_e V_*-(c/V)(1-\chi_\Omega).
\]
On the nonpositive branch \(\Phi_\mu\) is subharmonic,
and on the positive branch
\(\Phi_\mu+t|x|^2/6\) is subharmonic. The confocal averaging
derivative has positive weight
\((1-x^\top(T+u\,\mathrm{Id})^{-1}x)/4\) against the
probability on \((T+u\,\mathrm{Id})^{1/2}B_1\), \(T=5J\).
This follows by differentiating the linear pushforward and
integrating by parts. Moving inward to
\(u=-\lambda_{\min}(T)/2\) therefore bounds
\(-\int\Phi_\mu\,d\nu\) from above by the corresponding
interior average of \(-\Phi_\mu\), plus \(O(t)\) on the
positive branch. The new supports have a common interior
margin and densities bounded above uniformly.

## 3. The core and the role of Lipschitz regularity

For any continuous nonnegative subharmonic \(H^1_{\rm loc}\)
function u vanishing on the body, fixed interior patches give
\[
          \sup_{\rm inner}u
                 \le C\sqrt{B_0}\|u\|_{L^2({\rm outer})}.
\]
Indeed apply the submean inequality with a cutoff, replace the
integral against \(\nu\) by one against \(\nu-\mu\), use energy
duality and then the Caccioppoli inequality from the nonnegative
test \(\zeta^2u\). These operations are legitimate by approximation
for each fixed bounded density. No resulting constant involves
\(V^{-1}\). On the nonpositive branch apply five times to
\((\Phi_\mu)_+\), initially bounded locally in \(L^2\) by
Sobolev and the Fourier energy bounds. The result is
\(O(B_0^{5/2})=O(D_c^{5/4})\) on smaller fixed patches.
At contact points the signed submean inequality controls the
integral of the negative part by the integral of the positive
part. A fixed number of such balls covers the interior
ellipsoid because every fixed interior ball carries mass
eventually. This gives \(D_c\le C D_c^{5/4}\), impossible for
small positive \(D_c\). Zero means equality by positivity
of the symbol a.e. and regular openness.

On the positive branch the axial and quadratic fields are
bounded locally in the needed norms. In particular the quadratic
potential has a uniform \(1/2\)-Hölder bound by the \(L^2\)
Hessian estimate, since
\(\int |e^{i\xi\cdot h}-1|^2|\xi|^{-4}d\xi=C|h|\).
Here \(\int w^2|\widehat\mu|^2\le 2a_\mu+2c^2/V\)
is bounded directly in the present regime. Distributional
convergence therefore gives local uniform convergence of the
quadratic potential. The initial bounds on V in the core proof
use only the bounded slopes and the local \(L^2\) norm of F.

In detail \(|V_*|\) is subharmonic by harmonicity in the
exterior and its nonnegative continuous extension by zero.
The iteration above gives every power of \(B_0\) for its
supremum on a compact interior patch. Put
\(R=\partial_e\Delta^{-1}(\zeta V_*)\) with cutoff supported
on a slightly larger such patch and equal to one nearby.
Its supremum \(\eta\) has the same smallness by integrability
of the gradient kernel. Now \(\Phi_\mu-R\) is superharmonic
on the smaller patch. Apply the iteration to
\((-\Phi_\mu+R-\eta)_+\), which vanishes on the body.
This gives the negative part of \(\Phi_\mu\) to every power.
Supermean at contacts bounds its positive part in \(L^1\)
to every power by the same covering argument, with the
additional \(O(\eta)\) term. The uniform Hölder bound upgrades
the result to the supremum norm on smaller patches. Thus
\[
   \sup_{\rm patch}(|V_*|+|\Phi_\mu|)\le C_N B_0^N
\]
for every fixed N. The confocal comparison in §2 gives
\(D\le Ct+C_NB_0^N\), using \(D_c=D-cB_0\).
Since \(B_0^2\le C(D+t^2)\), this forces
\(t\ge c_* B_0^2\) eventually on a nonidentical sequence.

The boundary estimate can use the Lipschitz appendix in
positive_core directly. At a differentiability point \(x_0\)
of a boundary chart let \(n\) be the outer normal and
\(\tau=n\cdot e\). Blow up
\(\widetilde V=V V_*,\ U=-V\Phi_\mu\) by the first and
second spatial powers respectively, for a fixed body. The
remote part of the second convolution, after removal of its
quadratic Taylor polynomial, has bounded third derivatives on
each fixed ball by the tail integral of \(C|x|^{-4}\). The
near convolution has locally bounded first derivatives.
The polynomial left over is bounded by its values on a fixed
open interior ball in the limiting half-space, where the full
field vanishes. This supplies the local compactness used in
the appendix. The first field is Lipschitz by the vertical
bound. The limiting equations and vanishing on the interior
half-space give exactly
\[
    \widetilde V_\infty=\tau(n\cdot x)_+,\qquad
    U_\infty=(c-\tau^2)(n\cdot x)_+^2/2
\]
by subtracting these solutions and using uniqueness of global
harmonic continuation. In coordinates centered at \(x_0\),
\(U+(e\cdot x)\widetilde V/2-c|x|^2/6\) is harmonic in
the exterior, nonpositive on the body, and positive arbitrarily
near zero since its scaled limit at n is \(c/3\). The maximum
principle in any surrounding ball gives
\(\sup|\Phi_\mu|+(r/2)\sup|V_*|\ge tr^2/6\).
Differentiability points are dense and approximation of centers
uses continuity at fixed radius. This contradicts the core
smallness on every fixed interior ball containing a boundary
point. Weak convergence then places every compact interior
set eventually inside the body. Strict separation of the
limiting ellipsoid gap in the exterior and the common support
bound give the other inclusion. Hence
\((1-o(1))E\subset\Omega\subset(1+o(1))E\).

## 4. A short direct proof of the inner-ball test

For the annulus argument use **indicator sources**. Put
\(C=(5J)^{1/2}\), now a coordinate map, \(x=Cy\), and
\(f(y)=\chi_\Omega(Cy)-\chi_{B_1}(y)\). In frequency
coordinates on the unit sphere put
\[
    P=e\cdot C^{-T}\theta,\quad Z=|C^{-T}\theta|^2,\qquad
       m=(P^2-cZ)/Z^2 .
\]
The Hessian of the second potential supplies all the measured
symbols \(a=m(C^{-T}\theta)_i(C^{-T}\theta)_j\), up to a
common immaterial sign. Therefore \(m p_j\) for every
homogeneous polynomial of degree \(j\ge3\) is in the span of
the angular tests \(a p_{j-2}\).

For an interior radius R the measured outputs on \(f(R\,\cdot)\)
are constant in the unit ball. Here is a direct derivation of
the only plane test needed, avoiding the grade construction.
For homogeneous p of degree \(j-2\) use the compactly supported
test
\[
         h=p(\partial)(1-|y|^2)_+^{j-1}.
\]
It is in \(L^2\) with integral zero, and its Radon transform
in a direction \(\theta\) is
\(c_j p(\theta)\partial_s^{j-2}(1-s^2)_+^j\) with
\(c_j\ne0\), by the disk integral. Its second s derivative
is a nonzero constant times
\(p(\theta)P_j(s)\mathbf1_{|s|<1}\) by Rodrigues' formula.
There is no boundary mass because the original factor vanishes
to order j. By Fourier polar coordinates and one-dimensional
Plancherel the zero pairing of the multiplier output with h
is consequently proportional to
\[
  \int_{S^2} a(\theta)p(\theta)\int_{-1}^1
        P_j(s)\,\mathcal R(f(R\,\cdot))(\theta,s)\,ds\,dS_\theta=0 .
\]
The frequency volume factor accounts for the second derivative.
This is exactly the vanishing in interior_tests (1).

Latitude averaging a spherical harmonic of degree l against
the plane with signed normalized height \(Rs/r\) gives the
Legendre factor \(P_l(Rs/r)\). The radial volume factor after
the plane integration is \(r\,dr/R^2\). Thus the coefficients
after pairing are
\[
     b_{jl}(x)=\tfrac{2j+1}2\int_{-1}^1 P_j(s)P_l(xs)\,ds .
\]
Only equal parity \(l\ge j\) contributes. At 1 the coefficient
equals \(\mathbf1_{l=j}\). Its derivative there is j for
\(l=j\) by the leading coefficient of \(sP_j'\), and \(2j+1\)
for \(l>j\) by integration by parts with the endpoint term 2.

## 5. Annular concentration and the last sign

Write \(f_r(\omega)=f(r\omega)\),
\(s^2=\iint(r-1)f_r\,dr\,d\sigma>0\) as in positive_annulus.
Here \(d\sigma\) is probability area and s denotes the signed
layer scale only. With layers contained in \(|r-1|\le\eta\)
and \(\eta\to0\), the radial variation density
\(s^{-1}\int|f_r|\,dr\) has uniformly bounded \(L^2\) norm
by the elementary first-moment lower bound on each half-ray.
The low moments of \(f(y)dy\) through degree two are
\(O(s^2)\). For degree zero subtract the boundary value
\(2/5\) from \(|y|^2-3/5\), whose integral against f is zero
by covariance matching. Centering and the covariance formula
then handle the other moments. Replacing fixed radial powers
by one costs \(O(s^2)\).

For any fixed \(j\ge3\) first hold \(R<1\) fixed in §4 and
let the sequence tend to the limit. The paired series converges
absolutely and uniformly by smoothness of the angular tests
and \(|P_l|\le1\). Now send R to 1. For every weak \(L^2\)
limit g of \(s^{-1}\int f_r\,dr\), we obtain
\(\langle E_j(m_*p_j),g\rangle=0\), with \(E_j\) the exact
degree j projection. Taking \(p_j=E_j g\) on the sphere and
using \(m_*=P_*^2/Z_*^2>0\) a.e. kills that component.
Thus g is zero by the low moments too, and \(f\,dy/s\to0\)
weakly as signed measures.

The physical odd kernel for the first field gives, after
symmetrization against a smooth fixed cutoff \(\zeta\), a
kernel bounded by \(C|x-y|^{-1}\) in the quadratic pairing
of the signed layer with itself. The off-diagonal contribution
is \(o(s^2)\) by weak convergence, using continuous truncation.
The angular kernel on \(|x-y|<\tau\) has row and column
integrals bounded by \(C\tau\), so this part is \(O(\tau s^2)\)
by the projected \(L^2\) bound. The first affine coefficient
difference is \(o(s)\) by evaluation inside the common core.
Thus
\[
   \int\zeta(\chi_\Omega-\chi_E)(V_E-V_\Omega)=o(s^2),
      \qquad V_D=A_D\cdot x-F_D .
\]
On an upper transverse patch both contributions have positive
sign by vertical monotonicity. Both vertical intervals contain
a common interior plane on a slightly larger patch by the
annular inclusions. The sign on lower patches follows by
reversing the direction.

The quantitative lower bound on the lost layers also checks.
In the common cylinder use
\(U_D=N_D(y,z_0)+\int_{z_0}^z A_D\cdot(y,u)\,du-N_D(y,z)\).
It is nonnegative, zero with its gradient in the closed body,
and \(\Delta U_D=1-\chi_D\). Local \(C^1\) convergence follows
from the integrable kernels and the common core. For directions
v in a fixed cone about the upper vertical axis, the limiting
ellipsoid satisfies \(\partial_v U-U\ge0\) in a small patch,
since its smooth exterior Hessian tends to \(nn^\top\) at
the clamped surface. For the nearby bodies apply the minimum
principle to \(\partial_v U_D-U_D+|\,\cdot-x|^2/6\) in the
exterior part of a fixed-radius ball centered at x, obtaining
\(\partial_v U_D\ge U_D\) on a smaller patch. The positive
radius is independent of the layer thickness.

At height h above the upper endpoint, the point at half that
height is exterior. Otherwise the backward cone of a zero of
\(U_D\) would be zero by monotonicity, and the distributional
Laplacian and exterior density would put its interior inside
D, contradicting the endpoint. On a ball centered there of
radius \(\alpha h\), with small fixed \(\alpha>0\), apply the
maximum principle to \(U_D-|\,\cdot-X_0|^2/6\) in the exterior
part. Some sphere value is at least \(\alpha^2 h^2/6\), and
monotonicity in the cone transfers this to height h. Integrating
\(V_D=\partial_z U_D\) between the endpoints of the two bodies
therefore gives at least a constant times the squared height
difference. This forces \(o(s^2)\) integrated squared difference
on each smaller patch, and hence \(o(s^2)\) mass there for
\((r-1)f_r\,dr\,d\sigma\), since distance to the reference
sheet controls \(|r-1|\). Finite covering away from the limiting
rim thus puts every probability limit of
\(s^{-2}\int(r-1)f_r\,dr\,d\sigma\) on \(P_*=0\).

For the last test take \(j=4\) and \(\Pi_4 F=1,\ F=m p_4\)
with \(\Pi_4\) the projection on degrees \(0,2,4\).
The limiting multiplication compression is positive definite
by positivity of \(m_*\) a.e. Thus the polynomials \(p_4\)
are bounded and converge. The expansion of \(Z^{-2}\) in
powers of \(1-Z/M\) with M an upper bound for Z gives uniform
exponential harmonic decay. The Legendre generating function
gives \(|P_l(z)|\le C_b b^l\) for any fixed \(b>1\) on a
sufficiently small complex neighborhood of \([-1,1]\).
Taking b close to one allows analytic continuation in R
through 1 of the **paired series** in §4, with two uniformly
bounded derivatives in r. It vanishes for \(R<1-\eta\) near
one by the actual interior test, hence at 1. Its value there at
\(r=1\) is zero since \(E_4 F=0\). The r derivative there is
\(-9(F-1)\) by the coefficients checked above. The integrated
second-order error is \(O(\eta s^2)\). It follows that
\[
     \int(F-1)\,s^{-2}\int(r-1)f_r\,dr\,d\sigma=O(\eta),
\]
where the left side tends to \(-1\) since the limit of F
vanishes on the limiting rim. This contradiction finishes
the positive branch required for the bridge.

## Audit limits

The argument above retains the first-law vertical bound and
the individual Lipschitz hypothesis. The positive core reduction
uses \(c/V\to0\) supplied in the bridge. It is not an audit of
every separate assertion for \(c\to0\) and \(c/V\) uncontrolled.
The compactness conclusion and its quantitative estimates in
the open sector review stand independently of this local step.
