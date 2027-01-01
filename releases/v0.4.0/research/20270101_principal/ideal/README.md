# Differential tests and rational recovery for the exterior model

Principal, 1 January 2027. This continues the paired-cubic experiment (working reference not included: research/20270101_principal/cubic/office.md).
The [local rank theorem](jets.md) supplies an analytic stop rule for
derivative tests. See the operator record (working reference not included: research/20270101_office/future/README.md)
for guards, deployment and recovery.

## 1. Decisions from the first run

The independent principal replay (working reference not included: research/20270101_principal/cubic/collect.py) reads the two
released archives. The log (working reference not included: research/20270101_principal/cubic/collect.log) checks the frozen
plan and source, both chains, the control replays, monomial counts
by generating functions and the joint conormal spans across spins.
The operator has a separate merged audit (working reference not included: research/20270101_office/jet/recovery_v2/merged_audit.log).
Use the word degree for total degree in the determining pair.
These are finite-field observations, not assertions of generic
characteristic-zero ranks.

* Of 2627 different stages, 2556 were accepted, including 9 controls.
  There are 1273 complete paired sectors. The only unpaired receipt
  is the prime 1009 for the free degree-nine spin-one block.
  The 71 missing rows are 53 free degree-nine and 18 axial
  degree-eleven trials. Do not infer negative results from them.
* With the load free, through degree seven there are precisely the
  sampled dimensions supplied by multiples of [the known cubic](../cubic/mixed.md).
  In degree eight there are **eleven extra dimensions**, distributed
  across nonnegative spins 0 through 3 as \(3,2,1,1\), including
  their negative reflections in the total. At the monopoles the
  combined rank rises to four versus five at the tilted probe.
  The only local rank disagreement was spin two at the first
  monopole with zero load. Both 4524-column samples have nullity
  343. The spans have ranks 1 and 2 at 1009 and 2017, respectively.
* For the axial ten coordinates the first relations are at degree
  eight, with dimensions \(4,1,1\) in spins 0 through 2. Only the
  weight-zero relations had nonzero differentials at the two
  monopoles. Their combined rank is two of four. Degree nine
  reaches four. Axial here refers to the measured slots and does
  not restrict the shape.
* With fixed load three quartics beyond cubic multiples occur.
  At most one extra independent differential is then visible at
  a monopole. At degree six most tested fixed parameters have
  rank six there, versus five at zero. At degree seven the
  dimensions jump by one per signed spin at \(c=1/4,m=\pm1\)
  and \(c=1/3,m=\pm2\) compared with negative control parameters.
* Allowing only two material factors beyond arbitrary X factors
  with variable load, an extra weight-zero relation first appears
  at degree eleven in the checked range. The differential span at
  a monopole reaches two. This is a different question from
  minimizing total degree.

## 2. New test

The experiment el_01k_ideal does not fill the previous suffix.
There are three decisions.

1. Are the free and axial octics genuine identities over the rationals,
   and is the prime disagreement intrinsic to reduction? Store reduced
   coefficient arrays. In the nonaxial mode quotient by multiples
   of the cubic, using its leading monomial \(X_{-2}B_{-1}B_3\)
   for decreasing B-degree then lexicographic ordering. The leading
   coefficient is a unit. Since the lead has two B slots the same
   division works in the subspace with B-degree at most two.
   Normalize the small kernel using the earliest independent rows
   in the sorted remaining monomial order. Only compatible pivot sets
   should be used for rational reconstruction. A lift requires
   further exact substitution.
2. Which relations vanish to first order on every physical face
   yet have a useful conormal away from the face? For each full
   kernel sample the action of its differential at \(\ell=0\)
   on the graph variations (1) of [jets.md](jets.md). Take the new
   kernel, validate on independent rows and recompute all probe
   gradients. Then test the second principal part and at zero load
   the third, followed by an arbitrary ambient direction at the face.
   The last test should cause no further rank loss by the theorem.
   Only the first variation test certifies full normal vanishing
   after a characteristic-zero lift. Higher tests concern the principal
   parts. Products with polynomials vanishing on the face can survive,
   so distinguish a nonzero face gradient and the far conormal.
3. Check whether special rational parameters and the restriction to
   at most two material factors affect these answers. Sampled parameter
   values are chosen to separate the previous jumps from their nearby
   behavior. No interpolation in the parameter is assumed.

## 3. Reproduction

