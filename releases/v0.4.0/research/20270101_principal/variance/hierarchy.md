# Positive Taylor pairings of every order and a boundary obstruction

Principal, 1 January 2027. This extends the [sweepcheck chord
identity](../../20270101_sweepcheck/CHORD.md) and the branch's
second-order holomorphic argument. The scalar extension can be
chosen freely at order two. In particular no assumption about the
Laplacian of the roof is needed in the signed application.

## 1. All orders

Let K be a smooth bounded convex body in dimension \(n\ge3\).
Let S be its positive Newtonian layer against \(d\mu=h\,dS\),
for any smooth strictly positive h. Put
\(d=Y-X,\ r=|d|,\ d\zeta_X=d\mu(Y)/(\sigma_n r^n)\).
Take a real smooth f on the closed solid, with trace b. Let
\(J_{j-1,X}f\) be the Taylor polynomial evaluated at Y and
\(E=b(Y)-J_{j-1,X}f(Y)\). Fix \(j\ge1\), and suppose f harmonic
for \(j\ge2\). Define
\[
 \mathcal B_j f(X)=
 \left.D_U^j Sb-J_{j-1,X}f (working reference not included: research/20270101_principal/variance/U)\right|_{U=X}.
\]
Here the source polynomial is **frozen** under differentiation.
When expanding one should subtract every monomial in that Taylor
polynomial, including the constant if the layer is not at equilibrium.
Let \(c_1=1,\ c_j=n(n+2)\cdots(n+2j-4)\) for \(j\ge2\).
For any smooth real W,
\[
\begin{split}
 \frac{\int_K W D^j f:\mathcal B_j f}{c_j(j-1)!}
  &=\frac1{2\sigma_n}\int_{\partial K}d\mu_Y
     \int_{\mathrm{inward}}\frac{W(Y+\ell u) E(Y+\ell u,Y)^2}
                                  {\ell^{2j-2}}\,dS_u\\
  &\quad+\int_K\!\int_{\partial K}
      \left[(j-1)W+\frac12 d\cdot\nabla W\right]
      \frac{E(X,Y)^2}{r^{2j-2}}\,d\zeta_X\,dX .                 \tag{1}
\end{split}
\]
In the first term \(Y+\ell u\) is the far endpoint from Y.
Take sums for vectors. For complex f take conjugation in the
first argument and the real part of the pairing.

