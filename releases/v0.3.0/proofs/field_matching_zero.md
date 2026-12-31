> **Release v0.3.0 note.** Candidate proof note: field matching at c=0 and uniform volume isolation for c<=0 at arbitrary tilt.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# Field matching at zero and uniform isolation in volume

30 December 2026. This argument starts from S. Song,
[Estimates in the open range, v1.0.0](https://github.com/ssong26/Eshelby_Open_Range/blob/v1.0.0/paper/Eshelby_Open_Range.tex),
especially §§4–6 and the minimization in Lemma 5.1. We use
the archived source.
The new connections here are a physical obstruction to a
boundary minimizer at the zero loading parameter, the
[uniform exterior ball theorem](../notes/exterior_escape.md)
and a volume average for the small polynomial. These permit
simultaneous control of the loading and all axis ratios.
Every assertion concerns the original question
in its repeated-eigenvalue branch with both exact laws.

## 1. Results

Let the two affine and quadratic laws hold with \(c\le0\)
on a bounded connected Lipschitz open set \(\Omega\) of
arbitrary orientation. No uniform Lipschitz character is fixed.

1. At **all** these parameters there is a unique ellipsoid
   \(E_*\) and a unique positive density \(\theta\) for which
   \(K(\theta\chi_{E_*})\) has the same interior polynomial as
   \(K\chi_\Omega\), with \(K=\partial_{ee}\Delta^{-2}-c\Delta^{-1}\).
   Containment of its closed focal set in \(\bar\Omega\)
   implies \(\Omega=E_*\). For strictly negative \(c\) this is
   Song's result. The matching is for the second field with a
   density factor. In particular it does not prescribe the first
   field on an arbitrary trial ellipsoid.

2. For **any** reference ellipsoid \(E\) of extreme semiaxes
   \(a\ge s>0\), one absolute \(\epsilon_0>0\) suffices for
   \[
     \boxed{\quad
          \frac{|E\triangle\Omega|}{|E|}
             \le\epsilon_0(s/a)^5\quad\Longrightarrow\quad
                             \Omega=E_* .\quad}                   \tag{1}
   \]
   As a sufficient (not equivalent) reformulation, the threshold may be taken as
   \(\epsilon_1 A^{-15}\) with \(A=\operatorname{diam}(E)/|E|^{1/3}\).
   Both constants are independent of the nonpositive load.
   The exterior ball input makes them nonconstructive here.
   The reference \(E\) in (1) need not be the conclusion \(E_*\).

## 2. Matching, including the rank-two alternative

Set \(t=-c\ge0\), \(W=-K/(1+t)\) and
\(m(\omega)=(t+(\omega\cdot e)^2)/(1+t)\).
Then \(W\) has Fourier symbol \(m(\hat\xi)/|\xi|^2\),
strictly positive almost everywhere. Its real kernel is
\[
       \frac{t+(1-(e\cdot\hat x)^2)/2}{4\pi(1+t)|x|}.
\]
Use \(q=K\chi_\Omega/(1+t)\) on the body and extend it as
a single quadratic. In coordinates centered at the centroid it is
\(-M+x^\top Qx/2\), with \(M>0\) and \(Q\succ0\).
The linear term vanishes by averaging the odd gradient kernel,
the Hessian assertion follows by averaging
\(m(\hat\xi)\hat\xi\hat\xi^\top\) against the Fourier power
probability of the indicator, and \(q\) is negative in the
body by the kernel. In particular no assumption that the
centroid belongs to the body is needed.

Use probability area \(d\sigma\) on the sphere. For the
centered reference with squared axes \(G\succ0\) put
\[
 B(G)=\int\frac{m(\omega)}{\sqrt{\omega^\top G\omega}}\,d\sigma,
 \quad P_G=-2\sqrt{\det G}\,\nabla B(G),\quad
 \tau_G=\tfrac12\sqrt{\det G}\,B(G)=\tfrac12 P_G:G .
\]
The parabolic section calculation of Song's §2 or our
[covariance comparison](../notes/focal_covariance.md)
gives
\[
 W\chi_E(x)=\frac{\sqrt{\det G}}2
   \int\frac{m}{\sqrt{\omega^\top G\omega}}
    \left(1-\frac{(\omega\cdot x)^2}{\omega^\top G\omega}\right)_+
    d\sigma .
\]
In particular it is \(\tau_G-x^\top P_G x/2\) in \(E\)
and at least this polynomial everywhere. The calculation
holds also at \(t=0\).

For any fixed \(d_0>0\), minimize
\[
            J(D)=2d_0 B(D)+Q:D,\qquad D\succeq0 .               \tag{2}
\]
This is lower semicontinuous by Fatou and coercive because
\(Q\succ0\). On the positive cone the minimizer, if present,
is unique by strict convexity of \(r^{-1/2}\) and positivity
of \(m\) a.e. A null vector \(b\) with
\(t>0\) or \(b\cdot e\ne0\) precludes optimality because the
derivative of \(B(D+\delta I)\) tends to minus infinity
as \(\delta\downarrow0\), from the inverse cube singularity
about that direction. If the nullspace is a horizontal
two-plane at \(t=0\), the only remaining issue is rank one.

In that case \(D\) is a positive multiple of \(ee^\top\).
The same derivative still tends to minus infinity since
\(\int|\omega\cdot e|^{-1}d\sigma=\infty\).

Suppose \(t=0\) and \(D\) has rank two with horizontal
unit null vector \(b\). The matrix
\[
       Z=d_0\int\frac{(\omega\cdot e)^2\omega\omega^\top}
                          {(\omega^\top D\omega)^{3/2}}d\sigma
\]
is now finite. Let \(\Pi=I-bb^\top\). Varying the positive
block gives \(\Pi Q\Pi=\Pi Z\Pi\), and adding
\(\delta bb^\top\) gives \(Q_{bb}\ge Z_{bb}\). The derivatives
are justified by the displayed integrability and monotone
convergence from the right in the last variation. Rotations
mixing \(b\) with any vector in its orthogonal plane have
zero derivative of \(B\), by rotating the numerator and using
oddness in the \(b\) coordinate. Differentiation under the
integral here uses the integrable inverse square root alone.
The mixed variations of \(D\) generated this way span the
mixed block. Thus \(Qb=Q_{bb}b\). Finally
\[
              Z_{bb}=\operatorname{tr}(\Pi Z\Pi).
\]
Indeed write \(\omega=b\cos\varphi+v\sin\varphi\) with \(v\)
a planar unit vector. The surface Jacobian cancels the net
inverse sine from the numerator weight and the denominator.
The remaining polar integrals are those of \(\cos^2\varphi\)
and \(\sin^2\varphi\) over \([0,\pi]\).
Consequently \(2Q_{bb}\ge\operatorname{tr}Q\).

This contradicts a physical test. Put \(\chi=\chi_\Omega\)
and \(\mathcal T=\partial_{ee}\Delta^{-1}\). By the
[coordinate commutator](../notes/line_operator.md),
for this horizontal eigenvector we have inside the body
\[
 \begin{split}
 \mathcal T((b\cdot x)\chi)
   &= (b\cdot x)\partial_{ee}N
                           -2\partial_b H_{ee}\\
   &= (\operatorname{tr}Q-2Q_{bb})(b\cdot x).
 \end{split}
\]
Here \(N=\Delta^{-1}\chi,\ H=\Delta^{-2}\chi\).
The first step is just the kernel identity
\(\Delta^{-1}((b\cdot x)\chi)=(b\cdot x)N-2\partial_b H\).
At \(c=0\) the second step uses \(H_{ee}=q\) and its trace
equation. Pair with \((b\cdot x)\chi\) in full space.
The multiplier \((\hat\xi\cdot e)^2\) is strictly positive
a.e., so the coefficient must be **strictly positive**.
This excludes the rank-two boundary optimizer. At zero parameter the
algebraic obstruction uses the second-law polynomial and its Laplacian,
which yields the axial Newtonian derivative; the first-law geometric and
exterior estimates enter the subsequent isolation argument.

Thus the minimizer \(D\) is interior. It solves
\(\theta P_D=Q\) with \(\theta=d_0/\sqrt{\det D}\).
Every solution of the Hessian equation can be rescaled so
its determinant satisfies this last relation with the given
\(d_0\), since \(P_{rD}=P_D\). Uniqueness of the minimizer
therefore fixes both the shape and the density. The factor
\(r=M/(\theta\tau_D)\) in \(G_*=rD\) now fixes the size,
and the center is the minimum point of \(q\). This proves
the first matching assertion.

## 3. The sign needed from the body

Set \(\Theta=W\chi+q,\ \Theta_*=W(\theta\chi_{E_*})+q\).
Each vanishes on its own closed body. The section formula
gives \(\Theta_*\ge0\). By the
[vertical inequality](../notes/vertical_first_law.md)
for the first law \(N_e=A\cdot x\), with \(\alpha=A\cdot e\),
\[
      (1+t)\Delta\Theta
          =\alpha-N_{ee}+t(1-\chi)\ \ge0
\]
in distributions. For the probability \(\nu_s\) which is
the pushforward of uniform probability on the unit ball by
\(x_*+(G_*+sI)^{1/2}y\), \(\int\Theta\,d\nu_s\)
is nondecreasing from \(s=-\lambda_{\min}(G_*)\) to zero.
For smooth functions its derivative is
\(\tfrac14\fint_{B_1}(1-|y|^2)
 \Delta\Theta(x_*+(G_*+sI)^{1/2}y)\,dy\)
by integration by parts. Use mollification and continuity
for the general assertion including the degenerate endpoint.
Thus focal containment gives \(\int_{E_*}\Theta\ge0\).
For \(\sigma_*=\theta\chi_{E_*}-\chi\),
\[
 0\le\langle\sigma_*,W\sigma_*\rangle
        =-\int_\Omega\Theta_*-\theta\int_{E_*}\Theta\le0 .
\]
Strict positivity of the symbol a.e. gives \(\sigma_*=0\).
Thus \(\theta=1\) and the domains coincide by regular openness.
This is the field-matched argument of Song with a uniformly
normalized kernel. The possible zero of the multiplier on
a great circle causes no loss in this equality step.

## 4. Volume distance to an arbitrary reference

Translate to the center of \(E\), which may differ from \(x_*\).
Scale to longest semiaxis one and write \(1\ge b\ge s\)
for the other semiaxes of \(G^{1/2}\). The loading direction
is unrestricted. Write \(\eta=|E\triangle\Omega|/|E|\).
All implicit constants below are absolute. Assume
\(\eta\le\epsilon_0 s^5\).

**Filling.** From every point of \(E\setminus\Omega\),
including boundary points, the exterior ball property of
[ESCAPE](../notes/exterior_escape.md) gives an exterior ball
of radius at least a fixed positive multiple of the depth
in \(E\), contained in \(E\). See also the
[independent check](../notes/exterior_escape_audit.md).
Consequently the depth of such a point is at most
\[
         C |E\triangle\Omega|^{1/3}
               \le C\epsilon_0^{1/3} b^{1/3} s^2 .              \tag{3}
\]
This replaces the estimate from strict exterior forcing,
which degenerates at zero. In particular \(\frac12 E\subset\Omega\)
for small enough \(\epsilon_0\).

**Coefficient control.** On \(\Omega\cap E\) we have
\(p(x)=q(x)-x^\top P_G x/2+\tau_G=W(\chi_E-\chi)(x)\).
For every \(y\),
\[
                 \int_E\frac{dx}{|x-y|}\le C s .
\]
Indeed \(E\) lies in a cylinder of thickness \(2s\)
and base radius one. Drop the thin component in the
denominator and integrate the planar reciprocal distance,
uniformly bounded in the location of the pole. Hence
\[
                     \fint_E |p|\,\mathbf1_{\Omega}\le C s\eta .
\]

Equivalence of norms for quadratic polynomials on the fixed
ball \(|z|<1/2\), applied to \(p(G^{1/2}z)\), gives for
\(\rho=s\eta\)
\[
  |p(0)|+|G^{1/2}\nabla p(0)|
       +|G^{1/2}(Q-P_G)G^{1/2}|\le C\rho .                       \tag{4}
\]
A pointwise singular kernel estimate on the original small
symmetric difference would lose an important power here.

**Uniform relative Hessian.** Use \(d_0=\sqrt{\det G}\) in
(2) and relative variables
\(D=G^{1/2}(I+Y)G^{1/2}\). At \(Y=0\) the gradient has norm
at most \(C\rho\) by (4). Throughout \(|Y|\le1/2\) the
Hessian on a symmetric variation \(Z\) is bounded below by
an absolute positive constant times
\[
 \sqrt{\det G}\int
    \frac{m(\omega)(\omega^\top G^{1/2}ZG^{1/2}\omega)^2}
         {(\omega^\top G\omega)^{5/2}}\,d\sigma(\omega)
  =\int \frac{m(G^{-1/2}\xi/r)}{r^2}(\xi^\top Z\xi)^2\,d\sigma(\xi),
 \qquad r=|G^{-1/2}\xi|.
\]
Here \(d\sigma(\omega)=(\det G)^{-1/2}r^{-3}d\sigma(\xi)\),
from the polar change of variables. For
\(v=G^{-1/2}e/|G^{-1/2}e|\),
\[
   \frac{m(G^{-1/2}\xi/r)}{r^2}
       \ge \frac{(e^\top G^{-1/2}\xi)^2}{r^4}
       \ge s^4(v\cdot\xi)^2 .
\]

This uses \(m(\omega)\ge(e\cdot\omega)^2\), including at
\(t=0\). Compactness of the unit vector and unit symmetric
matrix spheres gives
\(\int(v\cdot\xi)^2(\xi^\top Z\xi)^2\,d\sigma\ge c_1|Z|^2\)
with \(c_1>0\), since a nonzero quadratic cannot vanish off
a great circle. Thus the Hessian is bounded below by \(c_2s^4\).
Also, by the same change of variables with a single factor,
\[
     G^{1/2}P_G G^{1/2}
      =\int\frac{m(G^{-1/2}\xi/r)}{r^2}\xi\xi^\top\,d\sigma
      \succeq (s^4/15)I .
\]
In particular \(\tau_G\ge s^4/10\).

Write \(l=\rho/s^4\le\epsilon_0 s^2\). On a sphere of radius
\(C l\le1/2\) about \(Y=0\), Taylor's lower bound makes (2)
strictly greater than its central value if \(C\) is large enough
and \(l>0\). Convexity puts the optimizer inside that sphere.
The case \(\eta=0\) is immediate by regular openness.
Thus for the optimizing matrix \(D\),
\[
       (1-Cl)G\preceq D\preceq(1+Cl)G,\qquad |\theta-1|\le Cl.
\]
The same estimates and (4) give \(G^{1/2}QG^{1/2}\succeq
(s^4/30)I\). Consequently
\[
     |x_*|\le |G^{-1/2}x_*|\le C l,\qquad
     |M-\tau_G|\le C\rho(1+l).
\]

Indeed \(x_*=-Q^{-1}\nabla p(0)\) and
\(-M=q(0)+\nabla p(0)\cdot x_*/2\).
The constant \(\tau_D\) is monotone in the Loewner order
by the nonnegative spatial kernel at the center, and is
homogeneous of degree one in \(D\). Therefore
\(M/(\theta\tau_D)=1+O(l)\), and after the size adjustment
\[
                  (1-Cl)G\preceq G_*\preceq(1+Cl)G .
\]

**Focal depth.** For a unit vector \(v\), write
\(h_E(v)=\sqrt{v^\top Gv}\le1\). The squared support function
of the centered focal set of \(G_*\), before shifting, is
bounded above by
\[
       (1+Cl) h_E(v)^2-(1-Cl)s^2\le h_E(v)^2-3s^2/4
\]
for small enough \(\epsilon_0\). The support gap is therefore
at least \(3s^2/8\) before shifting, at least \(s^2/4\)
after the shift \(x_*\). Containment in all the corresponding
half-spaces shows that every focal point has that much
Euclidean depth in \(E\). This exceeds (3) for one absolute
choice of \(\epsilon_0\). Section 3 applies. Finally
\(A^{-3}=\pi b s/6\le\pi s/6\) in this normalization, proving
the asserted power in \(A\).

This proof gives a volume test with arbitrary eccentricity.
It does not imply that every solution passes the test. No
matching of both fields by the reference has been assumed
or inferred before the final equality.
