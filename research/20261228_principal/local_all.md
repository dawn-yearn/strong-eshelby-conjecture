# Isolation of every nondegenerate ellipsoid for every single loading

> Selected AI-assisted working note. Not an independently verified proof. Unreleased dependencies are explicitly marked; the selection is not a complete proof archive. Original source SHA-256: `2486AA908507139350F4A6451D437F8AC4B565DB6B9B7705B442C92BDEA7EED2` (before public link formatting).

28 December 2026. Principal synthesis. This is a candidate theorem, conditional on the indicated project proofs and exact polynomial sign computations surviving review. It is a local statement in the topology of probability measures. It leaves the original global problem open.

## Statement

Let $\Omega$ be a solution of the repeated-eigenvalue problem in [the project normalization](../../knowledge/EQUIVALENCE.md), centered and scaled so $T=5\Sigma$ has trace three, where $\Sigma$ is its covariance matrix for uniform probability. Write $E=T^{1/2}B_1$, and write $\rho_D$ for uniform probability on $D$. For each $\kappa<\infty$ there is a number $\delta>0$ depending only on $\kappa$ such that
$$
 \operatorname{cond}(T)\le\kappa\quad\Longrightarrow\quad
 \Omega=E\quad\text{or}\quad W_1(\rho_\Omega,\rho_E)\ge\delta .
$$
The constants do not depend on the direction, the load parameter, any assumed graph bounds, or a common Lipschitz character. Here ellipticity of the matrix in the material law is as in [the goal](../../RESEARCH_PROGRESS.md). No quantitative value for the separation is claimed.

## Proof by assembly

Suppose there is a sequence of nonellipsoids with bounded condition number and vanishing distance. Take a subsequence with $T\to T_*>0$, with directions $e\to e_*$, and with parameters $c\to c_*$ in $[-1,1/2]$ by the chord exclusion *(unreleased working reference: `research/20261226_principal/chords.md`)*. The probability measures converge weakly to the uniform probability of $E_*=T_*^{1/2}B_1$. If $c_*\le0$, the through-zero theorem *(unreleased working reference: `research/20261227_principal/positive_annulus.md`)* already rules this out. Thus we may take $c_*>0$.

Sections 1–3 and 5 of the annular trace proof *(unreleased working reference: `research/20261228_independent/ANNULAR_TRACE.md`)* apply at this limit. In brief, the clamped nondegeneracy excludes interior holes, and the exterior vector discrepancy of the limiting ellipsoid excludes escaping arms by connectedness. The trace of the radial interaction fixes the limiting norm of the projected signed layers. This yields a nonzero $L^2$ spherical perturbation supported on degrees $j\ge3$ that satisfies the two parameter-independent angular tests degree by degree. It also identifies the quadratic moment of the signed layers, needed below in the sectoral case. This step is critical for a sequence without a common boundary chart.

* At a triaxial limiting ellipsoid the principal-plane cases *(unreleased working reference: `research/20261228_independent/FOUR_POINT.md`)*, including the dependencies in its first two paragraphs, exhaust all directions having a zero principal component. For all three components nonzero use paired residues *(unreleased working reference: `research/20261227_principal/paired_residues.md`)* in degrees $j\ge7$, and the finite determinant certificate *(unreleased working reference: `research/20261228_independent/HIGHER_OBLIQUE.md`)* for $3\le j\le6$. Thus all degrees vanish.
* At a nonspherical spheroid and nonaxial direction use the tilted spheroid argument *(unreleased working reference: `research/20261226_bifurcation/tilted_spheroid.md`)*. At an axial spheroid, including a sphere with any axis, the two tests can leave sectoral harmonics. Section 4 of the trace proof applies the fourth-degree zonal condition to the limiting squared density. Its strict and common sign on each nonzero sectoral degree contradicts that condition.

Every limit leads to a contradiction. This proves the stated uniform conclusion given the inputs. By equivalence of the mechanical formulations and the results for the scalar and distinct-eigenvalue cases recorded in the project, the same alternative then holds for the original single-loading setting.

## Evidence and remaining review

See principal checks *(unreleased working reference: `research/20261228_principal/oblique_review.md`)* and reproduction and bounds *(unreleased working reference: `research/20261228_independent/HIGHER_OBLIQUE.md`)*. The degree-six balanced run *(unreleased working reference: `research/20261228_independent/higher_degree6_balanced.log`)* finished with 105 mass nodes, 49,269,787 strict interior lower bounds, 264,347 covered negatives and zero errors. Its SHA-256 at my inspection was 11AA2C2C9B368FBB2A63594A4894B694061A4EB5D0B9A491E760EA8DC9225036. I inspected the terminal counts, and the operator reported exit status zero. My comparison with direct moments is a numerical diagnostic. The sign claim relies on the exact computation with assertions enabled. An independent implementation and a consolidated audit of the longer pre-existing angular and zero-parameter proofs would be valuable before publication.

The theorem gives no route by itself from a general nonellipsoid to a nearby one, and its constant may deteriorate without bound as the smallest normalized inertia goes to zero. A global proof has to eliminate distant solutions too.