Indeed, contraction of the j-th derivative of the Newtonian
kernel against \(D^j f\) leaves just
\(c_j D^j f[d^j]r^{2-2j}d\zeta_X\). All the other terms have
a trace. In polar coordinates \(X=Y+tu\) write \(g(t)=f(X)\).
Then
\[
 \frac{dE} {dt}=\frac{(-1)^j t^{j-1}}{(j-1)!}g^{(j)}(t).
\]
The integrand reduces to \(W E E'/t^{2j-2}\) after the indicated
normalization. Integration by parts gives (1) since \(E=O(t^j)\).
Uniform Taylor bounds give absolute convergence. Without convexity
the same derivation produces signed endpoints on all occupied
intervals, with interior terms unchanged, provided the endpoint
integrals converge. The area formula gives this convergence on
a smooth compact face, since the endpoint weight after the
Taylor estimate is \(O(\ell^2)\) times the solid-angle Jacobian.

For \(W=1,\ j\ge2\) the sign is strict unless f is a polynomial
of degree at most \(j-1\). Indeed vanishing forces E zero for
all interior X and all Y by continuity. At a fixed X the Taylor
polynomial is harmonic and agrees with f on the boundary, hence
everywhere. The weighted sign holds when \(W\ge0\) and
\(W^{1/(2j-2)}\) is concave for \(j\ge2\), by the supporting
plane inequality. Another class in (1) consists of weights
\(W=e^{\xi\cdot X}\) with
\(|\xi|\operatorname{diam}K\le2j-2\).

## 2. The second test for arbitrary comparison fields

Now assume a constant layer \(S1\) on the interior.
Let \(C=\int dd^T d\zeta_X,\ Z=\int d\zeta_X,\ m_b=Z^{-1}\int b\,d\zeta_X\).
For **any** smooth scalar f agreeing with b on the boundary, the
right side of (1) with \(j=2,\ W=1\), multiplied by n, equals
\[
 \begin{split}
 I(f)&=\int_K D^2 f:\left[D^2 S b-\partial_{\nabla f}C\right]
                  +\int_K (\Delta f)Z(m_b-f)\\
     &=\int_{\partial K}
      [\nabla f\cdot D^2 S b\,\nu
            -\tfrac12\partial_\nu C[\nabla f,\nabla f]]dS
                  +\int_K (\Delta f)Z(m_b-f).                 \tag{2}
 \end{split}
\]
Indeed \(\int d\,d\zeta_X=0\), so at order two
\(D^2 S b-\partial_{\nabla f} C=\int (n dd^T/r^2-I)E\,d\zeta_X\).
Restore its omitted trace term. The second equality follows
because \(D^2 S b\) is divergence free and \(\partial C\) is fully
symmetric and divergence free. The trace correction vanishes for
either the harmonic extension or the mean, when smooth.
For nonharmonic f the strictness statement follows directly by
differentiating \(E=0\) along every line through X. Every direction
is represented. This gives \(D^2 f=0\).

If \(S b\) is affine in the solid, the first boundary term is
zero. Consequently a nonaffine b with harmonic extension F
satisfies the strict sign
\[
                  \int_{\partial K}\partial_\nu C
                     [\nabla F,\nabla F]\,dS<0 .               \tag{3}
\]
This condition is unchanged by adding affine functions to F if
the corresponding Hessian of the new layer is also retained in
(2). A sign claim just on \(\partial_\nu C\) without this
adjustment is not invariant.

## 3. Physical consequence

In the convex smooth five-dimensional lift with both laws,
use \(b_i=(1-2c)p_i-2c S_i\) for \(i=1,2\), now writing S
for the squared half-height. These two densities have affine
layers and \(\partial C=-2c D_p^3N_3\) extended by zero in
vertical components. Let F be their two-component harmonic
extension. If \(c\ne0\), then on a nonellipsoid for every real
nonzero vector a
\[
 c\int_{\partial K_5}
  D_p^3 N_3[\nu_p,\nabla_p(a\cdot F),\nabla_p(a\cdot F)]\,dS>0 .        \tag{4}
\]
It suffices for the strict form that \(a\cdot b\) is nonaffine,
which follows for a nonellipsoid from [the directional
criterion](../../20261227_disproof/RIDGE.md). Hence a nonpositive
direction of this boundary matrix suffices for rigidity. No
universal such direction has been shown.

## 4. Exact tests on balls

Run the adjacent ball script (working reference not included: research/20270101_principal/dirac/ball.py) with
`--max 23 --rays 12`. Its output (working reference not included: research/20270101_principal/dirac/ball.log)
reports 3600 projection tests and 390 ray tests. The projection
uses meridional monomials and the triangular spherical Laplacian.
On spherical grade l the interior normal derivative has multiplier
l and the single layer has multiplier \(1/(2l+n-2)\). The test
obtains the two matrices from these eigenvalues and the commutation
with the spherical Laplacian. Both component slots are tested.

For the ray test take a spherical harmonic of grade l with unit
mean square and its homogeneous harmonic extension. On the unit ball
every lower Taylor term has zero j-th layer derivative because a
layer preserves the filtration by total degree. The squared gradient
of a homogeneous harmonic of degree k has spherical integral
\(k(2k+n-2)\) times that of the square, by integration in the ball.
It follows that the left side of (1), divided by sphere area and
with W one, is
\[
 \frac{\prod_{i=0}^{j-1}(l-i)\prod_{i=0}^{j-2}(2l+n-2-2i)}
  {(2l+n-2)c_j(j-1)!}.
\]
Independently on the right side the rotated covariance of two
values at \(Y+s u,Y+t u\) is the normalized homogenized Gegenbauer
polynomial of degree l. This follows by harmonicity in each
argument, invariance and normalization on the diagonal. With
\(x=-Y\cdot u>0\), the chord length is \(2x\).
A term of degree i in s is multiplied by
\((-1)^j\binom{i-1}{j-1}\) if \(i\ge j\), and is annihilated
otherwise. The code integrates the remaining monomials exactly
against the sphere cosine moments and includes the hemisphere
factor one half. These tests check normalization and special cases.
They do not check general geometry.
