# Joint physical moments, 2 January 2027

The [original problem](../../GOAL.md) is open. This is a change of representation following [A15](../20270102_weight15/runs/DOT_A15_02_AUDIT.md), with a proof of the [moment criterion](THEOREM.md), a [growth prediction](SPECTRAL_RATE.md), and a bounded discovery campaign el_02a_exact. [STATE](../../STATE.md) is the live record.

## A15 and the decision to change direction

The A15_02 four proposal digests, gate and post digest match the run summary. The exact positive result at zero is a common 142-term raw-sectoral certificate with 74 positive pivots. The \(1/9,1/11\) and no-material searches are undecided. Dot's independent Bareiss replay is recorded in the linked audit. The first A15 attempt failed in the SciPy runtime before the scientific stage. For any future SciPy run use the process-local DLL path fix in the audit. The new numerical kernel is standard-library integer/rational code.

We strengthened the adverse finding by constructing actual common products. [Direct evaluation](../20270102_frozen/adverse.py) and [my replay](../20270102_frozen/adverse.log) recover the full frozen vector from the exact flag and its dyadic multipliers. Let \(S_N\) be the cumulative form through positive mass N. The entries below are exact floors of \(10^{-6} S_N\). The same amplitudes apply at each mass, and all others vanish.

| Input | 15 | 16 | 17 | 18 |
|---|---:|---:|---:|---:|
| \(x_3=x_5=1/4\) | 68 | −5434 | −5437 | 1274899561594803 |
| \(x_3=x_4=1/4\) | 27 | 183 | 155 | −1255 |

In both rows the squared norm is \(1/8\). For the first row through 17 and the second through 18, **each** added grade layer evaluates to zero. These failures survive arbitrary rescaling of those layers. Changing the 60-coordinate base test could change the answer. A vector of formal products is not necessarily the field of an inclusion. A15 cannot support the conclusion that every witness grows too fast.

I chose instead to use the indicator in both the field and the metric of (1) in THEOREM. This allows the underlying shape to be tested by rational ordinary moments, including the global constraints from all axes and all materials. It has no inverse-germ hypothesis. The earlier [polynomial-kernel suggestion](../opencode_astra/WEIGHT15_REVIEW_20270102.md) helped motivate the use of one common body. The new test transfers the singular multiplier exactly to a reference ball.

## Hypotheses to distinguish

1. Do the two laws force eight bounded directions because at least seven independent defects grow on every nonellipsoid? This would be sufficient for rigidity. A persistent rank of six or less at all sampled orders could instead identify a smaller subspace to classify. It does not establish boundedness at infinite order. A candidate low-rank mechanism must be checked against the particular orientation of the physical span and one common c.
2. Does suppressing the first-field error make the second field weak as well, or leave earlier detection by the joint test? Match the enclosing radius, amplitude, frequencies and probe list. Compare the first depth of a joint exclusion with the first depth of the first-law tests. Retain both directions of disagreement. Counts concern the tested sufficient conditions only. Non-exclusion by a finite test gives no estimate that the law is close to holding.
3. Is a seemingly invisible direction caused by a missed angular frequency, concentration, symmetry, or a genuine cancellation? Compare fixed and mode-aware probes in the resolution block, paired depths in the stored matrices, and amplitude trajectories. Derive and test a formula for the dimension and limiting eigenspace. Geometry can change the exponential slope without changing that dimension. Do not fit a universal exponent from raw matrix norms.
4. A promising next analytic target is a rank increase from a planar nonquadratic Newtonian defect to the joint higher multipliers at several interior poles. Conversely look for a body with unusually many constant responses, then test whether that space can contain the physical eight. For solutions with an exactly affine first field the first-wave signal is zero, so perturbative controls must ultimately be replaced by exact first-law bodies. An independent route to weak tests through the same indicator is [CROSSINGS](../20270102_jointbudget/CROSSINGS.md). The [channel argument](../20270102_adversary/CHANNEL.md) is an ancillary aligned-geometry candidate awaiting independent review.

