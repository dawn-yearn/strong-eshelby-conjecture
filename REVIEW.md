# Review notes for the axisymmetric candidate

[Manuscript](AXISYMMETRIC_RIGIDITY.md) · [Scope and reproduction](README.md)

This record summarizes the internal AI-assisted readings of the argument. They found no specific unresolved gap in the restricted proof. Independent scrutiny is still needed. The six symbolic checks cover algebra in §5 only.

## The key dependency

Write $X=r^2/2$ and $t=z^2/2$. For the first grounded field $u$ put $k=u_t$ and $g=|\nabla u|^2/k$. The argument needs strict increase of $g$ with $X$ **at fixed $u$** throughout the exterior, together with a strict derivative into the exterior of $Y=-Xg_X|_u/2$ at contact. The second field is introduced only after establishing this ordering.

A reviewer can check §8 assuming that ordering, or audit §§4–6 independently of the second field. The order in one horizontal radius is the main obstacle to using this argument on an arbitrary planar projection.

## Questions for independent review

| Section | Check | Why it matters |
| --- | --- | --- |
| §2 | Does the rescaled Lipschitz graph limit justify the directional derivative maximum argument and exclude cavities? | This step must work before any smoothness of the inclusion is available. |
| §4 | Do convexity and the boundary Harnack estimates supply uniform smooth convergence in the rescaled charts, including both rims? | Openness of the sign condition requires control of derivatives up to a moving boundary. |
| §5 | Check the drift at $t=0$, the limit of $Y/X$ at $X=0$, and the first nonzero far-field coefficient in (5.9). | A lost sign at an axis or at infinity could invalidate continuation. |
| §6 | Check the thin-ring limits when $\delta/\rho$ tends to zero or to a positive number, including observation points approaching contact. | The proof needs a common tube where the barrier works uniformly. The proposed normalized coefficient is $45/8$ and the rescaled barrier limit is $-8$. |
| §7 | Check the quotient across the vertical origin and the normal derivative after the change of dimension. | The comparison uses identical boundary fluxes in two different dimensions. |
| §8 | Check the tangent variations when one point is the origin and the coefficient of $U^3$ at the boundary. | The two-point maximum and the local expansion must give opposite strict orders. |

## Computational coverage

[torus_identity.py](verification/torus_identity.py) differentiates in the physical variables through order five and eliminates higher vertical derivatives using the exterior Poisson equation for $t>0$. The six output labels are

```text
g_X True
Q True
B True
Z True
F True
Y True
```

In the script $F$ denotes the determinant quotient in §5. The omitted multiple of $X^{-2}$ solves the same linear equation by direct substitution. Extending the identities to the degenerate axes is an analytical step.

When reporting a check, please distinguish a verified calculation, an unresolved inference and a demonstrated error. A short explanation with a section or equation number is enough to start a discussion.
