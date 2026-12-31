# Numerical and symbolic material

*Release v0.3.0 draft. Code is licensed Apache-2.0; see
`../LICENSE-code.txt`. All results here are diagnostics, not proofs.*

| Directory | What it is | Dependencies |
|---|---|---|
| [symbolic_checks/](symbolic_checks/README.md) | Exact polynomial identities of the scalar reduction (coupling coefficients, secant identity, endpoint obstruction, bound at \(L=128\)) | Python 3.10, SymPy 1.14 |
| [joint_trace_prototype/](joint_trace_prototype/README.md) | Small CPU prototype of the simultaneous single-layer test on two internal spheres | NumPy |
| [bridge_quadrature/](bridge_quadrature/README.md) | Independent quadrature audit of the five-dimensional exterior-ray integrals against the reference kernel | NumPy, SciPy |
| [archived_campaigns.md](archived_campaigns.md) | Summary of the large computed campaigns and where their records live | none (text) |

Run each script from its own directory. Each prints a checksum of itself and
ends with a pass/fail line. The archived logs were produced on the project's
machines on 30 December 2026; rerunning may change floating-point digits.

## What is not included

* The large search/elastic solver campaigns rely on batch infrastructure and
  private inputs; only verified summaries (with their internal run labels)
  are given in [archived_campaigns.md](archived_campaigns.md).
* The completed 31 December fixed-marginal coupling experiment is summarized
  in [archived_campaigns.md](archived_campaigns.md#5-fixed-marginal-coupling-31-december).
  Raw inputs and stage archives are not included. A subsequent simultaneous
  three-dimensional residual test on sections is ongoing; no result is claimed.
* Python paths, scheduler identifiers and machine names have been removed.