## Physical inputs and controls

Put \(w=v_1+i v_2,\ z=v_3\) on the sphere. Define
\[
 A=\Re(w^m)+\eta\Re(w^n)+2\tau v_1z,\quad
 B=\tfrac12\sum_{l\ge3}(l-1)\Pi_{l,\ |s|<l} A^2.
\]
The body has radius \((1+aA+\epsilon a^2B)/(1+b)\), with \(\epsilon=0,1\). All parameters and all angular polynomials are rational. The implementation uses the elementary bound \(a(1+|\eta|+|\tau|)\) and an upper bound on the second term from the addition theorem and absolute values of its coefficients. In the paired cases b is the same sum for both arms (extra padding for the first arm). It is at most 0.9. The shapes are smooth, positive, star-shaped and mirror symmetric in the second coordinate. They do not exhaust the Lipschitz class. A quadratic tilt term in the geometry is not a restriction on the tested loading axis.

For an interior spherical expansion, perturbation of the degree-l Newtonian shell integral \(\int_1^R r^{1-l}dr\) gives \(aA+a^2(\epsilon B+(1-l)A^2/2)\) through second order for the unscaled body. The linear angular content at high degree is sectoral. At \(\epsilon=1\) every nonsectoral coefficient of degree at least three therefore vanishes through second order. Uniform scaling preserves this order of contact. These are **not exact first-law solutions**. No cancellation of the second law was imposed.

Each depth uses the real solid harmonics through degree four times \((1-r^2)^k\). The enriched list adds modes near m, up to degree \(m+2\), see [spec](science.py). The tested symbols comprise the constant, all five quadratics and all nine quartics. A compressed entry tests the entire body at once. The scalar codes first_all and z_first use \(Ue\). The code z_joint uses \(W_e\) for the vertical axis. The three counts are numbers of generalized eigenvalues strictly above 5 on the quadratic space, above 14 on the joint space and above 2 on the joint space. The third count alone is descriptive. The two sums8 entries are rigorous lower bounds multiplied by eight for the sums in (4), using right endpoint counts on a rational grid. Thresholds are 40 and 112 with strict comparisons.

### Arithmetic contract

