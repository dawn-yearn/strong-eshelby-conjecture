# A strictly subharmonic covariance on the common interior

Principal, 1 January 2027. The result is an interior identity for
one charge. It makes no claim about the sign of a missing boundary
comparison. Use the metric and powers of distance from the
trapezoid representation (working reference not included: research/20261230_principal/trapezoid.md).

## 1. Variance after subtracting the mean

Suppose a positive finite measure \(\mu\) with compact support in
\(\mathbb R^n,\ n\ge3\) has constant Newtonian potential in an open
region K disjoint from its support. At \(X\in K\) put
\[
 d=Y-X,\qquad
 d\zeta_X(Y)=\frac{|d|^{-n}}{|\mathbb S^{n-1}|}\,d\mu(Y),\quad
 T=(\int d\zeta_X)^{-1}.
\]
For any real vector boundary data \(b\in L^2(\mu)\) let
\[
 m=T\int b\,d\zeta_X,\qquad
 V_b=\int (b-m)(b-m)^T\,d\zeta_X .
\]
Use the unnormalized minimum, so the mass of the integrating
measure is \(1/T\). In the interior,
\[
 \boxed{\quad
 \Delta V_b=2n\int
 [b(Y)-m(X)-Dm(X)d]^{\otimes2}|d|^{-2}d\zeta_X .\quad}         \tag{1}
\]
For any row vector z the associated scalar Laplacian vanishes
at one point iff zb is affine in Y almost everywhere on the
support. In this event it vanishes everywhere. Thus the nullspace
does not depend on the receiver. The identity can be viewed as
the error left by the best fit of the first derivative using
the weight \(|d|^{-2}d\zeta_X\) and fixed intercept m.

Here is a direct proof. The first two derivatives of the constant
potential give
\[
    \int d\,d\zeta_X=0,\qquad
    n\int dd^T|d|^{-2}d\zeta_X=I/T.
\]
The constant m minimizes the variance at X. For a scalar smooth
receiver field v, ordinary differentiation gives
\[
 \Delta\int (b-v)^2d\zeta_X =
  2n\int (b-v-Dv\,d)^2|d|^{-2}d\zeta_X
               -2(\Delta v)(m-v)/T.
\]
Indeed \(\Delta_X |d|^{-n}=2n|d|^{-n-2}\) and the mixed term is
\(-4n\int (b-v)Dv\,d\,|d|^{-2}d\zeta_X\). Choose \(v=m\)
and polarize. Differentiating the mean gives
\[
 Dm=nT\int (b-m)d^T |d|^{-2}d\zeta_X .
\]
This proves the least-squares assertion for the derivative.
Affine data have their ordinary affine extension as mean. Any
zero square forces agreement with one affine function by positivity.

An affine addition \(LY+c\) to b changes V by a harmonic matrix.
Indeed the residual in (1) is unchanged. Explicitly
\(\int (b-m)d^T d\zeta_X=D_X S[b]\), with S the positive
Newtonian layer against \(\mu\), and
\(\int dd^T d\zeta_X=D_X S[Y]\). Both are harmonic. This also
shows why regression removing an X-dependent best **affine**
fit from V need not retain subharmonicity.

## 2. Normal data and a test at one point

If \(\mu=h\,dS\) with \(h>0\) continuous on the regular boundary
of a bounded connected solid, let \(b(Y)=\nu_Y/h_Y\). Vanishing of
\(\Delta\operatorname{tr} V_b\) at **one interior point** suffices
to prove the solid is an ellipsoid. Indeed it gives \(b=LY+c\)
on the whole boundary. Its mean against \(\mu\) is zero by the
divergence theorem. Its first moment is \(|K|I\), so L is
positive definite symmetric by the centered inertia of \(\mu\).
The boundary normal then coincides with the gradient direction of
a positive definite quadratic with center the charge centroid.
On each compact smooth boundary component this quadratic is
constant and hence the component is its full level surface by
openness and closedness. All normals point away from the common
center, so inner components are impossible. The converse here
requires the affine normal quotient, as holds for ellipsoidal
equilibrium charges.

## 3. The two physical lifts

Use a smooth reflected body with base D, radius \(R(p)=\sqrt{2S(p)}\),
outward normal \(h(-\nabla S,y)\) on the two lifted faces in
dimensions \(n=5,7\), and common grounded potentials with outward
derivative h. Thus \(h=(2S+|\nabla S|^2)^{-1/2}\), and the two
measures \(h\,dS_n\) have constant potentials a and b respectively.
In this section b denotes that constant. Use
\(\ell=p+\nabla S\) as two-vector data. Subtracting the position
and changing sign reduces the preceding scalar rigidity test
exactly to this choice. In either lift the matrix
\(\Delta V_\ell\) is positive definite for every nonellipsoid.
Indeed a zero direction would make a directional derivative of
S affine. The ridge test (working reference not included: research/20261227_disproof/RIDGE.md)
applies under these hypotheses.

There is only **one** mean \(m_\ell(p,r)\) in the two lifts. In the
notation of the logarithmic lift (working reference not included: research/20261230_principal/lift_flux.md),
take \(u_n=-F_n\) (the finite part exterior integral). Then
\[
  \int (\nu/h)d\zeta_X=\nabla u_n,\quad
        m_\ell=p-T\nabla_p u_n,\quad T^{-1}=\partial_r u_n/r .
\]
The first equality follows by translation of the exterior
integral and the third by its vertical component and the zero
first moment of d. The lift formula makes \(u_7-u_5\) constant
in the solid, so both T and the horizontal mean agree.

Set \(q=|y|^2/2\). For **any** boundary function B of p,
writing \(S_n\) for the corresponding layer, one has
\[
 \int B\,d\zeta^{(5)}_X-\int B\,d\zeta^{(7)}_X
                     =-\partial_q S_5 B(X).                   \tag{2}
\]
This follows by differentiating the kernel and integrating the
term with \(y\cdot y'/|y|^2\) by parts in the vertical cosine as
in the logarithmic lift. The same statement holds for any
adjacent radial lifts. Consequently
\[
 V_{\ell,5}-V_{\ell,7}=-\partial_q S_5(\ell\ell^T)
                    = S_7\Gamma(\ell,\ell),
 \qquad \Delta_7(V_{\ell,5}-V_{\ell,7})=0 .                     \tag{3}
\]
For the middle identification use [the differentiated-layer
identity](../../20261227_principal/paired_squares.md) and
\(\mathcal L\ell=0\) in its notation. The first equality and the
last harmonicity need no exterior trace calculus.
In particular the difference is positive semidefinite by the
positive jump kernel. Its trace is
\(S_7[-\Delta S-2+(3a-1)/b]\), by
the scalar formula (working reference not included: research/20261229_principal/trace_covariance.md).
If \(\Delta S\) is constant, the traced variances differ only by
a constant. The homogeneous Dirichlet boundary value needed to
deduce constancy of either variance is not supplied by (3).
