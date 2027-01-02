# Independent adversarial audit

Audited snapshot hashes are in `audit_snapshot.txt`.  The source SHA-256 of
`science.py` matches the frozen value stated in the polar README
(`5d5785f...d756b3`).  Verdicts below refer to the exact statements and code
in that snapshot, not to any subsequent production experiment.

## Executive verdicts

| Question | Verdict |
|---|---|
| **A. Finite joint exclusion theorem** | **Valid / verified** as a necessary-condition finite exclusion theorem, for every real `c` and admissible material, under the stated unit-ball normalization and bounded-measure hypotheses. |
| **B. Two-depth spectral growth proposition** | **Valid**, subject to explicitly stated assumptions (exact unrounded forms, fixed finite probe list, `B_delta \subset \Omega \subset B`). Two proof details are omissions, not errors: the scalar-probe block and the sharp `h`-limit; both are repaired in `PROOFS.md` §7. |
| **C. Computational certificates** | **Sound for the audited source and pilot artifacts.** Independent exact moment, product, Gram, response, outward-bound, inertia and threshold checks all agree. Certificates are conditional on the standard exact-integer execution of the supplied code, which was also tested independently. |
| **D. Existing pilot conclusions** | **Follow from the verified finite tests.** Index 5 at depth 6 and index 8 at depth 10 are rigorous finite-test exclusions, with the qualifications about `z_joint` and about what a finite exclusion does not prove. |

No claim of a proof or counterexample to the original Strong Eshelby
conjecture is made here.

## Part I — Mathematical audit

