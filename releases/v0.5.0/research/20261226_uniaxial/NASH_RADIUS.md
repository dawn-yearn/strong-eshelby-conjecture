# An unconditional outer bound from the slab energies

26 December 2026. This estimate assumes only a bounded open body of
positive volume, centroid zero, and the quadratic potential condition
\(K=H_{ee}-cN\) on the body, with \(c\le0\). It does not assume
symmetry or radial inclusion. The estimate does not prove rigidity.

## Normalization

Write \(T=5\int xx^\top\rho(x)\,dx\) for the physical covariance
multiplied by five, with \(\rho\) normalized volume. Work in
\(X=T^{-1/2}x\), let \(g_\theta\) be the probability density of
\(\theta\cdot X\), and set
\[
 D=T^{-1},\quad \ell=T^{-1/2}e,\quad
 P=\theta^\top D\theta,\quad
 w(\theta)=\frac{(\ell\cdot\theta)^2-cP}{P^2}.
\]
Let \(\mathbb E_w\) stand for spherical area weighted by \(w\) and
divided by its integral. Put
\[
 I_\theta=\int g_\theta^2,\qquad J_\theta=\int (g_\theta')^2,\qquad
 B=\mathbb E_w[\theta\theta^\top].
\]
The slabs have zero mean and second moment \(1/5\). Almost every one
belongs to \(H^1\) by projection-slice Plancherel.

Let \(C\) be the physical Hessian of \(K\). Define
\[
 M=\frac{T^{1/2} C T^{1/2}}{C:T}.
\]
The identities from [the radial calculation](RADIAL_HARDY.md),
at \(r=1\) only, give
\[
 \mathbb E_w J=\tfrac52\mathbb E_w I,\qquad
 M=\frac{\mathbb E_w[J\,\theta\theta^\top]}{\mathbb E_w J}.
                                                               \tag{1}
\]
Indeed under the coordinate change the symbol of the positive
convolution becomes \(w(\theta)/|\xi|^2\) up to the common positive
Jacobian factor. Polar Plancherel therefore gives (1) with that
factor canceled, using the homogeneous virial. The constant term
of \(K\) is \(-C:T/2\), and its linear part vanishes by centering
and the oddness of the gradient kernel. Since
\[
 -K(x)=\int_\Omega
 \frac{1-2c-(e\cdot\widehat{x-y})^2}{8\pi |x-y|}\,dy>0 ,
\]
the whole normalized body satisfies \(X^\top M X<1\).

## Bounds

The following statements hold:
\[
 \begin{aligned}
 \frac35\le \mathbb E_w I
     &\le\sqrt{\frac{135}{32\pi^2}},\\
 M&\succeq
 \left[\frac{15}{7}(5/7)^{3/2}\right]\!
 \left[\frac{2}{5}\sqrt{\frac{32\pi^2}{135}}\right] B
 \ \succeq\ \frac{79}{100} B.                                \tag{2}
 \end{aligned}
\]
In particular every normalized point satisfies
\(X^\top B X<100/79\).

For the first lower bound let \(p=3(1-s^2)_+/4\). Then
\(\int p g\ge(3/4)(1-1/5)=3/5=\int p^2\).
The nonnegative squared difference gives \(I\ge3/5\).
For the upper bound use a one-dimensional sharp interpolation
estimate, included here for clarity. Let \(a=\max g\).
Cauchy-Schwarz and the rise from zero to this maximum and back
give
\[
 \sqrt{J(a-I)}
 \ge\int |g'|\sqrt{g(a-g)}
 \ge 2\int_0^a\sqrt{u(a-u)}\,du=\frac{\pi a^2}{4}.
\]
Minimizing \(a^4/(a-I)\) for \(a>I\) at \(a=4I/3\) yields
\(J\ge(16\pi^2/27)I^3\). Average, apply Jensen and use (1).

Finally put \(R=\sqrt{7/5}\) and
\(b(s)=15(1-s^2/R^2)_+^2/(16R)\). Its mass and second moment
match those of \(g\), and
\(\int b'^2=15/(7R^3)\). The negative second derivative of \(b\)
is its interior quadratic extended by zero, and hence lies above
the quadratic extended everywhere. This gives
\(\int g'b'\ge\int b'^2\) since \(g\ge0\) and the moments match.
Thus \(J\ge15/(7R^3)\). Substitute this lower bound in the
numerator for \(M\) in (1) and the first upper bound in (2) in
its denominator. This proves the claim.

## Relation to the radial test

Where \(\lambda_{\min}(B)\ge100/(7\cdot79)\), the normalized body
lies in the ball of radius \(\sqrt7\). In that situation the tail
hypothesis of the scalar inequality (1) in
[the radial proof](RADIAL_HARDY.md) can be omitted since the only
use of that hypothesis was outside that ball. The Hessian identity
against radially contracted measures is a separate issue without
the radial inclusion property. For highly anisotropic \(T\) the
matrix \(B\) can have small eigenvalues and the bound is weaker.
