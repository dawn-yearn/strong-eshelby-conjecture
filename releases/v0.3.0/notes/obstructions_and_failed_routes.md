# Exact obstructions and failed routes retained from the v0.3.0 work

*Release v0.3.0, 31 December 2026.*

These results do not refute the conjecture. They describe inequalities, tests
and relaxations that are **false** or **insufficient**, with the exact
statement so that later work does not repeat them. Every item is either a
theorem about a relaxation or an exact counterexample to a proposed test.

## 1. The reduced path problems are sharp

| Relaxation | Threshold | Witness | Where |
|---|---|---|---|
| Identities of the scalar reduction (5.4), (6.1), (6.2) with spatial realization of \(R\) discarded | \(\Lambda>4\) | Abstract Hilbert-space path \(R_s=G_s\psi_s/Q_s\), \(Q_s=\lambda\) with \(\psi_s=\mathbf 1_{[0,Q_s]}\) | [nested_criterion.md](../proofs/nested_criterion.md) §4 |
| Same, but only the single constant-multiplier test of (7.4) | \(\operatorname{cond}M>7+4\sqrt3\) | Blow-up path with \(Q=y+|u|(-\dot y)/(\sqrt3|v_0|)\) and \(y=h(s/\epsilon)\); limit \(d(0)\mathcal T=2\sqrt3\sqrt{1+1/k}-4<0\) | §6 of [archived_inertia_criterion.md](../proofs/archived_inertia_criterion.md), audit in [sector_audit.md](../proofs/sector_audit.md) §4 |
| Whole class of vector-multiplier tests with arbitrary \(\zeta\), \(b\) in the variance scheme | Fails necessary test at inertia eigenvalues \(1,128\) with equal squared projections | Lower bounds for the product (7) of [variance_certificate.md](../proofs/variance_certificate.md) exceed \(4\) | [variance_certificate.md](../proofs/variance_certificate.md) §5 |

Consequence: any uniform proof must use information beyond these data;
candidates are the spatial curl of the residual, the exact starts of the
stopped fields, or positivity of the physical first-law fields. None of the
witnesses is realized by a domain.

## 2. The five-dimensional comparison is false as a universal claim

The proposed comparison of [five_dimensional_bridge.md](five_dimensional_bridge.md)
for the circular clamped functional fails on connected smooth strictly
star-shaped solids with rotational symmetry in the vertical variables. A
prolate conductor family with long radius \(L\to\infty\) gives the wrong sign.
This obstructs the *test*, not the conjecture; see
[five_dimensional_obstruction.md](five_dimensional_obstruction.md).

## 3. Relaxed (clamped) branches exist, so dropping the first law is fatal

If one keeps only the clamped boundary equation of the positive aligned
lift, there are real analytic branches of non-ellipsoidal solutions: the
even and odd spherical modes of the clamped branch of
[clamped_branch.md](../notes/clamped_branch.md), and the prolate branches of
[prolate_branch.md](../notes/prolate_branch.md) with scaling
\(\lambda\sim1/(4|\log N|)\). The audit [relaxed_branches.md](../notes/relaxed_branches.md)
shows that the physical normal condition \(D_i=n_i/g=aX_i\) excludes them;
without it, a linear kernel alone is misleading and the obstruction persists
at arbitrarily small coupling. The ellipsoid-pencil sections 10–12 in
[ellipsoid_pencil.md](../notes/ellipsoid_pencil.md) are provisional.

## 4. The first law alone does not imply the expected sign

On exact solid tori of large radius \(R\) with analytic boundary and fixed
axial slope \(a=1/(1+s)<1\), the first law holds throughout the body but

$$
a+a^2-2P=-\frac{s^2}{8(1+s)}\frac{\log R}{R^2}+O_s(R^{-2})<0,
\qquad P=\frac{\langle\chi,T^2\chi\rangle}{|\Omega|},\quad T=\partial_{zz}\Delta^{-1}.
$$

So the inequality \(a+a^2-2P\ge0\) (equivalently \(3b-a(2-a)\ge0\) for its
average) cannot be deduced from the first law alone; earlier numerical
ordering on finite families reversed under refinement. This is the content
of [annular_first_law_gap.md](../proofs/annular_first_law_gap.md), audited in
[annular_audit.md](../proofs/annular_audit.md), and first published in
v0.2.0. It is not a counterexample to the conjecture: the second law and
affineness of \(H_{zzz}\) are not imposed there.

## 5. Small observations with lasting force

* The family of tensor conditions and the earlier sufficient tests
  (commutator metric, projected tilt, weak tilt) are all superseded in the
  tested matrix example of [sector_audit.md](../proofs/sector_audit.md) §4; the
  all-orientation criterion covers cases where they fail even the sign test.
* In the relaxation of the nested comparison, an arbitrarily fast initial
  ramp is precisely what the physical clock forbids; the physical speed
  bound enters through \(t(s)\) in the bridge
  ([global_bridge.md](../proofs/global_bridge.md) §4).
* Finite sampling and floating-point lower bounds do not certify continuum
  statements; the numerical prototype of
  [simultaneous_layer_test.md](../notes/simultaneous_layer_test.md) has a
  finite-sample lower bound with an explicit error correction for *fixed*
  bodies only.

## 6. What is *not* an obstruction

Numerical evidence that the first-law residual becomes small while the
second field fails (v0.2.0, dates 27–29 December) is consistent with the
theorem that both laws must hold for one body; it is not evidence against the
conjecture. The five-dimensional and reduced-path obstructions constrain
specific comparison tests only.
