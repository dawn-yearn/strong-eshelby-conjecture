# Lean formalization workbench (partial)

This workbench accompanies the [axisymmetric Eshelby candidate](../AXISYMMETRIC_RIGIDITY.md). Its current checkpoint contains **38 proved workbench lemmas**, including a wrapper around Song's existing outer-range theorem. It does **not** establish the full all-loading axisymmetric rigidity theorem. [Goal.lean](EshelbyFormal/Goal.lean) defines the exact target proposition but does not prove it.

The checkpoint was built successfully with Lean/Mathlib v4.36.0 (18,475 build jobs). All 38 audited declarations depend only on the standard axioms `propext`, `Classical.choice` and `Quot.sound`; see [AXIOM_AUDIT.txt](AXIOM_AUDIT.txt). Check the CI run for the exact published revision before relying on its machine verification.

## Coverage

| Module | Audited declarations | Coverage |
| --- | ---: | --- |
| Material | 3 | Lamé parameters and loading convention |
| JetAlgebra | 7 | Finite-jet identities and dimension-lift coefficient |
| Reduction | 4 | Weak equilibrium to affine Kelvin and scalar-potential combination; derivative algebra |
| VerticalSections | 7 | Interval and monotonicity lemmas; signed energy components |
| Geometry | 3 | Logarithmic coefficient, determinant and radial correction |
| ExteriorEquations | 6 | Differential identities conditional on the specified jet relations |
| TwoPointComparison | 6 | Constrained multiplier, trace contradiction and local cubic comparison |
| RegularOpen | 1 | Cartesian Lipschitz graph implies regular openness |
| OuterRange | 1 | Wrapper of **Song's** existing outer-range ellipsoid theorem, not a new rigidity result |
| **Total** | **38** | **Partial only** |

The mathematical hypotheses of these declarations are explicit. Physical field regularity, the connection between the jets and the PDE, geometric comparison, dimension lifting, and the full constrained maximum argument still require formalization. In particular, §§4–6 require obstacle regularity, free-boundary regularity, boundary Harnack estimates and high-order convergence up to moving boundaries. The compatible [PDEAtlas revision](https://github.com/lean-dojo/PDEAtlas/tree/c11d50e04cce483dad4da0d43d70e4bbec6150da) offers maximum principles, Hopf and obstacle H2 results but does not yet supply the whole regularity chain required here.

## Reproduce

Install Elan; from this directory run:

```sh
lake exe cache get
lake build EshelbyFormal
```

The manifest pins Lean/Mathlib v4.36.0 and [LeanSolid 004f152d](https://github.com/AI4Solid/LeanSolid/tree/004f152d90463b6fc9932b7edadf3b8eefdae588). GitHub Actions builds the workbench and audits the 38 named declarations against the standard axiom whitelist.

## Attribution

The directory [vendor/song](vendor/song) preserves the 22 Lean source modules from [Siyuan Song's v1.0.2 release](https://github.com/ssong26/Eshelby_Conjecture/tree/c6d8fe7143453524e768932748250a127553aaf7) under its original [Apache-2.0 license](vendor/song/LICENSE). The inherited results are not claimed as original work; the count above counts only workbench declarations, including the explicitly identified reuse wrapper. See Song's [original repository](https://github.com/ssong26/Eshelby_Conjecture) for the paper and proof.

Continue by discharging the outstanding analytical hypotheses, not by adding axioms or placeholder proofs. AI was used extensively in deriving and formalizing these results. The candidate main theorem still awaits independent human review and full machine verification.