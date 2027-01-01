# Degree-six angular experiment

1 January 2027. [Scientific baseline and negative certificate](RESULTS.md). Office package (working reference not included: research/20270101_office/angular). This experiment asks whether the exactly certified degree-four obstruction on even polynomial inverse squared radii of degree at most eight can be overcome by raising the degree of the certificate, by keeping the sign information, or by keeping the remaining material equations. This is a finite test of representations. The general physical problem has no polynomial assumption.

## Discrete design

In every case use the exact two-row products of (1) through $q^6$. The [source](moments.py) uses primitive integer harmonic bases, and the [accelerated version](lift.py) uses integer test moments with common denominators. Validate the acceleration on the sextic and octic low rows. In objective coordinates a variable is scaled by inverse spherical RMS of its basis factor. The stored integer equations are converted to doubles and normalized only for optimization.

| Case | Axial pair | Extra material equations | Circle inequalities |
| --- | --- | --- | --- |
| free | yes | none | none |
| positive | yes | none | yes |
| resonance | yes | $c=1/11$ | none |
| resonance_positive | yes | $c=1/11$ | yes |

The chosen c is the degree-four resonance at the ball, where the order-four sectoral part of $q$ survives the linearized law. The sectoral test at $j=2k+2$ uses $\bar w^j(9-11(2j+1)t^2)$. At $k=1$ this removes the degree-six order-four pair because the order-four leading factor integrates to zero, the degree-six pairing is nonzero, and degree eight is orthogonal. For each included latitude $s=t^2$ put $b_m(s)=\int_0^{2\pi} q(s,\phi)e^{-im\phi}d\phi/(2\pi)$ at $t\ge0$. The real quadratic $b_0^2-|b_m|^2$ is nonnegative by positivity of q. Use the nine pairs $(s,m)$ given by
$$
 (0,4,6,8),\qquad (1/9,4,5,7),\qquad (1/2,1,2,3)
$$
where the first component of each group is the latitude, followed by the tested orders. Square-root factors cancel in each product. This is a proper subset of the information in positivity of q.

## Optimizer

The degree-six Gram bases contain all spin-nonnegative cubic monomials with a defect factor. Use squared weights equal to permutation multiplicity times two for positive spin, and just multiplicity for zero spin. The coefficient map A identifies the reflection-conjugate orbits of spin-zero products. Its rows are disjoint and scaled to unit length. Thus $AA^*=I$. In the unrestricted cases there are 33,248 coefficient coordinates with at least two defect factors. The additional 184 linear-in-defect coordinates are removed by projecting the multipliers against a small matrix of their coefficients. The Gram blocks have total side 2830 and largest side 260. This is well within the memory budget without forming the dense coefficient matrix.

Let B be the scaled sparse map of equation multiples with degree six in total. Project the multiplier vector u onto the kernel of the equations for the linear-in-defect coordinates. Let C be the additional linear map sending a list Z of positive semidefinite degree-two-monomial Gram blocks to the degree-six coefficients obtained by multiplying their quartics by the circle inequalities. Set
$$
        G= H + A^*(Bu-CZ-AH).
$$
A positive definite G would give a sum of squares strictly positive on any nonzero defect, since every single defect cube occurs up to conjugation. Together with positive semidefinite Z this is incompatible with (1) and the indicated optional assumptions. The search minimizes the squared Frobenius norm of the negative part of $G-I$, using inertial gradient steps, positive-semidefinite projection on Z, and an estimated step size. An early exit can occur if the observed least eigenvalue of G exceeds 0.25. Trace, residual and multipliers are logged. There is no assertion of guaranteed optimizer convergence. The projection and definiteness would need **independent exact or interval validation**. A negative minimum or slow convergence does not certify infeasibility.

## Reproducibility

The [campaign kernel](campaign.py) has three controls and checks source and parameter digests on resumption. The controls test positive margin in the sextic case, 74 comparisons between independently normalized row implementations plus resonance elimination, and checkpoint roundtrip with a replayed next step. Each Office worker has a stable directory and alternating states every 300 iterations. The four configurations are limited to 48,000 iterations each and share a four-hour wall cap, including holds. The principal reviewed the local hashes and guard package before authorizing the two separately qualified stages for bundle 9f307b3aea6808373758e79a03410ac9ec8fc287416f3c507ea793a35a1b5a32. Check STATE and the operator's records for actual live status. No GPU context is needed.

## Terminal observations

Completed 15:06:20 UTC, 1 January 2027, with release of the owned resources. Operator record (working reference not included: research/20270101_office/angular/LIVE.md), audit (working reference not included: research/20270101_office/angular/audit.log). The principal independently hashed each of the 38 archive inventory entries and compared the witness source with the final slot byte for byte. The terminal result SHA-256 is 717795250369066cb5e4ee2a8b9b84bc52e35515d9f5e499cde4f3c693224447.

| Input | Iterations | Minimum | Loss |
|---|---:|---:|---:|
| Axial only | 48000 | −0.462579 | 2.022688 |
| Axial with circles | 48000 | −0.527306 | 2.125664 |
| Fixed resonance | 7200 | +0.265590 | 0.938948 |
| Fixed resonance with circles | 8100 | +0.254932 | 0.944082 |

The [fixed resonance witness](certificate/THEOREM.md) was reconstructed and [independently checked](../../20270101_octic_audit/AUDIT.md) entirely by integers. The circle-augmented success is mathematically redundant for this theorem. Both failures are finite optimizer outcomes. The comparison includes a smaller model after eliminating the first material row, and a different step bound in the circle cases. It cannot establish necessity of the material equation for a degree-six certificate.

A common-load pilot (working reference not included: research/20270101_principal/sectoral/pencil.py) restores information about an unspecified real material by using determinants of pairs of sectoral measurements, including conjugate pairs. At degree six there were 1,317 added nontrivial invariant multiples in the short run (working reference not included: research/20270101_principal/sectoral/pencil.log). This is a count of supplied equations, without a claim of linear independence or feasibility.
