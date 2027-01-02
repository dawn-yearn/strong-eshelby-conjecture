# Research handoff

## 1. Principal result

**The assigned depth-4 all-axis, all-material-parameter exclusion certificate
for pilot unit 2 is rigorously IMPOSSIBLE.**  At the symmetry-axis loading
`e=e_3`, `c=14/125`, the true depth-4 compression satisfies
\[
  \mathcal H_4|_{W(e_3,14/125)}\prec M_\mu,\qquad
  \operatorname{tr}=0.6556<\kappa_{\rm lo}=0.8256\le\lambda_{\min}(M_\mu),
\]
so the common-measure matrix inequality and every dual/trace/rank-one
consequence hold; no depth-4 common-measure certificate can exclude that
loading.  Exact Sturm characterization at `e_3`:
`\operatorname{tr}(c)=P(c)/Q(c)`, `\deg P=\deg Q=4`; `F=P-T_{14}Q` has two real
roots; `\operatorname{tr}<T_{14}` on the certified window
`c∈(0.099394,0.123978)`; global `\min_c\operatorname{tr}=0.6544041` at
`c≈0.1118526`; limits `\operatorname{tr}(0)=414.04`,
`\operatorname{tr}(\pm\infty)=1574.08` (both above `T_{14}=9.0465`).
Mechanism: a **near-null resonance** — `W(e_3,c^*)` aligns with the
8-dimensional near-null space of `\mathcal H_4` (Ky Fan min `0.6169`, dip
`0.654`).

**Stronger representation that resolves it.**  The common-measure depth
hierarchy with the single indicator measure `\mu_\Omega`, plus a
c-independent core reduction:
* `W(e_3,c)` is depth-independent; `\operatorname{tr}_n(c)=P_n/Q` (deg 4).
  Sturm: `F_n` has **0 real roots at depths 6, 8, 10** ⇒
  `\operatorname{tr}_n(e_3,c)>T_{14}` for all `c`.  `\min_c` at `e_3`:
  `12.911 / 622.86 / 23315`.  The obstruction loading is excluded at depth 6.
* c-independent first-law: `\operatorname{tr}(\mathcal H_6|_{V_2(e_3)})=8.4273
  >T_3=3.3488` (and `>5`); stored `first_all=True` (exact Sylvester) excludes
  **every axis**, hence every `(e,c)`, at depth 6.
* Core `S(e)=\cap_c W(e,c)` (dim 6): `\operatorname{tr}_6(e,c)\ge
  h_6(e)=\operatorname{tr}(\mathcal H_6|_{S(e)})`, `h_6(e_3)=11.9458646553>T_{14}`
  exact; `\min_e h_6=h_6(e_3)` numerically (e_3 unique global min).

Earlier established results (retained): common-measure matrix inequality
`\mathcal H|_W\preceq M_\mu`; sharp Nash density floor
`\lambda_*=\frac{10}{7}(5/7)^{3/2}\approx0.8624`; strengthened trace/list
thresholds `14-6\kappa_*`, `5-2\kappa_*`; sharp pointwise kernel `14`; exact
synthetic off-diagonal separation `5>27/16`; repaired atomic-measure theorem;
finite-depth structural obstruction; exact pilot exclusions (unit 12 depth 8,
unit 3 depth 10 first-law, etc.).

## 2. Status

**Rigorous negative result** for the depth-4 all-`(e,c)` target (Theorem 10.1,
impossibility), plus **rigorous conditional/exact certificates** for the
depth-6 resolution and the core reduction.  The original Strong Eshelby
conjecture is **not** resolved.  The global-minimality `\min_e h_6=h_6(e_3)`
is computational evidence (exact at `e_3` and all rational probes), not yet a
proof for all axes; the depth-6 all-axis exclusion is nevertheless rigorous
via `first_all=True`.

## 3. Assumptions

* `GOAL.md` hypotheses; unit 2 rescaled into the unit reference ball, `V>0`.
* Probability area `\sigma` on `S^2`; unnormalized Fourier, `(2\pi)^{-3}`
  Plancherel; `W(e,c)` the 8-dim physical mean-zero symbol space.
* Stored pilot lower matrices `\mathcal H_{\rm lo}` (branch G, read-only) are
  certified lower Loewner bounds; `verify_exact.py` independently recomputes
  the true compression and checks `\mathcal H_{\rm true}-\mathcal H_{\rm lo}\succeq0`.
* `\kappa_{\rm lo}=\frac{169}{196}V/(L\sqrt[\uparrow]{L})` (Gershgorin `L`,
  rational outward sqrt) is a certified lower bound for `\kappa_*`.
* The core `S(e)` has dim 6 (exact at `e_3`, generic elsewhere); `\mathcal H_n\succeq0`.

