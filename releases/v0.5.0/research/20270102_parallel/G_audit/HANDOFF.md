# Research handoff

## 1. Principal result

This branch is an independent audit, not a new proof of the Strong Eshelby
conjecture.  The principal audited statements are:

1. **Finite joint exclusion theorem (verified).**  For a bounded connected
   Lipschitz `\Omega` rescaled into the unit ball `B` with positive missing
   volume, define the projected Gram/response matrix `\mathcal H` from
   `THEOREM.md` (1).  If constant interior strain holds for a repeated
   eigenstress with fixed axis `e` and fixed real `c`, then the associated
   eight-dimensional mean-zero physical symbol space in
   `Y_2\oplus Y_4` satisfies the Bessel/trace inequalities
   \[
     \sum_{j\le3}\lambda_j(Y_2)\le5,\qquad
     \sum_{j\le8}\lambda_j(Y_2\oplus Y_4)\le14.
   \]
   Consequently, three eigenvalues strictly above `5` in the quadratic
   test, or seven strictly above `14` in the full joint test, rigorously
   exclude the premise for the tested body.

2. **Two-depth spectral growth proposition (verified, proof completed).**
   Under `B_\delta\subset\Omega\subset B`, a fixed interior origin,
   `d=1-\delta^2`, a fixed finite list of distinct positive-degree probe
   harmonics and a finite even symbol space of degree at most four, let `D`
   be the rank of the stacked covectors `(A_i,B_i)_{i>0}`.  For any fixed
   `b>=1`, precisely the largest `D` eigenvalues of
   `\mathcal H_k+\mathcal H_{k+b}` grow exponentially, each with limiting
   logarithmic slope `-2\log d`; the remaining eigenvalues have limsup
   logarithmic slope at most zero.  The scalar probe and sharp `h`-limit
   omissions in the short proof were completed without changing the claim.

3. **Pilot conclusions (verified finite exclusions).**  Stored pilot index
   5 at depth 6 has `lower_counts = upper_counts = [2,7,7]` and
   `sums8 = [0,132]`; index 8 at depth 10 has
   `lower_counts = upper_counts = [2,9,11]` and `sums8 = [4,424]`.  Both
   are rigorous finite necessary-condition exclusions.  The sphere and
   ellipsoid controls pass with no exclusion markers.

## 2. Status

**Rigorous conditional theorem** for the finite test and the exact
two-depth proposition, together with **computational evidence/certificates**
for the pilot exclusions.  The original `GOAL.md` conjecture is **not**
resolved by this branch.

## 3. Assumptions

* `GOAL.md` physical/mathematical setting for the finite test: `\Omega`
  bounded, connected, open, Lipschitz, rescaled into the unit ball with
  positive missing volume; fixed isotropic admissible material; the
  repeated-eigenvalue reduction and the two potential laws of
  `EQUIVALENCE.md`.
* Probability area on `S^2` and normalized reference measure
  `dm=dx/|B|`.
* For the two-depth proposition additionally: exact unrounded forms,
  `B_\delta\subset\Omega\subset B` with `0<\delta<1`, a fixed finite list
  of distinct real probe harmonics orthogonal within each positive degree,
  a finite symbol space of even spherical harmonics of degree at most four,
  and a fixed `b>=1`.
* The computational pilot additionally uses smooth star-shaped
  reflection-even radial bodies and exact rational arithmetic; the moment
  code is not valid unchanged for non-reflection-even shapes.

## 4. Novelty

The underlying finite moment test and two-depth formula belong to the
principal polar research branch.  This branch's new contribution is
independent verification and adversarial scrutiny: a standalone exact
Cartesian/radial implementation, exact dimension checks at exceptional `c`,
completion of the scalar-block and sharp-slope proof steps, independent
outward-enclosure and inertia tests, exact replay of all 80 pilot threshold
records, and full recomputation of the two decisive units.  It does not
claim a new theorem beyond the repaired proof details and the audit
findings.

## 5. Critical proof steps

* Second derivatives of `N` and fourth derivatives of `H` have bounded
  angular Fourier symbols; differentiating the repeated-eigenvalue potential
  gives the strain symbol span.
* Irreducibility of `|v|^2` proves injectivity of the traceless-quadratic
  map to `Y_4` for every real `c`; trace is supplied by the 3D `Y_2` span.
* Orthogonal projection `P` gives `G=Gram(Pf_i)`, and Bessel plus Plancherel
  gives the universal pointwise bound `\sup_{S^2}\sum |p_j|^2`.
* Fourier slice inversion with `(1-t^2)P'_{n+1}` produces the exact
  polynomial transfer formula; Legendre pair coefficients produce the
  radial expansion used in `science.py`.
* Finite-dimensional compactness gives the limiting characterization and
  exponential lower bound; for two depths, the `O(k^{-2})` difference of
  the `B`-coefficients separates a rank-`D` subspace from its kernel.
* Outward integer rounding, positive-pivot Schur complements, symmetric
  congruence inertia and the layer-cake Riemann sum justify every strict
  numerical exclusion.

## 6. Adversarial checks

* Exact ranks `(3,5,8)` at `c=-3,-1,0,1/3,1,2,100`; no exceptional collapse.
* 625 exact harmonic-product identities (degree `<=4`) plus higher-degree
  selected products; no sign/factor mismatch.
