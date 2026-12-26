# Lean formalization workbench (partial)

This project accompanies the 26 December 2026 axisymmetric Eshelby candidate.
It does **not** establish the main theorem. The statements in the initial
modules are deliberately limited to explicit real-algebra identities and a
material-parameter interface. Check the CI result for the exact revision
before describing any statement as machine verified.

## Reproduce

Install Elan from the official Lean project, then from this directory run:

```sh
lake update
lake exe cache get
lake build
lake env lean EshelbyFormal/Material.lean
lake env lean EshelbyFormal/JetAlgebra.lean
```

Lean and Mathlib are fixed to v4.36.0. LeanSolid is pinned to
[004f152d](https://github.com/AI4Solid/LeanSolid/tree/004f152d90463b6fc9932b7edadf3b8eefdae588),
the revision used in [Song's formalization](https://github.com/ssong26/Eshelby_Conjecture).
The LeanSolid material definitions are imported rather than duplicated.
The initial code is original to this workbench; it does not copy Song's proof.

## Coverage and next steps

| Candidate proof | Status in this initial workbench |
| --- | --- |
| §1 Lamé admissibility, parameter convention | Explicit Lean statements and proofs in Material.lean |
| §1 whole-space equilibrium, Fourier/kernel representation, potential reduction | Not formalized here; relevant LeanSolid modules and Song's code are precedents |
| §2 vertical rigidity on Lipschitz inclusions | Open formalization obligation |
| §3 Newtonian characterization and axis-disjoint logarithmic term | Open formalization obligation |
| §4 obstacle family, free-boundary regularity and convergence | Open formalization obligation |
| §5 first-order g_X and Q identities, drift e and B, product-rule transformation to F, origin value | Explicit finite-jet proofs in JetAlgebra.lean |
| §5 remaining second-order equations, sign and continuation | Open formalization obligation |
| §6 thin-ring estimates and uniformity | Open formalization obligation |
| §7 algebraic coefficient in dimension lift | Explicit polynomial identity only; kernel representation and boundary jumps remain open |
| §8 two-point comparison and boundary contradiction | Open formalization obligation |
| All-c axisymmetric rigidity theorem | **Not machine-verified** |

The algebraic lemmas assume the listed jet relations; establishing those relations
from the correct differentiability and PDE hypotheses in the physical domain is
a separate formalization task. The original SymPy checks remain independent
computational evidence, not kernel proofs.

## Research handoff

Continue from the public manuscript and REVIEW.md, maintain a theorem-to-section
coverage map, use existing LeanSolid definitions where the hypotheses match,
and audit every theorem with `#print axioms`. Only the standard Lean axioms
`propext`, `Classical.choice`, and `Quot.sound` are permitted. Do not add
placeholder proofs or assumptions equivalent to the conjecture, and do not
claim unverified analytic steps are formalized. The strongest immediate target
is the exterior jet algebra in §5 followed by the dimension-lift comparison
in §§7–8. The hard free-boundary and thin-torus uniformity lemmas deserve
independent mathematical review before any final end-to-end claim.
