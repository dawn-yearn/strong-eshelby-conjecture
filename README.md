# The Three-Dimensional Strong Eshelby Conjecture

## 2 January 2027 — Joint physical moments and high-order obstructions (v0.5.0)

Danyang Zhang | Southeast University

**[Read v0.5.0](releases/v0.5.0/README.md)** | [Research progress](releases/v0.5.0/RESEARCH_PROGRESS.md) | [Reproducibility](releases/v0.5.0/VERIFICATION.md) | [Review questions](releases/v0.5.0/REVIEW_QUESTIONS.md)

A joint finite spectral necessary condition and a two-depth growth proposition use ordinary moments of one actual domain. Exact readback of the completed high-order formal campaign records mixed coefficient sign failures, finite positive certificates and frozen extension obstructions. A common angular measure gives additional constraints and exposes a strict finite-depth resonance. The general conjecture remains open. No ongoing experiment or unverified global theorem is included.



## 1 January 2027 -- Exact computation and structural rigidity (v0.4.0)

Danyang Zhang | Southeast University

**[Read v0.4.0](releases/v0.4.0/README.md)** | [Research progress](releases/v0.4.0/RESEARCH_PROGRESS.md) | [Reproducibility](releases/v0.4.0/VERIFICATION.md) | [Open questions](releases/v0.4.0/REVIEW_QUESTIONS.md)

The new snapshot includes an integer-certified octic inverse-radius rigidity theorem at fixed loading c=1/11, partial quartic/sextic shape extensions, an enlarged candidate active-inertia criterion, conditional exterior and boundary rigidity tests, exact formal all-order cancellations and a reproducible research workflow that uses obstructions to guide new computation. The ongoing high-order inverse-response experiment and a separate unrun signed-line-primitive covariance proposal are explicitly distinguished from proved claims. **The unrestricted conjecture remains open.** Text in the v0.4.0 directory is CC BY 4.0; code there is Apache-2.0.


## 31 December 2026 — Open research snapshot v0.3.0

Danyang Zhang · Southeast University

**[Read v0.3.0](releases/v0.3.0/README.md)** · [Research progress](releases/v0.3.0/RESEARCH_PROGRESS.md) · [Review questions](releases/v0.3.0/REVIEW_QUESTIONS.md) · [Numerical and symbolic material](releases/v0.3.0/numerics/README.md) · [AI contribution and verification limits](releases/v0.3.0/AI_DISCLOSURE.md)

The snapshot contains mathematical arguments, conditional results, exact
obstructions to proposed tests, unsuccessful approaches, and reproducible
checks. Its two main candidate directions are a second-moment sufficient
criterion for rigidity without an alignment assumption at \(c\le0\), and
field matching at \(c=0\) with uniform volume isolation for nonpositive
parameters. Both have analytic dependencies identified for independent
review. It distinguishes prior work by Song and Mortazavi, and retains
negative results and numerical limitations so that readers can build on
the research without repeating the same investigations.

**The unrestricted conjecture remains open.** The candidate proofs are
not externally refereed or end-to-end formally verified. Text in the v0.3.0
directory is licensed CC BY 4.0; code there is Apache-2.0. Earlier releases
are preserved with their respective licences.

## 30 December 2026 · Two partial results for review

Danyang Zhang · Southeast University · v0.2.0

[Polynomial squared-height rigidity and an annular obstruction](submission/README.md) · [Comparison with earlier results](submission/REFERENCES.md) · [Reproduction](submission/log.md)

For one regular bounded component of a polynomial squared height, the proposed proof covers every finite degree and loading ratio. A separate family of exact first-law tori violates a proposed energy sign. The second law on these tori is unproved. Neither result resolves the unrestricted problem. Only the new submission directory carries the licenses specified there.

**Open research notes · single-loading rigidity · general 3D problem remains open**

This repository collects selected AI-assisted mathematical investigations and finite numerical experiments on the repeated-eigenvalue case of the three-dimensional strong Eshelby conjecture. It aims to make promising ideas, conditional results and documented obstacles available to other researchers, so that independent work need not repeat the same exploratory calculations.

[Research progress and source notes](RESEARCH_PROGRESS.md) · [Axisymmetric candidate manuscript](AXISYMMETRIC_RIGIDITY.md) · [Partial Lean verification](lean/)

The notes below are research in progress, not a claim that the general conjecture has been solved. We welcome independent checks, corrections and collaboration through GitHub issues or the maintainer's contact information.

## Axisymmetric candidate (26 December 2026)

**Candidate proof · Open for independent review · 26 December 2026**

