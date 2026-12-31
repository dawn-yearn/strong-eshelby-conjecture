> **Release v0.3.0 note.** Scope audit of the published theorem (external work; not new in v0.3.0).
>
> Source: `knowledge/SONG.md` (see [SOURCES.md](../SOURCES.md)). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# Song v1.0.2 and the project statement

Scope audit on 2026-12-26. [Repository](https://github.com/ssong26/Eshelby_Conjecture) · [pinned revision](https://github.com/ssong26/Eshelby_Conjecture/tree/c6d8fe7143453524e768932748250a127553aaf7) · [Physics Commons submission of 23 December](https://github.com/OpenRSI-Foundation/physics-commons/issues/5268). The submission date and the version of the archived sources are separate facts.

## Theorem 1 in the shared notation

In §2, pp. 2–3, use one material and one eigenstress $\sigma^*=\operatorname{diag}(k_1,k_1,k_3)$, $k_3\ne k_1$. Put
$$
\nu=\frac{\lambda}{2(\lambda+\mu)},\quad
-1<\nu<1/2,\quad
\boxed{c=\frac{k_1(1-2\nu)}{k_3-k_1}=\frac{\mu k_1}{(\lambda+\mu)(k_3-k_1)}} .
$$
Since $\lambda+\mu>\mu/3>0$, all denominators are legitimate. Conversely $\lambda=2\mu\nu/(1-2\nu)$ gives the same physical range.

| Song and current project | Legacy $\beta=2c$ | Scope of Theorem 1 |
|---|---|---|
| $c\le -1$ | $\beta\le -2$ | Global in shape |
| $-1<c<1/2$ | $-2<\beta<1$ | Outside this theorem |
| $c\ge 1/2$ | $\beta\ge 1$ | Global in shape |

For $k_1\ne0$ the two covered intervals together are $2\nu\le k_3/k_1\le 3-4\nu$, with $k_3/k_1=1$ excluded. The quotient cannot be used when $k_1=0$. A uniaxial eigenstress has $k_1=0$ and $c=0$. A nonzero trace-free eigenstress with $k_3=-2k_1$ has $c=-(1-2\nu)/3\in(-1,0)$. Both examples are outside the theorem for every admissible material. These are examples of scope, with no priority attached.

The theorem assumes a nonempty bounded connected open set. It obtains containment in an open ellipsoid and a null difference. If $\Omega=\operatorname{int}\overline{\Omega}$, it obtains equality. Indeed, the null difference implies that no open ball in the ellipsoid can miss $\Omega$, giving identical closures. Lipschitz domains are regular open by their local one-sided graph representation. Thus the conclusion is exact for GOAL. No convexity, proximity, second material, second load, axis alignment or matching ellipsoid is assumed.

## Potential normalization and the sign test

Use the [operators of §3](equivalent_formulation.md). The vector field $B\rho=\nabla K\rho-F\rho\,e_3$ has divergence $-c\rho$ and convolution kernel
$$
\mathbf b(z)=\frac{z}{8\pi|z|^3}\left(1-2c-3t\right),\qquad t=z_3^2/|z|^2 .
$$

At the contact points of the minimum-volume enclosing ellipsoid $E$, §5, equation (6), p. 7, uses $\rho=\chi_E-\chi_\Omega$. The contact moments turn a weighted sum of normal components of the affine field difference into a trace, which vanishes by the divergence identity. For interior points of the difference set, each normal factor is strictly positive. The angular factor ranges from $-2-2c$ to $1-2c$. A fixed sign yields a contradiction to positive difference volume. At $c=-1$ the kernel vanishes only along the axial line through each contact, and at $c=1/2$ only on the transverse plane. Both have zero volume. For $-1<c<1/2$ the angular factor changes sign at $t=(1-2c)/3$, allowing cancellation. Section 6 explains the limit of this argument. Failure of this sign test supplies no counterexample.

## Formal statement and limits of verification

TeX · PDF · Rigidity.lean · source archive.

- `WholeV4.paper` quantifies openness, boundedness, preconnectedness, nonemptiness, material parameters, the loading and the disjunction on $c$. `axisymStress` uses the third coordinate as the simple axis. Orthogonal changes of basis preserve this isotropic problem.
- `Grad` is a matrix of $L^2$ fields. The theorem takes componentwise weak derivatives tested on compactly supported Schwartz functions, weak equilibrium, and a.e. constant symmetric gradient on the restricted volume. The project solution supplies these tests by using one vector component at a time. Its $L^6$ displacement is locally integrable, so all compactly supported pairings are defined. The Lean statement uses gradient uniqueness and has no separate $u\in L^6$ premise. The direction needed here is from the project hypotheses to the formal hypotheses.
- `JohnV4.openQuad` uses a positive definite quadratic form. The regular-open implication suffices, independently of the library's choice of chart predicate.
- The [repository](https://github.com/ssong26/Eshelby_Conjecture#verification) reports successful builds and standard axioms. The local audit checked the theorem statement, relevant definitions, source agreement and algebra. It did not replay Lean, independently validate imported libraries, or establish a complete proof of the full conjecture. A source-level check cannot substitute for a kernel run.

**Implication for completion.** With the cited theorem applicable, a proof for the entire open interval, the two outer ranges by citation, and the other spectral cases would cover the conjecture. One admissible counterexample suffices to disprove it. The stated interval describes this theorem's coverage, without prescribing a method or certifying that every subcase there is open.
