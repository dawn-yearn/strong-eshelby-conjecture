> **Release v0.3.0 note.** Internal note: prolate clamped branches.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# A clamped bifurcation with just one negative pressure direction

30 December 2026. This strengthens the relaxed obstruction of
[the ball branches](clamped_branch.md). It uses the spheroidal
coordinates of [the finite test](finite_parameter_pencil.md) §§2–3, the shifted
[dipole comparison](shifted_dipole.md) and the fixed-domain
analytic argument in the ball note. This addresses only the
five-dimensional clamped gradient, without the distinguished
normal identity or exterior nonnegativity.

## 1. Statement

For each sufficiently large fixed \(N\) let \(E\) have semiaxes
\((N,1,1,1,1)\). Let
\[
  Q(\lambda)=\operatorname{diag}(B_i-\lambda(1-t_i))
\]
be the pressure matched to \(E\) in the notation of
[the finite test](finite_parameter_pencil.md) §1. Use
\[
    U=\tfrac12 X^\top Q(\lambda)X-N_K+\lambda J_K,\qquad
    N_K=-G*\mathbf 1_K,\quad J_K=-2G*u_K .
\]
There is a parameter \(\lambda_{\rm bif}(N)\sim1/(4\log N)\)
and an analytic curve \((\lambda(s),K_s)\), through
\((\lambda_{\rm bif}(N),E)\) at zero, for which
\[
          \nabla U=0\quad\hbox{throughout }K_s,\qquad
          Q_1<0<Q_2=Q_3=Q_4=Q_5 .
                                                               \tag{1}
\]
The parameter is positive and can be arbitrarily small by taking
\(N\) large first. The nearby \(K_s\), \(s\ne0\), are strictly
convex, nonellipsoidal, invariant under every coordinate reflection
and under the orthogonal group on the last four coordinates.
They have real analytic boundary and strict angular order between
the first and the transverse coordinates. The condition
\(D_i=n_i/g=aX_i\) fails already at first order in any distinguished
transverse coordinate. In particular these are not physical
counterexamples.

## 2. Analytic equation at the reference

Let \(B=\operatorname{diag}(N,1,1,1,1)\) in this section only,
\(X=B\omega\), \(q=\omega_1\), and set
\[
   A(t)=(1+t/N^2)^{-1/2}(1+t)^{-2},\quad
   k=\tfrac12\int_0^\infty A(t)\,dt,\quad
   D_t=\frac{q^2}{N^2+t}+\frac{1-q^2}{1+t}.
\]
On the reference face, \(g=1/(k\sqrt{D_0})\),
\(d\mu=g\,dS=(N/k)d\omega\), and \(X\cdot n=1/\sqrt{D_0}\).
Use the parametrization
\[
     X_f=(1+kD_0 f)X.
\]
Thus the initial normal velocity corresponding to \(f\) is
\(d=f/g\). Restrict \(f\) to even zonal functions of mean
zero in \(C^{j,\alpha}(\mathbb S^4)\), \(j\ge3,\ 0<\alpha<1\).
Let \(\Pi\) subtract the mean in \(d\mu\). Solve
\[
       \mathscr F(\lambda,f)
          =\Pi\left[\frac{n}{g}\cdot\nabla U(X_f)\right]=0 .    \tag{2}
\]
The normal and density multiplying the gradient are fixed at
the reference. This avoids a derivative loss in the coefficients
of the boundary equation. Since \(\operatorname{tr}Q=1-2\lambda\),
the interior field is harmonic. The obliqueness of \(n/g\)
on all nearby faces and the maximum and minimum principle with
Hopf show that (2) is equivalent to interior constancy, as in
the ball note. The reference solves (2) at every \(\lambda\).

Here are the analytic details for a nonspherical reference.
The compactly supported radial graph pullback of the ball note
can be conjugated by \(B\). After that pullback the Kelvin
transform on the fixed exterior gives a Dirichlet problem on
a smooth bounded inverted domain, with all perturbations away
from zero. Dirichlet Schauder estimates give analytic interior
and exterior solution operators and normal maps, as before.
The reference jump of the two normal maps is again an
isomorphism \(C^{j,\alpha}\to C^{j-1,\alpha}\).
Indeed its inverse is the single layer with surface-area
density, by the distributional jump identity, uniqueness of
decaying transmission and the following mapping bound for
the fixed smooth surface.

