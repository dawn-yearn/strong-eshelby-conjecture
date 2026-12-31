> **Release v0.3.0 note.** Candidate proof note: convex subgradient flow and one-sided comparison of clocks at arbitrary tilt.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# An exact convex flow and sharp one-sided comparison of the clocks

30 December 2026. This is independent of the sector threshold
and uses the original vertical envelope in three dimensions.
The mass is one. The point of the comparison is that it holds
at **each** time for arbitrary tilt, including after gap splits.
We also obtain a nonnegative integral decomposition of the
axial energy deficit in the probability normalization. The
normalization matters. The fixed-density comparison of the
chord method is in general with a different mass.

## 1. The flow is a resolvent for every positive time

Use [the physical square](flow_square.md) and its
[mass conversion](global_bridge.md), so \(J_s=J+s\,\mathrm{Id}\)
is the covariance. Write \(F_s=\partial_z U_s\),
\(\pi_s=P_s/I_s,\ V_s=-\partial_z P_s,\ I_s=\int P_s\).
Here P is the positive gap parabola. Thus \(\pi_s\) integrates
to one, \(\dot F_s=-V_s/(2I_s)\) in ordinary \(L^2\), and
\(\partial_z F_s\le t(s)\), with equality inside the gaps.

On real \(L^2(\mathbb R^3)\) consider the convex functional
\[
 {\cal J}(f)=\sup_{\theta\in C_c^\infty,\ \theta\ge0,\ \int\theta=1}
                   -\int f\,\partial_z\theta .
\]
It is lower semicontinuous, positively homogeneous and nonnegative
by large-scale dilation of a test. At the actual trajectory
\({\cal J}(F_s)=t(s)\), and
\(w_s=-\partial_z\pi_s\in\partial{\cal J}(F_s)\).
Indeed approximate the compact positive density \(\pi_s\) by
convolution, using \(\partial_z\pi_s\in L^2\), and use equality
in the pressure bound on the gap. No horizontal derivatives of
the parabolas are required.

By nesting \(w_r\in\partial{\cal J}(F_s)\) whenever \(r\le s\).
It pairs with \(F_s\) to \(t(s)\). The integral of \(w_r\)
on a compact s window exists in \(L^2\), since
\(\|w_r\|_2^2=1/I_r=-2\dot t(r)\). Averaging the subgradients
gives the exact representation, for every \(0\le r<s\),
\[
  F_s=\mathop{\rm argmin}_{f\in L^2}
     \left\{\|f-F_r\|_2^2+(s-r){\cal J}(f)\right\}.             \tag{1}
\]
Strict convexity in fact gives a remainder \(\|f-F_s\|_2^2\)
at any competitor. This also proves the discrete semigroup
property along the path, an extra property beyond the ordinary
subgradient flow equation. It is consistent with
\((\|F_s\|_2^2)^{\displaystyle\cdot}=-t(s)\) and
\(\langle F_r,F_s\rangle=\|F_s\|_2^2+(s-r)t(s)/2\)
for \(r\le s\).

For any two such paths at the same s, possibly with different
initial covariances, put \(D_s=t(s)-\partial_z F_s\) and use
bars for the second path. Then
\[
 -\frac{d}{ds}\|F_s-\bar F_s\|_2^2
              =\int\pi_s\bar D_s+\int\bar\pi_s D_s\ \ge0 .     \tag{2}
\]
This is the subgradient monotonicity identity with both terms
retained, by vertical integration by parts. Both fields tend
to zero in \(L^2\) at infinity by energy decay. Thus the
integral of the right side over all s is exactly the initial
squared distance.

## 2. A matrix comparison at each covariance

