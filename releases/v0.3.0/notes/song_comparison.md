> **Release v0.3.0 note.** Comparison with Song's open-range note v1.0.0 (source hashes, argument map, differences).
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# Independent comparison with Song, open range v1.0.0

30 December 2026. I read the archived TeX
against the [published source](https://github.com/ssong26/Eshelby_Open_Range/blob/v1.0.0/paper/Eshelby_Open_Range.tex)
and the [submission](https://github.com/OpenRSI-Foundation/physics-commons/issues/15357).
At the check the issue was open with needs-review, no-checker and
type:solution and a single automatic response. I used the GitHub
connector for live content. The local source has the same Git blob
7d0f53c753b2eea43afd8c0a3d10b1d7da68ff5e. The TeX and PDF matched
the entries of the tag archive
byte for byte. The archive integrity check passed with 85 entries,
including 66 Lean sources. I did not compile the Lean development.
These checks identify the material and carry no claim of formal
verification here.

| File | SHA-256 |
| --- | --- |
| TeX | 9B0FAB14A93022FB8EA662E90468608F7A8989BBF1245C3B74FF1818E24A521D |
| PDF | C0CB36049517C991AD261DA089CF48E10A8E90BCC3B6ECAD62EF192677996FE3 |
| Archive | 3C8AE1CF5D980131B10AB147E08C32F31D923E5D7FC733874537B4447605F206 |

## 1. Contact and volume

For a least-volume enclosing ellipsoid with squared axes G, unit ball
contacts \(q_i\), interior point v in the same chart and weights of
sum one, the contact equations are centered and isotropic with moment
\(I/3\). Put \(b_i=1-q_i\cdot v\),
\(R_i=|G^{1/2}(q_i-v)|\), with horizontal and axial distances
\(\rho_i,z_i\). For each body the vector field
\(\nabla K\chi-eF\chi\) is affine inside and its linear part has
trace \(-c\). The difference at contacts thus has zero weighted
normal sum by the two contact moments. Its kernel evaluated on
\(r=p_i-y\) is \((1-2c-3t_i)r/(8\pi R_i^3)\), \(t_i=z_i^2/R_i^2\).
Indeed the subtracted \(eF\) cancels the axial numerator derivative.
This gives the gap identity of the paper.
Since \(b_i\ge |q_i-v|^2/2\), Jensen in each right singular
direction of the projected square root gives the weighted lower
bounds \(g/18,G_{33}/18\) for \(b_i\rho_i^2,b_i z_i^2\),
where \(g=\operatorname{tr}G-G_{33}\).

I obtain the radial bound
\[
 |E\setminus\Omega|\le(2/3)\vartheta
                [2d/(s\beta)]^{3/2}.
\]
Here \(s\) is the minor radius and \(\ell\) the major diameter.
For the first choice \(d=2(1+c)/3,\ \beta=g/(36\ell^5)\),
\(\vartheta=4\pi d\). For the second choice \(d=(1-2c)/3\),
replace g with \(G_{33}\) and take \(\vartheta=2\pi\sqrt{2d}\).
The factor one half in the angular bounds uses the support plane
through the contact to cut a centrally symmetric set of directions.
The radial maximization integrates
\((d/s-\beta R^2/2)_+\), having reserved \(\beta/2\) on the
gap. For \(D=\operatorname{diam}\Omega,\ v_0=|\Omega|\),
\(\ell\le\sqrt3D,\ s\ge v_0/(\pi D^2),\
g\ge\sqrt3 v_0/(\pi D)\) give the respective factors
\(9\pi^2D^8/v_0^2,\ 9\sqrt3\pi^3 D^{11}/v_0^3\).
This reproduces both constants and exponents \(12,33/2\) in 1.1.
It needs no uniform boundary regularity.
The [earlier endpoint proof](endpoint_gap.md)
uses covariance matching and different discrepancies. In particular
one cannot silently use its ellipsoid as a containing ellipsoid.

## 2. Matching and focal rigidity

With our signs \(w=-V,\ T=-K/|c|,\ \Theta=\Phi/|c|\) at negative
load. The first law gives the exterior sign of the axial derivative
and \(\Delta\Theta=1+P/|c|\ge1\). The blowup step for the upper
growth uses the fact that vanishing of the limiting field forces a
constant limiting density by the elliptic equation with operator
\(|c|\Delta+\partial_{ee}\). A ball with small exterior volume alone
would not give an interior ball condition on the original set.
The nondegeneracy argument for a positive exterior value uses the
clamped trace and the subharmonic comparison on its positive set.

I checked that the minimization of the reciprocal support integral
in Lemma 5.1 determines the shape and a positive density, with
the constant and linear terms fixing the remaining scale and center.
At negative load a null direction makes the one-sided derivative
minus infinity. Theorem 1.4 uses the matched quadratic, confocal
mean and the closed focal set in the closure of the body. It does
not assume pointwise nonnegativity of the body's field everywhere.
The sections on the kernel and on confocal means are essential.
Our [earlier focal note](focal_covariance.md) uses
a covariance ellipsoid. The sweep
treated a tangent condition without this general existence theorem.
Smaller focal tests and
deformed tests must be checked
with their own matching hypotheses. Matching the pressure Hessian
in the [positive lift](two_contacts.md)
is a different problem in a different dimension.

For Theorem 1.2 scale to unit volume, with relative volume difference
\(\eta\) and diameter A. The minor radius is at least a numerical
multiple of \(A^{-2}\). The depth estimate \(O_c(\eta^{3/10})\),
relative shape perturbation \(O_c(A^4\eta^{2/3})\) and center error
\(O_c(A^5\eta^{2/3})\) all fit within the focal margin of order
\(s^2/a\gtrsim A^{-5}\) when \(\eta\le\kappa(c)A^{-18}\).
In particular the first exponent gives \(A^{-5.4}\).
At the negative endpoint the constants are uniform on a fixed
compact negative interval. Combining the two exponents gives
\((12+18)2/5=12\) for Theorem 1.3. None of these steps supplies
a uniform enclosure of the focal set away from the endpoint.

## 3. What changes in the present work

The [zero matching and uniform isolation proof](../proofs/field_matching_zero.md)
keeps the second-field construction. It removes the lost coefficient
at zero using a strictly positive whole-space quadratic form applied
to \((b\cdot x)\chi_\Omega\) for a horizontal null direction b.
The second law alone gives the necessary strict inequality
\(2Q_{bb}<\operatorname{tr}Q\) at a horizontal eigenvector at
zero. The first law returns in the exterior and filling steps.
Together with [exterior escape](exterior_escape.md) this
gives isolation for \(c\le0\) at arbitrary tilt with threshold
\(\epsilon(s/a)^5\), in particular \(\epsilon' A^{-15}\).

I checked the [independent field audit](field_match_audit.md)
and its stronger thresholds. For extreme and middle radii
\(a\ge b\ge s\) the absolute volume criterion there is
\(\epsilon s^6/a^3\). For nesting in either direction a sufficient
relative threshold is \(\epsilon(b/a)(s/a)^3\), improved to
\(\epsilon(s/a)^3\) when \(c\le-1/2\). With the reference inside
the body one only needs shape stability. The reverse inclusion
uses positivity on the missing part and an exterior ball displaced
off the axial line.

The [overlap argument](song_overlap.md)
then uses the same contact moments and an additional local bound
on missing mass. With \(a=1\) it gives
\[
 |E\setminus\Omega|\lesssim \delta^4/(s^2 b g^2),\qquad
 \delta=2(1+c)/3.
\]
I checked the deep absorption, the dyadic use of the mass bound
for shallow angles, and the ball near the opposite end of the
chord for larger angles, including the cancellation
\(A_0/(R_*K_0^2)=1/2\) in its notation. Division by \(bs\) and
the nested threshold give rigidity for
\(0<1+c\le\epsilon s^{3/2}b^{1/2}\sqrt g\), hence for
\(0<1+c\le\epsilon'\Lambda^{-9/2}\).
The implication depends on the cited exterior and field results.
It is useful as a relatively direct quantitative route. Compare
the much longer [negative reduction](negative_reduction.md)
before making claims on the largest interval covered. The new
arguments still do not settle the original conjecture.