In a smooth four-dimensional face chart the localized kernel
of the trace layer has the form
\(|z|^{-3}b(x,|z|,z/|z|)\), \(z=x-y\), with \(b\) smooth up
to \(|z|=0\), away from the irrelevant origin of the angular
coordinate. This follows by factoring the distance of the two
parametrized points by \(|z|\). The leading coefficient is
even in direction. Differentiating at fixed \(y\) gives a
kernel of order \(-4\) with odd leading part and remainder of
order \(-3\). Its integral truncated at any centered radius
is uniformly bounded by that cancellation. In the derivative
of the potential subtract the value of the density at \(x\)
inside this differentiated kernel. The remaining constant
term is a smooth coefficient times that value, by integrating
the original kernel in \(z\) at fixed \(x\). The local part
of the subtracted integral on radius \(r\) is \(O(r^\alpha)\)
for \(C^{0,\alpha}\) data. In comparing points at distance
\(r\), the complementary contribution from the kernel difference
is bounded by \(C r\int_{2r}^1 s^{\alpha-2}ds\) by the next
derivative bound. The change of subtracted value contributes
\(O(r^\alpha)\) by uniform truncated cancellation, including
the annuli of comparable radii. This proves the gain to
\(C^{1,\alpha}\). Higher bounds follow by differentiating in
\(x\) at fixed \(z\) first, distributing derivatives over the
smooth coefficients and density. This proves all the bounded
inverses needed at the fixed face. The operator Neumann series
now gives the analytic inverse for nearby graphs, as in (4)
of the ball note. Thus (2) acts analytically in the original
Hölder space.

## 3. Linearized operator

Write \(S\) for the reference positive trace layer with density
relative to \(d\mu\), and \(\mathcal H f\) for the exterior
harmonic extension decaying at infinity. Its adjoint in the
form below uses \(d\mu\) on the face and ordinary exterior
volume measure. Let \(w=g^{-2}=k^2D_0\). On the mean-zero
subspace the shape derivative in (2) is
\[
    D_f\mathscr F(\lambda,0)=
             \mathcal L\,\Pi\,[\,w-2\lambda\mathcal H^*\mathcal H\,],
       \qquad \mathcal L=g^{-1}\Lambda^- S,                     \tag{3}
\]
where \(\Lambda^-\) is the interior normal derivative for
harmonic data. In fact \(\dot u=\mathcal H f\) in the exterior,
zero inside, and the interior variation of \(U\) is harmonic
with trace \(S[w f]-2\lambda(G*(\mathcal H f\,\chi_{E^c}))|_{\partial E}\).
The second trace is \(S\mathcal H^*\mathcal H f\), by testing
against the surface charge of any exterior harmonic Dirichlet
solution. Fubini is justified by decay \(O(|X|^{-3})\) of the
two exterior harmonic functions and local integrability.
The fixed interior calculation determines the derivative of the
gradient trace because the reference gradient vanishes throughout
the interior, as in §3 of the ball note. Finally \(S1=1\),
\(\mathcal L1=0\) and its range is mean-zero by the divergence
theorem, which explains the projection in (3).

The operator \(\mathcal L\) is an isomorphism on mean-zero
\(C^{j,\alpha}\) data. The layer \(S\) preserves the mean by
self-adjointness and gains one derivative. The interior Neumann
problem with normal data \(g\) times a given mean-zero function
has the required compatibility and yields the harmonic trace
with one more derivative, unique after fixing the mean.
The mapping \(\mathcal H^*\mathcal H\) is compact in this
Hölder space. For instance the potential of
\(\chi_{E^c}\mathcal H f\) has a trace bounded in
\(C^{j+2,\alpha}\). To see this, the contribution from a
source cutoff away from the face is smooth there with bounded
derivatives by harmonic decay. For the remaining cutoff source
solve a zero-Dirichlet Poisson equation on a fixed exterior
collar with another smooth boundary beyond the cutoff.
Schauder estimates give a \(C^{j+2,\alpha}\) solution and
\(C^{j+1,\alpha}\) derivative jumps on the two faces when
extended by zero. Subtracting their layers gives the volume
potential, with the indicated trace regularity. Applying
\(S^{-1}\) leaves one derivative of gain. Since \(\Pi w\)
on mean-zero data is invertible by division by the positive
function \(w\) and one scalar adjustment of the mean, (3) is
Fredholm of index zero. These inverses preserve even zonal
symmetry. The same Fredholm assertion also holds in the
unrestricted mean-zero space.

