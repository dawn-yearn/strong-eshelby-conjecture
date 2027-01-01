# Positive chord energies and vertical truncation

1 January 2027. Assume the notation and regularity of
CHAIN (working reference not included: research/20270101_sweepcheck/CHAIN.md). This note additionally assumes convexity of
the lifted solid. For the graph this is equivalent to convexity
of D and concavity of R, which is weaker than concavity of h.
No strict curvature bound is needed. The unnormalized layer
measure is \(d\mu=(\nu_r/r)\,dS\). The load in (5) below therefore
has no factor of \(L_5\).

## 1. An elementary identity

Let K be any bounded smooth convex body in dimension \(n\ge3\),
with a positive smooth equilibrium charge \(\mu\) and positive
single layer S, normalized so that \(S1=a\) in the solid.
Write \(\sigma=|\mathbb S^{n-1}|\). Let f be a smooth complex
function on the closure, identifying it with its trace when
applying S. For smooth real weights W and each inward ray from
\(Y\in\partial K\), write \(X_e\) for its other endpoint.
Then
\[
\begin{split}
 \Re\int_K W\nabla\bar f\cdot\nabla S f
 &=
 \frac1{2\sigma}\int_{\partial K}\!\!d\mu_Y
   \int_{\mathrm{inward}}W(X_e)|f(X_e)-f(Y)|^2d\omega\\
 &\quad+\frac12\int_K \nabla W\cdot
    \big[\nabla S|f|^2-2\Re(\bar f\nabla S f)\big].              \tag{1}
\end{split}
\]
Indeed \(\nabla S1=0\) gives
\[
 \nabla S f(X)=\frac1{\sigma}\int
 (f(X)-f(Y))\frac{X-Y}{|X-Y|^n}\,d\mu_Y .
\]
Use \(X=Y+s\omega\). The powers of s cancel and the real
pairing of \(f(X)-f(Y)\) against the radial derivative of
\(\bar f(X)\) is half the derivative of the squared difference.
Integrating once gives (1), since the vector with the positive
kernel \(|f(X)-f(Y)|^2(X-Y)/|X-Y|^n\) equals the negative of
the vector in square brackets after integration and normalization.
The differences remove the local singularities.

The unweighted form is strictly positive unless the trace is
constant. For example its endpoint kernel in surface area at
\(X_e\) is \((X_e-Y)\cdot\nu_{X_e}/|X_e-Y|^n\).
If the square vanished identically in the integral, for any
fixed Y the trace would have to be constant on all points X
whose supporting plane misses Y. To compare any two distinct
points \(Y_1,Y_2\), take an interior point O and a supporting
plane with normal perpendicular to both \(Y_i-O\), possible
in \(n\ge3\). That plane misses both points. Continuity and
positivity of the charge justify this pointwise use of the
kernel.

