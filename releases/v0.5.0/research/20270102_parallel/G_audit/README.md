# Branch G — Independent adversarial audit of the joint spectral theory

Date: 2 January 2027. Assigned directory: `research/20270102_parallel/G_audit/`.
The branch-specific prompt is `PROMPT.md` (the launch message referred to it as
`G_rank`; the existing directory is `G_audit`).

## Research question

This branch is an independent mathematical and computational audit of the
finite moment test in `research/20270102_polar/THEOREM.md`, the two-depth
growth proposition in `research/20270102_polar/SPECTRAL_RATE.md`, and the
certificates produced by `science.py`, `spectrum_review.py`, and the pilot
artifacts.  It does not attempt to prove or disprove the original Strong
Eshelby conjecture by itself.  It tests whether the announced intermediate
theorems and the pilot exclusions are valid under their stated hypotheses.

## Approach

1. Re-derive the Fourier/potential identities and the eight-dimensional
   physical symbol space from the original equations, including `c=0`, `c=1`,
   `c=1/3`, negative `c`, and large `c`.
2. Independently verify the moment-to-Gram/response algebra, spherical
   harmonic products, Legendre transfer formula, and radial expansions using
   a standalone exact Cartesian polynomial implementation.
3. Independently verify the Loewner-order outward rounding, integer inertia,
   strict threshold logic, and Riemann lower bound for sums of ordered
   eigenvalues.
4. Replay all 80 stored pilot threshold records with an independent exact
   inertia routine, and recompute the two decisive pilot units (5 and 8) in
   full from the frozen source.
5. Attempt to construct counterexamples to the stated lemmas, especially at
   exceptional `c`, degenerate probe spaces, imprecise certificates, and the
   scalar-probe block in the two-depth proposition.

## Principal findings

* **A. Finite joint exclusion theorem: verified.**  The physical strain
  components span an eight-dimensional subspace of `Y_2 ⊕ Y_4` modulo
  constants for every real `c` and every admissible material.  The projected
  Gram/Bessel inequality and the trace/eigenvalue thresholds are correct.
  Violation of the finite inequalities is a rigorous obstruction to constant
  interior strain; non-violation has no converse implication.
* **B. Two-depth spectral growth proposition: verified** for the stated exact,
  unrounded, fixed finite probe list and `B_delta ⊂ Ω ⊂ B` hypotheses.  Two
  steps in the written proof need explicit completion: the scalar probe block
  is only polynomially conditioned and does not contribute an exponential
  eigenvalue; and the passage from fixed `h<d` bounds to the sharp slope uses
  an infimum over `h`.  Both repairs are supplied in `PROOFS.md` and
  `AUDIT.md`.
* **C. Computational certificates: sound for the audited source and pilot
  artifacts.**  The outward bounds were validated on 333 random rational test
  cases (including low precision), exact inertia was checked on 180 random
  matrices, all 80 stored pilot threshold records and `sums8` values were
  replayed independently, and a small non-ellipsoid had every moment, Gram
  entry and response entry matched by direct Cartesian integration.
* **D. Pilot conclusions: they follow from the verified finite tests.**  In
  particular index 5 at depth 6 has seven joint eigenvalues above 14 (both
  bounds) with `sums8 = 132 > 112`, and index 8 at depth 10 has nine joint
  eigenvalues above 14 (both bounds) with `sums8 = 424 > 112`.  These are
  rigorous finite necessary-condition violations, not a proof of the
  original conjecture.  Unit 8 also crosses the axis-specific `z_joint`
  diagnostic at depth 8; its first-law diagnostics alone do not exclude at
  any pilot depth.

## Files

* `AUDIT.md` — theorem-by-theorem and implementation-by-implementation verdict.
* `PROOFS.md` — independent derivations and completed proof details.
* `FAILURES.md` — adversarial failures, obstructions and scope limitations.
* `STATE.md` — current progress and recovery instructions.
* `HANDOFF.md` — nine-section handoff and Chinese summary.
* `audit_math.py`, `audit_cert.py`, `audit_algebra.py`, `audit_lg.py` —
  reproducible independent scripts; corresponding `.log` files contain their
  outputs.
* `audit_snapshot.txt` — hashes of the inspected source files.
