# Comparison with Mortazavi (arXiv:2612.48237v1)

*Written for release v0.3.0, 31 December 2026. This is our own reading of the
preprint, not a refutation or an endorsement of it. Numbers in brackets refer
to the preprint's own numbering.*

## 1. Source and parameter dictionary

H. Mortazavi, *An inequality for equilibrium measures and the strong Eshelby
conjecture for inclusions that do not rotate*, arXiv:2612.48237v1
(https://arxiv.org/abs/2612.48237), submitted 30 December 2026, 20 pages.

The preprint uses a uniform eigenstrain \((\alpha,\alpha,\beta)\) and

$$
c_M=\frac{2(\alpha+\nu\beta)}{\beta-\alpha}.
$$

With our eigenstress \(\sigma^*=\operatorname{diag}(k,k,l)\) and
\(c=k(1-2\nu)/(l-k)\), Hooke's law gives **\(c_M=2c\)**. Do not compare the
preprint's thresholds \(-2\), \(1\) with our \(-1\), \(\frac12\) without this
factor. The preprint's \(\sigma=\partial_{zz}\psi\) with
\(\psi=\int_\Omega|x-y|\,dy\) corresponds to \(H_{zz}=-S_{zz}/(8\pi)\)
in the normalization of [equivalent_formulation.md](equivalent_formulation.md),
with \(\kappa=4\pi a\) in its notation for the axial slope; the equivalence of
its two conditions (\(\partial_z\phi=g\cdot x+g_0\) and
\(\sigma-c_M\phi\) quadratic) with (L1), (L2) of the main text is exact.

## 2. What the preprint proves, in our parameters

* **Theorem 1.1(b)** (mechanical rigidity, non-rotating). For
  \(-1<c\le0\), if the interior displacement is constant-strain and its
  antisymmetric gradient vanishes (equivalently, the row \(g\) of the affine
  axial derivative is parallel to \(e\)), then \(\Omega\) is an ellipsoid
  (more precisely: contained in an open ellipsoid \(E\) with
  \(|E\setminus\Omega|=0\), hence equal for regular open \(\Omega\)). The
  proof uses the reflection symmetry that alignment gives.
* **Theorem 1.2** (equilibrium-measure inequality): for the equilibrium
  measure of a compact set of positive Newtonian capacity and its covariance
  \(\Sigma\), \(\iint (x-y)^\top\Sigma^{-1}(x-y)|x-y|^{2-n}d\mu\,d\mu\le
  4\iint|x-y|^{2-n}d\mu\,d\mu\), with equality only for the equilibrium
  measure of a solid ellipsoid.
* **Proposition 5.2** uses a five-dimensional lift \(K\) of \(\Omega\) and
  its equilibrium potential \(w=U/(\kappa|y|)\). The lift is shown to be a
  genuine equilibrium potential *only for an aligned first field*. This gives
  a strictly positive quantity \(\mathcal J\ge0\) (positive unless an
  ellipsoid) for aligned bodies satisfying the first law, with sign handled
  by Theorem 1.2.
* **§6** defines \(d(\theta)\ge0\) (our \(\delta\)) and proves
  \(c_M\int_{\mathbb S^2}d=\mathcal J/2\). With our normalizations this is
  exactly the identity
  \(\int_{\mathbb S^2}\bigl(1-2c-3(\theta\cdot e)^2\bigr)\delta(\theta)\,d\omega=0\)
  of [chords.md](chords.md). **We do not claim priority for this identity**;
  our own derivation is dated 26 December 2026 and the preprint's §6 is
  independent. Note that the same identity requires both laws in both places.
* **§7** classifies the remaining difficulty for arbitrary tilt: the axial
  identity persists, but the reflection symmetry and the five-dimensional
  lift fail; it also lists linearized non-trivial perturbations
  \(c=1/(2k+3)\), \(k\ge3\) accumulating at \(0^+\), which are not
  counterexamples.

The preprint discloses substantial AI assistance and has no formal
verification. We have read it but have not independently verified its
Theorem 1.2, the lift in §5, or the equality analysis of §4.

## 3. Where our v0.3.0 results stand relative to it

| Result | Relation to the preprint |
|---|---|
| [Theorem 2.1/2.2](../proofs/arbitrary_tilt_inertia.md): arbitrary tilt, \(c\le0\), \(\operatorname{cond}M\le7+4\sqrt3\) on the cyclic subspace of \(e\) | **Partially overlapping hypotheses; complementary tilted range if the candidate proof is validated.** Mortazavi's Theorem 1.1(b) assumes the interior displacement is non-rotating (equivalently \(g\parallel e\)), which for us amounts to a strong alignment property of the first field; its condition number is unrestricted. Our condition permits a genuinely tilted response and proposes rigidity under a bound on the second-moment condition number. Neither contains the other. |
| Aligned results in our notes ([aligned_positive_sector.md](../proofs/aligned_positive_sector.md)) | The preprint gives aligned \(c\le0\) with no condition-number bound via a different (equilibrium-measure) route. Our aligned result concerns \(0<c<\frac12\) with a horizontal Hessian bound, a complementary range. |
| [field_matching_zero.md](../proofs/field_matching_zero.md), \(c\le0\) | Uses Song's matched ellipsoid rather than equilibrium measures; at \(c=0\) it removes a lost coefficient by a whole-space quadratic form. Different mechanism and different conclusion (volume isolation with an explicit power, not equality under a focal hypothesis). |
| [annular_first_law_gap.md](../proofs/annular_first_law_gap.md) (v0.2.0) | Not comparable: our negative gap is for a volume Fourier projection at the first law only. In particular it does **not** contradict Mortazavi's \(\mathcal J\ge0\), which is a different functional requiring the first law with alignment and defined through the five-dimensional lift. |
| [chords.md](chords.md) angular identity | Same identity as the preprint's Lemma 6.2; we credit independent discovery and claim no priority. |

## 4. What we do not claim

We do not claim that \(\mathcal J\) equals our volume Fourier functional, nor
that one sign implies the other. The preprint's statements about zero-measure
sets and regular open sets are compatible with the exact-equality convention
used in this repository. Any comparison of constants for the aligned negative
range would require checking the normalization of \(\mathcal J\) and the
notion of covariance used in Theorem 1.2 (equilibrium-measure covariance is
not the volume covariance \(\Sigma=M/|\Omega|\)); we have not carried out
such a comparison.