* Independent radial/transfer checks for `n<=8`, all allowed modes.
* Independent moments for smooth non-ellipsoids and ellipsoid moments
  through degree 5; all matched.
* Full independent Gram/response assembly on a small non-ellipsoid
  (45 Gram entries, 135 response entries); exact match.
* 80 random rational outward-bound tests and 253 low-precision stress
  cases; no invalid enclosure.
* 180 random integer inertia comparisons; all matched.
* All 80 pilot threshold records replayed from stored lower matrices; all
  lower counts and `sums8` matched.
* Full recomputation of units 5 and 8 matched stored result payloads and
  canonical digests.
* Attempted scalar-probe blow-up and kernel-growth counterexamples both
  reduced to correct polynomial/kernel bounds; no counterexample found.
* No false claim with a reproducible counterexample was found.

## 7. Remaining mathematical gap

The remaining gap is not in the audited finite theorem or the two-depth
proposition as stated.  It is the global bridge: to prove the original
conjecture one still needs either a proof that every non-ellipsoid violates
one of these finite physical tests (or a stronger limiting/rank exclusion
that rules out all axes and all `c`), or, conversely, an actual
non-ellipsoidal body whose physical eight-dimensional space lies in the
constant-response space.  A merely passing finite-depth test or a small
numerical rank plateau is not enough.  The audited pilot exclusions apply
only to the specific sampled smooth bodies; no uniform degree over all
bodies and no universal lower bound on `D` is established.

## 8. Reproducibility

Audited source snapshot SHA-256 values are in `audit_snapshot.txt`;
`science.py` matches the frozen hash
`5d5785f27542f2938dadea7092ed071e9df9f39cd1bea7305f3dd10732d756b3`.

From `<snapshot-root>/research/20270102_parallel/G_audit`:

```text
python audit_math.py      -> audit_math.log
python audit_cert.py      -> audit_cert.log
python audit_algebra.py   -> audit_algebra.log
python audit_lg.py        -> audit_lg.log
```

`audit_cert.py` reads the pilot artifacts under
`research/20270102_office/prepared/el_02a_pilot/results/office/el_02a_pilot/collected`
and the polar source under `research/20270102_polar`.  It verifies receipt
hashes, recomputes exact threshold inertias and Riemann sums from stored
lower matrices, and prints the decisive unit-5 and unit-8 rows.  Full
recomputation of units 5 and 8 from `science.compute` was also performed
and matched; that step is not part of the four short scripts to keep the
audit fast.  The inspected files are listed in `audit_snapshot.txt` and
the detailed verdicts are in `AUDIT.md` with proofs in `PROOFS.md`.

## 9. Recommendation

**Integrate as a verified foundational audit, but do not report it as
progress on the original conjecture.**  Use the validated finite test and
the completed two-depth statement for future discovery and certification.
Before expanding computationally, (i) keep separate lower and upper
matrices in stored artifacts so upper incidences are replayable, (ii)
record the scalar/axis-specific diagnostics with unambiguous names
(`z_joint` versus threshold joint counts), and (iii) retain the
reflection-even restriction in any general moment reuse.  The natural
mathematical next step is a structural theorem forcing a genuine
non-ellipsoid to either violate the physical eight-direction test at
finite order or to contain the physical span in a low-dimensional
constant-response space; that is a new research problem, not an audit
task.

## 中文简述（供 Stan）

本次是对极坐标联合谱理论的独立对抗性审计，不是对原猜想的证明。结论如下：

* **有限联合排除定理成立。** 对任意实数 \(c\)（包括 \(0,1/3,1\) 等特殊值），物理符号空间确为 8 维；投影 Gram、Bessel 不等式及 \(5/14\) 阈值判据均正确，违反它们是严格的有限阶必要条件排除。
* **两层谱增长命题成立。** 在固定原点、\(B_\delta\subset\Omega\subset B\)、精确未舍入形式下，增长子空间维数确为堆叠映射的秩 \(D\)，指数斜率为 \(-2\log(1-\delta^2)\)。原证明中缺少的标量探针块和 \(h\to d\) 的极限论证已补齐，结论不变。
* **计算证书可靠。** 独立实现了精确笛卡尔多项式、矩、Gram/响应矩阵、Loewner 外推舍入、整数惯性与特征值和下界；80 条试点阈值记录全部独立复算一致，第 5、8 号关键单元从冻结源码完整重算也与存储结果及摘要一致。
* **试点结论成立但有边界。** 第 5 号（深度 6，7 个特征值 \(>14\)，`sums8=132`）和第 8 号（深度 10，9 个特征值 \(>14\)，`sums8=424`）都是严格的有限阶排除，不是原猜想的解。第 8 号在深度 8 已出现轴向 `z_joint` 联合诊断，但这是联合诊断而非第一定律诊断；若把 `z_joint` 混入计数，README 中“9 个组合”的统计口径会变为 20，建议后续统一命名。
* **原猜想仍未解决。** 还缺的关键是：证明每个非椭球必在某个有限物理检验（或极限检验）中失败，或构造一个真正落在常数响应空间内的非椭球；小秩平台本身不足以完成证明。

建议：作为基础审计结果整合，不要把本分支表述为对原猜想的推进；后续存储同时保留上下矩阵，并继续寻找从有限排除通向全局刚性的结构定理。
