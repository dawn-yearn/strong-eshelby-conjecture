> **Release v0.3.0 note.** Review note: which relaxed (clamped) branches exist, and why the physical first law excludes them.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# What the bifurcations rule out

30 December 2026. Principal review of [the signed
branch package](signed_index.md). The clamped
equation discussed in this package comes from the aligned
positive-parameter case. It is a relaxation. For the physical
lift the extra condition \(D_i=n_i/g=aX_i\) is required on the
three vertical coordinates, with the **same** coefficient.

## Ball

I checked [the spherical proof](clamped_branch.md)
§§1–5. The layer inverse gains the derivative needed to view
the boundary gradient equation as a map back to the original
Hölder space. The factor at degree l in the linearized gradient
can be recovered by adding the interior shell coefficient
\(1/(2l+3)\) to the equilibrium correction. For the latter
the exterior equilibrium variation has coefficient
\(3r^{-l-3}\), and the radial part after integrating against
the regular interior harmonic kernel gives
\(\int_1^\infty r^{-2l-2}dr=1/(2l+1)\).
The full factor is therefore
\[
          \frac{l}{2l+3}\left(1-\frac{6\lambda}{2l+1}\right).
\]
The inverse away from the kernel follows from the compact
perturbation argument there. On the even zonal slice the
crossing is simple after fixing scale, so the analytic branch
argument works. The pullback is important. Applying the rotation
action to an arbitrary Hölder function as an analytic map would
not be justified. The finite kernel and complement construction
avoids that problem.

For an even zonal harmonic \(Y_l\) of degree \(l\ge4\) the
first variation of \(g\) is \(3(l-1)Y_l\) by differentiating
the exterior field on the moving face. Thus the first variation
of \(D_i-X_i/3\) equals minus one third the i derivative of
the homogeneous harmonic. Its nonzero degree \(l-1\) rules
out even a varying scalar a.

The odd dihedral harmonics
\(\operatorname{Re}(X_1+iX_2)^l\) are more instructive. There
the linear normal defect vanishes in every vertical coordinate.
In the order-two calculation the moving exterior source gives
the area contribution \(-3Y_l^2/2\), which must be retained.
For \(B=\Pi_{2l-4}Y_l^2\) the projections of the differentiated
solid harmonics obey \(L_0=-4B-L_1\) and
\(L_1=-4(4l-1)B/(4l+1)\) by one Laplacian and vertical
differentiation. Thus the two coefficients differing by
\(5/(2(l-2))\) give
\[
    c_{2l}L_0+c_{2l-2}L_1+(4l-6)B
      =-\left(4+\frac{10(4l-1)}{(l-2)(4l+1)}\right)B .
\]
The negative of this quantity occurs in the quotient in (7)
there. Nonvanishing follows from the twice-Laplacian test in
the same note. These branches fail the physical test at order
two. In particular a linear kernel alone is misleading.

## Long spheroid

In [the prolate proof](prolate_branch.md)
§§1–8 I checked the transformation to the symmetric pencil
and the separated crossing mechanism. The coefficient of
\(q^2\) in the volume weight determines the off-diagonal
factor \(k-\lambda I_m\). The strict comparison of the
decaying radial factors makes the \(I_m\) strictly decreasing.
At the selected crossing the surviving tail of the exact
dilation solution supplies the even kernel on the reduced space.
The corresponding odd argument uses the translation tail.
The quadratic form derivative in the coupling is strictly
negative on the crossing vector and the leading polynomial
component cannot be canceled by a change of ellipsoid.
The same moving-face normal constraint excludes the branches.

The \(N\to\infty\) scaling \(\lambda\sim1/(4\log N)\)
matters because the obstruction persists even at arbitrarily
small positive coupling. The two reported ratios
\(-Q_1/(\lambda\eta)\to13/4,5/2\) indicate that one cannot
discard the linear dependence on the normalized capacity
\(\eta\) in a uniform sign argument for the **relaxation**.
This says nothing adverse about the full physical conjecture.

In [the general pencil](ellipsoid_pencil.md)
I checked the initial polynomial cancellations, the logic of
the compatibility reduction and the distinction between
unrestricted modes and tangent modes satisfying the physical
law. I have not independently reproduced all estimates in
§§10–12, in particular the asymptotic lower bound at fixed
zonal degree and the logarithmic correction. Keep these as
provisional specialized results. The five local
checks test coefficients
and finite truncations. They cannot certify the claimed
infinite-dimensional lower bound, uniformly growing degree or
nonlinear control on rods. No global result in this folder
depends on these last estimates.
