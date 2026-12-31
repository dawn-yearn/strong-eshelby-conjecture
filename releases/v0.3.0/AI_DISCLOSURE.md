# AI contribution and verification disclosure

*Release v0.3.0 draft, 31 December 2026.*

## Who produced this material

The mathematical notes, proofs, failed-route records, symbolic and numerical
checks, and the organisation of this draft were produced substantially by AI
systems under human direction. The human owner (Danyang Zhang, Southeast
University) set the problem, the scope, the resource limits and the
publication decision.

Within the project, different AI sessions and models were used for
derivation, implementation, internal adversarial checking and synthesis.
Internal "audits" cited in the notes are reviews written by another AI run or
by a second reasoning pass on the same material; they are not independent
human referees, and agreement between AI runs does not establish a proof.

## What has and has not been checked

* Most technical notes carry a written proof and at least one line-by-line
  internal check. The chain of
  [Theorem 2.1](proofs/arbitrary_tilt_inertia.md) was derived in two ways
  (moving-trial and static/bounded-variation routes), with the scalar
  reduction checked independently in [sector_audit.md](proofs/sector_audit.md)
  and symbolic coefficients checked in
  [numerics/symbolic_checks/](numerics/symbolic_checks/README.md).
* No part of this draft has been through qualified external peer review.
* No end-to-end formal verification exists for any result added after
  v0.2.0. The v0.2.0 partial Lean development was not extended here.
* Numerical values in `numerics/` are floating-point diagnostics unless
  stated; none is a certificate for a continuum statement. The polynomial
  pressure checks are exact symbolic checks of local identities only.

## What readers should treat with caution

* Statements labelled *candidate proof* depend on at least one step that
  has only been internally reviewed (see the list in
  [REVIEW_QUESTIONS.md](REVIEW_QUESTIONS.md)).
* The `notes/` folder includes working notes whose dependencies are not all
  reproduced here; links to omitted notes were downgraded to plain text.
  Those arguments are not independently checkable from this draft alone.
* Statements about the external literature (Song, Mortazavi, Zhang–Cui,
  Qian, Ma) are our readings of public sources at fixed versions; they have
  not been confirmed with the authors.
* The obstructions in
  [notes/obstructions_and_failed_routes.md](notes/obstructions_and_failed_routes.md)
  concern relaxations and tests, not counterexamples to the conjecture.

## Corrections

Corrections, counterexamples to intermediate claims, and requests for the
omitted working notes are welcome through the public issue tracker of the
repository. Please identify the file, the displayed equation number and the
revision.