Let J temporarily denote any positive covariance, with
\(E=\{x:x^\top J^{-1}x<5\},\ \nu_J=1_E/|E|\).
Write \(M_J=D^2N_{\nu_J}|_E\) for its constant interior Hessian
and
\[
               \pi_J(x)=\frac{(5-x^\top J^{-1}x)_+}{2|E|}.
\]
It has integral one and is the normalized gap parabola on E
for **every** direction. For any compactly supported centered
probability \(\rho\) of covariance J one has
\[
       \boxed{\quad
           \int D^2\Delta^{-1}\pi_J\,d\rho
                     \succeq M_J .
                  \quad}                                        \tag{3}
\]
The difference is positive definite if \(\rho\) gives positive
mass outside the closed ellipsoid. The left side is
\(\int\pi_J D^2N_\rho\) by duality. For the axial entry with
a bounded weak derivative \(F_z\) one can interpret the latter
as an ordinary integral by convolution.

To verify (3), take any direction e. As in
[the uniform comparison](global_bridge.md),
\(\partial_r\nu_{J+r\,\mathrm{Id}}|_{r=0}=\Delta\pi_J/2\).
Use
\(W_J=-\partial_{ee}\Delta^{-2}\nu_J\) and let \(Q_J\) be its
interior quadratic continuation. By Fourier slicing, as in
[the probability proof](../notes/probability_gap.md),
\[
 \phi_J(x)=W_J(x)-Q_J(x)
  =\frac{3}{32\pi^2}\int_{\mathbb S^2}
       (e\cdot\theta)^2
       \frac{((x\cdot\theta)^2-b_\theta^2)_+}{b_\theta^3}
       dS_\theta,\qquad b_\theta^2=5\theta^\top J\theta .
\]

At active directions the derivative of the last fraction under
\(J\mapsto J+r\,\mathrm{Id}\) is
\(\tfrac52(b_\theta^2-3(x\cdot\theta)^2)/b_\theta^5<0\).
The equality set in direction space has area zero since
\(xx^\top\ne5J\). Differentiation and continuity follow by
bounded convergence on compact sets. Denote the derivative by
a dot on quantities depending on J. Then
\[
 \partial_{ee}\Delta^{-1}\pi_J=-2\dot Q_J+\mathfrak d_J,\qquad
 \mathfrak d_J=-2\dot\phi_J\ge0 .
\]
The distributional calculation commutes the convolution and
the Laplacian, with no polynomial ambiguity by the compact
support of \(\pi_J\). The derivative is strictly positive in
the excess term at every point outside \(\overline E\), because
an open set of directions is active. Integrate against \(\rho\)
and subtract the same calculation for \(\nu_J\). The degree-two
terms cancel by matching moments and the reference integral
is \(e^\top M_J e\). This proves (3) with its exact remainder.

## 3. Clock ordering with no tilt restriction

Take the barred flow in (2) to be the ellipsoidal reference
at \(J_s=J+s\,\mathrm{Id}\). Thus \(\bar\pi_s=\pi_{J_s}\)
and \(\bar t(s)=e^\top M_{J_s}e\). By (3),
\[
   \boxed{\quad h(s)=t(s)-\bar t(s)
             =\int\bar\pi_s D_s+\int\mathfrak d_{J_s}\,d\rho_s
                   \ \ge0.\quad}                                \tag{4}
\]
At any such equality, \(F_{s,z}=\bar t(s)\) a.e. on the whole
reference ellipsoid. Since
\(\|\nabla F_s\|_2^2=t(s)\) and
\([\bar F_s,F_s]=\int F_{s,z}d\nu_{J_s}=\bar t(s)\),

we have \(F_s=\bar F_s\), so \(\rho_s=\nu_{J_s}\) by the
distributional equation and compact support. Here the energy
of \(F_s\) follows by testing against \(F_r\) at slightly
larger outward times, using nesting as in
[the energy proof](../notes/envelope_variance.md).
Already at zero this proves a sharp bound for the **initial
axial response divided by volume** and characterizes equality.

In fact the inequality (4) is strict for every finite s on any
nonellipsoid. Here is a useful separate fact.

