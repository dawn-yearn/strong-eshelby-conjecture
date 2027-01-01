# Research progress

## 1 January 2027 -- v0.4.0

See [the new research narrative](releases/v0.4.0/RESEARCH_PROGRESS.md), [scope and status](releases/v0.4.0/README.md), and [open review questions](releases/v0.4.0/REVIEW_QUESTIONS.md). New evidence includes integer-certified finite rigidity, precisely scoped obstructions, conditional rigidity targets, and a formal all-order degree-drop law. Previous snapshots remain unchanged.


## 31 December 2026 — v0.3.0

See the [current research index](releases/v0.3.0/RESEARCH_PROGRESS.md), [precise hypotheses and status table](releases/v0.3.0/README.md), and [open review questions](releases/v0.3.0/REVIEW_QUESTIONS.md). This snapshot adds a candidate arbitrary-tilt trace criterion and zero-parameter field matching, with their dependencies, retained failed approaches and empirical numerical comparisons. The older snapshots below are retained unchanged.

## 30 December · Cutoff at 14:45 UTC

[Theorem A](submission/README.md) assumes a global reflected polynomial squared height with regular rim. The argument treats large root multiplicities by continuing a pressure period. The [internal review](submission/research/20261230_periodcheck/REVIEW.md) is part of the proof. The shorter two-mark generalization remains outside this release.

[Obstruction B](submission/research/20261230_principal/annular_gap.md) holds at each fixed positive aspect parameter for sufficiently large ring radius. This is a strict first-field sign obstruction. A separate small-vertical-response argument in smooth aligned geometry on compact positive loading strips remains under dependency review and is excluded from the claims below.

[References and distinctions](submission/REFERENCES.md)

## Earlier snapshot · 29 December 2026

**The general three-dimensional strong Eshelby conjecture remains open.** This is a curated snapshot of AI-assisted work, rather than a complete manuscript or an exhaustive research log. Its purpose is to share useful ideas, evidence and obstacles so researchers can avoid repeating work, independently audit the arguments, and build on or correct them.

## 1. Problem and scope

For a single uniform eigenstress of the form $\operatorname{diag}(k_1,k_1,k_3)$, $k_1\ne k_3$, in a fixed isotropic material, set

$$
c=\frac{k_1(1-2\nu)}{k_3-k_1}.
$$