## 4. The tridiagonal calculation and a simple crossing

Let \(Y_m(q)\) be real orthonormal zonal harmonics with positive
leading coefficients, in \(d\mu\). Thus they are normalized
Gegenbauer polynomials with parameter \(3/2\), orthogonal in
the one-variable weight \(1-q^2\). We use even \(m\ge0\).
For each \(m\),
\[
 \mathcal H Y_m=R_m(t)Y_m(q),\qquad
 X=(\sqrt{N^2+t}\,\omega_1,\ \sqrt{1+t}\,\omega_\perp),
\]
where \(t\ge0,\ R_m(0)=1,\ R_m(\infty)=0\) and
\[
  R_m''+\left(\frac1{2(N^2+t)}+\frac2{1+t}\right)R_m'
                -\frac{m(m+3)}{4(N^2+t)(1+t)}R_m=0 .           \tag{4}
\]
The metric computation is the one in §3 of the finite test.
In particular the volume element in these coordinates is
\[
      \frac{k}2 (1+t/N^2)^{1/2}(1+t)^2 D_t\,dt\,d\mu .
\]
One can solve (4) on finite intervals with zero right value
and increase the intervals by comparison. The positive decaying
supersolution \(1/(1+t)\) bounds every solution from above.
This gives existence and the correct far condition. The
maximum principle in the scalar equation gives
\(0<R_{m+2}<R_m\) for \(t>0\). The extensions consequently
have finite \(L^2\) norm, also by exterior harmonic comparison
with a far sphere.

Use the symmetric pencil
\(B_\lambda=w-2\lambda\mathcal H^*\mathcal H\), first with
the constant included. Its matrix in these even degrees is
tridiagonal, because both angular weights \(D_0,D_t\) are
quadratic in \(q\). Its off-diagonal entry linking \(m,m+2\)
is
\[
 \langle Y_m,B_\lambda Y_{m+2}\rangle
    =-k(1-N^{-2})\langle Y_m,q^2Y_{m+2}\rangle
                   [\,k-\lambda I_m\,],\qquad
 I_m=\int_0^\infty\frac{(1+t)R_m R_{m+2}}{\sqrt{1+t/N^2}}\,dt .
                                                               \tag{5}
\]
Here \(\langle Y_m,q^2Y_{m+2}\rangle>0\) by the leading
coefficient in expanding \(q^2Y_m\). Formula (5) follows
by taking the coefficient of \(q^2\) in \(D_t\), namely
\(-(N^2-1)/((N^2+t)(1+t))\). All \(I_m\) are finite by
the displayed supersolution and strictly decrease with \(m\).
In particular the distinct crossings of the off-diagonal
entries cause no multiplicity at the selected parameter.

The key vector on the **full** even space is
\[
         f_{\rm dil}=\frac{1}{kD_0}
                  =\sum_{m\ {\rm even}} a_m Y_m .
\]
It is the dilation speed in our parametrization. Since every
dilate of \(E\) solves the same zero-gradient problem, all
positive rows of \(B_\lambda f_{\rm dil}\) vanish for every
\(\lambda\), by (3) also applied to the full-space derivative.
Each \(a_m>0\). Indeed \(1/D_0\) has a convergent geometric
series in \((1-N^{-2})q^2\), and the expansion of \(q^{2j}\)
has positive coefficients in all even degrees through \(2j\).
For the latter statement the three-term recurrence for
multiplication by \(q\) has positive neighbors by leading
coefficients and self-adjointness, and zero diagonal by parity.

