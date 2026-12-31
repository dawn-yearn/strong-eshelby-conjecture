> **Release v0.3.0 note.** Supporting note: long loop bound.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# An obstruction to a thick loop around a projected hole

The later [exterior path estimate](exterior_escape.md) gives a direct
bound by the planar inradius, without a global aspect ratio.
The column, load and horizontal contact tests below remain
separate consequences.

30 December 2026. This combines the linear gap,
the nodal derivative bound, and the negative
region argument of the nodal curtain.
It works for \(c\le0\) at arbitrary tilt, under the original
bounded connected Lipschitz hypotheses. The nodal version of
the hole flux at this
regularity is proved in Section 3 here.

## 1. Statement

Take both physical laws and use centroid coordinates with \(e=e_3\).
As usual \(V=A\cdot X-N_e,\ W=B\cdot X-\mathcal H_{eee}\),
\(a=A\cdot e,\ \ell=B\cdot e,\ g=\nabla V,\ P=V_e,\ q=P-|g|^2\),
\(R=W-PV,\ \Phi=Q-\mathcal H_{ee}+cN,\ \gamma=-c\ge0\).
Here \(\mathcal H\) denotes the biharmonic potential and \(v=|\Omega|\).

Suppose a horizontal simple closed curve \(\Gamma\subset\mathbb R^2\)
encloses a bounded hole of the projection, and for some \(l\in\mathbb R\)
and \(h>0\)
\[
            \Gamma\times[l-h,l+h]\subset\Omega .
\]
Let \(H=\sup_{\Omega}|z-l|\), and let \(\rho\) be the radius of
any planar disk containing the projection. Then, for a numerical
constant independent of the tilt, load and geometry,
\[
 \boxed{\qquad \left(\frac hH\right)^3\log^+(H/\rho)\le C .\qquad} \tag{1}
\]
In particular there is no family of these solutions in cylinders
with \(\rho/H\to0\) and \(h/H\) bounded below. Neither a volume
lower bound nor control of the horizontal width of the loop is
required. A hole with a very short or vertically staggered enclosing
loop is not excluded by this result.

The proof gives the more direct dichotomy
\[
             a\le C v/h^3\qquad\text{or}\qquad
                       \gamma>h/(32 H).                         \tag{2}
\]
In the second case \((h/H)^7\le C(\rho/H)^2\). At \(c=0\) only
the first case is possible.

## 2. Long individual columns