| # | Item | Verdict | Location and explanation |
|---|---|---|---|
| 1 | Fourier multipliers | **Verified.** | `knowledge/EQUIVALENCE.md` 12–18; derivation in `PROOFS.md` §1. With `\hat N=-|\xi|^{-2}` and `\hat H=|\xi|^{-4}`, second derivatives of `N` and fourth derivatives of `H` multiply by `v_iv_j` and `v_iv_jv_kv_l`; `\nabla K` and `F` have the `1/r` factors recorded there. The signs and constants cancel in the strain. |
| 2 | Physical 8D symbol space, all `c` | **Verified.** | `THEOREM.md` §2 lines 27–33. The six strain components give all six quadratic factors `(v_3^2-c)v_iv_j` plus `v_3v_1,v_3v_2,v_3^2`. The map from traceless quadratics to `Y_4` is injective because `|v|^2` is irreducible and cannot divide `v_3^2-c|v|^2`; the trace part lies in the displayed 3D `Y_2` span. Independent exact ranks `(3,5,8)` for `c=-3,-1,0,1/3,1,2,100` are in `audit_algebra.log`. |
| 3 | Projected Gram matrix and Bessel | **Verified.** | `THEOREM.md` §1 lines 7–23; `PROOFS.md` §§2–3. `G` is the Gram matrix of `Pf_i` for the orthogonal projection `P` (identity on `E`, mean on `\Omega`). Under constancy of `T_p\chi`, Bessel gives `\sum L(p_j)^TG^{-1}L(p_j)\le\sum\|T_{p_j}\chi\|^2`, and Plancherel yields (2). No truncation or approximation is hidden. |
| 4 | Volume / angular / Fourier normalization | **Verified.** | `dm=dx/|B|`; `d\sigma` probability area; `Cov` uses no `(2\pi)^{-3}` factor because the inequality is normalization invariant after the probability-sphere bound. The slice calculation in `PROOFS.md` §3 gives the exact canceling factor `(n+1)(n+2)/(2P'_{n+1}(1))=1`. |
| 5 | Generalized eigenvalues and trace inequalities | **Verified.** | `THEOREM.md` §2 lines 35–41. `H` is positive semidefinite; the `r`-smallest sum is the minimum trace over `r`-subspaces; the full harmonic addition theorem bounds the pointwise sum by `d` (`5` or `14`). Strict thresholds are sufficient and safe: three values `>5` imply the three-smallest sum `>5` since eigenvalues are nonnegative; seven values `>14` imply the eight-smallest sum `>14`. |
| 6 | Polynomial transfer formula | **Verified.** | `THEOREM.md` §4 lines 67–81; full derivation in `PROOFS.md` §3. The Legendre derivative identity, disk integral (3.1), omission of endpoint deltas for `x\in\Omega\subset B`, and exact prefactor were checked. `p=1` reconstruction matched all `n<=8` modes by independent exact integration (`audit_math.log`). |
| 7 | Legendre normalization, slice inversion, endpoints | **Verified.** | `science.leg`, `deriv`, `norm`, `radial`; `PROOFS.md` §§3–4. The norm formula is the probability-sphere norm; the Legendre pair formula (3.3) matched independent monomial integration; endpoint distributions live at `|x|=1`, while every `x\in\Omega` has `|x|<1`. |
| 8 | Limiting characterization of bounded directions | **Verified.** | `THEOREM.md` §3 lines 48–50; `PROOFS.md` §6. Monotonicity follows from the Rayleigh quotient; boundedness implies continuity of `L` on the range of `P`, hence vanishing on `ker P`, hence constancy of `T_p\chi` on `\Omega`; converse is Bessel. |
| 9 | Exponential growth for nested polynomial probes | **Verified.** | `THEOREM.md` §3 lines 52–61; `PROOFS.md` §6. The zero-mean difference of normalized kernels gives `Pf=f1_E`, denominator `O(j^{3/2}(1-\delta^2/4)^j)`, numerator tending to a nonzero difference of interior values, and uniform separation on finite-dimensional complements. This is a divergence mechanism only, not a universal statement over all bodies. |
| 10 | Two-depth rank and slope proposition | **Valid, with repairable exposition gaps.** | `SPECTRAL_RATE.md` lines 16–35. The formula (7.1), the `O(k^{-2})` separation of the two `B`-coefficients, and the rank-`D` min-max argument are correct. Missing details supplied in `PROOFS.md` §7: (i) the scalar probe has `G_{00}\asymp k^{-3}` and `L_0=O(k^{-3/2})`, couples to centered positive probes at `O(d^{2k})`, and contributes no exponential growth; (ii) for fixed `h<d`, the kernel bound is `O((d/h)^{2k})`, and taking the infimum over `h<d` after `\limsup` gives the sharp nonpositive upper slope. |
| 11 | Uniformity, centering, cancellations, degeneracies, regularity | **Verified with stated assumptions.** | Centering gives exactly zero `\Omega`-mean; the `m_{i,k}=O(d^k)` cancellation uses `B_\delta\subset\Omega`; the fixed finite probe list gives uniform positive separation on compact unit spheres; `T_p\chi` is real analytic inside `\Omega` for the finite physical symbols; Lipschitz boundary gives the exterior open subset for every `h<d`. No uniform rate in the body or uniform degree over shapes is asserted. |

### Classified issues

**Verified.** Items 1–9 and 11 above; all arithmetic identities tested in
`audit_math.py`, `audit_lg.py`, `audit_algebra.py`, and `audit_cert.py`.

**Correct subject to explicitly stated assumptions.**
* `SPECTRAL_RATE.md` assumes exact unrounded forms and a fixed origin with
  `B_\delta\subset\Omega\subset B`; it is not a statement for general
  translated/scaled bodies without invoking translation/scaling invariance
  separately, and it has no uniform slope over bodies.
* `science.moments` sets all negative-azimuthal moments to zero.  This is
  correct for the reflection-even shapes specified in the README and used in
  the pilot, but is not a general-domain formula.
* The finite test is necessary, not sufficient; non-exclusion has no positive
  implication.

**Repairable gaps (exposition only; no change of conclusion).**
* `SPECTRAL_RATE.md` proof does not display the scalar-probe Schur
  complement or the `\inf_{h<d}\limsup` step. Repaired in `PROOFS.md` §7;
  neither changes the proposition.