**Exterior determination under the first law.** Suppose two
mass-one bodies have identical axial Newtonian fields near
infinity, one is a centered uniform ellipsoid, and the other
is a bounded connected Lipschitz body with the first law. Then
the unknown body must be a uniform ellipsoid in this same
confocal family. Equal covariance traces fix the same member.

To prove it, the centroids agree by the dipole term. Indeed any
directional derivative determines the decaying Newtonian potential
on a neighborhood of infinity by integration along at least one
outward half-ray. Write \(E_r=\{x:x^\top (J+r\,\mathrm{Id})^{-1}x<5\}\)
for the reference family with \(r>-\lambda_{\min}J\), including
the given ellipsoid. Their probability potentials agree outside
the larger ellipsoid in each nested pair by the identity
\(\partial_r N_{\nu_{J_r}}=\pi_{J_r}/2\). Choose the smallest
r with \(\overline\Omega\subset\overline E_r\). This exists in
the open parameter range since the limiting flat set cannot
contain an open ball. There is a point of contact y.

The common exterior axial field extends real analytically through
a patch of the ellipsoid near y. For example the confocal parameter
of a point near y is analytic there by the implicit function theorem,
and the exterior field is its interior affine ellipsoid formula
evaluated at that parameter. To see the latter, approach each point
from larger confocal surfaces and use continuity of the field and
the common exterior identity. The interior coefficient is analytic
by the usual ellipsoid formula or differentiation of the potential
in r on a common interior ball.

This analytic extension coincides with the actual field on the
exterior side of a Lipschitz chart at y by harmonic continuation.
One can shrink the chart inside the extension neighborhood, with
connected exterior side meeting the open exterior of \(E_r\).
Thus the extension minus \(A_0\cdot x\) vanishes on this boundary
patch of the physical body by continuity. Its gradient at y is
parallel to the ellipsoid normal. Indeed this is automatic for
zero gradient. Otherwise its regular zero surface contains an
open patch of the Lipschitz boundary around y, by invariance of
domain, and is tangent to the enclosing ellipsoid there. On the
other hand, on the ellipsoid the extension has values
\(A_r\cdot x\), with \(A_r=M_{J_r}e\). Hence \(A_r-A_0\) is
normal to the ellipsoid and \((A_r-A_0)\cdot y=0\). Strict
star-shapedness forces \(A_r=A_0\).

Now the two axial fields have the same squared Dirichlet norm
\(e\cdot A_0\). Their inner product is the same number by
testing against the physical probability supported inside the
enclosing ellipsoid. Thus the fields and the probabilities agree.
Regular openness gives equality as bodies. This proves the fact.
In (4), equality at any time makes the initial and ellipsoidal
exterior fields identical near infinity by the compact gap bound.
The fact just proved applies, giving the strict assertion.

The comparison of scalar slopes alone overlaps a consequence of
the older pressure bound
with zero auxiliary coefficients. That argument also extends to
each envelope measure by mollification. What is useful here is
the positive matrix remainder, the exact variational flow and the
exterior uniqueness mechanism. No priority assertion is intended.

Integrating (4) and using (2) gives the two positive budgets
\[
\begin{split}
  \|F_0\|_2^2-\|\bar F_0\|_2^2
       &=\int_0^\infty\left(\int\bar\pi_s D_s+
                              \int\mathfrak d_{J_s}\,d\rho_s\right)ds,\\
  \|F_0-\bar F_0\|_2^2
       &=\int_0^\infty\left(\int\bar\pi_s D_s+
                              \int\pi_s\bar D_s\right)ds .
\end{split}                                                       \tag{5}
\]
Their difference is \(2\int\phi_J\,d\mu\) by the initial
parabola calculation and matching moments. In particular
\[
        \int_0^\infty\int\pi_s\bar D_s\,ds
           \le \int_0^\infty\int\mathfrak d_{J_s}\,d\rho_s ds .
\]
All cross pressures here are ordinary nonnegative integrals.
The estimate uses the confocal reference path. It does not
replace \(D_s\) with the initial pressure at later times.
