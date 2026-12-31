> **Release v0.3.0 note.** Internal check note (Schur complement estimate).
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# Equilibrium tensor comparison and an aligned application

30 December 2026. Independent audit of
confocal_schur
(CS) Sections 1–3, SHA-256 prefix 3137D40C, followed by a
consequence for the three-dimensional loading. All tensor
pairings below are Euclidean trace pairings. Use positive
volume solids with connected exterior.

## 1. Audit of the signs and equality

With \(G=1/(3|\mathbb S^4|\,|X|^3)\), the kernel of
\(\Delta^{-2}\) is \(|X|^2G/2\) and its gradient is
\(-XG/2\). Consequently for the charge \(m_t=-\Delta u_t\),
\[
       G*(X m_t)=Xu_t-2\nabla\Delta^{-1}u_t .
\]
The sign uses \(\Delta^{-1}=-G*\). The kernel
\(X_i X_jG/2\) has angular-frequency Fourier transform
\(\delta_{ij}|\xi|^{-4}-4\xi_i\xi_j|\xi|^{-6}\).
Differentiating the inverse-square symbol introduces no
delta contribution in dimension five. In the integration
by parts outside a radius \(\varepsilon\), the two boundary
terms are \(O(\varepsilon)+O(\varepsilon^2)\) for smooth
compactly supported tests. The regularized spatial kernel
is bounded by \(C/|X|\), integrable on charge pairs since
the charges have compact support and finite Newtonian
energy. The potentials converge in \(L^2\) under
mollification. This verifies CS (2) including
\(\operatorname{tr}T(t)=\int u_t^2\).