* `THEOREM.md` line 33 argues injectivity by requiring `|v|^2` to divide
  `(e\cdot v)^2 q`; strictly one should use the homogeneous polynomial
  `(v_3^2-c|v|^2)q` modulo `|v|^2`.  The irreducibility check gives the same
  conclusion for every real `c`.
* The phrase "take `h` up to `d`" in `SPECTRAL_RATE.md` means taking a
  pointwise supremum/infimum of inequalities valid for every fixed `h<d`,
  not setting `h=d` in a constant that may diverge.

**Serious unresolved issues within the audited claims.** None found.  The
original conjecture remains unresolved by this branch.

**False claims with reproducible counterexample.** None found.

## Part II — Computational audit

| # | Item | Verdict | Evidence / explanation |
|---|---|---|---|
| 1 | Spherical harmonics and ordinary moments | **Verified.** | `audit_math.py`: 625 exact coupling identities; selected products through degree 8; independent moments against direct Cartesian polynomial integration for three non-ellipsoidal shapes; ellipsoid moments through degree 5 by affine-map integration. All agree. |
| 2 | Perturbative first-law correction | **Verified.** | `make_shape`'s `B=(l-1)/2 * (A^2)_{l,\mathrm{ns}}, l>=3` is the second-order term of `\int_1^R r^{1-l}dr`; filtering by `l!=|m|` is the non-sectoral projection. Scaling and `bound(A)=O(a^2)` add only sectoral high modes, degree 2, and constants, so non-sectoral high modes remain zero through `O(a^2)`. Shapes are smooth, positive and inside `B`; values were checked exactly on rational sphere points. This is not exact first-law satisfaction. |
| 3 | Gram and response matrix assembly | **Verified.** | `audit_lg.py` independently reconstructed `V`, all 45 Gram entries and all 135 response entries for a `cut=2,k=1` non-ellipsoid from direct polynomial integration; exact equality. The constant-symbol identity is asserted in `assemble`. |
| 4 | Loewner outward rounding and Schur complements | **Verified.** | `bounds` uses outward integer rounding, diagonal padding of current size, positive-pivot Schur elimination, and negation of the bottom block. `audit_cert.py`: 80 random rational cases and 253 low-precision stress cases; every returned enclosure satisfied `lo <= L^TG^{-1}L/V <= hi` in Loewner order; `None` is returned when precision is insufficient. No invalid wide enclosure found. |
| 5 | Integer inertia and strict thresholds | **Verified.** | `neg`'s zero-diagonal congruence and Schur elimination preserve inertia; compared with an independent Fraction congruence on 180 random integer matrices (including zero rows/blocks). Threshold matrices use `tN-H`, with negative inertia counting generalized eigenvalues strictly above `t`; lower/upper monotonicity is correct. |
| 6 | Lower bounds for sums of ordered eigenvalues | **Verified.** | `small_sum` implements an 8-times-scaled right-endpoint lower Riemann sum; independent code matched for all 80 pilot records and synthetic diagonal cases; direction `small_sum <= 8*true sum` verified. |
| 7 | Uncertain or insufficient precision | **Correct subject to a reporting qualification.** | If `bounds` returns `None`, `compute` emits `unresolved`. If all bit levels exist but the width target is unmet, the current code keeps the still-valid wide enclosure and reports its width; this is sound for one-sided decisions, but the downstream reader must check `lower_counts` versus `upper_counts` and is warned by the README. No pilot record was unresolved or threshold-inconclusive. |
| 8 | Formula/code consistency | **Verified for audited tasks.** | Code formulas match `THEOREM.md` and `PROOFS.md`; `moments`'s reflection-symmetry reliance is the only scope restriction. All 16 pilot units match receipt hashes; full recomputation of units 5 and 8 from the frozen source matches the stored result dictionaries and canonical digests exactly. |

### Pilot replay and certificate check

`audit_cert.py` checked 16 pilot units × 5 depths = 80 threshold records.
For each stored lower matrix it independently recomputed the three negative
inertias `(t=5,n=5)`, `(t=14,n=14)`, `(t=2,n=14)` and both `sums8`
coordinates; all 80 records matched exactly.  Important stored rows:

| Unit, depth | lower/upper counts `(q5,q14,q2)` | `sums8` | first markers | joint marker |
|---|---|---|---|---|
| 5, 6 | `[2,7,7]` / `[2,7,7]` | `[0,132]` | none (`q_first=2`, `first_all=z_first=false`) | `z_joint=true`, `q14=7`, `sum8=132>112` |
| 8, 10 | `[2,9,11]` / `[2,9,11]` | `[4,424]` | none (`q_first=2`, `sum_first=4`, `first_all=z_first=false`) | `z_joint=true`, `q14=9`, `sum8=424>112` |

Reading the table:
* Unit 5 depth 6 has seven eigenvalues above 14 under both bounds and its
  smallest-eight lower bound is `132/8=16.5>14`.  Its vertical first-law
  diagnostic is below 1 and no first-law exclusion marker occurs at that
  depth.  Therefore it is a certified finite joint exclusion.
* Unit 8 depth 10 has nine eigenvalues above 14 under both bounds and
  `sums8=424`.  Its first-law threshold count is 2 (`<3`), its quadratic sum
  bound is 4 (`<=40`), and its axis-specific first diagnostic is false; it
  has no first-law exclusion at any pilot depth.  Thus it is certified as a
  joint exclusion without a first-law exclusion.  Separately, unit 8
  already satisfies the axis-specific joint diagnostic `z_joint` at depth
  8; this is a joint test, not a first-law test, and does not contradict the
  README statement.
* The README statement of "nine individual depth/shape combinations with
  joint exclusion without first-law exclusion" is reproduced exactly if one
  compares the literal `joint` marker (`q14>=7` or `sum8>112`) with the
  literal `first` marker.  If axis-specific `z_joint` and `z_first` are also
  included, the count is 20; the label `z_joint` is separate in the review
  tool and should be kept separate in prose.

The sphere and ellipsoid controls (units 0 and 1) produced no marker and no
threshold count above zero.  All 80 pilot records were resolved (no
`unresolved` rows and no lower/upper count disagreement).

## Implementation-by-implementation notes

* `science.py` `pol`, `leg`, `deriv`, `norm`, `pair`, `integ`, `kernel`,
  `radial`, `expand`: formulas verified independently; no arithmetic sign or
  factorial error found.
* `coupling`: checked exactly on a broad set of degrees and azimuths,
  including negative modes; no factor-of-two or Condon-Shortley inconsistency
  found relative to its own norm formula.
* `make_shape`: geometry and perturbative `B` verified; bound estimate is
  conservative and shape radius is positive.
* `moments`: matches (4.1) for sphere, ellipsoid and general reflection-even
  radial shapes.  **Restriction:** negative-azimuth moments are hard-coded
  zero; do not reuse this routine unchanged on a non-even shape.
* `assemble`: exact independent agreement on all entries of a small
  non-ellipsoid.
* `bounds` / `neg` / `counts` / `small_sum`: valid proofs and stress tests.
* `frame` / `diagnostic`: exact rational polynomial identities for `Ue` and
  `W_e`, unit pointwise norms, and strict Sylvester/`>1` comparisons verified.
  Display floats are not used for decisions.
* `spectrum_review.py`: exact Fraction inertia replays the stored lower
  matrices; only the lower matrix is stored, so upper-count replay requires
  recomputation (done for units 5 and 8; exact match).
* `cartesian.py`: conceptually independent low-degree check; our audit used
  a separate implementation rather than relying on it.

## What is and is not established for the original conjecture

Established: the finite rejection test is a valid necessary condition; the
pilot certificates for units 5 and 8 are rigorous finite exclusions; the
two-depth rank/slope statement is valid under its exact hypotheses.

Not established: that every non-ellipsoid violates some finite test, that
boundedness of the physical eight directions forces ellipsoidality, or any
new positive solution of `GOAL.md`.  In particular, the statement in the
README that a persistent rank of six or less could identify a smaller
subspace is an open direction, not a consequence of the audited results.