The symbol basis uses \(\partial_z^{|m|}P_l(z)(1-z^2)^{|m|/2}\) times cosines for positive and sines for negative m. Its probability-area squared norm is \((l+|m|)!/[(2l+1)(l-|m|)!(1+\mathbf1_{m\ne0})]\). The radial coefficient of \(r^dY_l\) in \(S_{n,l}\) equals \([u^d]P'_{n+1}(u)\) times \(d!/((d-l)!!(d+l+1)!!)\) at matching parity. The triangular change of basis and angular product give L. The moment of \(r^dY_l\) is \(3\langle R^{d+3}Y_l\rangle/(d+3)\). Laurent multiplication uses \(w\bar w=1-z^2\). Terms too far in azimuth to return in the remaining powers are discarded exactly. The Gram and moment matrices use rational arithmetic.

For inversion the augmented matrix \([G,L;L^T,0]/V\) is enclosed above and below in Loewner order after scaling by \(2^b\). Each entry rounding error is at most one unit. Adding or subtracting the current matrix size on the diagonal suffices by the row-sum bound. Schur complementation is monotone with positive eliminated pivots by minimization in the eliminated variables. Repeat outward rounding at every elimination, then negate the final block, swapping the bounds. Failure to find a positive pivot on the lower enclosure prompts higher precision. An unresolved row has no verdict. The code aims for maximum diagonal width below \(2^{-32}\), tries 192, 384, 768 and 1536 bits, and records width in scaled units. Even a wider enclosure remains one-sided if valid. For precise slopes check the width divided by \(2^b\) against the individual signal. Each stored lower triangular matrix is a list of hexadecimal signed integers in row order. Divide by \(2^b\) for the certified lower form. Entries in z_scores and z_scalar are only display floats. The decisions use rational inequalities and integer symmetric congruences. No floating-point eigenvalue is accepted as proof.

## Validation and pilot findings

* [Independent low-degree Cartesian integration](../20270102_polar_audit/cartesian.log) agreed in four cases, each with 85 moments, 45 Gram entries and 135 response entries. [Local fraction checks](verify.log) tested both matrix bounds at two depths on three shapes, and [an enriched check](probe5.log) tested the seventh mode at depth six.
* Office [pilot](../20270102_office/prepared/el_02a_pilot/results/office/el_02a_pilot/collected) returned all 16 tasks. Ten selected payloads matched locally computed digests after canonical serialization. The other six were not rerun on the local machine. [Readback](pilot_hosts.log) and [independent rational congruence](spectrum_review.log) checked 240 threshold inertia counts. The sphere and ellipsoid triggered neither exclusion. Nine individual depth/shape combinations had joint exclusion without exclusion by the registered first-law diagnostics at that depth. The tasks were selected for discovery and do not estimate a population frequency.
* Unit 5, \(m=7,a=1/12,\eta=\tau=0,\epsilon=1,k=6\), gives seven joint eigenvalues above 14 (both bounds), against a maximum of six allowed by the two laws. The smallest-eight sum has a lower bound \(132/8\). The vertical first-law and joint lower scores are about 0.159 and 126.43. Only the second exceeds one. Unit 8 has \(m=6,n=7,\eta=1/2,\tau=1/4,a=1/10,\epsilon=1\) with nine joint eigenvalues above 14 at depth ten and no first-only exclusion at any pilot depth. These are rigorous exclusions in the finite test subject to the stated formula and code checks.
* The compact [initial pilot](pilot.py) uses a different radial probe list. Do not compare its depths one for one with production. [Matched local spot checks](spot.log) show the second-order correction at indices 570/571 delays the first-law diagnostic while leaving a joint threshold crossing at k=7.

## Frozen run and recovery

The scientific source SHA-256 is 5d5785f27542f2938dadea7092ed071e9df9f39cd1bea7305f3dd10732d756b3. Use the full digest in the frozen manifest below when verifying the source. The [queue builder](queue_build.py) and [paired indices](groups.json) define 9,228 units. The first 16 repeat the pilot for operational validation. The rest are 4,606 pairs. The queue deliberately exceeds the 14-hour allocation. It is ordered by scientific priority with a fixed shuffle within blocks. The maximum moment degree 96 refers to the plan and may not be reached. The [queue log](queue.log) records the last index of each block. Launch controls, angular resolution, core and separated modes precede contact, wide-amplitude, alias and deeper expansion work. Local runs on a representative 64-degree pair took 21 and 102 seconds, compared to a 25-second mixed Office pilot task at degree 48. Eight workers for 14 hours provide at most 403,200 worker seconds, including less useful time during qualification, contention and sealing. Measure coverage from committed receipts.

Production bundle 25f1d817b24c536ce518519391bcfe33e2f4b6c796bc2a3a028012b9b3b60364. Queue SHA-256 5f074282fe6051e68906fce70bcbaf24bbc13441413a7b6a0f8ff5df4610a4fd. Use the [operator record](../20270102_office/LIVE.md) and [procedure](../20270102_office/README.md) after explicit resumption. Confirm terminal output and release before collection. Use the archived store verifier before scientific readback. Do not relaunch automatically. After collection, run from this directory in PowerShell with the pinned Python interpreter.

~~~powershell
& 'python' -B -X utf8 'spectrum_review.py' el_02a_exact
~~~

The default checks the first 16 repeated controls independently and summarizes only matched arms by block. Add --full to replay every threshold inertia. Restrict any amplitude fit to complete trajectories. A missing comparison or a non-exclusion is not a counterexample. First inspect persistent small ranks and differences between axes from the retained matrices. For adverse examples vary the harmonic span and enclosing scale before interpreting them.
