# Public snapshot checks — 29 December 2026

These checks were rerun against the selected public files before release. They are restricted algebraic/symbolic and finite numerical diagnostics, not an independent proof of the conjecture.

| Script | Result |
| --- | --- |
| [Envelope speed](research/20261229_principal/check_bulk.py) | PASS, 240 gap and 240 moment tests; maximum scaled error 3.62e-15. |
| [Signed level comparison](research/20261229_principal/check_signed.py) | PASS, 12 combinations of ellipsoid axes and signed parameter. Includes negative kernels outside the sufficient regime. |
| [Confocal comparison](research/20261229_principal/check_confocal.py) | PASS, 48 comparisons; largest translation gap error 2.22e-16, maximum field and layer errors 6.75e-14 and 6.83e-14. |
| [Planar screen](research/opencode_astra/src/check_screen.py) | PASS, exact polynomial identities and the two double roots / dual identity. |
| [Line operator](research/20261228_principal/line_operator_check.py) | PASS, all selected exact tests. |
| [Slope difference](research/20261228_principal/slope_difference_check.py) | PASS, ball identity and mixed-interval tests; mixed term 5/12 retained. |

All selected source hashes were verified when copying. Working-note links to unreleased material are explicitly labeled rather than left as broken links. The numerical tables are recorded historical results; we did not rerun the full boundary-integral campaigns. The local Python environment required its numerical-library DLL directory on PATH for the NumPy linear-algebra checks. This is an environment issue, not a mathematical result.

The notes retain their stated assumptions and unresolved proof steps. See [Research progress](RESEARCH_PROGRESS.md) and the [axisymmetric review guide](REVIEW.md).
