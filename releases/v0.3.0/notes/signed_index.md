> **Release v0.3.0 note.** Index note of the relaxed-branch package.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# Signed aligned sector and the relaxed clamped problem

30 December 2026. This indexes the finite comparison, dipole,
branch and linearization work in this folder. It does not
replace the principal's project state.

## Scope

The global result uses the aligned reduction \(N_z=az\),
\(0<c<1/2\), the positive Newtonian kernel \(G_5\), unit
equilibrium \(u\), and \(N_K=-G_5*\chi_K,\ J_K=-2G_5*u\).
The five-dimensional relaxed equation requires
\(\nabla(\tfrac12 X^\top QX-N_K+\lambda J_K)=0\) in \(K\).
The physical lift also requires \(D_i=n_i/g=aX_i\) for
three vertical coordinates, where \(g\) is the equilibrium
charge density. The global physical conclusion below uses
both conditions. The nonellipsoidal bifurcations satisfy only
the relaxed equation. The remaining physical signs, general
tilt and the full question are unresolved by
these results.

## Results and dependencies

1. [FINITE](finite_parameter_pencil.md) §§1–12 give counterexamples to a
   comparison on **trial conductors** using only scalar
   constraints. Sections 13–14 reduce the positive pressure
   case of the clamped equation to the strict inequality
   \(T:A+\operatorname{tr} W^2>2V^2\). The
   [dipole proof](coordinate_energy_inequality.md) and the
   [principal's coordinate argument](../proofs/aligned_positive_sector.md)
   prove the needed estimate.
2. [SHIFTED_DIPOLE](shifted_dipole.md) §§2–4 audit the
   inequality and develop a level-dependent shift. Section 6
   uses a centered pair measure, Jensen and isocapacity.
   With \(K\) inside a ball of radius \(R\) and
   \(\eta=\operatorname{cap}(K)/(3|\mathbb S^4|R^3)\), it
   suffices to have \(Q_i\ge-\lambda\max\{\eta^2/64,
   \eta/(320+81\eta)\}\) on the active axes only.
   The [physical corollary](../proofs/aligned_shifted_hessian.md)
   includes \(\lambda_{\max}(\mathsf C_h)\le
   (1-2c)|\Omega|/(2688\pi R^3)\), with
   \(\mathsf C=D^2(H_{zz}-cN)|_\Omega\).
   The passage to initially Lipschitz domains uses the
   regularity inputs in the principal's note.
3. [CLAMPED_BRANCH](clamped_branch.md) §§2–3 justify analytic
   shape dependence of the moving gradient trace and identify
   every spherical kernel. Sections 4–5 exclude the extra
   vertical identity for these relaxed branches, at second
   order for the odd dihedral horizontal branches.
4. [PROLATE_BRANCH](prolate_branch.md) §§2–4 give the
   nonspherical analytic proof. Sections 5–8 construct actual
   strictly convex, nonellipsoidal clamped branches with just
   one negative entry, at arbitrarily small \(\lambda>0\).
   Along sequences on the even and odd branches
   \(-Q_1/(\lambda\eta)\to13/4,\ 5/2\), respectively.
   Section 9 excludes all hidden kernels using a transverse
   Hardy estimate. This fixes the order in \(\eta\) of a
   possible sign theorem based solely on the relaxed equation.
5. [ELLIPSOID_PENCIL](ellipsoid_pencil.md) §§1–3 show that
   the linearized operator preserves weighted polynomial
   degrees on any ellipsoid in dimension five. Sections 4–7
   give the axial spectrum and an independent linear
   compatibility test on nonspherical horizontal spheroids.
   The note uses the shape derivative of the prolate note
   and its Hardy estimate.

## Long rods

For axes \((N,1,1,1,1)\), take \(P=w f\) with
\(w=g^{-2}\), \(f=g\) times the normal speed. The norm uses
\(d\mu/w\), where \(d\mu=g\,dS\). Let \(\mathcal H\) be
the exterior harmonic extension and
\(\mathcal T=2\mathcal H^*\mathcal H w^{-1}\), with the
adjoint taken before reweighting, in \(d\mu\).
Measure the relative error by the distance of
\((I-\lambda\mathcal T)P\) to degree at most two divided
by the same distance for \(P\). This specifies the
preconditioning and removes ellipsoidal tangents.

[ELLIPSOID_PENCIL](ellipsoid_pencil.md) §8 treats perturbations
with planar harmonic \(S P\) modulo quadratics. Section 10
transfers the **physical linearized first law** to this
condition on \(S(I+a\mathcal T)P\) and gives the explicit
bound (15) when \(c>1/(6-N^{-2})\). Section 11 proves
that for fixed \(m\ge3\) at the \(m\)-th zonal crossing the
infimum over first-law tangents is asymptotic to
\[
    \frac{\sqrt{(m-1)m(m+1)(m+2)}}{2}\frac{\log N}{N^2}.
\]
The same result holds with \(\dot a=0\). Formula (19) covers
nearby loads and §12 gives the logarithmic corrections.
These results concern **infinitesimal** perturbations in the
stated norm. They do not estimate the nonlinear remainder on
degenerating bodies or treat growing resonant degrees.

## Reproduction

The local run log records interpreter,
versions, script hashes, outputs and one quadrature comparison.
From the project root, use the existing environment with
the following PowerShell settings and each script below.

(The local run commands are omitted; the assertions checked by each script are listed in the table below.)

| Script | What was checked |
|---|---|
| check_clamped_branch.py | Exact rational second-order quotients for odd degrees 3 through 13 |
| check_prolate_branch.py | Independent crossing formulas agree to relative error below \(5\cdot10^{-10}\) for six axes |
| check_ellipsoid_pencil.py | All angular types through degree six for seven axes, maximum tested relative row error below \(6\cdot10^{-8}\) |
| check_rod_transfer.py | The meridional 3D single layer independently recovers the prescribed planar quartic to relative error below \(2\cdot10^{-11}\) |
| check_rod_minimum.py | Truncated real planar basis through degree ten, exact and detuned comparisons for target degrees 3–6. Ratios to (24) lie between 0.993 and 1.001 at \(N=100,10^3,10^4,10^5\). The maximum change on reducing quadratures was below \(4.1\cdot10^{-5}\) |

These computations check algebra and give finite numerical
probes. The infimum lower bound and all-degree claims use the
analytic proofs. The earlier scratch file
finite_modes.py is exploratory and plays
no role in them.
