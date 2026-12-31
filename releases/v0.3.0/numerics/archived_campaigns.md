# Archived computational campaigns (summary only)

*Release v0.3.0 draft, 31 December 2026.*

The project ran several large CPU campaigns between 27 and 30 December 2026.
Their raw records (off-site, hash-chained) are **not** reproduced in this
draft. This page records the verified summary numbers and the interpretation
boundaries; treat them as unverified unless the raw records are inspected.
None of it is a proof. The completed 31 December coupling experiment is summarized below; the subsequent simultaneous residual test has not yet been reported.

## 1. First-field refinement (v0.2.0)

At fixed moment deficit \(g=0.02\), refining the boundary-integral
optimisation from degree 4 to degree 12 reduced the normalised first-field
residual from \(5.22\cdot10^{-6}\) to \(7.15\cdot10^{-10}\), while the fitted
second-field residual stayed near \(2.56\cdot10^{-4}\) and an independent core
strain RMS near \(1.60\cdot10^{-3}\). Small first-field residual does not mean
the second law or the uniform strain holds. This material remains in v0.2.0.

## 2. Free-mass obstacle recovery (29–30 December)

Design: 958 groups of boundary-integral trajectories of an obstacle
constrained only by the first potential law; fixed solver, three mesh
resolutions (R16–R48). Executed once off-site.

* 876 immutable records verified (874 distinct finished indices, two repeated
  start events); 874 of 958 groups closed, 84 never started.
* All 874 rows carry empty physical and sampling flags. 861 satisfy the
  solver tolerance; 13 nonlinear contacts reached the iteration cap; two rows
  have fragmented voxel thresholds; nine transport rows have column-capacity
  warnings. 836 unflagged nonlinear rows have strictly positive vertical lower
  and global dual diagnostics (minima \(2.05055\cdot10^{-5}\) and
  \(3.21385\cdot10^{-5}\)); the core axial residual exceeds three times both
  the first axial error and the cutoff drift, weakest ratio \(38.35\).
* A tilted quadratic control at R48 has vertical RMS \(2.58\cdot10^{-7}\) and
  core axial RMS \(9.23\cdot10^{-8}\).
* Independent local replay reproduced all six controls, all 874 records and
  thirteen source digests; an apparent tie in a quadratic comparison was
  traced to a normalisation convention and resolved, after which the
  covariance difference is \(4.5\cdot10^{-16}\). The largest direct derivative
  discrepancy among 864 printed checks is \(2.91\cdot10^{-13}\).
* A principal readout found that an apparent ordering \(c_0<c_2\) in five
  families reversed on new 1024-point probes. The finite residuals suggest a
  persistent obstruction in the sampled family; they do not certify continuum
  contact, exterior slack or topology, and they do not cover all first-law
  shapes.

## 3. Tapered arc pilot (30 December)

Six planar profiles \(\times\) three contact resolutions = 18 designs plus
three controls. The campaign stopped normally after 73 of 100 stages (two
contention holds), leaving 14 complete pairs. Nine eligible pairs show smaller
axial RMS, six also a smaller direct scalar residual; the two boundary-heavy
branches show larger boundary scalar residuals instead. At two higher
resolutions the cubic controls exceeded the 5% first-law threshold. **None of
the designs met the physical first-law gate**; the pilot tested the
implementation, not a candidate counterexample.

## 4. Paired harmonic exteriors (30 December)

768 matched pairs of prescribed five-dimensional harmonic exteriors, five
profiles each, orders 112, 168, 240, in a single wall-capped queue. The run
closed the authenticated prefix of 1409 of 4608 stages. A summary supplied by
the project from the closed record states: 467 classifiable terminal records
(460 positive, 4 negative, 3 unresolved), 3 invalid stages, 233 pairs with
both members terminal. The four stable negatives (`g0034`, `g0052`, `g0070`,
`g0094`) all belong to the first member of the `aspect-and-skew` family;
their partners are positive in the same record. These are floating-point
classifications of a relaxed five-dimensional comparison, not bodies
satisfying the physical laws. Signs are interpreted only through the
pairwise classifier; incomplete, failed or invalid rows are never counted.

## 5. Fixed-marginal coupling (31 December)

This experiment concerns a relaxed test family, not a family of inclusions
satisfying both potential laws. Source weights are
\((w-\theta,\theta,\theta,1-w-\theta)\), with \(\theta=q w\) and
\(q\in\{0,1/4,1/2,3/4,1\}\). The one-dimensional marginal atoms and masses
and associated diagonal data are preserved, while mixed moments change.

Eight families, five coupling fractions, and quadrature orders 112, 168,
240 give 40 cases and 120 stages, with eight additional control stages.
All 128 stages were recorded and hash-checked, including failed cases.
All eight controls and eight baseline replays passed. Of the 40 terminal
classifications, 12 were positive, 8 negative, 2 unresolved, 16 invalid,
and 2 failed checks.

| Family | q=0 | q=1/4 | q=1/2 | q=3/4 | q=1 |
|---|---:|---:|---:|---:|---:|
|34|-0.869999533|invalid|invalid|-0.662865633|-0.601946693|
|52|-0.060159506|invalid|+0.032119119|+0.071169487|+0.103464855|
|70|-0.733997897|invalid|invalid|-0.628652681|-0.596293856|
|94|-0.029680946|invalid|+0.351500137|+0.559538674|+0.762347013|
|106|unresolved|invalid|invalid|+0.095255395|+0.153569134|
|202|unresolved|invalid|invalid|failed check|failed check|
|88|+0.177106588|invalid|invalid|invalid|invalid|
|232|+0.022284213|invalid|invalid|+0.060615608|+0.079163764|

A sign is accepted only after all checks at three orders pass, the recent
quadrature discrepancy decreases, the last two signs agree, and the gap
magnitude exceeds the empirical sensitivity width. Families 52 and 94
show supported sign reversal at fixed marginals; at q=1/2 the widths are
3.48e-4 and 4.98e-4 and the first-law proxies are approximately 0.096
and 0.188, respectively. Those proxies do not vanish. Invalid and unresolved
cases do not establish a sign. The sensitivity width is not a rigorous
quadrature error enclosure. This is evidence that coupling matters for
the relaxed diagnostic, not an Eshelby counterexample.

Result SHA-256: b6f1df4bd70f15ed44d270c685f9bdb45e30bbb95d9030b24047f5945d7d4507.
Case input SHA-256: 3cbeb6a1fb0c8d9d84c99d9037ad21b333e8c8a7e8e4b7da2d44b52a4b51e011.
These identify the collected archive and case specification; the raw files
are not included in this release.

## 6. Interpretation limits

* Every classification is a floating-point diagnostic; the experiment notes
  state explicitly that no rigorous error enclosure is claimed.
* Sampling a finite family cannot exclude all Lipschitz domains, and a
  failure of a relaxed comparison does not refute the conjecture.
* The record counts differ between the interim snapshots and the closed
  prefix; only the final counts above are quoted. The raw records of the
  off-site campaigns were not available in this draft's environment.
