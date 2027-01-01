# What the second Office batch separates

Principal scientific audit. The operator recovery (working reference not included: research/20270101_office/parallel/LIVE.md)
records clean completion of el_01k_parallel, no holds and release.
All 421 receipts were accepted. The principal final replay (working reference not included: research/20270101_principal/ideal/certificate/final.log)
repeats [integer lifting](lift.md) and the chain verification.
The [separate analysis](normal.py) checks the small spaces with
unblocked integer row reduction, compares each nested pair, checks
annihilation of the sampled tangents, independently tests face
directions through every recorded order, and combines the recorded
spins. See output (working reference not included: research/20270101_principal/ideal/certificate/normal.log) and [data](normal.json).
This exercise does not replay the large modular matrices. Its scope
is the recovered rows and checks, plus exact verification of any
separate rational certificates.

## Comparison

There were 180 normal sectors at both 1009 and 2017. The only rank
disagreement is exactly the spin-two initial discrepancy explained
by the Smith factor (working reference not included: research/20270101_principal/ideal/certificate/smith.log). Every filtered count and probe
rank agrees. In the table below ranks combine all dispatched spins
at that load and degree, including their reflections. They are
written as triples at the first generic monopole, face and tilted
non-face probes. At c zero in the joint sector, the third principal
part has also been tested before the arbitrary-direction check.
Every last principal test leaves exactly as many coefficients as
the arbitrary-direction test, as predicted by [the analytic rank
calculation](../jets.md). A missing rank is written as zero.

| Data | Degree | Raw | After first | After second | All face directions |
|---|---:|---:|---:|---:|---:|
| Axial | 8 | 244 | 000 | 000 | 000 |
| Axial | 9 | 444 | 000 | 000 | 000 |
| Axial | 10 | 444 | 224 | 204 | 204 |
| Free | 8 | 455 | 101 | 101 | 101 |
| Free | 9 | 555 | 101 | 101 | 101 |
| Joint zero | 6 | 566 | 345 | 101 | 101 |
| Joint zero | 7 | 666 | 646 | 326 | 106 |
| Joint zero | 8 | 666 | 646 | 626 | 606 |
| Joint ±1/4 | 6 | 666 | 001 | 001 | 001 |
| Joint ±1/4 | 7 | 666 | 346 | 103 | 103 |
| Joint ±1/4 | 8 | 666 | 646 | 406 | 406 |
| Joint ±1/4 | 9 | 666 | 646 | 606 | 606 |

The last column tests the whole ambient differential at the face,
not all normal derivatives of the polynomial composition. A product
with a factor vanishing on the face may give an uninteresting
survivor. In particular all free-load rows with at most two material
factors in the tested degrees 12 through 17 lose every candidate
at the *first* test. The extra raw degree-seven dimensions observed
at the special positive parameters have no corresponding gain in
the recorded first-order totals on the comparable spins.

## Decision

The six far conormal directions with a vanishing face gradient at
joint degree nine cannot be used as a propagation theorem. Raising
the degree or covering more parameters would not address this
defect. There is one quantitatively small, qualitatively distinct
signal. In the axial data at degree ten the four final survivors
all come from weight zero. The generic tilted rank is four and
the monopole rank is two. Independent testing of products of the
eight known octics by quadratics gives 74 columns, all independent
even after restriction of the ambient gradients to the face over
each of three fields. See product test (working reference not included: research/20270101_principal/ideal/certificate/generate10.py) and
log (working reference not included: research/20270101_principal/ideal/certificate/generate10.log). In particular an additional genuine
face-flat criterion is worth reconstructing. A parity reduction
makes this a small sequential calculation. No repeat or extension
of the Office grid was authorized on the basis of these counts.