Set
\[
        \lambda_{\rm bif}=k/I_2,\qquad
        f_* = f_{\rm dil}-a_0Y_0-a_2Y_2 .
\]
At this value the link \(2,4\) vanishes and all other links
are nonzero. The even mean-zero kernel is exactly the span
of the smooth function \(f_*\). For existence, the tail
of the dilation vector satisfies every row from four upwards
and does not couple to the row two. For uniqueness, the
diagonal entry at row two is nonzero: the full row applied
to \(f_{\rm dil}\) is zero, its link to zero is nonzero, and
both \(a_0,a_2\) are positive. A mean-zero solution therefore
has vanishing degree two. The remaining rows successively fix
all coefficients in terms of the degree-four entry since
all higher links are nonzero. The row calculations only
require orthogonal expansions in \(L^2(d\mu)\), as testing
the symmetric pencil against one polynomial gives finitely
many degrees. No norm convergence of a series of high
derivatives is needed.

The derivative of the pencil in the kernel direction has
strict negative pairing
\[
  \langle f_*,\partial_\lambda B_\lambda f_*\rangle
                      =-2\|\mathcal H f_*\|_{L^2(E^c)}^2<0 .
\]
After applying \(\mathcal L^{-1}\) to (2), the derivative
in \(f\) has range the mean-zero functions orthogonal to
\(f_*\), by symmetry and the index-zero assertion of §3.
The preceding pairing therefore gives transversality. Solve
the complement equation by the analytic implicit function
theorem with kernel coordinate \(s f_*\), and then the
remaining scalar equation after division by \(s\), as in
§3 of the ball note. This gives an analytic curve
\[
                 f(s)=s f_*+O(s^2),\qquad
                 \lambda(s)=\lambda_{\rm bif}+O(s).
\]
In particular the first relative radial variation is
\[
               k D_0 f_*=1-kD_0(a_0Y_0+a_2Y_2).
\]
It is a polynomial of degree four with nonzero leading
coefficient. A centered ellipsoid in the reference coordinates
would have squared inverse radial function of degree at most
two. This rules it out for small nonzero \(s\). The solids
retain positive curvature by continuity. They also retain
strict long-axis order: in normalized polar directions the
first and transverse inverse squared radial coefficients of
the reference differ strictly, and a small even smooth
perturbation changes the corresponding angular derivative
divided by the two coordinates by \(o(1)\), by odd division.

For spatial analyticity one need not assert rotation equivariance
of (2) at fixed anisotropic parameters. Use instead the equivalent
oblique equation on ordinary radial graphs over the sphere and
allow the full symmetric far matrix with prescribed trace to be
a parameter. Here are details. At the reference the ordinary
radial parametrization and the \(B\omega\) directions differ by
a **fixed** smooth analytic sphere diffeomorphism. The scalar
variation coordinates are related by multiplication with a fixed
smooth nonvanishing function. The ordinary radial direction test
at the reference can also be replaced by the fixed reference
normal test of (2). Keep a full graph variable, allowing the
mean to vary. In (2) absorbing the mean into the kernel adds
one finite direction, and the product map is still Fredholm
with finite-dimensional kernel and closed finite-codimensional
range by §3. It suffices to work with (2) on the full graph
space and to retain the free far-matrix parameter. Choose a
bounded projection of the graph variable onto its finite kernel
using integrals against fixed real analytic density functions.
Such functionals separate the kernel by density of polynomials
in \(L^2\). Choose any bounded projection onto the closed
finite-codimension range in the target and solve that projected
equation by the implicit function theorem, with kernel coordinates
and the matrix as finite parameters. This describes every nearby
solution by an analytic graph.

