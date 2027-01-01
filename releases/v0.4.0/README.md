# The Three-Dimensional Strong Eshelby Conjecture — v0.4.0

**Exact computation and structural rigidity · research snapshot, 1 January 2027**

Danyang Zhang · Southeast University

[Research progress](RESEARCH_PROGRESS.md) · [Results and reproducibility](VERIFICATION.md) · [Open questions](REVIEW_QUESTIONS.md) · [Source provenance](SOURCES.md) · [References](references.md) · [AI disclosure](AI_DISCLOSURE.md)

**The unrestricted conjecture remains open.** This snapshot continues the [v0.3.0 research record](../v0.3.0/README.md). The original quantifiers are unchanged: one bounded connected Lipschitz open inclusion in an infinite homogeneous isotropic elastic solid, the same moduli inside and outside, and one nonzero prescribed uniform eigenstress with two equal principal values. The conclusion sought is exact ellipsoidality. Neither convexity, alignment, axial symmetry, analytic boundary, proximity, nor a second loading is part of the original premise.

The repeated-eigenvalue reduction fixes one loading axis \(e\) and one real \(c=k_1(1-2\nu)/(k_3-k_1)\). With \(\Delta N=\chi_\Omega,\ \Delta H=N\) and the standard whole-space kernels, the two physical laws are
\[
N_e\in\mathcal P_1,\qquad H_{ee}-cN\in\mathcal P_2\quad\text{on }\Omega.
\]
Both refer to the **same** body and fixed loading. See [the problem](GOAL.md) and [potential equivalence](knowledge/EQUIVALENCE.md). Song's outer-range theorem covers \(c\le-1\) and \(c\ge1/2\); the general remaining interval is \(-1<c<1/2\).

## Main new results

| Statement | Scope and status | Material |
|---|---|---|
| Octic radial rigidity at the sectoral resonance | A body about its center with \(0\le r<q(v)^{-1/2}\), \(q>0\) a real even spherical polynomial of degree at most eight, satisfying both laws near the origin at \(c=1/11\), is an ellipsoid. Any loading direction; **computer-assisted restricted theorem**, internally checked by two independent integer verifiers. | [Proof and certificate](research/20270101_principal/angular_sos/certificate/THEOREM.md), [independent replay](research/20270101_octic_audit/AUDIT.md) |
| All-load quartic and spheroidal sextic extensions | Quartic \(Q_4+Q_3<Q_2\), with \(Q_2,Q_4>0\) off the origin, from the two differentiated axial laws: **candidate with earlier exact rank dependencies**; arbitrary tilt. Sextic \(Q_6+Q_3Q_2<Q_2^2\), \(Q_2,Q_6>0\), \(Q_2\) rotationally invariant about the loading axis: **internally checked partial result**, any \(c\), not necessarily centrally symmetric. | [Quartic](research/20270101_principal/song/quartic.md), [audit](research/20270101_pair/QUARTIC_AUDIT.md), [sextic](research/20270101_pair/SEXTIC_CUBIC.md), [review](research/20270101_principal/song/resonance.md) |
| Negative/nonpositive loading at active inertia ratio 27 | Candidate with \(c\le0\) and \(j_+/j_-\le 27\) on the eigenspaces of the centered volume inertia with nonzero loading-axis projection. The 253,440 coefficient certificate is exact; the analytic upstream chain is not fully included or externally reviewed. Its open positive extension has additional dependencies and a volume factor. | [SWITCH27](research/opencode_astra/SWITCH27.md), [exact verifier](research/opencode_astra/src/check_switch27.js) |
| Exterior and boundary rigidity criteria | The exterior determining tensor pair, its cubic scalar sign criterion, two quartic normal traces on an analytic boundary patch, and four stationary decic forms give alternative conditional targets. The implication from the original laws to the extra vanishing or sign is missing. These are **conditional criteria**, not a general proof. | [Cubic](research/20270101_principal/cubic/angular.md), [far-field](research/20270101_principal/cubic/far.md), [boundary](research/20270101_principal/ideal/rim.md), [decic](research/20270101_principal/ideal/certificate/decic.md) |
| Exact formal all-order degree drop | Using an implicit torsion coordinate and Lagrange inversion, a term with \(n\) factors and total input degree \(L\) has angular degree at most \(L-2n+4\) in the second response. The shared material parameter admits rational reconstruction and a formal transfer theorem. **All-order formal identities**, not convergence or global rigidity. | [Degree drop](research/20270101_principal/inverse/drop.md), [pencil](research/20270101_principal/inverse/pencil.md), [transfer](research/20270101_principal/inverse/transfer.md) |
| Barriers to relaxed tests | Finite pair tests can admit artificial midpoint couplings even with true displacement statistics; angular rank/covariance witnesses can obey many exact constraints without originating in a physical solution. At octic degree, axial rows alone cannot yield new quadratic restrictions via homogeneous degree-four SOS. **Obstructions only**, not counterexamples to the conjecture. | [Finite pair](research/20270101_pair/REALIZABLE.md), [triangle](research/20270101_principal/triangle/triangle.md), [SOS obstruction](research/20270101_principal/angular_sos/RESULTS.md) |

## Research workflow and immediate frontier

The strongest lesson is not that higher order alone solves the problem. Increasing the size of a search without supplying missing physical information can create a provable ceiling. Instead, exact computations should discover structure and make the next mathematical decision:

1. Derive a representation and valid constraints from both physical laws.
2. Generate exact observations across degree, load and geometric data, including unfavorable examples.
3. Extract identities, cancellations, indefinite directions, recurrence or coercivity.
4. Verify useful discoveries using independent arithmetic and pursue all-order or continuum arguments; preserve the limits of the method.

The octic example illustrates this cycle. A low-degree SOS obstruction motivated a higher-degree experiment with the material row; a positive numerical candidate was reconstructed as an integer positive-definiteness certificate, then independently replayed. This is a proof only for the specified shape class and load.

Two open implications are particularly valuable:
* **Original double laws \(\Longrightarrow\) the extra exterior/boundary rigidity criterion.**
* **Formal all-order response identities \(\Longrightarrow\) global rigidity of an actual arbitrary Lipschitz body.** Neither a formal germ nor a finite certificate implies global continuation, phase positivity or the desired universal quantifier.

The new inverse-response campaign is [designed](research/20270101_principal/inverse/EXPERIMENT.md) and was launched before the snapshot cutoff. It examines exact mixed coefficients, parameter dependence and phase-aware certificates. Production outcomes are **pending**; only the preflight and initial finite tests are known. A separate [signed line-primitive covariance experiment](research/opencode_astra/PRIMITIVE_COVARIANCE_20270101.md) is an **unrun proposal** with initial target \(J=mI,c=1/8\), not a theorem or general proof.

## Use and review

Source notes, mathematical scripts and selected exact outputs are included. Some supporting working notes are deliberately omitted and marked as such; the snapshot does not claim every upstream dependency is independently certified. See [VERIFICATION.md](VERIFICATION.md) for portable commands and [SOURCES.json](SOURCES.json) for hashes. Text is CC BY 4.0 ([license](LICENSE-text.txt)); code is Apache-2.0 ([license](LICENSE-code.txt)). Earlier releases retain their terms. Substantial AI assistance contributed to theory, implementation, derivations and critical review. No complete proof, counterexample, human peer review, or end-to-end formal verification is claimed.