In particular for planar holomorphic f,
\[
 \Re\int_K \overline{f'(z)}\partial_z S f=
 \frac1{4\sigma}\int\!\!\int_{\mathrm{inward}}
             |f(X_e)-f(Y)|^2d\omega\,d\mu_Y .                   \tag{2}
\]
Here the horizontal plane is identified with the complex numbers.
Thus a holomorphic f with antiholomorphic planar \(S f\) has
constant trace.

## 2. A full family of positive planar forms

Return to the two aligned laws, let \(n=5\), and take as f
any real or complex linear combination of the horizontal rows
of \(p,D=-Dh\), and constants. Here and below D in a formula
for a vector is the horizontal normal quotient, and the
integration set D is the projected domain. The field \(S_5 f\)
is planar. For the positive product error \(\Gamma\) of the
boundary operator in paired squares (working reference not included: research/20261227_principal/paired_squares.md),
that note's equations (1) and the identity just below them give
\[
        -\partial_q S_5 |f|^2=S_7\Gamma(f,\bar f)\ge0 .          \tag{3}
\]
For clarity, the trace of the left side on \(K_7\) is the
layer of the product error since the boundary operator kills
all these f. Both sides are harmonic in \(K_7\), so the equality
holds throughout the solid. Real and imaginary parts add.
The right side is strictly positive for a nonconstant trace by
the boundary Hopf argument with the squared difference.

In (1) use vertical cutoffs tending to \(1_{\{r<s\}}\)
from smooth nonincreasing functions of r. The mixed term
with \(\nabla S_5 f\) vanishes. The only other term uses
\(rW'(r)\partial_q S_5|f|^2\). Suppress the common factor
\(4\pi/3\) and put \(w_s(p)=\min(R(p)^3,s^3)\).
For a regular value s of R this gives
\[
 \boxed{\quad
 \Re\int_D w_s \nabla_p\bar f\cdot\nabla_p S_5 f\,dp
 \ \ge\ \frac{3s^3}{2}\int_{R>s}
                    S_7\Gamma(f,\bar f)(p,s)\,dp .\quad}       \tag{4}
\]
The notation \((p,s)\) on the right means radius s.
The inequality at arbitrary \(s>0\) follows by approximation
from larger regular values and bounded convergence. The right
side is strictly positive for nonconstant f if \(s<\max R\).
For \(s\ge\max R\) use the unweighted strict positivity in K.
After dividing (4) by \(s^3\) and taking \(s\downarrow0\), one
also obtains strict positivity for the flat planar measure,
with right side \(3\int_D S_7\Gamma(f,\bar f)(p,0)\,dp/2\).
Thus one may use any nontrivial finite positive mixture of the
flat weight and truncated weights, with any positive rescalings.

## 3. The physical pencil

Let \(d=1-2c,\ c\ne0,\ \lambda=d/(2c)\) and write
\[
 A=-D_p^2h,\qquad C=D_p(S_5 p),\qquad B=D_p^2N_5 .
\]
The input \(N_5-dN_3\) quadratic and (1) of CHAIN give
\[
 D_p(S_5 D)=B,\qquad B+\lambda C=M
                         \quad\text{with M constant symmetric}. \tag{5}
\]
Indeed \(C=L_5 I-D_p^2(N_3-N_5)\), so the nonconstant
coefficient in \(B+\lambda C\) is \(d-\lambda(1-d)=0\).
Also \(\operatorname{tr}C\) is constant by the two axial laws.
Use a weight w from Section 2 and denote its normalized
horizontal average by a bar.

Suppose \(K_3\) is nonellipsoidal. For any unit eigenvector e
of \(\bar A\) with eigenvalue t the row \(f=e\cdot(D-\bar A p)\)
has nonconstant trace. Otherwise the corresponding derivative
of h is affine, ruled out by [the one-component argument](../20270101_principal/rim/alternation.md)
or directly by the maximum principle there. In the latter proof,
subtract the affine interpolant of the other derivative at
the extremal transverse sections, after removing the mixed
linear term. Continuity suffices even if the extremal sections
are segments. A nonzero extremum would be reached in the open
base. This uses convexity of D. For a quadratic roof the bounded
positive component is ellipsoidal.

Apply the positive form to the row f, noting \(\overline{Df}=0\)
with D here denoting differentiation. Since
\(S_5 f\) is affine minus \((t+\lambda)e\cdot S_5p\), it gives
\[
    -(t+\lambda)\ e^\top
        \overline{(A-\bar A)(C-\bar C)}\,e>0 .                  \tag{6}
\]
Even without constant \(\Delta h\), **no eigenvalue of a
weighted mean \(\bar A\) may equal \(-\lambda\)**.

If \(\Delta h\) is constant, both centered matrices are symmetric
and trace-free on the plane. Their product has the form
\(uI+vJ\) with J the quarter-turn matrix, also after averaging.
The two positive energies in (6) therefore have the same factor
\(-u\) and one obtains
\[
 \boxed{\quad
 \bar A+\lambda I\text{ must be strictly definite for every
 allowed weight w.}\quad}                                     \tag{7}
\]
The sign cannot change between weights by convex interpolation.
In particular a single mixed or singular weighted matrix forces
rigidity. For the weight \(R^3\), \(\bar A\) equals the positive
definite moment \(|K_5|^{-1}\int_{\partial K_5}DD^\top d\mu\)
by the divergence theorem. The same positivity for the
truncated weights follows by integration by parts in p,
\(\int w_s A=\int_{\{R<s\}}3R\,Dh(Dh)^\top\). The matrix is
strict since the zero rim has normal directions spanning the
plane and the integral includes a collar.

Consequently (7) by itself gives no new exclusion in
\(0<c<1/2\). In the negative-\(\lambda\) ranges it can exclude
an interval even on a single solid. One simple excluded point
is \(\lambda=\Delta h/2\), at which the pencil is trace-free.
Alternatively at that point write \(v=Dh=\alpha z+\overline F\)
with \(\alpha=\Delta h/2\) and F holomorphic. Then
\(S_5 F=(\lambda-\alpha)S_5\bar z+\text{affine}\).
The coefficient \(\partial_z S_5 z=\operatorname{tr} C/2\)
is a positive constant by the first-order moment kernel.
Subtracting an appropriate holomorphic affine term from F makes
\(\partial_z S_5 F=0\), so (2) gives the same exclusion.