## 4. Novelty

Relative to the previous C handoff and the cross-review:
* **Settles the open quantitative target (item 8) in the negative** and
  **withdraws the incorrect numerical claim** that sampling showed no smaller
  value than `≈414`.  The exact all-`(e,c)` depth-4 minimum is `≈0.654`, a
  near-null resonance at `c≈0.11` missed by the coarse `c`-grid.
* First exact Sturm/rational-function characterization of the physical-subspace
  trace `\operatorname{tr}(c)=P/Q` (deg 4) at the symmetry axis, with certified
  sub-threshold window, minimum and limiting regimes.
* Proves the depth-4 **matrix inequality itself is satisfied** at the dip
  (`\lambda_{\max}\le\operatorname{tr}<\kappa_{\rm lo}\le\lambda_{\min}M_\mu`),
  so the impossibility is not just a trace-test artifact.
* Develops the **c-independent core reduction** `\operatorname{tr}_n(e,c)\ge
  h_n(e)`, turning the all-`c` problem into a c-independent 6-dim trace, and
  the joint-depth hierarchy as the stronger representation; identifies minimal
  exclusion depth 6 for the worst loading of unit 2.

## 5. Critical proof steps

1. `W(e_3,c)` basis `B(c)=B_0+cB_1` (8 generators; `zz` second-list dropped via
   the c-independent trace relation).  `\operatorname{tr}(c)=\operatorname{tr}
   (G^{-1}HW)=P/Q`, exact interpolation, `\deg P=\deg Q=4`, verified.
2. `\mathcal H_4\succeq0` ⇒ `\lambda_{\max}(\mathcal H_4|_W)\le\operatorname{tr}`;
   floor `M_\mu\succeq\kappa_* I`; `\operatorname{tr}(14/125)<\kappa_{\rm lo}`
   ⇒ `\mathcal H_4|_W\prec M_\mu` (Theorem 10.1).
3. Sturm chain of `F=P-T_{14}Q` (squarefree, real-root isolation) ⇒ certified
   window and root count; `P'Q-PQ'` ⇒ unique minimum; leading-coefficient
   ratio ⇒ `c\to\pm\infty` limit.
4. True compression recomputed exactly (`science.assemble` + Fraction
   `G^{-1}`); `\mathcal H_{\rm true}-\mathcal H_{\rm lo}\succeq0` (PSD check).
5. Depth-independence of `W(e_3,c)` ⇒ shared `Q`; Sturm `F_n` root counts
   2/0/0/0 for n=4/6/8/10.
6. First-law `V_2(e)` c-independent; `\operatorname{tr}(\mathcal H_6|_{V_2(e_3)})
   =8.4273>T_3`; `first_all` Sylvester replay.
7. Core `S(e)=W(e,0)\cap W(e,1)` exact nullspace intersection; `S\subset W(e,c)`
   ⇒ `\operatorname{tr}_6\ge h_6`; `h_6(e_3)` exact `>T_{14}`.

## 6. Adversarial checks

* Dip verified by TWO independent exact bases (`dip_certificate` explicit
  generators vs `offdiagonal_certificate.trace_physical_exact`): identical.
* Dip confirmed on the TRUE recomputed compression, not only the stored lower
  bound; `H_true-H_lo` PSD; width `~10^{-42}` (not a rounding artifact).
* Ky Fan consistency: dip `0.654 ≥` sum of 8 smallest generalized eigenvalues
  `0.6169` (the earlier unweighted Jacobi `2.43` was the wrong spectrum; the
  N-weighted generalized spectrum is the correct one).
* Interpolation verified at extra rational points (`1/2,-3,25,11/100,1/7`).
* Limiting regimes `c=0,\pm\infty` above threshold; dip isolated.
* `h_6(e)\ge h_6(e_3)` at 7+ exact rational sphere points (margins `10^4`–`10^5`).
* Float axis scans (labelled) confirm e3 the global worst axis at all depths;
  per-`c` e3-minimality holds for all relevant `c` (only `c=1` deviates, both
  values `~7.9\times10^4\gg T_{14}`).
* No claim of original-conjecture resolution; no counterexample to it.

## 7. Remaining mathematical gap

1. (Optional, not needed for exclusion) Prove `\min_{e\in S^2}h_6(e)=h_6(e_3)`
   rigorously — a degree-6 `D_{3h}`-invariant positivity on `S^2` (SOS /
   Positivstellensatz or certified spherical covering).  This would make the
   core-reduction certificate fully exact for all axes.  `first_all=True`
   already gives rigorous all-axis depth-6 exclusion.