Take now any one of the small solutions and rotate its ordinary
radial function together with the matrix. These rotated objects
solve (2) for the rotated matrix, since the full gradient vanishes.
The kernel coordinates are analytic functions of the rotation:
change variables to put the rotation on the fixed analytic test
densities, using the analytic reference diffeomorphism and
nonvanishing analytic weights. To ensure continuity of the
rotations, one can carry out the full-space argument one
Hölder exponent lower than the original construction, in
\(C^{j,\alpha'}\), \(0<\alpha'<\alpha\). Its analytic graph
therefore gives an analytic rotation orbit in that space.
Evaluating at a point proves real analytic boundary as before.

## 5. Pressure signs and the vertical law

For the fixed degrees \(m=2,4\), the supersolution of §4 and
the lower barrier of §3 of the finite note give
\[
                   I_2\sim2\log N,\qquad
                   \lambda_{\rm bif}\sim(4\log N)^{-1} .
\]
Explicitly \(I_2\le\int_0^\infty(1+t)^{-1}(1+t/N^2)^{-1/2}dt
=2\log N+O(1)\). For any \(0<\gamma<2\), put
\(T_0=N^\gamma,\ \delta=10(1+T_0)/N^2\). On the interval
\([0,T_0]\) the subsolution
\((1+t)^{-1-\delta}-(1+T_0)^{-1-\delta}\)
lies below \(R_4\le R_2\), by substitution into (4).
Inserting it in (5) gives \(I_2\ge(\gamma+o(1))\log N\).
Finally \(k\to1/2\).

Thus the transverse pressure at the bifurcation tends to
\(1/4\), strictly positive. Here is a direct strict comparison
for the first entry, independent of the signed rigidity theorem.
Write
\[
     L_p=\int_0^\infty(1+t)^{-1}(1+t/N^2)^{-p}\,dt,\qquad
     \lambda_*=B_1/(1-t_1).
\]
For \(p=(m+1)/2\),
\((1+t)^{-1}(1+t/N^2)^{-p}\) is a supersolution of (4):
the left side divided by this trial is
\[
       \frac{p(p+1/2)}{(N^2+t)^2}
            -\frac{(m+1)(m+2)}{4(1+t)(N^2+t)}\le0 .
\]
Applying it for \(m=2,4\) gives \(I_2\le L_{9/2}\).
The coefficient formulas for \(B_1,t_1\) give
\[
      k/\lambda_*=
        \frac{L_{3/2}}{\int_0^\infty
                  (1+t)^{-2}(1+t/N^2)^{-3/2}\,dt}-1
                   > L_{3/2}-1.
\]
But \(L_p-L_{p+1}\to1/p\) by \(t=N^2v\) and dominated
convergence. Consequently
\[
    \liminf_{N\to\infty} (k/\lambda_*-I_2)
                      \ge 2/3+2/5+2/7-1=37/105>0 .
\]
Hence \(\lambda_{\rm bif}>\lambda_*\), making \(Q_1<0\).
Continuity now gives (1) for all sufficiently small \(s\).
This also agrees with [the shifted comparison](shifted_dipole.md):
for fixed \(N\) a zero entry at the reference would leave
room in its rigidity range for nearby pressures.

Finally, suppose along a sequence of nonzero parameters tending
to zero that \(D_i=aX_i\) in some transverse coordinate. Then
also \(S X_i\) is proportional to \(X_i\) there by the
clamped gradient and \(a+\lambda>0\). Indeed
\((a+\lambda)S X_i=(Q_i+\lambda)X_i\).
In particular \(\partial_iN_K=S D_i\) on the face is linear
in \(X_i\), and hence so in the interior by harmonicity. By
the transverse orthogonal symmetry the assertion holds in all
four transverse coordinates. The scalar coefficient is
differentiable at zero, for instance by differentiating the
corresponding interior Hessian at the origin. The first
variation of \(N_K\) would then be quadratic in the interior
by harmonicity and reflection. But its trace is \(-S[w f_*]\),
where \(w f_*=k^2D_0 f_*\) has nonzero degree four. The
reference layer preserves the space of zonal harmonics of
degrees zero and two by an elementary verification.
Constants are preserved, and the harmonic quadratic
\(X_1^2-|X_\perp|^2/4\) restricts to a linear combination of
one and \(q^2\). Its normal derivative divided by \(g\) has
the same two-degree bound since \(n_i/g=kX_i/s_i\).
The exterior derivative divided by \(g\) preserves the zonal
degree by (4) and \(\partial_n t/g=2k\) on the reference.
Thus the inverse layer maps the space of zonal degrees zero
and two into itself. This contradicts the degree-four density.
It also excludes first-order compatibility of the vertical
normal constraint by the same differentiated identities.

## 6. The exact gap and the scale of the signed estimate

The order in the [signed comparison](shifted_dipole.md) cannot
be improved in the relaxed class, up to a universal constant.
In fact
\[
   \boxed{\qquad
        k/\lambda_* - I_2\ \longrightarrow\ \frac{13}{6},
        \qquad
        \frac{-Q_1}{\lambda_{\rm bif}\,(r_c/R)^3}
                          \ \longrightarrow\ \frac{13}{4}
             \quad\text{at the bifurcation points}.
           \qquad}                                              \tag{6}
\]
Here \(R=N\) is the enclosing radius at the reference and
\(r_c^3=m/(3|\mathbb S^4|)\) as in that comparison. For each
fixed \(N\) one can take a small enough **nonzero** amplitude
in (1) that the ratio based on the new solid differs by less
than \(1/N\) from its reference value. Thus the same limit
holds on actual nonellipsoidal clamped solids. This statement
does not assert the numerical constant \(13/4\) is optimal.

To prove it, put \(d=N^2-1,\ x=\sqrt{(N^2+t)/d}\), and
\(x_0=N/\sqrt d\), so \(x_0^2-1=1/d\). Use the Legendre
functions \(\mathsf Q_j\) on \(x>1\), normalized by
\[
 \mathsf Q_j(x)=\tfrac12\int_{-1}^1\frac{\mathsf P_j(y)}{x-y}\,dy,
 \qquad \mathsf Q_0(x)=\tfrac12\log((x+1)/(x-1)),
\]
where \(\mathsf P_j\) are the Legendre polynomials with value
one at one. They solve
\(((x^2-1)\mathsf Q_j')'=j(j+1)\mathsf Q_j\).
This follows by passing the Legendre operator through the kernel
and integrating by parts in \(y\), with zero endpoint term.
Their decay at infinity is \(O(x^{-j-1})\), by polynomial
orthogonality, and the corresponding differentiated bound follows
by the same expansion. For fixed \(j\), as \(x\downarrow1\),
\[
  \mathsf Q_j=\mathsf Q_0-H_j+O((x-1)|\log(x-1)|),\qquad
  (x^2-1)\mathsf Q_j'=-1+O((x-1)|\log(x-1)|),
\]
where \(H_j=\sum_{k=1}^j1/k\). For example the integral gives
\(\mathsf Q_1=x\mathsf Q_0-1\) and the standard polynomial
recurrence
\((j+1)\mathsf Q_{j+1}=(2j+1)x\mathsf Q_j-j\mathsf Q_{j-1}\)
for \(j\ge1\). Induction gives these two expansions.

In the variable \(x\), (4) becomes
\((x^2-1)R_{xx}+4xR_x-m(m+3)R=0\), the differentiated
Legendre equation of degree \(m+1\). Hence, for large \(N\)
and the fixed degrees used below,
\[
               R_m(t)=\mathsf Q_{m+1}'(x)/
                              \mathsf Q_{m+1}'(x_0).
\]
It follows that
\[
 \begin{aligned}
 I_2&=\frac{2N d^{3/2}}{\mathsf Q_3'(x_0)\mathsf Q_5'(x_0)}
         \int_{x_0}^\infty (x^2-1)\mathsf Q_3'\mathsf Q_5'\,dx,\\
 L_{3/2}&=\frac{2N^3}{d^{3/2}}
         \left(\mathsf Q_0(x_0)-\frac1{x_0}\right).
 \end{aligned}
\]
Both prefactors are \(2+O(N^{-2}\log N)\). The integrals
in these formulas are \(O(\log N)\). The denominator in
the formula for \(k/\lambda_*\) of §5 is
\(1+O(N^{-2}\log N)\), by splitting at \(N^2\).
Integration by parts and the Wronskian give
\[
 \begin{aligned}
 \int_{x_0}^\infty (x^2-1)\mathsf Q_3'\mathsf Q_5'\,dx
     &=-(x_0^2-1)\mathsf Q_3'(x_0)\mathsf Q_5(x_0)
                                  -12\int_{x_0}^\infty\mathsf Q_3\mathsf Q_5\,dx,\\
 18\int_{x_0}^\infty\mathsf Q_3\mathsf Q_5\,dx
     &=-(x_0^2-1)(\mathsf Q_3\mathsf Q_5'-\mathsf Q_3'\mathsf Q_5)(x_0)
         =H_5-H_3+o(1).
 \end{aligned}
\]
Thus \(k/\lambda_* - I_2\) tends to
\[
    2\left[H_5-1+\frac{12}{18}(H_5-H_3)\right]-1=\frac{13}{6}.
\]
Finally \(B_1/k\sim N^{-2}\),
\(-Q_1/\lambda_{\rm bif}=(B_1/k)(k/\lambda_* - I_2)\),
and \((r_c/R)^3=1/(3kN^2)\sim2/(3N^2)\), proving (6).

## 7. Independent numerical check

A short local calculation uses reduction
of order from the polynomial interior solutions of (4), without
the Legendre functions of §6. It also computes the crossing by
the degree-two row restricted to the first two coefficients of
the dilation vector. Their relative discrepancy at 8,000
logarithmic quadrature intervals was below \(5\cdot10^{-10}\)
on the six displayed axes. The small-aspect cases show why the
one-negative-entry conclusion is stated for sufficiently large
\(N\).

| \(N\) | \(\lambda_*\) | \(\lambda_{\rm bif}\) | \(Q_1\) | \(Q_\perp\) | \(k/\lambda_*-I_2\) |
|---:|---:|---:|---:|---:|---:|
| 2 | 0.352370 | 0.957279 | −0.137137 | −0.194355 | 0.74102 |
| 4 | 0.240329 | 0.572512 | −0.035651 | −0.027344 | 1.11611 |
| 10 | 0.149489 | 0.293253 | −0.004562 | 0.104514 | 1.60646 |
| 32 | 0.092641 | 0.147198 | −0.000285 | 0.176472 | 1.99419 |
| 100 | 0.065690 | 0.091189 | −0.0000194 | 0.204410 | 2.12744 |
| 300 | 0.051039 | 0.065468 | −0.00000157 | 0.217267 | 2.15897 |

## 8. Without axial reflection the ratio can be reduced to \(5/2\)

There is a second branch, in the full zonal space with no imposed
reflection of the first coordinate. In this case use the
off-diagonal crossing
\(\lambda_{\rm odd}=k/I_1\) between degrees one and three.
The radial comparison of §4 works in every nonnegative degree,
so this value is distinct from every other crossing in either
parity. The Legendre calculation of §6 applies with
\(\mathsf Q_2,\mathsf Q_4\) instead of \(\mathsf Q_3,\mathsf Q_5\).
Consequently
\[
       k/\lambda_*-I_1 \longrightarrow
      2[H_4-1+(6/14)(H_4-H_2)]-1=5/3 .
\]
In particular \(Q_1<0<Q_\perp\) for large fixed \(N\).

The full-space special vector for the odd rows is
\[
              f_{\rm trans}=\frac{q}{NkD_0},
\]
the speed of axial translation. Every odd coefficient is
positive by the same recurrence as for dilation. Its image
under \(B_\lambda\) has only degree one, and is nonzero
when \(Q_1\ne0\). Indeed translating the reference ellipsoid
by \(s e_1\) changes the interior field \(U\) at fixed points
by \(s Q_1 X_1\) up to an additive constant and higher powers
of \(s\). The formula (3) for the interior trace applies to
this translation speed. The reference \(S^{-1}\) preserves
the degree-one zonal space: exterior separation gives the
exterior normal derivative divided by \(g\) in this space,
and \(n_1/g\) is proportional to \(X_1\). Oddness removes
the constant.

At the crossing the first diagonal entry is therefore nonzero
and the mean-zero odd kernel consists of the tail of
\(f_{\rm trans}\) after its degree-one term is removed. The
even mean-zero block has zero kernel. In fact its higher
row recurrence determines every entry from the first two
entries including the constant one. Comparing to the
dilation vector, any nonzero solution with zero constant
would be independent of it. For two such solutions
\(a_m,b_m\) the discrete Wronskian
\[
     \langle Y_m,B_\lambda Y_{m+2}\rangle
                         (a_m b_{m+2}-b_m a_{m+2})
\]
is constant in \(m=0,2,\ldots\) by the common symmetric
recurrence at rows at least two. It vanishes at infinity
since the links are uniformly bounded by (5) and both
coefficient sequences are square summable. With nonzero
links and \(a_0>0\) this excludes the independent solution.

The same complement solve and simple crossing therefore give
the odd branch. Its relative radial speed has a nonzero cubic
coefficient by subtraction of the degree-one term multiplied by
\(kD_0\). The capacitary centroid is zero: integrating the
clamped gradient against equilibrium charge gives
\(Q\int X\,d\mu=0\), and here \(Q\) is nonsingular. Thus an
ellipsoid would again be centered, excluded by the radial
variation. The vertical normal identities fail by the
same argument with cubic in place of quartic. In the
volume-potential argument, a linear term in the first
coordinate is allowed and does not affect the degree test.

This yields a sequence of smooth strictly convex nonellipsoids
with
\[
               -Q_1/(\lambda\eta)\longrightarrow 5/2.
\]
The even branch of §1 retains all reflections and strict
angular order, while the odd branch is only used for the
unrestricted sign comparison.

## 9. Full kernel simplicity by a transverse Hardy inequality

For sufficiently large \(N\) the two crossings of §§4,8 are
simple even in the **full mean-zero graph space**. This check
does not impose any symmetry restriction on possible extra
solutions of the linearized equation. The unnormalized space
also contains the dilation direction at every parameter.

For the even crossing the possibility of an odd zonal kernel
is excluded by the discrete Wronskian argument of §8. All the
odd links are nonzero, and any odd kernel vector and the
translation vector have matching homogeneous recurrences on
rows three and above. The constant Wronskian must be zero at
infinity, forcing proportionality down to degree one. But
the degree-one response of the translation vector is nonzero
since \(Q_1\ne0\). The reverse parity was already checked at
the odd crossing.

For the remaining modes split off the zonal projection by
averaging over the transverse orthogonal group. Both the
pencil and the mean projection commute with this averaging.
Take \(f\) with zero such average and let \(v=\mathcal H f\).
It has zero angular mean in the transverse four-dimensional
variables on every transverse sphere in the exterior. Put
\[
     \rho=|X_\perp|,\qquad W=\rho^2+X_1^2/N^2-1
\]
in this section. All volume integrals below are exterior.
Integration of \(W\Delta(v^2)\), using \(W=0\) and exterior
domain normal derivative \(-2\sqrt{D_0}\) on the face, gives
\[
       \int W|\nabla v|^2
       =(4+N^{-2})\int v^2+\int_{\partial E}\sqrt{D_0}f^2\,dS .
                                                               \tag{7}
\]
The outer terms vanish by \(v=O(|X|^{-3})\) and the corresponding
first derivative decay. On each fixed longitudinal slice the
angular Poincaré inequality on \(\mathbb S^3\) has first
eigenvalue three. Meanwhile
\[
 \begin{aligned}
  \int W|\partial_\rho v+3v/\rho|^2
       &=\int W|\partial_\rho v|^2
                       +3\int (W/\rho^2)v^2-6\int v^2 .
 \end{aligned}
\]
Indeed integrate the cross term against \(\rho^3d\rho\).
The endpoint term vanishes at \(W=0\), or at the axis where
the factor \(\rho^2\) vanishes, and at infinity by decay.
The angular inequality bounds the middle term on the right
by the angular part of \(\int W|\nabla v|^2\). Thus the latter
integral is at least \(6\int v^2\). More generally for purely
transverse angular degree \(s\ge1\), use the coefficient
\(s+2\) in the radial square and the eigenvalue \(s(s+2)\)
to obtain \(2(s+2)\int v^2\).

Together with (7) and \(w=g^{-2}=k^2D_0\) this gives
\[
        \langle f,w f\rangle
         = k\int_{\partial E}\sqrt{D_0}f^2\,dS
         \ge k(2-N^{-2})\int v^2 .
\]
Hence on this entire angular complement the pencil is positive
definite for \(\lambda<k(1-1/(2N^2))\). The latter threshold
tends to \(1/2\), whereas both selected crossings tend to zero.
This excludes every remaining kernel.
