# Polynomial squared heights and a first-law obstruction in the strong Eshelby problem

Danyang Zhang · Southeast University · v0.2.0 · research cutoff 30 December 2026, 14:45 UTC
Two partial results submitted for mathematical review. The unrestricted three-dimensional conjecture remains open.

## Physical scope

Use a nonempty bounded connected Lipschitz open inclusion in a homogeneous infinite isotropic solid with perfect bonding, the same moduli throughout, $\mu>0$, $3\lambda+2\mu>0$, no body force or remote load. Take one nonzero constant transformation stress $\operatorname{diag}(k,k,l)$, $l\ne k$, in the loading frame. Singular stresses are allowed. For the decaying finite-energy displacement, uniform symmetric gradient in the inclusion is equivalent to the two interior laws below. See the [derivation](knowledge/EQUIVALENCE.md) and [problem and references](REFERENCES.md).

Write $N=-|\cdot|^{-1}*\chi_\Omega/(4\pi)$ and $H=-|\cdot|*\chi_\Omega/(8\pi)$. Put $c=k(1-2\nu)/(l-k)$, $\nu=\lambda/[2(\lambda+\mu)]$. Both fields must come from the same indicator for one fixed loading.

## A. Rigidity for a regular component of a polynomial squared height

Let $P$ be a real polynomial on the horizontal plane of arbitrary finite degree. Let $D$ be **one bounded connected component** of $\{P>0\}$ with smooth boundary and $\nabla P\ne0$ on that boundary. In the loading frame, after translation, assume
$$
\Omega=\{(p,z):p\in D,\quad z^2<P(p)\}.
$$
If $N_z$ is affine and $H_{zz}-cN$ has degree at most two throughout $\Omega$, the proposed theorem gives an ellipsoid for every real $c$. No bound on the top multiplicities is assumed. For an ellipsoid in these coordinates the polynomial itself agrees with a quadratic on an open set, hence globally. The hypotheses already impose centered sections and a regular fold. Neither follows here from arbitrary loading data.

**Proof route.** Read the [guide](research/20261230_hyper/POLYNOMIAL_GUIDE.md), [theorem](research/20261230_hyper/POLYNOMIAL_PRESSURE.md) and [audit with essential qualifications](research/20261230_periodcheck/REVIEW.md) together. The audit takes precedence over preliminary alternatives in the notes.

1. Boundedness settles degree at most two. The real first-exit argument treats cubics. For $d\ge4$ with leading multiplicities at most $2(d-1)/3$, the axial period is positive and constant but its compact transport decays.
2. Otherwise one real direction has high multiplicity. The conjugate isotropic multiplicities satisfy $m_0<(d+2)/6<2(d-1)/5$, including zero. Use the high derivative argument also for absent isotropic roots. The compact fibers and odd restriction in audit §2 matter. The argument does not assume semisimplicity on arbitrary punctured fibers.
3. The transverse period has an entire extension. The transport uses frozen initial weights, with separate cutoff subtractions in degrees five and eight. Uniform decay on large circles contradicts the positive value at the origin. In the remaining affine-derivative exception use only the translation conclusion in audit §5 under **both marked laws**. An arbitrary roof with an affine directional derivative is insufficient.

The shorter two-mark variant, rational roofs, implicit surfaces and low-degree extensions outside this theorem are excluded. Auxiliary historical notes are included for the cited steps only.

## B. A strict failure of a first-law inequality

For each fixed $s>0$, put $a=1/(1+s)$. For every sufficiently large $R$ the [construction](research/20261230_principal/annular_gap.md) gives a connected analytic solid torus with $N_z=az$ throughout. With $T=\partial_{zz}\Delta^{-1}$ on the whole space and $P_T=\langle\chi_\Omega,T^2\chi_\Omega\rangle/|\Omega|$,
$$
a+a^2-2P_T=-\frac{s^2}{8(1+s)}\,\frac{\log R}{R^2}+O_s(R^{-2})<0.
$$
This disproves nonnegativity from the first law alone. The torus is not shown to satisfy the second law. Here $P_T$ is a volume average, unrelated to the polynomial in A. The large-radius threshold can depend on $s$.

The analytic meridian equation keeps the response fixed. In the [sign check](research/20261230_roots/ANNULAR_AUDIT.md), the direct logarithmic coefficient in $2P_T-a$ is $s/8$ and the shape correction is $-as/8$. Their sum is positive. Subtracting from $a^2$ reverses its sign. Numerical ring experiments motivated this question but supply no premise.

## Evidence and reuse

The derivations, proof searches, code, drafting and separate internal checks were substantially AI-generated with OpenAI Codex agents. Separate checks can share assumptions. No independent human review, complete Lean verification or platform acceptance of this work is claimed. See [log](log.md), [replay](check_output.txt) and [sources](REFERENCES.md). The proof notes use TeX syntax. Read the source when a renderer omits an equation.

This package alone uses [CC BY 4.0 for original text](LICENSE-text.txt) and [Apache-2.0 for code](LICENSE-code.txt). Cite Danyang Zhang, title above, version and immutable revision. External works retain their own terms.
