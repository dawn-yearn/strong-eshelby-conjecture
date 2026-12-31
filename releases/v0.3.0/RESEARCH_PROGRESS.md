# Research progress — 31 December 2026 (v0.3.0 draft)

**The general three-dimensional strong Eshelby conjecture remains open.**
This page is the index of the v0.3.0 draft: what has changed since the
published v0.2.0 snapshot, which results are new candidates, which are
established small facts, and which are obstructions. The detailed status
table is in the [README](README.md); provenance is in [SOURCES.md](SOURCES.md).

## 1. The question and the formal setting

For one uniform eigenstress \(\operatorname{diag}(k_1,k_1,k_3)\),
\(k_1\ne k_3\), in one material, the problem is whether uniform interior
strain forces a bounded connected Lipschitz inclusion to be an ellipsoid.
With \(c=k_1(1-2\nu)/(k_3-k_1)\), the two potential conditions (L1), (L2)
of [the main note](proofs/arbitrary_tilt_inertia.md) must hold for the
**same** characteristic function and the **same** fixed \(c\). The two
constant bounds \(c\le-1\), \(c\ge\frac12\) are Song's (v1.0.2).

## 2. What is new in this draft

1. **Arbitrary tilt with a second-moment condition.** The candidate proof chain
   [chords](notes/chords.md) → [vertical first law](notes/vertical_first_law.md)
   → [envelope](notes/envelope_events.md) → [square identity](proofs/flow_square.md)
   → [static energy](proofs/static_bv_energy.md) →
   [constrained direction](proofs/sector_audit.md) yields: the first law alone
   forces \(T:=\operatorname{tr}(M^{-1}[Y_0,Y_0])-3a>0\) for nonellipsoids
   whenever the volume second moment has condition number at most
   \(7+4\sqrt3\) on the cyclic subspace of the loading axis
   ([Theorem 2.1](proofs/arbitrary_tilt_inertia.md)). The second law gives
   \(T=2c\int\delta\), so \(c\le0\) then forces an ellipsoid, endpoint
   included. No alignment, convexity or proximity is used.
2. **Stronger tests and sharp barriers.** The two-number criterion
   ([nested_criterion.md](proofs/nested_criterion.md)) and the
   variance-corrected one
   ([variance_certificate.md](proofs/variance_certificate.md)) cover some
   directions of arbitrarily large condition number; the superlevel
   identity gives an exact branchwise obstruction showing that the first
   threshold is sharp for the reduced identities. The variance mechanism
   can pass at \(\Lambda>4\), while its own multiplier family fails at
   inertia eigenvalues \(1\) and \(128\).
3. **Field matching at zero.** For all \(c\le0\) at arbitrary tilt the
   proposed result gives existence and uniqueness of a matched ellipsoid
   and an isolation threshold \(\epsilon_0(s/a)^5\); at \(c=0\) a rank-two boundary
   minimizer is excluded by a whole-space quadratic-form calculation using the second-law polynomial and its trace relation
   ([field_matching_zero.md](proofs/field_matching_zero.md)). The matched
   mass satisfies \(m>1\) and the focal average is strictly negative
   ([matched_mass.md](proofs/matched_mass.md)).
4. **Quantitative bridge and open sector.** A weak comparison
   \(W_1(\mu,\nu_M)\le C\mathcal E^{1/4}\) opens a non-effective sector
   around every compact family of the closed criterion, including
   \(c\le\epsilon_0|\Omega|\)
   ([global_bridge.md](proofs/global_bridge.md), audited in
   [open_sector.md](notes/open_sector.md)).
5. **Aligned positive interval \(0<c<\frac12\) with a Hessian bound.**
   Coordinate monotonicity gives an intrinsic energy inequality with exact
   equality only on ellipsoids; applied to the aligned lift it gives
   rigidity under a horizontal Hessian bound including arbitrarily negative
   semi-definite horizontal Hessian
   ([aligned_positive_sector.md](proofs/aligned_positive_sector.md),
   [aligned_shifted_hessian.md](proofs/aligned_shifted_hessian.md)).
6. **Flow, hierarchy, escape, degeneration.** The convex clock
   ([dual_clock.md](proofs/dual_clock.md)); all-degree harmonic hierarchy
   and a non-harmonic column with positive bulk term
   ([harmonic_hierarchy.md](proofs/harmonic_hierarchy.md),
   [nonharmonic_bulk_column.md](proofs/nonharmonic_bulk_column.md));
   uniform exterior balls for \(c\le0\) and logarithmic-loss paths for
   \(c>0\) ([exterior_escape.md](notes/exterior_escape.md),
   [positive_escape.md](notes/positive_escape.md)); saturation resonance
   \(q_*^2=2c_*\) and strip profiles
   ([saturated_limits.md](notes/saturated_limits.md), partly reviewed).
7. **An obstruction for the five-dimensional comparison.** The proposed
   universal sign for arbitrary smooth conductors is false; a prolate family
   gives the opposite sign, so the test is obstructed
   ([five_dimensional_bridge.md](notes/five_dimensional_bridge.md),
   [five_dimensional_obstruction.md](notes/five_dimensional_obstruction.md)).
8. **Diagnostic tool.** A simultaneous single-layer test equivalent to both
   laws at the continuum level, with an explicit finite-sample lower bound
   and a small empirical prototype
   ([simultaneous_layer_test.md](notes/simultaneous_layer_test.md),
   [numerics/joint_trace_prototype/](numerics/joint_trace_prototype/README.md)).

## 3. Unchanged from v0.2.0

* The polynomial squared-roof theorem (rigidity for one regular component of
  a polynomial roof \(|p|\le\sqrt{W}\) of any finite degree under both laws)
  remains in v0.2.0 and its own document; it is complementary, not derived
  from the new chain. Its Physics Commons presentation is #15399.
* The exact first-law tori and the negative volume Fourier gap are
  reproduced here for completeness
  ([annular_first_law_gap.md](proofs/annular_first_law_gap.md)).
* The axisymmetric candidate (all \(c\), under rotational symmetry) remains
  a candidate in v0.2.0 with its own review guide; it is not re-opened here.
  The finite numerical first-field studies of 27–29 December are summarised
  in [numerics/archived_campaigns.md](numerics/archived_campaigns.md).

## 4. What is blocking progress

The exact statements of the remaining gaps are collected in
[notes/open_problems.md](notes/open_problems.md). In one sentence: the two
laws have been converted into exact positive identities and into a square
whose one signed term is controlled only in restricted regimes; what is
missing is a coupling that pays for that term at arbitrary tilt and for
\(c>0\).

## 5. Working rules that shaped the notes

* A statement is public only with a type (lemma, proposition, candidate) and
  a status; a numerical check never carries the status of a proof.
* Small steps, sharp negative results and dead ends are kept with their
  exact statements, so that other readers do not repeat them.
* Every rate or identity states its normalization: \(N,H\) carry
  \(-\frac1{4\pi},-\frac1{8\pi}\); the volume second moment is \(M\) (older
  notes write \(J\)); \(c_M=2c\) relates to Mortazavi's parameter.
* The full problem is open; no claim here would settle it, and no
  counterexample is claimed.

## 6. How to contribute

Attack one of the five points in [REVIEW_QUESTIONS.md](REVIEW_QUESTIONS.md),
or any gap of [open_problems.md](notes/open_problems.md). Include the
revision and the exact displayed equation. See
[AI_DISCLOSURE.md](AI_DISCLOSURE.md) for what has been verified and how.
