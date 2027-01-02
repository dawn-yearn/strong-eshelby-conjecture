# Experiment A15 · pre-registered bounded diagnostic

**Prepared only, 2 January 2027. No execution authorized in this turn.** See the [mathematical reassessment](REVIEW.md) and the [alternative analytic closure](POLES.md). The [full conjecture](../../GOAL.md) is still open.

## Decision and limits

Run a short local decision on the *free* Gram cone when approved. A free dual must lose common-amplitude structure in every augmented case by the product descent. It therefore diagnoses an over-relaxation. A free primal supplies a test whose extension price can be measured. Neither outcome produces an inclusion. The scientific return of another order-by-order search would be low without these distinctions.

Use the empty-background raw sectoral germ \(X=-U,\ Z=-\mathcal V(-X)\), absolute frequencies at least 3. Weight means positive mass, distinct from perturbation order. For \(3\le M\le15\) use one block per M, with all partitions into parts at least 3. There are 74 coordinates in total. Use the real symmetric zonal rows at indices \(i\ge3\) and all nonempty conjugate heads plus conjugates at \(i\ge2\). In the augmented family also use the material residual at \(i=1\), including its linear term at the same c for every weight. See [the conventions](../20270101_principal/inverse/EXPERIMENT.md) and [grading](../20270102_review/GRADING.md).

| Case | Rows | Purpose |
|---|---|---|
| ninth | augmented, \(c=1/9\) | primary transition after a known strict result through 14 |
| eleventh | augmented, \(c=1/11\) | distinct resonance with a second through-14 control |
| zero | augmented, \(c=0\) | nonresonant material control, raw coordinates |
| axial | no material rows | test dependence on the material equation |

Each case is separate. No varying c by spin, no selection of a best load after seeing the data, no coefficient regeneration, no fitting on weights 16–18. All scans in this package are deterministic conditional on numerical libraries and deadlines. Numerical paths and timeouts can vary. Mathematical claims are attached to exact replayable artifacts.

## Fixed inputs and controls

[Archive](../20270101_office/inverse/results/office/el_01n_inverse/collected), terminal prefix 1,751. The expected SHA-256 of output/result.json is 1FEFA223F3DF541B0234C0AEAB9531985046E67D121B1EC6A834A0361B5C6DC5. Each used unit must pass the pinned inventory, local hashes, completion seal, configuration and identity checks. The parent archive was [verified previously](../20270102_review/README.md). This run only needs five units.

1. Compare 0324 and 0071 for exact support and ordinary coefficients. Reconstruct the complete matrix family twice, by unique head cuts and by independent head removal with harmonic-norm normalization. Include the fifth head in the control and verifier. Verify its redundancy when it occurs. Check 74 original coordinates and 60 at grades at most 11. Check the entire overlap with 0066.
2. [Arithmetic audit](audit_review.py) of the independent note. Check its equation (2) against all stored triples of mass 9–15 and opposite parts 3–15, all four small determinants over the rationals, their stated residues, and the subsequent scalar pivots. Check the five zonal signs in 0083 and 0324. Check the two alternative nonzero coefficients have denominator valuations exactly one at 29 and 31 in both tables. This checks the algebra on stored data without generating jets.
3. Revalidate both strict through-14 archived witnesses from 0066, reject their negatives, and reconstruct the [known singular zonal dual](../20270101_principal/inverse/obstruction.md) using the vector \((3,-8,5)\) on three weight-11 pairs plus seven positive singleton masses. Reject a trace-one PSD tuple that fails the equations and a zero-pivot matrix with a nonzero residual row. The known zonal dual only tests the zonal family.
4. Reserve 0408 for postprocessing after all four searches and validations, checking its overlap with 0324 before use. Never use the previously stored search proposals from 15–18 for fitting.

## Methods and certificate contract

[Search](search.py) uses upper triangles with off-diagonal factor \(\sqrt2\), pivoted QR, trace-normalized smoothed minimum eigenvalue optimization, and optional congruence scaling. It first peels the proved grades 15 through 12 by the pair square and singleton tests. It then tries additional grade exposures. A failed exposure leaves the whole remaining cone for joint primal and orthogonal-space searches. Exact operations use rational arithmetic. The dual search tries coordinate faces, exact homogeneous elimination with rounded free variables and zero extensions. The fallback tries smaller grade supports and the uncompressed primal. Numerical ranks and small eigenvalues are proposal tools only. This procedure is incomplete on ill-conditioned or non-coordinate faces and does not reconstruct irrational points.

[Verification](validate.py) uses [exact arithmetic](exact.py) in a fresh process with 0071. The accepted object has to cover all 74 coordinates.

* **certified_primal** requires a common rational coefficient vector w with every block \(A_M=\sum_j w_jT_{j,M}\) strictly positive by exact Schur elimination. No per-block fit.
* **certified_primal_existence** requires an ordered partition of all coordinates. For each step one exact combination must be PD on its layer and identically zero on every other entry of the then-active principal submatrix, including all cross entries. This suffices by reverse induction. Given a positive form on the remaining coordinates, the Schur complement on the new layer becomes positive after adding a sufficiently large positive multiple of that layer's certificate. The code saves this proof before attempting explicit dyadic lifting. Only a validated explicit vector qualifies for extension diagnostics.
* **certified_dual** requires a trace-one rational PSD family, with exact zero residual rows at zero pivots and \(\sum_M\operatorname{tr}(D_M T_{j,M})=0\) for every original label, counting off-diagonal entries twice. A missing coordinate is zero. This is the separating alternative to simultaneous strict feasibility. In augmented cases require a recorded (Z) violation. At the two positive loads require weight-15 support. A conflict with any of these conclusions halts the run for review.
* **undecided** covers exhausted iterations, absent exact reconstruction and timeouts without a verified certificate. No inference of infeasibility. A gate error, malformed proposal, failed exact check or inconsistent replay is a technical stop, never evidence for either alternative.

