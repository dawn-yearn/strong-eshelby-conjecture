# Obstructions, sharpness checks and failed strengthenings

## 1. Projection-kernel supremum cannot be improved

Replacing the full-space addition bound by the actual pointwise projection
kernel `K_W(v,c)` of `W(e,c)` fails: `kernel_projection.py` verifies that
\[
  \max_{v\in S^2}K_W(v,c)=K_W(e,c)=14
\]
for sampled `c` (`-10,-1,0,1/3,1,2,10,100`) and the proof gives all real
`c`: the full-space evaluation kernel `5P_2(e\cdot v)+9P_4(e\cdot v)` lies
in `W(e,c)` for every `c`.  The three-dimensional `Y_2` physical space has
supremum `5`.  Thus any strict improvement must use shape-dependent
constraints on the common measure, not a better pointwise polynomial bound.

## 2. Exact algebraic moment identities are not available at low degree

Attempts to express the degree-two/four moments of `\mu_\Omega`
algebraically through the ordinary inertia tensor alone do not give an
exact identity: the second angular moment is a Riesz-kernel quadratic
functional of `\chi`; for an ellipsoid it involves depolarization integrals.
The rigorous ordinary-moment input used here is the Fourier slice plus
sharp one-dimensional derivative inequality (NASH_RADIUS) giving the
density floor
\[
  \rho_\mu(v)\ge\frac{10}{7}\left(\frac57\right)^{3/2}
  \frac{V}{(v^\top Tv)^{3/2}} .
\]
It uses only `V` and `T`; it does not see fourth or higher spatial moments.
Incorporating quartic moments in a sharp one-dimensional inequality remains
open.

## 3. Improved bound is not uniform over all shapes

Although `\kappa_*>0` for every body,
\[
  \kappa_*=\frac{10}{7}\left(\frac57\right)^{3/2}
  \frac{V}{\lambda_{\max}(T)^{3/2}}
\]
can be arbitrarily small for highly anisotropic bodies.  No universal
positive margin over all admissible shapes is asserted.  For stored pilot
shapes the thresholds are about `9.0`--`10.0` instead of `14`, giving
several earlier exclusions but still no global rigidity.

## 4. Finite-moment relaxation admits artificial atomic measures (repaired)

The earlier naive measure
`\kappa\sigma+(1-\kappa)(\delta_e+\delta_{-e})/2` does **not** satisfy the
floor `\kappa_*\sigma` unless `\kappa\ge\kappa_*`, and it need not satisfy
`\mathcal H\preceq M_\mu` for a prescribed `\mathcal H`.  The repaired
statement in `PROOFS.md` §8 starts from a true feasible measure `\mu`, writes
`\mu=f\sigma+\nu` with a certified lower density `f`, and uses Carathéodory
quadrature in the 81-dimensional space of spherical polynomials of degree
at most eight to replace `\nu` by an antipodally symmetrized atomic measure
with the same moments through degree eight.  The resulting
`\mu_{art}=f\sigma+\nu_{atom}` has the same `M_\mu` on all physical symbol
products (degree at most eight), hence obeys the same matrix inequality and
floor, but has atoms and cannot arise from an indicator.  Thus the
finite-moment relaxation is not equivalent to the true indicator constraint.

## 5. Finite-depth obstruction: strict ball margin

For any fixed finite probe space and the ball `B_t`, the full measure
norm exceeds the finite-probe compression norm strictly for every nonzero
physical symbol (the potential field is nonzero outside the reference ball).
Compactness gives a positive definite margin
`M_\mu-\mathcal H|_W\succ0`.  A sufficiently small smooth non-ellipsoidal
radial perturbation preserves this strict inequalities by continuity.
Hence **no single finite-depth common-measure matrix test can exclude all
non-ellipsoids**; global rigidity needs the limit over all depths or
additional analytic/infinite-moment information.  This explains why finite
pilot exclusions are body/depth specific.

## 6. Off-diagonal dual is stronger than trace, but a global body
   exclusion with it remains open

`offdiagonal_certificate.py` gives an exact synthetic separation: for
`\varphi=\sqrt{15}xz`, `\mathcal H_0=5|\varphi\rangle\langle\varphi|`, and
`\kappa=3/4`, the strengthened scalar trace criteria pass
(`trace_W=5<19/2`, full smallest-eight sum `0`), while the rank-one common
measure dual fails (`5>27/16`).  Thus off-diagonal/rank-one constraints are
genuinely stronger than trace on fixed subspaces.  The synthetic matrix
`\mathcal H_0` is not asserted to come from an actual indicator body; the
hard part is proving a violation for every loading `(e,c)` simultaneously
using the exact moment matrix of a body.

For stored unit 2 depth 4, the physical-subspace trace at the single loading
`e=e_3,c=0` is exactly about `414.04`, far above `T14≈9.05`, while the
full-space spectral lower bound at that depth is only `0.25`.  **The earlier
claim that "numerical axis/c sampling found no smaller value" is WRONG and is
withdrawn.**  That sampling used `c∈{-10,-1,0,1/3,1,2,10}` and missed a deep
resonance at `c≈0.11`.  The exact all-`(e,c)` minimum at `e_3` is `≈0.654`,
far BELOW `T14`; the all-`(e,c)` depth-4 trace exclusion is **false**.  See §9
and `PROOFS.md` §10–12 for the rigorous obstruction and its resolution.

