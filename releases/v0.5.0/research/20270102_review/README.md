# What survived the inverse experiment

2 January 2027. Analysis of the [collected prefix](../20270101_office/inverse/results/office/el_01n_inverse/collected) under the [original design](../20270101_principal/inverse/EXPERIMENT.md). No new experiment or remote operation was performed. The [general problem](../../GOAL.md) is open.

## Scope and provenance

The terminal result says budget_complete at 04:06:20 UTC after 44,694.609 seconds. The archived verifier accepted 1,751 of 1,968 planned units, including four passed controls. All levels through L4 and the first 185 L5 units are present. The other 217 expansion units are unobserved. The local SHA-256 of output/result.json matches result.sha256, 1FEFA223F3DF541B0234C0AEAB9531985046E67D121B1EC6A834A0361B5C6DC5.

The [production summary](summary.json) covers 11 catalog, 114 family, 20 Gram, 676 spectrum and 926 stripe units. Maximum family perturbation order is 48. The 20,490,358 channels, 855,216 rational functions and 18,055,612 held-out evaluations count work, with overlaps. Readback verifies algebra on stored data. It does not independently reconstruct every Taylor jet from the field equations.

## Three conclusions

1. **The unrestricted zero-material coefficient sign conjecture fails.** Use the [material change of variables](../20270101_principal/inverse/pencil.md) at \(c=0\) and the monic conventions of the [transfer identity](../20270101_principal/inverse/transfer.md). Among the direct catalog, family and stripe records there are 1,931 negative mixed occurrences at index 1. After deduplication in the archive's conjugation convention, 1,794 distinct words have all absolute labels at least two. Of these, 1,762 use only labels of magnitude at least three. The earliest observed order in the latter class is ten. No negative pure interior entry at \(i\ge2\) was reported in those direct zero-material counts. Neither absence nor minimal order is claimed outside coverage. The one-opposite-letter theorem survives. All 92,986 edge and 549,878 interior ordered Newton tests in the selected stripe and packet spectra passed. Those spectra do not exhaust the highly unbalanced words in the direct data.

   In unit 0075 take seven copies of \(-6\) and three of \(+3\). Its monic pullback coefficient in \(Z[-33,0,1]\) is
   \[
   -\frac{116584138017180101477656368962224288952322359296}
   {36286360634865819151242841505486582085355593028125}.
   \]
   The lesser spin mass is 9 and the order is 10. The [degree bound](../20270101_principal/inverse/drop.md) forces \(i\le9+2-10=1\), so adding any constant combination of higher indices at that spin cannot change this coefficient. The same phenomenon occurs with just one absolute frequency in unit 0146, ten copies of \(-4\) and three of \(+4\). The [reader](audit_edges.py) checked the sign switch, factorials, and the stored induced coefficients \(X_I=-2(m+1)(2m+1)Z_1/((2m+3)(2m+5))\) at \(m=|\sum I|\) for all counted negative entries. See the [exact log](edges.log). These are signs in independent defect variables. They do not produce a body satisfying both laws.

2. **Phase-sensitive positivity is still viable.** [Independent exact elimination](gram/README.md) recovers all 16 recorded successes from 98 searches. In the raw germ, with no quadratic background, there are separate simultaneous positive certificates through weight 14 at \(c=1/9\) and \(1/11\), each with 151 nonzero integer multipliers and 57 positive pivots. At zero the best cutoff was 13. No certificate was found at 15–18, and none in the axial-only searches. The 82 unsuccessful runs prove no impossibility. The [new grading argument](GRADING.md) explains the saturation of the multiplier cap at 15 and removes 14 of 74 coordinates without changing strict feasibility. This argument is a deduction about the finite matrix family and remains available for independent review.

3. **Moment structure is selective.** [Family readback](series/RESULTS.md) confirms positive ordinary and shifted Hankel pivots in all 23 detuning records, up to 23 coefficients. In contrast the spin-three forbidden zonal row \(z_3\) has a strictly negative eighth leading determinant in raw, fixed and detuned data. The phase of the ninth mode reverses a degree-five interaction with mode six. All 300 modular fit rank drops disappear on held-out rows. These facts favor investigating joint forms over extrapolating a universal scalar moment representation.

## Proposed decision experiment, awaiting discussion

The physical question is whether one common material parameter and the independent axial equations can force the nonellipsoidal amplitudes to vanish **together**. The next useful distinction is between poor conditioning, an obstruction to the chosen tests, and an obstruction realizable by actual amplitudes.

* Start from stored unit 0324 at cutoff 15, check its support against 0071, and compress to 60 coordinates by the grading lemma. Use all heads through length four, separately at \(1/9,1/11\), with zero and the axial-only family as controls. No additional Taylor coefficients are required for this step. Seek either strict primal positivity or a trace-one PSD tuple annihilating the tests. Use exact rank reduction and facial reduction for singular candidates. Accept only a replayable exact witness, including rational or certified algebraic pivots and exact linear equalities. Otherwise report undecided.
* For a dual witness, examine its highest grade and rank. Recover the smallest support forced by the equations. Test the entire candidate face against the product relations, not just one returned matrix. For an unnormalized single amplitude vector, \(D_{P,Q}=x^P\overline{x^Q}\) requires \(D_{P\cup R,Q\cup S}=D_{P,Q}D_{R,S}\) whenever the pairs have equal weights and fit. Restore the overall scaling before testing this condition. Use zero rows and shared factors to prune supports. A dual matrix alone only excludes one certificate family. Even a product witness would face truncation, the remaining field equations and reconstruction of a real body.
* For primal success, extract the shortest exact identity on the leading three-part blocks, compare the two loads with the controls, then use weights 16–18 as held-out data. Look for an integral square or an exact null direction using the single-opposite recursion. Track coefficient growth and coercivity before ordering new high-order work. Unrestricted mixed multipliers would give automatic finite success and no information by themselves.

The eventual bridge must control the infinite tail and move from a germ at the sphere to the [all-pole identities](../20261230_duality/hierarchy.md) for an arbitrary connected Lipschitz body. Neither finite alternative decides that question. No proposed test has been launched.

## Local readback

In PowerShell from the project root, with the existing environment, the following commands only inspect the archive.

~~~powershell
$py = 'python'
$run = 'research/20270101_office/inverse/results/office/el_01n_inverse'
Get-FileHash -Algorithm SHA256 -LiteralPath "$run/collected/output/result.json"
& $py -B -X utf8 "$run/src/store.py" --verify "$run/collected"
& $py -B -X utf8 'research/20270101_principal/inverse/read_results.py' "$run/collected"
& $py -B -X utf8 'research/20270102_review/audit_edges.py'
& $py -B -X utf8 'research/20270102_review/gram/replay.py'
& $py -B -X utf8 'research/20270102_review/series/readback.py'
~~~