The question is whether uniform interior strain forces a bounded inclusion to be an ellipsoid. For the repeated-eigenvalue setting, [Song's work](https://github.com/ssong26/Eshelby_Conjecture) covers $c\le-1$ or $c\ge1/2$; the remaining interval is $-1<c<1/2$. The physical assumptions, quantifiers and potential reduction are in [the equivalent formulation](knowledge/EQUIVALENCE.md). The two potential conditions must hold for the **same** characteristic function and the **same fixed** loading. Do not treat variation of $c$ for a fixed shape as a supplied hypothesis.

## 2. Main theoretical directions

| Topic | What the notes attempt to establish | Scope and unresolved issue |
| --- | --- | --- |
| [Axisymmetric manuscript](AXISYMMETRIC_RIGIDITY.md) and [review guide](REVIEW.md) | All-loading rigidity of rotationally symmetric inclusions. | Candidate proof; the axis is parallel to the simple eigenstress direction. Obstacle regularity and boundary limit steps require independent review. The 38 Lean declarations are only partial formalization. |
| [Uniform local isolation](research/20261228_principal/local_all.md) | With bounded covariance condition number, a candidate uniform separation in the Wasserstein metric from the matching ellipsoid, independent of the loading direction and parameter. | Candidate assembled from several proof chains and exact sign computations; does not exclude shapes separated from ellipsoids. The full dependency chain has not been independently certified. |
| [Closed negative parameter strips](research/20261228_principal/negative_reduction.md), [transverse rod height control](research/20261228_principal/rod_length.md) | Candidate exclusion of covariance degeneration for fixed negative parameter strips; control a particular rod-limit regime without preset confinement. | Limit and finite-shape statements are distinct. The proof chains are incomplete in this public selection; bounded-aspect nonellipsoids remain possible under the analysis. |
| [Five-dimensional confocal comparison](research/20261229_principal/confocal_comparison.md), [audit](research/20261229_structure/CONFOCAL_AUDIT.md), [signed criterion](research/20261229_principal/signed_levels.md), [inertia criterion](research/20261229_structure/INERTIA_LEVELS.md) | Candidate sharp energy comparison and a sufficient rigidity criterion in a lifted smooth aligned setting, including some positive parameter values. In the latest version the test uses the conductor's own capacitary inertia rather than requiring a matching ellipsoid in advance. | Internal audits and ellipsoid tests support selected steps. This is conditional on a scalar signed-kernel criterion; a global minimizer need not be the only stationary shape. It does not establish general tilted rigidity. |
| [Vertical-envelope speed](research/20261229_principal/bulk_speed.md) | A candidate speed inequality from a positive matrix of spacetime measures, allowing intervals to split and singular measures. | The ideal comparison holds where the squared tilt is at most $1/2$, with a quantified loss beyond; nonaffine moving midpoints and large tilt still need control. |
| [Planar two-field screen](research/opencode_astra/SCREEN.md) | Candidate classification of a reduced planar limiting system, including parameter ranges beyond an earlier elementary estimate. | The threshold refers to the stated certificate and assumptions, not the whole 3D problem; its sharpness does not construct a counterexample. |

## 3. Attempts and obstacles worth retaining

- [Line operator](research/20261228_principal/line_operator.md) and [polarized slope correction](research/20261228_principal/slope_difference.md): the latter retains a signed mixed term rather than discarding it. Its sign and the implication from the second potential law to vanishing residual are unresolved. Do not infer full rigidity from midpoint affineness alone.
- [Restricted energy-closure multipliers](research/opencode_astra/ENERGY_CLOSURE.md): enlarging the multiplier space does not by itself yield a positive certificate for all parameters and axes. The classification concerns the specified finite ansatz, not the impossibility of all energy methods.
- [Signed level test](research/20261229_principal/signed_levels.md): there are negative kernels outside the sufficient regime, even with positive far quadratic. This obstructs the *test*, not the original conjecture.
- [Numerical first-field refinement](research/20261227_numerics/FINDINGS.md): a first-field residual can become tiny while the second field and physical strain still fail to become uniform. It is not safe to optimize a single surrogate and interpret this as an Eshelby solution.

## 4. Representative computations

The [27 December findings](research/20261227_numerics/FINDINGS.md) describe FP64 boundary-integral experiments on parametrized shapes. The [refinement table](research/20261227_numerics/evidence/g2_refine27a/SUMMARY.md), [field data](research/20261227_numerics/evidence/g2_refine27a/fields.csv), [strain data](research/20261227_numerics/evidence/g2_refine27a/strain.csv), [segment data](research/20261227_numerics/evidence/g2_refine27a/segment.csv), and [configuration](research/20261227_numerics/evidence/g2_refine27a/config.json) are selected source results.

At fixed moment deficit $g=0.02$, the degree-4 to degree-12 first-field refinement reduces its normalized residual from approximately $5.22\times10^{-6}$ to $7.15\times10^{-10}$, while the fitted second-field residual remains approximately $2.56\times10^{-4}$ and the independent core strain RMS approximately $1.60\times10^{-3}$. This is finite numerical evidence on a specific family, not a lower bound for all shapes, nor a counterexample. The sampled data and configuration are provided for inspection; the complete boundary-integral optimization workflow and geometry payloads are not yet included.

### Small standalone checks

See [the public snapshot verification record](VERIFICATION.md) for rerun results.

Install Python with NumPy, SciPy and SymPy. From the repository root:

```sh
python -B research/20261229_principal/check_bulk.py
python -B research/20261229_principal/check_signed.py
python -B research/20261229_principal/check_confocal.py
python -B research/opencode_astra/src/check_screen.py
python -B research/20261228_principal/line_operator_check.py
python -B research/20261228_principal/slope_difference_check.py
```

The first three are algebraic/numerical diagnostics. The screen script checks selected exact symbolic identities and writes [screen.txt](research/opencode_astra/results/screen.txt). The final two scripts check line-operator and slope identities. They do not prove the underlying PDE implications.

## 5. How to contribute

The remaining central difficulty is the general nondegenerate three-dimensional geometry away from ellipsoids, particularly inside the middle loading interval. We welcome independent verification, counterexamples to intermediate claims, stronger inequalities, and new approaches not tied to particular loading signs. Please refer to the note and exact claim being checked. Results were generated with substantial AI assistance, including independent AI checks; the maintainer has not completed human review of all steps. No general proof, certified counterexample or end-to-end formal verification is claimed.

This snapshot is deliberately selective. Links to omitted internal dependencies in working notes are marked as unreleased; their omission must not be taken as proof of the cited assertions. The original mathematical statements and numerical values are preserved; public formatting and link adjustments are identified. We will add further material as it is organized and checked.
