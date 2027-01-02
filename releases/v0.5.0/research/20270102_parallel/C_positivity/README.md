# Branch C — Joint positivity and common angular measures

Date: 2 January 2027 (continued, session 3). Directory:
`research/20270102_parallel/C_positivity/`.

## Question

The finite moment test of `THEOREM.md` uses the scalar Bessel bound
`\sum_j \mathcal H(p_j,p_j)\le\sup_{v\in S^2}\sum_j p_j(v)^2`.  This branch
retains the common angular probability measure `\mu_\Omega` of the indicator,
derives the strongest matrix/density consequences, tests off-diagonal dual
constraints, and identifies what finite-moment positivity can and cannot
prove about the original conjecture.

## Headline result (session 3): the depth-4 target is IMPOSSIBLE

The assigned **all-axis, all-material-parameter exclusion certificate for
pilot unit 2 at depth 4 does not exist**.  At the symmetry-axis loading
`(e_3, c=14/125)` the true depth-4 compression satisfies
`\mathcal H_4|_W \prec M_\mu` strictly (`tr=0.6556 < kappa_lo=0.8256`), so the
common-measure matrix inequality and all its consequences hold — no depth-4
certificate can exclude that loading.  Confirmed on the exact recomputed true
compression (`verify_exact.py`), not just the stored lower bound.

This **corrects and withdraws** the earlier claim (HANDOFF item 8 / PROOFS §7)
that numerical sampling "shows no smaller value" than the fixed-loading trace
`≈414`: the coarse `c`-grid missed a deep **near-null resonance** at `c≈0.11`.
Exact Sturm characterization (`dip_certificate.py`): `tr(c)=P/Q`, `deg P=deg
Q=4`; certified sub-threshold window `c∈(0.0994,0.1240)`; global
`min_c tr=0.6544` at `c≈0.11185`; limits `tr(0)=414`, `tr(±∞)=1574` (above
`T14=9.05`).  Mechanism: `W(e_3,c*)` aligns with the 8-dim near-null space of
`\mathcal H_4` (Ky Fan min `0.6169`, dip `0.654`).

## Stronger representation that resolves it (depth 6)

* **Joint-depth common-measure hierarchy** (single `\mu_\Omega`):
  `W(e_3,c)` is depth-independent; `tr_n(c)=P_n/Q` (deg 4).  Sturm: `F_n` has
  **0 real roots at depths 6/8/10** ⇒ `tr_n(e_3,c)>T14` for all `c`
  (`min_c` = 12.91 / 622.9 / 23315).  The obstruction loading is excluded at
  depth 6 (`certificate_hierarchy.py`).
* **c-independent first-law** excludes every axis at depth 6:
  `tr(H6|V2(e3))=8.4273>T3=3.3488` (and `>5`); stored `first_all=True`
  (exact Sylvester) ⇒ all `(e,c)` excluded.  Minimal exclusion depth = 6.
* **c-independent core reduction**: `S(e)=∩_c W(e,c)` (dim 6),
  `tr_6(e,c) ≥ h_6(e)=tr(H6|S(e))`, `h_6(e3)=11.9458646553>T14` exact;
  `min_e h_6=h_6(e3)` numerically (e3 unique global min,
  `h_6(e)-h_6(e3) ≳ 10^5 sin²θ`).  Turns all-`c` exclusion into a
  c-independent 6-dim trace (`exact_S.py`).

## Earlier main results (retained)

1. **Common-measure matrix inequality** `\mathcal H|_{W(e,c)}\preceq M_\mu`,
   `M_\mu(p,q)=\int p q\,d\mu_\Omega`, same measure for all symbols/probes.
2. **Sharp Nash density floor** `\rho_\mu(v)\ge\lambda_* V/(v^\top Tv)^{3/2}`,
   `\lambda_*=\frac{10}{7}(5/7)^{3/2}\approx0.8624` (improves `0.5113`);
   uniform `\kappa_*=\lambda_* V/\lambda_{\max}(T)^{3/2}>0`.
3. **Strengthened trace/list bounds** `\sum_j\mathcal H(q_j,q_j)\le
   \kappa_* r+(1-\kappa_*)\sup_v\sum q_j^2`; thresholds `14-6\kappa_*` (8-space)
   and `5-2\kappa_*` (first-law `Y_2`); Ky Fan partial sums.
4. **Sharp pointwise kernel** `\max_v K_W(v,c)=14` for every `e,c`, average 8.
5. **Pilot exclusions (exact rational)**: unit 12 depth 8, unit 8 depth 8,
   unit 15 depth 9 (joint); unit 3 depth 10 (first-law); stored files unchanged.
6. **Exact synthetic off-diagonal separation**: `\varphi=\sqrt{15}xz`,
   `\mathcal H_0=5|\varphi\rangle\langle\varphi|`, `\kappa=3/4`: trace passes
   (`5<19/2`) while rank-one dual fails (`5>27/16`).
7. **Repaired artificial-measure theorem** (Carathéodory degree-8 quadrature)
   and **finite-depth structural obstruction** (strict ball margin persists
   for small non-ellipsoidal perturbations).

## Files

* Records: `PROOFS.md` (§10–12 new), `FAILURES.md` (§9–10 new, §6 corrected),
  `STATE.md`, `HANDOFF.md`, `DOT_CROSS_REVIEW_20270102.md`.
* Exact certificates: `dip_certificate.py/.log`, `verify_exact.py/.log`,
  `certificate_hierarchy.py/.log`, `exact_S.py/.log`, `polyexact.py`
  (Fraction polynomial arithmetic / interpolation / Sturm / root isolation).
* Earlier exact: `common_measure.py/.log`, `kernel_projection.py/.log`,
  `offdiagonal_certificate.py/.log`.
* Float exploration (labelled, NOT certificates): `explore_trace.py`,
  `explore2/3/6/6b.py`, `explore_depth.py`, `explore_S.py`, `matrix_search.py`.

No existing research file or Office process was modified or accessed; pilot
artifacts and G-audit helpers are read only.  The original conjecture remains
unresolved.