For regular levels the outward velocity vector in the
pairing is \(D=n/g\), with \(D m_t=-\nabla\chi_t\).
Writing \(V=V(t)\), the mixed integral
\(\int D_i G*(X_j m_t)dm_t\) equals
\(tV\delta_{ij}-W_{ij}\) by the divergence theorem.
The diagonal term from the Schur pairing is
\(t\int D_i X_j dm_t=tV\delta_{ij}\). Thus the mixed
pair is **positive** \(W\), as in CS (3).
The trace of the Newtonian energy of \(D m_t\) is
\(V\) by Plancherel. Coarea gives
\(\int |D|^2 dm_t=-V'\), and the paired square of
\(D\) is \(-t V'-V\).

Inside \(0<t<1\), \(u_t'=\chi_t\) in \(L^2\) because
positive exterior levels have zero volume. This also
holds a.e. on the intervals used in the argument.
The exterior critical set has zero volume by analyticity,
so coarea gives the claimed absolute continuity up to
\(1\) from the left. The charge at the upper endpoint
can equivalently be handled by \(u_t\to u\) in \(L^2\).
The matrix equations give \((AB)'=2AB^2\), \(A'=\tau A\).
Consequently
\[
 \begin{aligned}
 A^{-1}\!\left[A\left(\tfrac12 B:T-tV\right)\right]'
 &=B^2:T-2B:W-(tV)'\\
 &=\tfrac12\iint G(X-Y)
       |D(X)-D(Y)-B(X-Y)|^2\,dm_t(X)dm_t(Y).
 \end{aligned}
\]
At the lower endpoint the bracket with the factor \(A\)
is \(O(t)\) by monopole decay and \(A=O(t^{5/3})\).
The remainder formula and the round constant six follow.

If the integrated square vanishes, on almost every
regular level there is one vector \(b_t\) with
\(D=BX+b_t\) on the entire level, by positivity of
the kernel and continuity. The normal points toward
increasing values of the corresponding centered positive
quadratic. Each compact component is a complete ellipsoid,
and two concentric nested surfaces cannot both have this
outward orientation as boundary components of a bounded
superlevel. The charge masses and first moments are fixed
by the compactly supported distribution
\(-\Delta(u-t)_+=m-m_t\). On the ellipsoid the equilibrium
charge is symmetric about its center, so that center is
the same at all selected levels. Taking levels up to one
determines the original smooth solid, using \(u<1\)
in the open exterior. Conversely dilation of a reference
ellipsoid multiplies \(k,S,\ell\) by the same squared
scale and preserves \(B(t)\). The confocal formula
indeed gives \(D=B(t)(X-X_0)\). Thus the asserted
equality case holds for the stated smooth class.

## 2. A consequence with the physical chord mass

Assume the aligned branch in the original Lipschitz class
where the smooth radial lift applies, \(0<c<1/2\).
The coordinate axes diagonalize the physical volume inertia,
with \(j_i=\int_\Omega x_i^2\) and vertical \(j=j_3\).
The centroid is the origin. Let \(N=\Delta^{-1}\chi_\Omega\),
\(F=N_3=az\) in the body, \(H=\Delta^{-2}\chi_\Omega\).
Here the subscript of \(N_3\) denotes differentiation.
Write \(L\) for the Hessian of the original fitted
\(H_{33}-cN\). Set
\[
 \beta_i=\frac1{j_i}\int_\Omega x_i\partial_iN,\qquad
 C_i=L_{ii}+c\beta_i=\frac1{j_i}\int_\Omega x_i\partial_i H_{33}.
\]
The physical chord mass is \(M=\int\delta(n)\,d\sigma(n)\)
from [chords](chords.md), with
probability area on \(\mathbb S^2\). Thus
\[
       \sum_i C_i=a-cM,\qquad
       \sum_i\beta_i=1-M.
\]
For \(s_i=j_i/j\), put
\(S_0=\operatorname{diag}(s_1,s_2,1,1,1)\) and
\(a_E=k(S_0)\). The latter is the physical vertical
Newtonian coefficient of the matched ellipsoid, since
the two extra unit factors of the determinant supply
the extra inverse vertical denominator. With
\(v=\widehat{\operatorname{diag}(s_1^{-1/2},s_2^{-1/2},1)n}\),
the chord formulas give
\[
 a_E-a=\int v_3^2\delta\,d\sigma,\qquad
     \int n_3^2\delta\,d\sigma=\tfrac13(1-2c)M .
\]

For the five-dimensional lift in CS normalize the equilibrium
potential to one. The charge is \(n_r/(ar)\,dS_5\) and
the lifted volume is \(V=2\pi j\), by
the aligned lift
Section 3. In the Fourier convention
\(\widehat f(\xi)=\int e^{-iX\cdot\xi}f(X)dX\), the exact
charge transform is
\[
        \widehat m(\xi_p,\xi_y)=
         \frac{2\pi}{a}\widehat\chi_\Omega(\xi_p,|\xi_y|).
\]
Indeed at a horizontal base point \(p\) with physical
half-height \(R(p)\), the disintegrated charge has mass
\(4\pi R(p)/a\) distributed uniformly on the vertical
two-sphere of that radius. Its transform contains the
factor \(\sin(R|\xi_y|)/(R|\xi_y|)\), while the physical
column transform is \(2\sin(R|\xi_y|)/|\xi_y|\).
This also follows by radial Fourier transformation
of the equilibrium field \(F(p,r)/(ar)\).

For \(\theta=\xi/|\xi|\) in dimension three write
\[
 d\mathcal M=\frac{|\widehat\chi_\Omega(\xi)|^2\xi_3^2}
                        {(2\pi)^3|\xi|^4}\,d\xi .
\]
Using CS (2) and integrating the vertical frequency
directions gives
\[
 \frac{a^2 T_{ii}}{2\pi}
  =\int (1-4\theta_i^2)d\mathcal M\quad(i=1,2),\qquad
 \frac{a^2 T_{vv}}{2\pi}
  =\int (1-\tfrac43\theta_3^2)d\mathcal M
\]
for each one of the three lifted vertical axes \(v\).
On the other hand \(H_{33}\) has symbol
\(-\xi_3^2/|\xi|^4\). Pairing \(\partial_i H_{33}\)
against \(x_i\chi_\Omega\), taking the real part and
integrating by parts in frequency yields
\[
       2 j_i C_i=\int(1+2{\bf1}_{i=3}-4\theta_i^2)\,d\mathcal M.
\]
At zero the cutoff error is \(O(\varepsilon)\) by boundedness
of the transform. At infinity it tends to zero by integrability
of \(d\mathcal M\). The original derivative pairing is valid
by local integrability of the symbol and \(L^2\) away from zero.
Therefore the horizontal entries on the preceding display for
\(T\) are \(2 j_i C_i\), and each vertical entry is
\(2j C_3/3\).

The trial \(S_0\) now gives
\[
  \frac{B(S_0):T}{2V}=\frac{a_E}{a^2}(a-cM).
\]
If the body is a nonellipsoid, the lift cannot be an ellipsoid
by its meridional section, and \(M>0\). Thus
\[
 \boxed{\qquad
 c<\frac{a}{a_E}\frac{a_E-a}{M}
    \ \le\ \frac{a}{a_E}\,\frac{(1-2c)\max_i j_i}{3j}.
 \qquad}                                                       \tag{1}
\]
The upper estimate uses \(v_3^2\le(\max_i j_i/j)n_3^2\).
Writing \(L_0=\max_i j_i\) gives the shape-only
threshold \(c\ge L_0/(3j+2L_0)\) for exclusion, without
a multiplicity assumption on any of the three physical
inertias. This comparison improves the simple uniform
\(k=1\) criterion of
integrated levels
when the minimum is simple. That note retains a different
eccentricity-dependent improvement at a multiple minimum,
so neither estimate in that generality should be discarded.
The factor \(a/a_E<1\) in (1) is available at every
nonzero chord mass.

## 3. Optimization over all tensor shapes

Set \(x_3=1,\ x_i>0\) for \(i=1,2\) and take the trial
shape \(S=\operatorname{diag}(s_1/x_1,s_2/x_2,1,1,1)\).
Writing \(q_x=\sum_{i=1}^3 x_i v_i^2\), the same calculation
as in (1) gives, on nonellipsoids,
\[
      \boxed{\quad
       (C_3+x_1 C_1+x_2 C_2)
            \int_{\mathbb S^2}\frac{v_3^2}{q_x}\,d\sigma(n)>a^2 .
       \quad}                                                    \tag{2}
\]
At the minimizing trial among these diagonal matrices one has
\[
 \frac{C_i}{\sum x_j C_j}=
  \frac{\int v_3^2 v_i^2/q_x^2\,d\sigma(n)}
       {\int v_3^2/q_x\,d\sigma(n)}\qquad (i=1,2,3).
\]
To see the existence and scope of the minimum, put
\(D=S^{-1}\) for a general five-dimensional trial.
The polar Gaussian formula gives
\(k(S)=\tfrac13\int_{\mathbb S^4}(\omega^\top D\omega)^{-1}
d\sigma_4\). Its proof is to integrate
\(\det(I+\ell D)^{-1/2}
=\int(1+\ell\omega^\top D\omega)^{-5/2}\,d\sigma_4\)
in \(\ell\), dividing by two. On the slice \(D:T=1\)
the objective is strictly convex. The positive definite
matrix \(T\) bounds the closed slice, and Fatou gives a
minimum of the lower semicontinuous extension there.
Any boundary minimizer has rank at most four. The derivative
toward a positive scalar matrix in the slice is \(-\infty\)
since \(\int(\omega^\top D\omega)^{-2}d\sigma_4=\infty\)
at such a matrix. This follows by radial integration in
the positive eigenspace. One may differentiate from the right
by monotonicity of the convex difference quotients and their
integrable upper bound at a fixed positive step. A boundary
point with infinite objective is already excluded.
Thus the unique normalized minimizer is interior.

In the aligned frame \(T\) is block diagonal by vertical
rotation invariance. Uniqueness and reflection invariance
in the horizontal eigenbasis of \(T\) reduce the full
minimum to (2) in that basis. For this purpose alone use
\(j_i=\int_\Omega x_i^2\) in the new basis and the
associated diagonal trial scales. The virial formula
for \(C_i\) remains valid with \(C_i=j_i^{-1}
\int_\Omega x_i\partial_i H_{33}\). No simultaneous
diagonalization of the full inertia and \(T\) is required.
In particular, on the two horizontal axes
one may also send the unused \(x_i\) to zero. For the active
axis \(j\), the integral then becomes
\(1/(1+\sqrt{x_j/s_j})\) by planar angular integration.
Minimizing the resulting quadratic in \(\sqrt{x_j}\) gives
\[
              C_3>a^2+\frac{a^4}{4s_j C_j}\qquad(j=1,2),
\]
with strictness from the strictly larger interior minimum
than \(a^2\). Here \(C_i>0\) follows from \(T>0\).

## 4. Exact vertical row and horizontal residual

Return to the physical inertia axes. Let \(p_i=\int X_i^2dm\)
denote the five diagonal second moments. They are
\(V s_i/a\) horizontally and \(V/a\) vertically.
Define \(b_i^*=V/p_i,\ r_i=D_i-b_i^*X_i\) at the top level,
\(\mathcal L\) the positive single-layer operator, and
\(\lambda=(1-2c)a/(2c)\). Then
\(\int X_j r_i\,dm=0\) for every \(i,j\), and
\(r_v=0\) on all three vertical axes by the prescribed normal
relation. The [affine layer identity](radial_lift.md)
gives \(\mathcal L[(D_i+\lambda X_i)m]\) affine on the
body, so its pairing with \(r_i\,dm\) vanishes. Hence
\[
  W_{ii}-b_i^*T_{ii}
     =-\int r_i \mathcal L[X_i m]\,dm
     =\frac{\|\mathcal L[r_i m]\|_{\dot H^1}^2}{b_i^*+\lambda}
     \ \ge 0.
\]
The first equality follows by expanding CS (3), using
orthogonality to the coordinates. Vertically it gives
\(W_{vv}=a T_{vv}\). Summing and using (1)'s calculation
before applying the bound yields
\[
 \boxed{\quad
 \sum_{i=1}^2\frac{\|\mathcal L[r_i m]\|_{\dot H^1}^2}
                         {b_i^*+\lambda}
       =\frac{2V cM}{a}
       <2V\frac{a_E-a}{a_E}
       \quad}
\]
on nonellipsoids. In particular the whole discrepancy in
this contraction is horizontal. For example in the remaining
isotropic physical inertia case (1) requires \(c<a(1-2c)\)
or \(\lambda>1/2\), so the rescaled lifted clamped Hessian
has strictly negative trace. Neither this fact nor stationarity
of the tensor trial by itself rules out smaller positive
physical \(c\).