2. (Toward the conjecture) Bridge finite-depth to indicators: an
   infinite-depth/analytic compatibility theorem for `\mu_\Omega` and all
   ordinary moments, or a uniform family of certificates as depth grows.  The
   resonance (§10) and the ball-margin obstruction (§9) show fixed finite
   depth is blind; global rigidity cannot come from any single finite depth.

## 8. Reproducibility

From `<snapshot-root>/research/20270102_parallel/C_positivity`:

```text
python dip_certificate.py        > dip_certificate.log
python verify_exact.py           > verify_exact.log
python certificate_hierarchy.py  > certificate_hierarchy.log
python exact_S.py                > exact_S.log
```

`polyexact.py` provides exact Fraction polynomial arithmetic / interpolation /
Sturm / root isolation (standard library only).  All threshold, window and
minimum decisions are exact `Fraction`; decimals are display only.  Float
explorations (`explore_*.py`, `matrix_search.py`) are explicitly labelled and
are NOT certificates.  Reads (never writes) the frozen polar source,
`pilot_tasks.json`, the collected pilot directory, and read-only `G_audit`
helpers; `verify_exact.py` recomputes the compression from the frozen shape.
No file outside this directory is written.

## 9. Recommendation

**Close the depth-4 all-`(e,c)` target as a rigorous negative result and adopt
the stronger representation.**  Do not re-attempt a depth-4 all-`(e,c)`
trace/matrix certificate for unit 2 (impossible).  Integrate:
* the joint-depth common-measure hierarchy (single `\mu_\Omega`) — strictly
  stronger than any fixed depth, resolves the resonance at depth 6;
* the c-independent core reduction `\operatorname{tr}_n(e,c)\ge h_n(e)` — reduces
  all-`c` exclusion to a c-independent 6-dim trace;
* the exact Sturm/rational-function machinery (`polyexact.py`) for
  physical-subspace trace certificates at symmetry axes.
Prioritize either closing `\min_e h_6=h_6(e_3)` exactly (degree-6 invariant
positivity), or the infinite-depth/analytic indicator-compatibility theorem
needed for global rigidity.  The original conjecture remains open.

## 中文简述（供 Stan）

本次续做把指定的「第 2 号试点、深度 4、全轴全材料参数排除证书」目标**严格证否**，并据此发展出更强的共同测度表示：

* **深度 4 目标不可能**：在对称轴加载 `(e_3, c=14/125)` 处，真实深度 4 压缩满足 `\mathcal H_4|_W \prec M_\mu`（迹 `0.6556 < κ_lo=0.8256`），即共同测度矩阵不等式及其全部对偶/迹/秩一推论都成立，任何深度 4 共同测度证书都无法排除该加载。已用从冻结形状**精确重算的真实压缩**独立确认（非仅存储下界）。
* **纠正旧结论**：上一版 HANDOFF 第 8 条/PROOFS §7 称「数值抽样未见更小值（≈414）」是**错的**，现撤回。粗 `c` 网格漏掉了 `c≈0.11` 处的深共振；精确全局最小迹 ≈0.654，远低于阈值 9.05。
* **精确刻画**：`e_3` 处迹为有理函数 `tr(c)=P/Q`（`deg P=deg Q=4`，额外有理点验证）。Sturm 给出 `tr<T14` 的认证窗口 `c∈(0.0994,0.1240)`、全局最小 `0.6544`（`c≈0.11185`）、极限 `tr(0)=414`、`tr(±∞)=1574`（均高于阈值）。机理是**近零空间共振**：`W(e_3,c*)` 几乎与深度 4 压缩的 8 维近零空间重合（Ky Fan 最小 0.617，dip 0.654）。
* **更强表示（深度 6 解决）**：`W(e_3,c)` 与深度无关；Sturm 显示深度 6/8/10 的 `F_n` **无实根**，故对所有 `c` 都有 `tr_n(e_3,c)>T14`（深度 6 最小 12.91）。c 无关的第一定律检验在深度 6 排除所有轴（`tr(H6|V2(e3))=8.43>T3=3.35`，存储 `first_all=True` 精确复核），从而排除所有 `(e,c)`。最坏加载的最小排除深度为 **6**。
* **c 无关核约化**：`S(e)=∩_c W(e,c)`（6 维），`tr_6(e,c) ≥ h_6(e)=tr(H6|S(e))`，`h_6(e_3)=11.9459>T14`（精确）；数值上 `min_e h_6=h_6(e_3)`（e_3 唯一全局最小，差 ≳10^5·sin²θ）。把全 `c` 问题化为 c 无关 6 维迹。
* **原猜想仍未解决**。剩余可选缺口：严格证明 `min_e h_6=h_6(e_3)`（6 次 D_3h 不变量在 S² 上的正性），但深度 6 的全轴排除已由 `first_all` 严格保证。全局刚性仍需无限深度/解析相容性。