[Read the manuscript](AXISYMMETRIC_RIGIDITY.md) · [Review the critical steps](REVIEW.md) · [Inspect the symbolic checks](verification/torus_identity.py)

Can a solid torus sustain uniform interior strain under a single uniform eigenstress aligned with its symmetry axis? This draft proposes a way to rule out that possibility. The argument would establish rigidity for **all loading ratios under an additional assumption of rotational symmetry**. The general three-dimensional conjecture remains open in this work.

### Proposed result

Let $\Omega$ be a nonempty bounded connected Lipschitz open set in $\mathbb R^3$. Assume it is invariant under every rotation about a line parallel to $e_3$. In an infinite homogeneous isotropic elastic medium with $\mu>0$ and $-1<\nu<1/2$, prescribe a single uniform eigenstress $\mathrm{diag}(k_1,k_1,k_3)$ with $k_1\ne k_3$. Set

$$
c=\frac{k_1(1-2\nu)}{k_3-k_1}.
$$

The proposed implication is that constant strain almost everywhere in $\Omega$ for the finite-energy solution forces $\Omega$ to be an open spheroid about that line, including the possibility of a ball. The proof allows any fixed real $c$. It does not assume that the body meets the axis.

### Relation to prior work

The notation follows [Siyuan Song's proof repository](https://github.com/ssong26/Eshelby_Conjecture). For the Lipschitz domains considered here, the two statements have different scopes.

| Work | Shape hypothesis | Loading range | Verification |
| --- | --- | --- | --- |
| [Song, Theorem 1](https://github.com/ssong26/Eshelby_Conjecture/tree/c6d8fe7143453524e768932748250a127553aaf7) | No rotational symmetry required | $c\le -1$ or $c\ge 1/2$ | Published Lean formalization |
| This draft | Rotational symmetry about a line parallel to the simple eigenstress direction | All real $c$ | AI-assisted derivation and internal checks, awaiting independent human review |

The additional range addressed here is $-1<c<1/2$ under the stated symmetry. Even an affirmative result in this class would leave general shapes in that interval to be studied. See also [Physics Commons discussion #5268](https://github.com/OpenRSI-Foundation/physics-commons/issues/5268).

### Where to start

For the central contradiction, read [§8](AXISYMMETRIC_RIGIDITY.md#8-contradiction-by-comparison-of-two-points) first. It compares two points on one level of a harmonic field. A maximum principle orders their values for a second field, while a boundary expansion gives the reverse order.

| Manuscript | Role in the argument |
| --- | --- |
| [§§1–3](AXISYMMETRIC_RIGIDITY.md#1-statement-and-reduction) | Reduce elasticity to two potential conditions, prove reflection and interval sections, and settle bodies meeting the axis. |
| [§4](AXISYMMETRIC_RIGIDITY.md#4-a-connected-smooth-family-of-toroidal-obstacles) | Embed the remaining toroidal shapes in a connected obstacle family. |
| [§§5–6](AXISYMMETRIC_RIGIDITY.md#5-ordering-on-the-exterior-levels) | Prove the proposed strict ordering by continuation from thin tori. This is the main analytical step. |
| [§§7–8](AXISYMMETRIC_RIGIDITY.md#7-what-the-second-field-requires) | Derive the second field with matching boundary flux and obtain the contradiction. |

### Reproduce the algebra

The only computational dependency beyond Python is SymPy. The script was tested with Python 3.10.20 and SymPy 1.14.0. From the repository root run

```sh
python -B verification/torus_identity.py
```

The script checks six differential identities in §5 by eliminating derivatives of the obstacle gap. Each line should end in `True`. The analytical arguments about regularity, signs and limits require separate review.

### Partial Lean verification

[Lean workbench](lean/) · [Axiom audit](lean/AXIOM_AUDIT.txt) · [CI](https://github.com/dawn-yearn/strong-eshelby-conjecture/actions/workflows/lean.yml)

The current workbench includes **38 proved Lean declarations** (including a wrapper of Song's existing outer-range result), and a precise definition of the target proposition. The all-loading axisymmetric theorem is not yet proved in Lean. The difficult obstacle/free-boundary regularity and boundary convergence steps remain open formalization obligations.

### Collaboration and AI disclosure

AI systems contributed substantially to the mathematical derivations, drafting, cross-checks and verification code. No independent human validation or end-to-end formal proof is claimed for this draft.

We welcome corrections, related references and attempts to extend the result. If you find a gap, please open an issue identifying the section, the exact inference and the missing hypothesis or counterexample. The [review notes](REVIEW.md) give short, focused questions for readers who want to check one part of the argument. Please include the revision you reviewed so others can build on your work.

