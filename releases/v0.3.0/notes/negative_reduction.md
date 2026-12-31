> **Release v0.3.0 note.** Earlier negative-parameter reduction (longer route, incomplete in places).
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# Reduction on closed negative parameter strips

28 December 2026. Principal. Candidate theorem after combining the rod and plate work. The proof chain is distributed across the linked arguments. This is a partial result and a map for its independent verification.

## Statement

Fix \(c_0>0\). Among nonellipsoidal solutions in the original class with \(c\le-c_0\), the ratio of the largest to the smallest eigenvalue of the covariance matrix is bounded by a constant depending only on \(c_0\).

Indeed [chords](chords.md) restricts the parameter to \((-1,-c_0]\). Normalize the centroid and use \(\operatorname{diag}(a^2,b^2,1)\), \(0<a\le b\le1\), for five times covariance. If \(a\to0\), pass to a subsequence on which the loading axis, parameter, \(b\) and \(a/b\) converge.

* For \(b\) bounded below, one-axis isolation gives a contradiction. The preceding classification of the planar limiting contact uses the connector argument and exclusion of pinches.
* For \(b\to0\) and \(a/b\) bounded below, rod tips, the quantitative bulk theorem and the two polynomial equations give a contradiction. The last arithmetic step can use only the test of weight \(H^3\) there, allowing omission of Section 6 of the bulk theorem. See audit and an independent Gram argument.
* For \(b\to0,\ a/b\to0\), use the middle-scale argument after the axial-sector estimate, the absence of apex energy, tip magnification and the parabolic screen.

## Review of the disparate-axis assembly

I checked how the three scales fit, in addition to the author's audit. The following points matter in assessing the reduction.

1. The critical magnification at the positive endpoint is \(X=(0,0,1)+b^2 q\). Its physical mass variable is \(b^2\rho\) and the source divided by \(\sqrt{A/b^6}\) has bounded \(\dot H^{-1}\) norm. In the critical finite nonzero case, the transverse Hessian cutoff estimate implies local \(H^{1/2}\) density on the limiting screen. In the high-frequency integral the near-normal tube radius \(R^{2/5}\) costs \(R^{-1/5}\) by mass. The outside costs \(O(R^{-1/5})\) by integrating \((|\xi_y|^2|\xi|^2)^{-1}\) first in \(\xi_s\). This supplies the local Newtonian control needed for the connector argument even without compact support.
2. The two-plane affine trace uses the odd combination \(-\partial_e G_1+(\delta/w_1)\partial_s G_w\). Its planar kernel has coefficient \(\tau/w_1\) relative to the tangent first-field kernel. This is essential for the transferred convexity and the final rank-one contradiction. The signed far part permits all first derivative tests after reference subtraction, while the absolute mass growth \(O(R^2)\) gives summable Hessian tails. In the connector stopping argument the new \(M^{7/6}\) error is still smaller than the selected \(M^{1+1/16}\), including the polynomial losses in the cutoff length. For unbounded components the downward tube and the \(L^4\) control of the difference force the affine trace to vanish. Both the up-axis \(Z\log Z\) and the slanted-ray quadratic growth of the reference exclude the other possible recession directions. These observations support the use of the planar inputs with this unbounded reference.

3. In the apex argument, the two limiting fields on the parabolic rim are collinear, with \(W_Z=-T W_T\). Their stationarity equations give the coefficient \(5/T+O(T^{-2})\) for the logarithmic derivative of the longitudinal density on the rim when the load has nonzero middle component. When it is zero, the bounded conditional first moment contradicts the nonzero right side as \(|T|\to\infty\). Finite mass is used here. Only after the dyadic summation of the axial sector can the endpoint relation in rod tips remove the full endpoint energy.
4. In the middle scaling the measure is \(b^2\rho(br,z)\), and the gradient is \((\nabla_r,b\partial_z)\). The \(L^2\) high longitudinal frequency bound \(O(b\log(1/b))\) for the unnormalized marginal is sufficient even after magnifying lengths \(b\). The intermediate-scale planar trace uses zero total mass for a compact line-supported \(\dot H^{-1}(\mathbb R^2)\) source. This follows by logarithmic cutoffs and is independent of the unknown slice constant. Removing this constant before commuting the order-one multiplier is necessary. The separated axial tail of the commutator costs \(O(b)\) including the Sobolev loss \(b^{-1/3}\). The final horizontal field has last component zero, and both the symmetrized derivative pairing and the double commutator use increments in \((k,b\omega)\). On the rim \(M_Z=w\), so \(M_t=-M_s\) and the field contributes \(-t(6w+M_s)\). The trace density is strictly negative in the interior and its integrated value is strictly negative on charged rim pieces, contradicting the nonnegative global trace difference.

I found no blocking error in these steps. The chain is long and this is not a stand-alone verification of all the cited lemmas. Particularly delicate inputs include the planar extinction argument, its extension to a growing density, and the tangent estimates at the exact interaction scale.

## A geometry-independent gap and a weak compactness consequence

On the above normalization there are now uniform positive lower bounds, depending only on \(c_0\), for the physical volume, the deficit \(1-|\Omega|/|E|\), the probability distance \(W_1(\rho,\nu)\), and the interaction \(\langle\sigma,G_w*\sigma\rangle\) of any such nonellipsoid. Here \(E\) is the ellipsoid with the same covariance and centroid, \(\rho,\nu\) the two uniform probabilities, \(\sigma=\rho-\nu\). In fact the covariance bounds allow direct application of the [probability gap](probability_gap.md) after a bounded dilation. The volume lower bound also follows there from the uniform Hessian trace bound and \(-c\ge c_0\). The matched radial cost controls the squared symmetric difference in the unit ball coordinates, so a vanishing deficit would violate the probability separation. For \(c<-1\) the nonellipsoid class is empty.

For completeness, these nonellipsoids are precompact as indicators in \(L^1\). Their supports are uniformly bounded by the same probability estimates. Extract a weak-* limit \(0\le\theta\le1\), converging load parameters and converging coefficients of the **volume-source** contact fields. The potentials of orders minus one and minus two converge locally uniformly, including first derivatives in the latter case, by splitting the integrable local singularity off before using weak convergence. Thus in the limit the first residual \(V\) and the second residual \(\Phi\) vanish a.e. on \(\{\theta>0\}\). By local \(H^1\) and \(H^2\) estimates and the Sobolev level-set property, \(\partial_e V=0,\ \Delta\Phi=0\) a.e. there. The limiting distributional identity
\[
                   \Delta\Phi=\partial_e V+\tau(1-\theta)
\]
forces \(\theta=1\) on that set. Weak convergence to an indicator implies strong \(L^1\) convergence. The limiting set has positive measure and the uniform gaps persist.

In particular the negative regime is reduced to a **macroscopic** problem. Neither the existence of a measurable limit nor an energy gap rules out an isolated smooth nonellipsoid. The compactness statement alone makes no assertion that every limit is open, has a smooth boundary, or retains connectedness. Uniformity as \(c\uparrow0\) is also absent.
