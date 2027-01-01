# Integer recovery of the load-independent relations

Principal, 1 January 2027. See [plan and meaning](../README.md),
record checks (working reference not included: research/20270101_principal/ideal/certificate/ingest.py) and initial integer replay (working reference not included: research/20270101_principal/ideal/certificate/preview.log).
The input is the sealed 61-row prefix of el_01k_parallel, ending in
`e83457f86c85c315ae914cc7d7b46694449952ea9ea916dfc9eb5d8e804bfb02`.
The model results below already have separate integer checks. They do
not require the normal experiment to finish.

## What was proved

Use the twelve coordinates and the universal mixed cubic \(C\) of
[the model](../../cubic/mixed.md). Work modulo multiples of \(C\),
eliminating the leading monomial \(X_{-2} B_{-1} B_3\) by B-degree
and then lexicographic order. No surviving monomial is divisible
by this product. There are eleven explicitly recovered, independent
degree-eight model equations modulo this one relation, valid
simultaneously for all real \(c\). In each file the term indices are
zero-based, in the order \(X_{-2},\ldots,X_2,B_{-3},\ldots,B_3\).

| Spin | Number in file | Absolute heights | Source |
|---|---:|---|---|
| 0 | 3 | 14616,716,239 | [rows](free8s0.json) |
| 1 | 2 | 218,310 | [rows](free8s1.json) |
| 2 | 1 | 96 | [row](free8s2.json) |
| 3 | 1 | 130 | [row](free8s3.json) |

The remaining four use reflection of the indices. The independent
pivots certify independence before reflection and the separated
weights certify it across different spins. A further
[degree-eleven equation](free11s0.json) of spin zero has only one
or two B factors per term, with height 422. No assertion of
independence from the full ideal generated through degree eight
is needed here. The axial rows at spins 0 through 2 coincide with
the earlier independently reconstructed [crossing equations](crossing.md).

Each displayed relation was lifted from the same pivots over six
primes from 100003 to 100069. Its validity does not rely on the
probability of reconstruction or an unverified generic sample.
The polynomial chart [identity](chart.py) after multiplication
by \(z^7\) holds in the integral circle ring. Homogeneity and
rotation cover the omitted scale and azimuth, and polynomial
continuity covers zero denominators. The [replay](verify.py)
substitutes integer polynomials into each form with injective
mixed-radix packing over the entire relevant degree box. The
triangle bound for the sum of absolute coefficients before
cancellation is below \(2^{66}\) in every displayed case. Thus
zero in unsigned 128-bit arithmetic is exact. See
reduction (working reference not included: research/20270101_principal/ideal/certificate/reduce.cpp). No use of a floating determinant is
made in this verification. The experiments measure additional
upper bounds on nullity. The equations by themselves give no
propagation theorem for physical domains.

## Why the small primes differed

Let \(P\) denote the spin-two octic, and \(\sigma\) the reflection.
At the first monopole with zero load the physical chart gives
\(2/625\) times the primitive integer vector
\[
(-600,200,225,200,-600,-1216,312,416,-387,416,312,-1216).
\]
Indeed \(t=-3/5,\ z=4/5,\ a=b=s=1,\ f=c=0\).
This common scaling is a unit at both earlier primes.
At this point gradients of spin-two multiples of \(C\) span
the gradient of \(C\), since the multiplier \(X_2 X_0^4\)
is a unit there. Reflection changes the sign of \(C\).
Both small-prime quotient receipts have rank deficit one,
with the primitive \(P\) nonzero in the quotient, so for the
corresponding unrestricted forms it suffices to compute
\(dC,dP,d(\sigma P)\). The quotient also has dimension at most
one over the rationals by lifting the nonzero modular evaluation
minor along the rational circle parametrization, conditional only
on the recorded modular elimination. The rank of the following
three rows can be checked entirely independently of that bound.

The nonzero Smith factors at the primitive vector are
\[
8000,\qquad 510806250000000000=2^{10}3^4 5^{14}\,1009 .
\]
See exact rows (working reference not included: research/20270101_principal/ideal/certificate/smith.log) and script (working reference not included: research/20270101_principal/ideal/certificate/smith.py). This explains
the drop to one at 1009 compared with two at 2017 and in
characteristic zero. No new geometric degeneracy is indicated.

At the two symmetric monopole probes and at a mirror face
probe, the combined rank of the cubic and eleven octic rows
is four, of which one is even under reflection. Two nonsymmetric
probes have rank five. Only the second spin-one form, the spin-three
form and their reflections are nonzero as polynomials on arbitrary
mirror profiles. These statements concern exact probes or
polynomial restrictions as specified, not the whole zero set.