Search heads through four suffice at 15 by the redundancy check. Each graded proposal gets up to 3 seconds, each joint primal attempt 13 seconds, each corresponding dual attempt 18 seconds, each extra face 7 seconds. Exact lifting has a 35-second sublimit and a maximum binary shift of 16,383. These soft limits share a 115-second decision target and yield to the process watchdog. A verified certificate ends the case. No extra trials or background retries.

## Registered postprocessing

**Rank ceiling.** Compute the exact single-opposite triple kernel at weights 15–18, for the augmented and axial families. Project the remaining leading one-letter and zonal tests onto it and check that the leading two-letter tests vanish on it. Store the kernel, ranks and restricted rational forms. A kernel vector here need not annihilate the other grades. A strict sign on this restriction alone does not solve the full problem.

**Cost of a frozen explicit primal.** For each such w define
\[
 \rho=\min_{3\le M\le15}1/(A_M^{-1})_{(M),(M)} .
\]
This is the singleton-energy margin, obtained by eliminating all nonsingletons first. Record \(\max_j|w_j|/\rho\), and at weights 16–18 the exact PSD test, maximum absolute row sum divided by \(\rho\), the same bound divided again by M, and an upper bound on the negative spectral part from Gershgorin. Use these to assess a *specific* lift. A large cost is not an optimal lower bound.

**A common-product comparison.** For \(q=\sum_{m=3}^{18}|x_m|^2\le1/4\), the [input estimate](REVIEW.md) motivates using the same amplitudes across all weights. Test the six predeclared pairs \(a\in\{1,1/2,1/8\}\), \(b\in\{1,1/2\}\), reporting all of them. On each new block set \(H=A_M/\rho-a e_1e_1^T\) with the singleton first. If H is PSD its deficits are zero. Otherwise use
\[
 d_P=\Big[\sum_{Q\ne P}|H_{PQ}|b^{r(Q)-r(P)}-H_{PP}\Big]_+,\qquad
 L_j=\max_{M=16,17,18,\ r(P)=j} \frac{d_P}{j!/\prod_m n_m(P)!}.
\]
The empty maximum is zero. Weighted Young inequalities bound each block below by \(-\sum d_P|x^P|^2\) after the singleton charge. Across all new blocks the distinct length-j partitions with their multinomial factors sum to at most \(q^j\). The first 15 weights already cover their singleton charge. Therefore
\[
 \sum_{M=3}^{18}v_M^* A_M v_M
 \ \ge\ \rho q\left(a-\sum_j L_j4^{1-j}\right).
\]
A positive rational bracket proves a bounded-product margin through 18 even if individual free matrices lose positivity. A nonpositive estimate is inconclusive. No result in this package controls the infinite tail, low modes, or continuation to an arbitrary physical inclusion.

## Reproduction after approval

Use local PowerShell in the project root with the existing pinned environment. No download, package change, Office connection, GPU or scheduled task. The source manifest pins five Python files. Workers are sequential, use BelowNormal priority on Windows and one numerical library thread. The launcher creates a new directory and refuses reuse. This short diagnostic has no calibration results yet.

~~~powershell
Set-Location -LiteralPath '<snapshot-root>'
$py = 'python'
$entry = 'research/20270102_weight15/run.py'
& $py -B -X utf8 $entry --run A15_01
~~~

| Stage | Watchdog in seconds |
|---|---:|
| Archive, arithmetic and controls | 120 |
| Four sequential proposals | 4 × 140 |
| Four fresh exact validations | 4 × 45 |
| Frozen diagnostics | 105 |
| Total stage allowances | 965 |
| Overall run budget | 1,000 |

The 1,000 seconds are a ceiling for scheduling and worker waits, not measured runtime. Process shutdown and filesystem latency may add small overhead. The supervisor can terminate only its own direct worker, which has no subprocesses. A proposal timeout with a completed layer proof triggers exact validation of the checkpoint. A timeout without a proof leaves the case undecided. A validation timeout withholds acceptance. A postprocessing timeout records post_incomplete and retains earlier verdicts. Abort manually with Ctrl+C. After an interruption retain the directory and use a fresh identifier for any authorized rerun.

Inspect runs/A15_01/summary.json first, then gate.json, the individual logs, *.proposal.json, optional *.flag.json, check_*.json and post.json. Rational witness entries are canonical hexadecimal numerator and positive denominator pairs. Only checked verdicts in summary.json count. Every case records the source and proposal identities via the run manifest and validation receipts. An unverified checkpoint alone carries no verdict.

For separate exact replay after a completed run, without a new search, use the following command. This writes a separate replay directory and compares the gate, validation receipts and available postprocessing against the original. Its separate watchdog budget is 450 seconds.

~~~powershell
& $py -B -X utf8 $entry --verify A15_01
~~~

**Decision rule after review.** A dual leads to analysis of its first broken product implication. A cheap frozen positive margin leads to analysis of the single-opposite kernel and its complement. If the margin collapses or only an existence proof survives, prioritize the shared-source physical test in [the review](REVIEW.md) over a larger free-cone campaign. Stop at the stated bounds in every case.