For any single column \(\{p\}\times[l-h,l+h]\subset\Omega\)
the second scalar law gives
\[
             |B\cdot(p,l)|\le C v/h^2,\qquad
                       0<\ell\le C v/h^3 .                     \tag{3}
\]
Indeed the kernel of \(\mathcal H_{eee}\) at horizontal separation
\(r>0\) is
\[
 K_r(z)=\frac{3r^2 z}{8\pi(r^2+z^2)^{5/2}},\qquad
 \int K_r(z)\,dz=0,\qquad \int |z K_r(z)|\,dz=1/(4\pi).
\]
For any fixed smooth test \(\varphi\) supported in \((-1,1)\),
pair the affine law on the column against \(\varphi((z-l)/h)\).
In each source contribution subtract the test value at the source
height and use the first absolute moment. The resulting integral
is bounded by \(v\|\varphi'\|_\infty/(4\pi h)\). Fubini applies
since the absolute vertical kernel integral is \(O(1/r)\), locally
integrable in the two horizontal coordinates. An even test of nonzero
mean and an odd test with nonzero first moment give (3).
The Fourier probability in the principal note gives
\[
             |A|^2<a,\qquad a^2\le\ell ,
\]
the second inequality by Cauchy on \(\theta_e^2\).
Thus *any* such column and any hole, even if unrelated in position,
imply by the nodal flux bound
\[
          \gamma\le C |A|\le C\ell^{1/4}\le C(v/h^3)^{1/4}.     \tag{4}
\]
In particular if \(\gamma>h/(32H)\), then
\((h/H)^4\le C v/h^3\le C\rho^2 H/h^3\), as claimed.

## 3. A negative path and a distant reversal

Assume \(\gamma\le h/(32H)\). Suppose \(a>C_1 v/h^3\) for a
large numerical constant \(C_1\) to be chosen. Consider
\[
                J=(z-l)V-2\Phi,\qquad \Delta J=2c\le0
                           \quad\text{in the exterior}.
\]
It has zero trace on the body. It is strictly negative somewhere
over the enclosed hole by the argument of Section 5 below.

No connected component of \(\{J<0\}\) is bounded by the minimum
principle. Over the bounded region enclosed by \(\Gamma\), the
vertical quadratic coefficient of \(J\) at infinity is
\(a(1-\gamma)-\ell>0\) by (3) and the assumed large \(C_1\).
Indeed \(\Phi_e=W+\gamma V\) in the exterior, so
\(Q_{ee}=\ell+\gamma a\). The positivity is uniform for horizontal
positions in this bounded region. Thus a negative path from the
hole must cross a vertical line above \(\Gamma\) at a negative
value. The crossing lies above or below the material interval.

On this line choose the sign \(\sigma=1\) for the upper ray and
\(-1\) for the lower. Write \(t=\sigma(z-l)>0\) and
\(s=\sigma(z-z_{\rm end})\), with \(z_{\rm end}\) its material
endpoint on that side. We have \(s\le t-h\). Between the endpoint
and the crossing, \(J\) must decrease in the outward vertical
direction at some point. At that point put \(v_0=\sigma V\);
then \(0\le v_0\le s\), and
\[
 0> \sigma\partial_e J
    =(1-2\gamma)v_0+tP-2\sigma W
    =(1-2\gamma-2P)v_0+tP-2\sigma R .                          \tag{5}
\]
The linear gap gives \(|R|\le C_2\delta q\), where
\(\delta={\rm dist}(X,\bar\Omega)\).
We claim
\[
                             \delta\ge c_0 t                    \tag{6}
\]
for an absolute \(c_0>0\). For \(t\ge2H\) this is immediate.
For \(t<2H,\ P\le1/4\), the coefficient of \(v_0\) in the last
expression in (5) is nonnegative, so \(tP<2C_2\delta q\)
and \(q\le P\) gives (6). For \(t<2H,\ P>1/4\), use
\[
 (1-2P)v_0+tP
      \ge h P+(t-h)\min(P,1-P)
      \ge hP+(t-h)q .
\]
Here \(2\gamma v_0\le4\gamma H\le h/8\le hP/2\). Thus
\(2C_2\delta q>hP/2+(t-h)q\ge t q/2\), proving (6).

## 4. The contradiction and the logarithm

At the point of (5), (6), ordinary kernel bounds and (3) on that
same column give
\[
 \begin{aligned}
 P&\ge a-Cv/\delta^3\ge a-Cv/h^3,\\
 |W|&\le |B\cdot(p,l)|+\ell t+Cv/\delta^2
                \le C(v/h^3)t ,
 \end{aligned}
\]
since \(t\ge h\). But (5) implies \(tP<2|W|\). This contradicts
the assumption on \(a\) for a sufficiently large \(C_1\).
It proves (2).

Finally the Plancherel expression for \(a\) is the integral of
\(\xi_e^2/|\xi|^2\) against the normalized squared Fourier
transform of \(\chi\). Translate the containing cylinder to the
origin when estimating that squared modulus. On
\[
   \frac1{8H}\le|\xi_e|\le\frac1{4H},\qquad
           \frac1{4H}\le|\xi_{\perp}|\le\frac1{4\rho},
\]
the absolute phase throughout the cylinder is at most \(1/2\).
Thus the squared modulus before normalization is at least
an absolute multiple of \(v^2\), with any fixed Fourier convention.
The normalized integral on this region is at least
\(c_1 v H^{-3}\log(H/\rho)\) when \(H>\rho\), by integrating
\(d|\xi_\perp|/|\xi_\perp|\). This proves (1) in the first case
of (2). In the other case use \((h/H)^7\le C(\rho/H)^2\) and
boundedness of \(x^{6/7}\log(1/x)\) on \(0<x<1\).

## 5. A sign change test at a horizontal contact

Here \(l\) is arbitrary and only \(c\le0\) is needed. Suppose a
three-dimensional ball in the exterior touches the closed body
at \(X_0=(p_0,z_0)\), with horizontal inward ball normal \(\nu\).
Such a ball is obtained over a hole by taking any disk in the
hole tangent to its rim at \(p_0\) and centering the ball of
the same radius over the disk center at any material contact
height \(z_0\) over \(p_0\).

In every sufficiently small such tangent ball, \(J\) takes a
negative value. Indeed if \(J\ge0\) throughout the ball then
it is strictly positive in it. For \(c<0\) this follows from
\(\Delta J<0\). For \(c=0\) a zero would make the harmonic
function identically zero on the connected exterior, contrary to
its vertical quadratic coefficient \(a-\ell>0\) at infinity.
This last strict inequality follows from the Fourier integral
of \(\theta_e^2(1-\theta_e^2)\). Comparison in the outer half
annulus with a radial harmonic barrier gives
\(J\ge k\,\mathrm{dist}(\cdot,\partial{\rm ball})\) there, for
some \(k>0\).

Pass to a locally uniform limit \(V_*(y)\) of
\(V(X_0+r y)/r\) as \(r\downarrow0\) along a subsequence.
It is globally 1-Lipschitz, vertically nondecreasing and vanishes
at zero. It is harmonic in the halfspace \(\nu\cdot y>0\)
and there satisfies \(|\nabla V_*|^2\le\partial_e V_*\)
by interior convergence. Clamping gives \(\Phi(X_0+r y)=o(r)\)
locally uniformly. Hence the barrier implies
\[
                 (z_0-l)V_*(y)\ge k\,\nu\cdot y
                   \qquad(\nu\cdot y>0).
\]
This already contradicts \(z_0=l\). Otherwise put
\(\sigma=\operatorname{sign}(z_0-l)\) and use the vertical
unit interval \(I\) from \(-\sigma\) to \(0\), irrespective of
orientation. Monotonicity and the limiting sign give
\(V_*(z e)=0\) throughout \(I\). By the Lipschitz bound,
for every \(s>0\),
\[
 \int_I|\nabla V_*(s\nu+z e)|^2\,dz
   \le \int_I\partial_e V_*(s\nu+z e)\,dz\le 2s .
\]
Integrate in \(s\) from zero to \(t\). The result is at most
\(t^2\), whereas Cauchy on each horizontal interval and the
barrier give a lower bound \(k^2t/|z_0-l|^2\). This contradiction
proves the claim. At \(c=0\) the same proof with \(-J\) gives
both signs in every horizontal tangent ball.
