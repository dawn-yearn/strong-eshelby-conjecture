# A polarized line identity for the midpoint slope difference

> Selected AI-assisted working note. Not an independently verified proof. Unreleased dependencies are explicitly marked; the selection is not a complete proof archive. Original source SHA-256: `F60DD2534943371DD6C3E432669D58CF4D9980A2750CC5EB39C0C8894012AD56` (before public link formatting).

28 December 2026. This is the last midpoint calculation before the
requested pause. Use the physical interval-column notation of
[midpoint energy](midpoint_energy.md) and
[the line operator](line_operator.md). Assume the smooth closed
base and fold there, and $N_e=A\cdot x$ in the material.
The second physical law is unnecessary here. All integrals use
unnormalized Euclidean volume except for spherical averages, which
are probability averages.

## 1. Only one primitive needs zero trace

Let $B$ be smooth through the closure, zero on the boundary, and
$f=\nabla B$. Let $g$ be smooth on the convex hull of the
body. Write
$$
  T_g(x,y)=2\int_0^1g((1-t)x+ty)\,dt-g(x)-g(y),\qquad
  \delta=e\cdot(x-y),\quad r=|x-y|.
$$
Then
$$
 \boxed{\quad
 (g,L f_e-A\cdot f)_\Omega
   =\frac3{8\pi}\int_{\Omega^2}
            \frac{\delta\,D_B(x,y)T_g(x,y)}{r^5}\,dx\,dy .
 \quad}                                                         \tag{1}
$$
In particular the right side does not depend on the extension
of $g$ across gaps. One should not delete pairs crossing gaps.

To prove this, extend $f$ by zero. It is a whole-space gradient
by the zero trace. Contract the identity
$L_{3vv^\top-I}=\mathbb T-Y$ of the line calculation with $e$,
using $Ye=A$. With $t_v=e\cdot v$ it gives
$$
     L f_e-A\cdot f=3\left\langle
        t_v(L_v-I)\partial_v B\right\rangle .
$$
On each line take a primitive $G$ of the restriction of $g$
on the entire convex hull interval. For coordinates $s>u$
write $F=B|_{\rm line}$, $h=s-u$.

Polarize the elementary mixed derivative in the line proof:
$$
 \frac{D_F D_G}{h^3}
 =\frac{(F'(s)-F'(u))(g(s)-g(u))}{h}
 -2\partial_s\partial_u
       \frac{(F(s)-F(u))(G(s)-G(u))}{h}.
$$
Here $D_G=h T_g$. The corner values on distinct components
are zero because $F$ vanishes at both endpoints of each.
On one ordered triangle the mixed derivative integrates to
$\int F'g$: the partial derivative in the first argument
limits to $F'g$ on the diagonal and the lower edge contributes
zero by the same endpoint condition. Thus the bilinear line
form $(g,(L_v-I)\partial_v B)$ is $1/4$ of the integral of
$D_F D_G/|s-u|^3$ over all ordered pairs in the section.
The identity extends by exhaustion. All pair terms are absolutely
integrable by smooth extension of $B$ and $g$, including
across gaps. Averaging as in the line calculation proves (1).
For any affine $g$ both sides are zero.

## 2. The actual slope correction

Take $B=S(p)-(z-m(p))^2/2$, so $f_e=m-z$.
For $x=(p,m(p)+s),y=(q,m(q)+t)$ use
$h=p-q,\ u=m(p)-m(q)$, and write $T_m(p,q)$ using
any smooth planar extension of $m$. Put
$$
 E(p)=\int(u-b(p)\cdot h)^2 Z(p,q)\,dq,\qquad
 \mathcal E=\int E(p)\,dp,\qquad
 \mathcal C=\int b^\top G(b-\nabla m)\,dp .
$$
Here $G$ is now the positive two-by-two Gram matrix, unrelated
to the preceding line primitive. Since $G b=-I A_h$,
midpoint energy (4),(5) and (1) give

$$
 \boxed{\quad
 \mathcal C=-\mathcal E+
       \frac{3}{8\pi}\iint_{\Omega^2}
             \frac{\delta\, D_B(x,y) T_m(p,q)}{r^5}\,dx\,dy .
 \quad}                                                         \tag{2}
$$
The subtraction of the affine coordinate $z$ from $m$
does not affect $T_m$. The integrated slope correction is thus
a negative square plus a specific mixed trapezoid error. Define
$$
 P_B=\langle t_v^2 E_v(\nabla B)\rangle,\qquad
 J_m=\frac1{8\pi}\iint_{\Omega^2}\frac{T_m(p,q)^2}{r^3}\,dx\,dy .
$$
Cauchy–Schwarz and the exact pair square give
$$
         |\mathcal C+\mathcal E|\le 3\sqrt{P_B J_m}.              \tag{3}
$$
One may take the infimum of $J_m$ over smooth extensions.
For an extension with horizontal Hessian bounded in operator norm
by $H$, integration twice on a segment gives
$|T_m|\le H|h|^2/6$. Hence $J_m\le
H^2|\Omega|^2\operatorname{diam}(\Omega)/(288\pi)$.
Also for any affine $\ell(p)$,
$|T_m|\le4\|m-\ell\|_\infty$ along each segment.
Neither estimate needs a bound on the inverse of the local
Gram matrix.

For a related identity retaining spatial localization, any smooth
planar $g$ satisfies
$$
 \int g(p)\left[
 \int u\{Z(p,q)+Z(q,p)\}\,dq-2R(p)A_h\cdot\nabla S(p)
 \right]dp
  =\frac{3}{8\pi}\iint_{\Omega^2}\frac{\delta D_B T_g}{r^5}\,dx\,dy .
$$
This follows by integrating $L m-F-A\cdot f$ on the target
column and using midpoint energy (1).

## 3. Checks and limit of this argument

The [exact check](slope_difference_check.py), run with Python
in the existing pinn_torch environment, uses the unit ball with
$B=z(1-|x|^2)$ and $g=|p|^2$. Direct line action and
direct paired triangle integration give $-4/175$ after volume
normalization. It also tests the polarized primitive identity
on two unequal intervals $[0,1]$, $[2,4]$ with independent
cubic polynomials $F$ and a cubic primitive $G$ with arbitrary
relative constant. The self terms are $-1/40,-4/15$, and the
mixed term is $5/12$ independently of that constant. The
tests verify the coefficients in these examples. In particular
the ball example is **not** a sign example for the actual roof
and midpoint pair in (2).

The signed product in (2) is the unresolved term. The reflection
potentials control source moments at cuts, especially at smooth
contacts, but have not provided an inequality on this product
integrated over all chord directions. Neither $\mathcal C=0$
nor a sign of $\mathcal E+\mathcal C$ follows here. Even equality
of the latter to zero would require an additional argument to force
$\mathcal E=0$. The exact pointwise implication that
$E(p)=0$ at one interior point forces midpoint affineness
is unchanged. A general classification with affine midpoint
must also be justified separately.