## 7. First-law and pilot scope

With the sharper Nash floor the new exclusions include unit 12 at depth 8
(joint), unit 3 at depth 10 (first-law), unit 8 at depth 8 and unit 15 at
depth 9.  They remain finite necessary-condition exclusions.  They do not
prove that every non-ellipsoid eventually violates the finite test, nor
force ellipsoidal shape.  The original conjecture remains unresolved.

## 8. Directional floor not fully optimized over `(e,c)`

The uniform threshold uses `\kappa_*` (via Gershgorin `\lambda_{\max}`),
losing the directional dependence on `v^\top Tv` and the angle between `e`
and the principal axes of `T`.  The directional floor (11) is strictly
stronger for anisotropic bodies.  Optimizing its integral against the exact
`K_W(t,c)` over all `(e,c)` is a natural next step; no certified all-shape
result is claimed here.

## 9. Depth-4 all-`(e,c)` exclusion target FAILED (rigorous negative result)

The assigned target — a rigorous all-axis, all-material-parameter exclusion
certificate for pilot unit 2 at depth 4 — is **impossible**, not merely
unproved.  At the symmetry-axis loading `(e_3, c=14/125)` the true depth-4
compression satisfies `\mathcal H_4|_W\prec M_\mu` strictly:
`\lambda_{\max}(\mathcal H_4|_W)\le\operatorname{tr}=0.6556<\kappa_{\rm lo}
=0.8256\le\lambda_{\min}(M_\mu)`.  Hence the common-measure matrix inequality
and ALL its dual/trace/rank-one consequences hold there; no depth-4
common-measure certificate can exclude that loading.  Confirmed on the exact
recomputed true compression (`verify_exact.py`), not just the stored lower
bound.

Exact characterization (`dip_certificate.py`, `polyexact.py` Sturm):
* `\operatorname{tr}(c)=P(c)/Q(c)` at `e_3`, `\deg P=\deg Q=4`.
* `F=P-T_{14}Q` has exactly 2 real roots; `\operatorname{tr}<T_{14}` on the
  certified window `c∈(0.099394,0.123978)` (contains `11/100`, `14/125`).
* global `\min_c\operatorname{tr}=0.6544041` at `c≈0.1118526` (bracketed).
* limiting regimes `\operatorname{tr}(0)=414.04`,
  `\operatorname{tr}(\pm\infty)=1574.08`, both above `T_{14}`.

**Obstruction mechanism.**  A near-null resonance: the generalized spectrum
of `\mathcal H_4` has eight small eigenvalues summing to `0.6169` (Ky Fan
minimum); at `c^*≈0.1113` the physical 8-space `W(e_3,c^*)` nearly coincides
with that near-null space, so `\operatorname{tr}=0.654\approx0.617`.  This is
the concrete, quantitative instance of the finite-depth blindness of §5.

**Resolution (stronger representation).**  The common-measure depth hierarchy
with the single indicator measure resolves it at depth 6:
* `W(e_3,c)` is depth-independent; `\operatorname{tr}_n(c)=P_n/Q`, `\deg4`.
  Sturm: `F_n` has 0 real roots for `n=6,8,10` ⇒ `\operatorname{tr}_n(e_3,c)>T_{14}`
  for ALL `c`.  `\min_c` at `e_3`: `12.911` (n=6), `622.86` (n=8), `23315` (n=10).
* The c-independent first-law test excludes every axis at depth 6:
  `\operatorname{tr}(\mathcal H_6|_{V_2(e_3)})=8.4273>T_3=3.3488` (and `>5`);
  stored `first_all=True` (exact Sylvester) ⇒ all `(e,c)` excluded.
* c-independent core reduction: `S(e)=\cap_c W(e,c)` (dim 6),
  `\operatorname{tr}_6(e,c)\ge h_6(e)=\operatorname{tr}(\mathcal H_6|_{S(e)})`,
  `h_6(e_3)=11.9459>T_{14}` exact; `\min_e h_6=h_6(e_3)` numerically (e_3
  unique global min, `h_6(e)-h_6(e_3)\gtrsim10^5\sin^2\theta`).

The minimal exclusion depth for the worst loading of unit 2 is **6**.  The
original conjecture remains unresolved; this is a body/depth-specific
negative result plus a stronger representation, not global rigidity.

## 10. Remaining gap for a fully exact core certificate

`\min_e h_6(e)=h_6(e_3)` is verified numerically and at all exact rational
probes but not yet proved for all `e∈S^2`.  `h_6` is a `D_{3h}`-invariant
function (degree-6 polynomial character) with an isotropic strict minimum at
the axis; a rigorous SOS/Positivstellensatz or certified spherical covering
would close it.  This is NOT needed for the depth-6 exclusion, which
`first_all=True` already establishes rigorously for all axes.