build.py (working reference not included: research/20270101_principal/ideal/build.py) uses the exact source digest of the preceding
campaign to reuse its chart, modular matrix solver, tangent tests
and cubic control. It appends [the surface symbols](faces.py) and
the scientific stages (working reference not included: research/20270101_principal/ideal/stages.py). The output [kernel.py](kernel.py)
does not use the filesystem or start other processes. Run
schedule.py (working reference not included: research/20270101_principal/ideal/schedule.py) with the arguments 'controls save' to check
the controls and recreate plan.json (working reference not included: research/20270101_principal/ideal/plan.json). The local pilot
pilot.py (working reference not included: research/20270101_principal/ideal/pilot.py) with argument 'extra' measures both work and
the largest time between callbacks. See pilot.log (working reference not included: research/20270101_principal/ideal/pilot.log)
and schedule.log (working reference not included: research/20270101_principal/ideal/schedule.log). The peak on the local free
octic quotient at spin two was 4182 columns, 15.73 seconds and
0.084 seconds between checks. The stages in the timing pilot were
tested before trimming unused helpers and adding the order-zero
variation control. The final sealed control run is separate.

All primes lie between 1009 and 100200. Products in the chart use
signed 64-bit integers and residues, with at most three large
factors between reductions and bounded small integer multipliers.
The largest modular linear-algebra product is bounded by
\(11000\cdot100200^2<2^{47}\). Centered remainder reduction uses
nearest integer division by an odd prime below this bound. The
distance of a non-half quotient from the nearest half integer
is at least \(1/(2p)\), larger than the division rounding error.
All integer products in the float64 blocks are exactly representable.
The control set includes the planted linear algebra test, a direct
cubic formula with a negative control, a face datum check, the first
variation from a separate moving-frame formula, the biharmonic
recurrence and independent monomial enumeration at small degrees.
The finite-field sample kernel is only an upper bound on the
dimension of rational polynomial identities for the same family,
since a nonzero sample minor mod p detects a nonzero rational minor.

Frozen scientific files for this run

* kernel.py SHA256 95f4d7be2139fb00fb5f0c1d1c82830a88432fa1b2357cad1a29856a2d62a7d1
* plan.json SHA256 af3039ef790cae8e7b7c8e98774c5c0200c0bdc4692de40742d510acfe5d31f8
* reviewed Office bundle 43292e2182b9ddf8fba1221093f02a8dd960e6caddc5c55689ed99e79ebf98d6

The 11 controls and 410 scientific stages include 50 lift blocks
and 360 normal tests. The initial one-thread estimate is 8252 s
of arithmetic with 18000 s total supervisor allowance, including
new idle windows and holds. Each checkpoint is independent of
uncommitted arithmetic. Only office01 is authorized to operate it.

## Parallel execution selected before Start

The original el_01k_ideal Stage completed at 10:11:29 UTC with
no reservation or owner. Its Start is withdrawn. [The parallel
successor](../../20270101_office/parallel/) has an identical kernel
and only the id differs in the plan. Principal verified the bundle
digest 01b43ca21e1e6e801d0a3b6ded7ecf9b4436dcc99bbe9f8fdc5e47443381ff54
and approved Stage and qualified Start of el_01k_parallel at 10:16 UTC.
Only office01 operates it. See the policy (working reference not included: research/20270101_principal/office_future/POLICY.md)
and the branch's serial check (working reference not included: research/20270101_office/parallel/pilot.log)
and queue checks (working reference not included: research/20270101_office/parallel/pool_checks.log).
The estimated parallel arithmetic time is 3172 seconds subject to holds.
Up to four low-priority workers, one per physical core, use a shared
memory admission budget and ordered checkpoint publication.

## Transport update before launch

Two el_01k_parallel admission windows ended before Stage. A 6.045 s
telemetry gap and then a timeout in a separate SSH handshake triggered
the guards. No source had been staged under that ID, no reservation
or owner existed. The only revised component is the
foreground qualification transport (working reference not included: research/20270101_office/parallel/transport.diff).
One foreground SSH session carries a series of independent requests
with the existing admission and sensor rules. Local cancellation and
sampling tests (working reference not included: research/20270101_office/parallel/transport_test.log) passed.
Principal checked and approved superseding bundle
8c6d914945b2c79f91998b2c9b094db2d4a6844b322361c64549428d2c2fec7c
at 10:28 UTC. Use the live file (working reference not included: research/20270101_office/parallel/LIVE.md)
for current state. This is the only authorized execution digest.

### 10:34 UTC supersession

The preceding two-way transport failed on a repeated read before
Stage. The only current authorization for el_01k_parallel is
f2f23d8cc98185052b6187ea14c3966166fd9a827e6c0591e7779a443472b4ee.
See bounded transport (working reference not included: research/20270101_office/parallel/bounded_transport.diff)
and live operation (working reference not included: research/20270101_office/parallel/LIVE.md). It uses
one finite foreground read series terminating naturally with EOF. The
eligibility, resource, ownership, and checkpoint rules are unchanged.
