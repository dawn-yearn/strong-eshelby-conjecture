# Open problems and the precise location of the gaps

*Release v0.3.0, 31 December 2026.*

This note lists what would have to be proved to close the repeated-eigenvalue
strong Eshelby conjecture in the range \(-1<c<\frac12\), and where each
current route stops. It is a map of gaps, not a claim that the stated
approaches are exhaustive.

## 1. The statement still open

Let \(\Omega\subset\mathbb R^3\) be bounded, connected, open and Lipschitz,
\(e\in\mathbb S^2\), and assume (L1) and (L2) of the
main notes for one real \(c\). Rigidity is proved, in this release, only in:

* the external range \(c\le-1\) or \(c\ge\frac12\) (Song; all shapes);
* \(c\le0\) with \(\operatorname{cond}M\le7+4\sqrt3\) on the cyclic subspace
  of \(e\), or more generally under the two-number test
  ([Theorem 2.3](../proofs/arbitrary_tilt_inertia.md), [nested_criterion.md](../proofs/nested_criterion.md))
  or the variance-corrected test ([variance_certificate.md](../proofs/variance_certificate.md));
* the weak neighborhood \(\operatorname{cond}M\le7+4\sqrt3+\epsilon_0\),
  \(c\le\epsilon_0|\Omega|\) with an ineffective \(\epsilon_0\)
  ([global_bridge.md](../proofs/global_bridge.md));
* the aligned range \(0<c<\frac12\) with the horizontal Hessian bound (1) of
  [aligned_shifted_hessian.md](../proofs/aligned_shifted_hessian.md);
* (external, non-rotating) \(-1<c\le0\) when the interior response satisfies
  the rotational condition of Mortazavi, e.g. aligned loading axis
  ([mortazavi_comparison.md](mortazavi_comparison.md));
* \(c<0\) with a volume proximity hypothesis to an arbitrary ellipsoid
  (Song v1.0.0), and at \(c=0\) with threshold \(\epsilon_0(s/a)^5\)
  ([field_matching_zero.md](../proofs/field_matching_zero.md)).

## 2. Gaps, in order of generality

### Gap A — general tilt, \(-1<c\le0\), large condition number

After Theorem 2.1 the remaining case in the nonpositive range is genuine
tilt with large \(\operatorname{cond}M\) (on the cyclic subspace of \(e\)).
Two facts frame it.

* The obstruction of [nested_criterion.md](../proofs/nested_criterion.md) §4 shows
  that the entire body of identities retained in the scalar reduction admits
  negative traces for \(\Lambda>4\); and [archived_inertia_criterion.md](../proofs/archived_inertia_criterion.md)
  §6 does the same above \(7+4\sqrt3\) for the simpler inequality.
* What these relaxations discard is the spatial realization of the residual
  \(R\), its curl ([plateau_curl.md](../notes/plateau_curl.md)), and the
  cross-time overlaps ([stopped_gram.md](../notes/stopped_gram.md),
  [envelope_variance.md](../notes/envelope_variance.md)).

The variance test shows that additional physical information (the vertical
discrepancy integral) can push past \(\Lambda=4\) for some data, but its
inequality (7) rules out a whole family of constant-multiplier arguments
already at eigenvalues \(1\) and \(128\). A missing ingredient is a
quantitative lower bound on the realizable stopped field that survives large
anisotropy.

### Gap B — positive loading \(0<c<\frac12\)

* Arbitrary tilt: nothing beyond the weak bridge and the field-matching
  neighborhood is known. The identity (5.3) has no sign for \(c>0\).
* Aligned: [aligned_positive_sector.md](../proofs/aligned_positive_sector.md) gives
  rigidity under the Hessian bound (1) with constant
  \((1-2c)|\Omega|/(2688\pi R^3)\); this is a strong quantitative restriction
  at \(c\to\frac12\) but vacuous near \(c=0\) and not implied by (L1), (L2).
  [harmonic_hierarchy.md](../proofs/harmonic_hierarchy.md) gives positive remainders
  for harmonic tests of every degree, but no mechanism forces equality in the
  hierarchy; see also [nonharmonic_bulk_column.md](../proofs/nonharmonic_bulk_column.md).
* The linearized deformation modes \(c=1/(2k+3)\to0^+\) described by
  Mortazavi are not counterexamples but explain why perturbative arguments
  near \(c=0\) cannot replace a global sign.

### Gap C — the global comparison needed for the sector opening

[global_bridge.md](../proofs/global_bridge.md) proves
\(W_1(\mu,\nu_M)\le C\bigl(\int_0^\infty\|R_s\|^2ds\bigr)^{1/4}\) and uses
compactness to open the sector. The constant \(C\) is not effective; the
fixing of the far terminal state uses the ellipsoidal comparison path in
mass-one units and the rate of the actual clock. Effective constants here
would turn a qualitative opening into an explicit region.

### Gap D — the reversal of the focal-average sign at \(c=0\) and beyond

[matched_mass.md](../proofs/matched_mass.md) proves \((m-1)K_L>0\) and
\(-\int\Phi\,d\nu_L\ge\frac12\bigl((m-1)K_L+\mathcal K(\mu-\nu_L)\bigr)>0\)
for nonellipsoids. A mass upper bound \(m\le1\) (or a lower bound of the
right sign on the focal average of the unknown obstacle excess) would close
the nonpositive range by an independent route. Neither is known.

### Gap E — degeneration limits

For sequences of nonellipsoids with normalized response collapsing
\(s=1-|A|/q\to0\), the reviewed chain forces \(q_*^2=2c_*\) and, for
\(0<q_*<1\), strip profiles with the planar load parallel to the strip axis
in the critical rod; see [saturated_limits.md](saturated_limits.md). The
endpoint \(q_*=1,\ c_*=\frac12\), vanishing response, and general
non-saturating bodies are not covered. The individual claims of that chain
carry different review statuses, and the assembly note is an author
self-audit.

### Gap F — three-dimensional aligned lift without extra hypotheses

The five-dimensional comparison of [five_dimensional_bridge.md](five_dimensional_bridge.md)
needs a sign not supplied by the clamped equation: relaxed branches exist on
the sphere and on prolate spheroids ([relaxed_branches.md](relaxed_branches.md)).
The universal comparison fails for smooth conductors
([five_dimensional_obstruction.md](five_dimensional_obstruction.md)), so any
continuation must use the physical boundary condition (the first law)
quantitatively.

## 3. What would count as progress

1. Any rigidity proof in Gap A without a condition-number bound, or a
   counterexample using the freedom left by the obstructions (the
   obstructions only show that the relaxed data are insufficient; they do not
   produce domains).
2. A lower bound on \(\int\|R_s\|^2ds\) for nonellipsoids at arbitrary tilt
   in terms of geometry, which would make the bridge quantitative.
3. A sign for the variance-corrected kernel outside the current range, or a
   proof that the physical realized fields exclude the negative abstract
   paths of [nested_criterion.md](../proofs/nested_criterion.md) §4.
4. For \(0<c<\frac12\) aligned: deriving the Hessian bound from the laws, or
   removing it.
