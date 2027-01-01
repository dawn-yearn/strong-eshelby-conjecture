# Tilted exterior tests, leading trace and simultaneous constraints

Principal, 1 January 2027. Independent check and extension of
[OpenCode's tilted hierarchy](../../opencode_astra/rim/tilted.md).
I use the same negative Newtonian kernel and spherical area measure.
This result is conditional on the stated common inner confocal core
for the chosen ellipsoid. It imposes no alignment and does not assume
that the body is a radial graph except in the second-variation example.

## 1. Common core and a finite sum

Let \(C=C^T>0,\ E=CB_1,\ C_t=(C^2+tI)^{1/2}\). Use \(e=e_3,\ Z=e\cdot X,\ d=1-2c\).
The support of \(f=1_\Omega-1_E\) misses a closed smaller
confocal ellipsoid \(E_{t_0}\) with regular \(C_{t_0}\).
Let \(h_Y=N[Y\,d\omega]\) mean the single layer on \(C\omega\)
continued from the exterior. Its trace operator S on the reference
sphere is invertible on each degree. In fact the harmonic extension
of polynomial Dirichlet data into E is polynomial of no higher degree.
Subtract the product of the defining quadratic with a polynomial
of degree two less to cancel the Laplacian. This works by injectivity
and dimension. In confocal coordinates rotate into principal axes
with squared semiaxes \(a_i\) to get
\[
 4p(t)\partial_t(p(t)\partial_t u)
     =-\sum_i(a_i+t)L_i^2u,\qquad
 \partial_n u\,dS=2p(t)\partial_t u\,d\omega,\quad p(t)=\det C_t .
\]
These follow from the normal speed \(\sqrt{q_t}/2\),
\(q_t=|C_t^{-1}\omega|^2\), and the rotational cofactor formula
in the linked calculation. In particular the exterior Dirichlet
operator preserves angular degree by uniqueness in each angular
Sturm equation and its exterior solution extends back to \(t_0\).
For interior Dirichlet data of degree j the polynomial extension
has at most degree j on every level. The interior flux operator
\(2p(0)\partial_t\) is self-adjoint in spherical area by Green's
formula, so it preserves each degree as well. This gives a short
alternative to examining its angular parities. The difference of
the two fluxes is the charge density. Its kernel is zero by uniqueness
of the globally harmonic decaying solution. This proves the statement
about S including the convention for its jump.

Let \(Y=\sum_{j=4}^J Y_j\) be a finite real sum, with \(Y_j\in\mathcal H_j\).
Put
\[
 a=Z(C\omega),\quad K=S^{-1}(a SY),\qquad D=d\,aY-K,\qquad
 T_Y=Z h_Y-h_K,\qquad w=C(e_1+i e_2).
\]
Multiplication by a only raises or lowers degree by one. For (1)
below impose
\[
  Y_j(w)=0\ (4\le j\le J),\qquad
  (\Pi_l D)(w)=0\ (3\le l\le J+1).                             \tag{A}
\]
These are homogeneous harmonic polynomial evaluations with the
complex bilinear pairing. Crucially, in the second set sum both
neighbors **before** imposing the condition. Then
\[
            T_Y|_{\partial E}=0,\qquad \int f T_Y=0 .           \tag{1}
\]
For verification use the flux
\(\int_{\partial E_{t_0}}(u\partial_n h_Y-h_Y\partial_n u)\)
with n outward from the core. When \(u=N[g]\) with g exterior to
the core this is \(\int g h_Y\) by Green's formula. For harmonic
polynomial u move the surface to zero confocal parameter and
subtract the interior flux, obtaining \(\int Y u(C\omega)\).
The two applications use different continuations across the
intermediate region. In the common core set \(M_f=N[Z f]\).
Both bodies obey the laws there, so
\[
 N_f=P_2+U(p),\qquad M_f=P_3+d ZU(p)+V(p),
\]
where p denotes the two horizontal coordinates and the \(P_i\)
are harmonic polynomials of degrees at most i. Indeed
\(\partial_e M_f=dN_f+Z\partial_e N_f-2K[f]\) with \(K[f]\)
the physical second potential. For the polynomial primitives
correct the constant or affine Laplacian with a planar polynomial.
The ellipsoid laws follow also by integrating quadratic plane
sections. The unknown planar harmonic U,V are single valued on
a neighborhood of the projected closed core by vertical intervals.
The two flux pairings with \(M_f,N_f\) kill the polynomials.
For harmonic polynomial U,V the remaining term is
\(\int(Y V((C\omega)_h)+D U((C\omega)_h))d\omega\).
Spherical even moment contractions give zero by (A), since only
powers of \(w\cdot\omega\) and their conjugates need testing and
no slots of a harmonic tensor can be paired together. For general
U,V scale their horizontal arguments by a common parameter s.
The power series suffice near zero and real analytic continuation
to \(s=1\) holds for the smaller-core flux integrals by compactness
and convexity of the projection. Only the polynomial calculation
uses values on the possibly larger reference surface. This proves
(1), verifying the one-degree result
including for a non-null w.

## 2. An exact formula for all low degrees

Return to a **single** \(Y_j,\ j\ge4\) without (A). Use
\(q=|C^{-1}\omega|^2\), \(W_Y=\partial_\rho T_Y(\rho C\omega)|_1\).
The following is stronger than the check on ellipsoidal velocities
alone.
\[
\begin{split}
 & W_Y\perp\mathcal P_{j}|_{S^2},\qquad qW_Y\in
                  \mathcal H_{j+1}+\mathcal H_{j-1},\\
 &\boxed{\displaystyle
 W_Y=(I-\Pi_{\le j-1})\,\frac{aY-K}{q\,\det C}} .             \tag{2}
\end{split}
\]
First, a harmonic exterior field v with smooth trace and decay
\(O(|X|^{-l-1})\) has trace perpendicular to degree below l.
Glue its regular interior harmonic extension. Its layer charge
annihilates harmonic polynomials of degree below l by the flux
at infinity. For polynomial trace tests pair the charge instead
with the interior trace of S of the test, extending it as a
harmonic polynomial of the same or lower degree. Symmetry proves
the assertion. Apply this observation to the spatial derivatives
of \(h_Y,h_K\), which decay one power faster than the layers.
Lower harmonic moments of the layers vanish by orthogonality.
Every component of
\[
          \nabla T_Y=e h_Y+Z\nabla h_Y-\nabla h_K
\]
therefore has trace perpendicular to polynomials of degree below j.
Since the trace is \(C^{-1}\omega W_Y\), this proves the first
orthogonality by factoring positive-degree monomials through
coordinates, and using \(\sum\omega_i^2=1\) for constants.
Differentiating in confocal parameter proves the two-band assertion
since \(q W_Y=2\partial_t T_Y(C_t\omega)|_0\).

Now use the actual interior layers in the formula for T. The
interior polynomial is zero on E's boundary and thus divisible by
\(|C^{-1}X|^2-1\), with quotient of degree at most \(j-1\).
For example divide by the last squared coordinate after normalizing
to the sphere and test both roots on an open disk. Hence its radial
derivative on the boundary has degree at most \(j-1\). The exterior
minus interior radial derivative is \((aY-K)/(q\det C)\)
by the jump and continuity. Orthogonal projection gives (2).

## 3. An injective leading block and quantitative dimensions

The map \(Y_j\mapsto\Pi_{j+1}W_{Y_j}\) is injective. Otherwise
pair qW with W in (2) to get \(\int qW^2=0\) on an element of
the kernel. Then the exterior biharmonic field has both zero
Dirichlet and Neumann data. Integrating by parts twice using its
decay gives \(\Delta T=0\), so \(\partial_e h_Y=0\).
Decay on vertical exterior rays yields \(h_Y=0\), proving the
claim by S. Thus the leading block has exactly codimension two
before (A). For a finite sum the first nonzero input degree
contributes a nonzero leading block that no higher input can
change. The truncated derivatives through degree \(J+1\)
are already independent in this sense.

For every bounded continuous radial velocity h of an actual
family relative to E with normalized radii \(1+\epsilon h+o(\epsilon)\)
uniformly, (1) gives
\[
             \int_{S^2}W_Y h^2=0\quad\text{for every (A)} .
\]
Indeed the leading integral is \(\epsilon^2\det C/2\) times
this expression, by zero trace. The bound on independent tests
for \(4\le j\le J\) together is
\((J+1)^2-16-2(J-3)-2(J-1)=J^2-2J-7\).
This exceeds the sum of the separate lower bounds by \(2(J-5)\)
for \(J>5\). These are dimension **lower bounds**, including when
some evaluations are dependent. In particular among polynomials
through degree \(J+1\), the orthogonal complement to the tests
has dimension at most \(6J+11\), compared with \((J+2)^2\).
The result does not imply that positive functions in that
complement are constant. In particular every polynomial through
degree four belongs to it. For spheroids the separate
weighted sign argument (working reference not included: research/20270101_principal/gram/confocal_review.md) uses much more
than a dimension count. No common sign for a distant arbitrary
body follows from the present expansion.
