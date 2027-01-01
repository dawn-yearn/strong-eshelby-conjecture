# The Three-Dimensional Strong Eshelby Conjecture

**Geometric rigidity under a single uniform eigenstrain in a fixed isotropic material — the repeated-eigenvalue case**

The objective is a complete proof or a rigorous counterexample to the statement below. Either outcome settles the question. This file fixes the mathematical scope across sessions. Literature coverage belongs in STATE.md (working reference not included: STATE.md). No proof method is prescribed.

## Physical setting

Follow [Song v1.0.2, §§2–3](../v0.3.0/notes/song_v1.0.2.md) for notation. Let $\Omega\subset\mathbb R^3$ be a nonempty, bounded, connected open set with Lipschitz boundary. Consider an infinite homogeneous isotropic linearly elastic solid, perfect bonding, the same moduli inside and outside $\Omega$, no body forces and no remote loading. Fix the shear modulus $\mu$ and Poisson's ratio $\nu$. The stiffness tensor is
$$
\mathbb C:E=2\mu E+\lambda\operatorname{tr}(E)I,\quad E\in\mathrm{Sym}(3),\quad
\mu>0,\quad -1<\nu<\tfrac12,\quad \lambda=\frac{2\mu\nu}{1-2\nu}.
$$
These conditions are equivalent to $\mu>0,\ 3\lambda+2\mu>0$. One prescribed nonzero uniform eigenstrain $\varepsilon^*\in\mathrm{Sym}(3)$ determines the uniform eigenstress $\sigma^*=\mathbb C:\varepsilon^*$. Equivalently one may prescribe any nonzero $\sigma^*\in\mathrm{Sym}(3)$. Singular and indefinite eigenstresses are admissible.

Write $\nabla^s u=(\nabla u+\nabla u^\top)/2$. Let $u=u_{\Omega,\mathbb C,\sigma^*}$ solve
$$
\operatorname{div}\big(\mathbb C:\nabla^s u-\sigma^*\chi_\Omega\big)=0\quad\text{in }\mathcal D'(\mathbb R^3),
\qquad
u\in\dot H^1(\mathbb R^3;\mathbb R^3)
=\{u\in L^6:\nabla u\in L^2\}.
$$
Equivalently, for every smooth compactly supported vector field $\varphi$,
$$
\int_{\mathbb R^3}(\mathbb C:\nabla^s u):\nabla^s\varphi\,dx=\int_\Omega \sigma^*:\nabla^s\varphi\,dx .
$$
Coercivity and the whole-space Korn inequality give a unique finite-energy solution with this choice of representative. Inside $\Omega$, total strain $\nabla^s u$, elastic strain $\nabla^s u-\varepsilon^*$ and actual stress $\mathbb C:\nabla^s u-\sigma^*$ are uniform simultaneously.

## Statement to prove or disprove

For every admissible $(\nu,\mu,\Omega)$, is the following implication true?
$$
\left[\exists\,\sigma^*\in\mathrm{Sym}(3)\setminus\{0\},\
\exists\,\varepsilon_{\rm in}\in\mathrm{Sym}(3):
\nabla^s u_{\Omega,\mathbb C,\sigma^*}(x)=\varepsilon_{\rm in}\ \text{for a.e. }x\in\Omega\right]
\ \Longrightarrow\
\left[\exists\,x_0\in\mathbb R^3,\ A=A^\top>0:\ \Omega=x_0+AB_1(0)\right].
$$

The response $\varepsilon_{\rm in}$ is unknown. One material and one loading suffice in the premise. The conclusion requires exact equality as open sets. Translations, rotations and arbitrary positive semiaxes are allowed. Rigidity means membership in the ellipsoid family. Stiffness refers to $\mathbb C$. Uniqueness of specific semiaxes and quantitative stability are separate questions.

## Scope across sessions

The repeated-eigenvalue branch of [EL01 / R1](https://generativemechanicslab.github.io/mechanics-open-problems/#EL01) has $\sigma^*=\operatorname{diag}(k_1,k_1,k_3)$ in an eigenbasis, $k_1\ne k_3$. The axis belongs to the **eigenstress**. It imposes no shape symmetry. The cases $k_1=0$, $k_3=0$ and opposite signs are admissible. Use the dimensionless parameter
$$
c=\frac{k_1(1-2\nu)}{k_3-k_1}=\frac{\mu k_1}{(\lambda+\mu)(k_3-k_1)}\in\mathbb R .
$$
Each instance supplies exactly one fixed value. A proof must account for all values, including any covered by cited theorems, and the scalar and distinct-eigenvalue branches. [Equivalent potential formulation](knowledge/EQUIVALENCE.md) and [coverage checks](../v0.3.0/notes/song_v1.0.2.md) are optional background.

Connectedness does not require simple connectivity or a connected exterior. Any additional geometry, regularity, material, loading, matched field or neighborhood assumption must be derived, discharged or clearly reported as a restriction.

## Completion criteria

- A proof covers the entire statement. Justify the applicability of external results, including any change of domain class, physical formulation or normalization.
- A counterexample supplies at least one admissible material, nonellipsoidal domain and nonzero constant eigenstress. Establish the whole-space equation, solution class, exact whole-interior uniformity and nonellipsoidal shape. A rigorous existence construction suffices.
- Retain verifiable arguments, dependencies and, where applicable, rigorous computational error bounds. Distinguish a complete candidate from partial results, approximations and unresolved lemmas. No external review or formalization is required to begin research.
