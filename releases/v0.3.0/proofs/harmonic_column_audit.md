> **Release v0.3.0 note.** Internal audit of the Clifford trace argument with a fixed non-harmonic quadratic column.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# A fixed quadratic with nonzero Laplacian in the level quotient

30 December 2026. I checked the [principal Clifford argument](harmonic_hierarchy.md)
for the static trace and the monotone hierarchy. The fixed extra
column below has a signed remainder. A static lower bound survives
at full strength. I have no sign for the derivative of this enlarged
quotient in general.

## 1. The Clifford enlargement

Write \(d\) for the number of real polynomial tests modulo constants
and \(m\ge2\) for their maximum degree. Take all harmonic polynomials
up to degree m and append any one quadratic of nonzero trace.
Equivalently the prescribed Laplacians are arbitrary constants.
In the notation of the principal calculation, enlarge the
left-monogenic space to
\[
 \mathcal M'=\{F\in {\rm Cl}_n[X]_{\le m-1}:
                       \mathcal D F\ \text{is constant}\}.
\]
This adds \(2^n\) dimensions since
\(\mathcal D(X a)=-na\) for a constant Clifford coefficient a.
The enlarged space remains invariant under all right multiplications.
Its pure vector part consists precisely of the gradients of the
enlarged polynomial space. Consequently, writing \(H'\) for these
gradients and using the volume Fourier energy of the principal note,
\[
 \binom{n+m-2}{n-1}+1-\operatorname{tr}(A B^{-1})
    =\sum_{F\in{\rm ONB}(\mathcal M'\ominus H')}
                \mathcal A_K(F_1) \ge0 .                       \tag{1}
\]
In the left side B is the Gram of the gradients in \(L^2(K)\)
and A is the Gram of their whole-space longitudinal projections
after multiplication by the indicator of K. In particular for
\(q\) of trace \(d_0=\Delta q\) the source in A is
\(\partial_n q\,dS-d_0\chi_K\).

I checked the key basis change independently. The scalar slot after
right multiplication by a real unit vector \(\theta\) is minus the
dot product of the vector slot with \(\theta\). This is an orthogonal
change of real basis, even though the frequency evaluation is complex.
The trace may therefore be computed at each \(\xi\ne0\) using
\(\theta=\xi/|\xi|\). The scalar slot computes a \(2^{-n}\) fraction
of the full trace since the monomial right multiplications are signed
permutations of the slots. Integration uses Plancherel only after
this step. In dimension three the same proof works with the four
quaternion slots instead. For \(n=3,m=2\), \(\mathcal M'\) is the
entire affine Clifford space. Formula (1) reduces to subtracting just
the three weighted rotations from the full affine trace four, as
expected from [HARMONIC (2)](../notes/harmonic_degree_two.md).

## 2. Static lower bound without differentiation

Use the notation in [HARMONIC §1](../notes/harmonic_degree_two.md). On a regular
level let \(Z_f\) have its prescribed values f on the entire
solid, with the minimum energy harmonic extension outside. Neither
harmonicity of f nor charge centering is needed for
\[
 M=t^2 C-tP\succeq t^2 B,\qquad
 M-T=\operatorname{Gram}_{\dot H^1}(t Z_f-S f)\succeq0 .        \tag{2}
\]
For the first inequality the exterior energy of \(Z_f\) is
at least \(P/t\), by expanding
\(\int_{\rm ext}u^2|\nabla(Z_f/u)|^2\) and using the exterior
harmonic equation for u. On the surface \(u=t\) and the exterior
domain normal derivative is \(g\). The contribution from large
spheres vanishes by decay. The second identity uses only
\(\langle Z_f,Sf\rangle_{\dot H^1}=P\). Both M and T kill constants.

Let \(q^\perp\) be q minus its M-orthogonal projection on the
harmonic tests. In a basis ending with this column M is block
diagonal. Thus on every regular level
\[
 \operatorname{tr}(TM^{-1})_{\rm enlarged}
   =\operatorname{tr}(TM^{-1})_{\rm harmonic}
                 +\frac{\|q^\perp\|_{t-S}^2}{M(q^\perp,q^\perp)}
   \ \ge\ \binom{n+m-2}{n-2}-1 .                               \tag{3}
\]
The principal monotone hierarchy was used only for the original
harmonic space. In dimension three the right side is m.
The same static argument applies to any added column at a fixed
level, including the corrected harmonic value \(q-d_0N_t\) when
independent modulo constants. On an ellipsoid a multiple of the
defining quadratic vanishes on the boundary, has the required
nonzero Laplacian, and is M-orthogonal to the harmonic tests by
integration by parts. Hence the enlargement by q adds precisely
zero to the quotient on every ellipsoid. In particular T in the
enlarged system can be singular even on a regular level.

## 3. Exact derivative with all volume corrections

This section uses a **fixed** vector f with \(\Delta f=l\) constant
and allows any dimension \(n\ge3\). No centering varying in time is
required. Work at a regular level, with \(\chi=\mathbf1_{K_t}\),
\(G\) the positive Newton kernel, and
\[
 \begin{gathered}
 b=\int_{K_t} f,\quad U=G*\chi,\quad E=\int_{K_t}U,\quad
 H=\partial_n(f-Z_f^+),\quad z=tH/g-f,\quad
 Y=t Z_f-Sf,\quad w=\int_{K_t}Y,\\
 N=M-T,\quad W_{ij}=\int_{K_t}\nabla f_i\cdot\nabla Y_j,\quad
 D_i=-\operatorname{div}(\chi\nabla f_i),\quad
 A_{ij}=\int D_i(G*D_j).
 \end{gathered}
\]
The last pairing is in the energy duality. In particular
\(W_{ij}=\langle G*D_i,Y_j\rangle_{\dot H^1}\).
By the source of \(Z_f\) and the argument of (2),
\[
 -\Delta Y=z\mu_t-tl\chi,\qquad S z=Y+tl U,\qquad
 N=\operatorname{Gram}_{\dot H^1}Y .
\]
On the surface \(Y=(t-S)f\). It follows that
\[
 \begin{aligned}
 \langle z,(t-S)f\rangle &= N+t l w^\top ,\\
 \langle z,S z\rangle &= N+t(l w^\top+w l^\top)+t^2 E l l^\top .
 \end{aligned}                                                  \tag{4}
\]
The derivatives at fixed f are
\[
 \begin{aligned}
 P'&=-2B-b l^\top-l b^\top,\\
 M'&=2t B-\langle z,z\rangle+t(b l^\top+l b^\top),\\
 T'&=2t B-2(W+W^\top)-(w l^\top+l w^\top).
 \end{aligned}                                                  \tag{5}
\]
The first is the Laplacian of the products, with the negative sign
for shrinking superlevels. The shape derivative of C is unchanged
because it uses only the fixed interior values, matching tangential
derivatives and exterior harmonicity. For T, in a scalar contraction
the pair-kernel calculation gives
\(-\int_{K_t}\Delta(t f^2-2f S f+S[f^2])\), which gives the
last line after polarization.

Suppose first \(T\succ0\). Put \(K_0=M^{-1}TM^{-1}\),
\(r=z-NT^{-1}f\) and \(e=G*D-tB M^{-1}Y\), the latter a vector
of full-space potentials. Then
\[
 \boxed{\begin{aligned}
 [t\,\operatorname{tr}(T M^{-1})]'={}&d-2\operatorname{tr}(A B^{-1})
       +2\operatorname{tr}\big(B^{-1}\operatorname{Gram}_{\dot H^1}e\big)\\
   &+\operatorname{tr}\big(K_0\langle r,(t-S)r\rangle\big)
                       +t^2(E l^\top K_0 l-2l^\top K_0 b).
 \end{aligned}}                                                 \tag{6}
\]
Indeed (4) yields
\[
 \langle r,(t-S)r\rangle=t\langle z,z\rangle-MT^{-1}M+M
   -t\big[l w^\top T^{-1}M+MT^{-1}w l^\top\big]-t^2 E l l^\top.
\]
The terms involving w give \(-2t\,w^\top M^{-1}l\) after taking
the trace against \(K_0\), exactly the extra contribution of
\(T'\) in (5). The two remaining volume corrections give the
last parentheses of (6). Thus ignoring the Laplacian source in
the second column of [HARMONIC (4)](../notes/harmonic_degree_two.md) would miss a
specific term.

There is also a version of (6) when T is singular. Interpret the
third term on the right involving r by
\[
 \left\|T^{1/2}M^{-1} z
      -(T^{+1/2}-T^{1/2}M^{-1})f\right\|_{t-S}^2
                  + \dim\ker T,                               \tag{7}
\]
where the norm sums over components and \(T^{+1/2}\) is the
Moore–Penrose inverse of \(T^{1/2}\).
The squared norm in (7) is congruence invariant. Indeed the
boundary column f modulo constants lies in \({\rm ran}\,T\),
and expanding the square uses the Moore–Penrose inverse only
on pairs in that range, where it gives the intrinsic inverse
pairing. Equivalently expand using
\(T^{1/2}T^{+1/2}f=f\) modulo constants and
\({\rm tr}(T^+T)={\rm rank}\,T\).
To check (7), replace the basis by a fixed congruence making
\(M=I,\ T=\operatorname{diag}(\beta_i)\) at the level in
question. The formula (6) may be verified there by the scalar
expansion on each nonzero \(\beta_i\). If \(\beta_i=0\), the
trace of \(f_i\) is constant so \(T_{ii}'=0\). In that direction
\(Y_i\) vanishes at the face and \(W_{ii}=-l_i w_i\).
Also \(N_{ii}=1=\|Y_i\|_{\dot H^1}^2\) and
\(t l_i w_i=-1\), by the source of Y. Because Y vanishes
outside and has gradient \(t\nabla f_i\) inside, \(t^2 B_{ii}=1\).
In the expansion of the first line of (6) the corresponding
contribution after cancellation of the A traces is
\(1-4tW_{ii}+2t^2 B_{ii}N_{ii}=-1\). The additional unit in
(7) therefore gives the correct zero derivative.

Formula (6) leaves a signed scalar \(l^\top K_0 b\).
Even if it were harmless, (1) and the dimension count would give
only the lower constant of (3) minus one without a further estimate.
This is why the static projection in §2 is useful in the present
problem.

## 4. Independent checks of the principal sharpness proof

I checked §§1, 3, 4 of
[clifford_trace.md](harmonic_hierarchy.md),
SHA-256 prefix 9777DA8F. The argument checks out, conditional only
on the regularity and level setup there. Here are the points most
sensitive to normalization and loss of powers.

* The degree-k vector summand V has \(dV\) of degree \(k-1\).
  If \(dV\) is coclosed, then
  \(\delta(x^\flat\wedge dV)=-[(n-2)+(k-1)]dV\).
  This accounts for both the form degree and the polynomial degree.
  The monogenic completion really has vector part V. For a projected
  volume field to have zero longitudinal energy is equivalent to
  vanishing distributional divergence after cutoff to the solid.
  When the bulk field is divergence free this is exactly zero
  normal component. Thus the implication from the static trace
  equality to the tangent projection holds.
* With \(B_s=(L^{-1}+sI)^{-1}\), differentiating the power of
  \(b-X^\top B_s X\) against the weight \(\det(B_s)^{1/2}\)
  gives the factor \(4(k+1)\) in the Laplacian calculation.
  For \(k=0\) the s derivative acts on the step function.
  Differentiation with respect to b gives the density
  \(1/(2|LX|)\) at \(b=1\), so the charge probability is the
  image of uniform sphere probability under \(L^{-1/2}\).
  The spanning argument uses all multi-indices of order k.
  No boundary derivative appears in order k because the power
  vanishes to order k. The pairings with the degree-k monomials
  have diagonal entries \((-1)^k\alpha!\int_K(1-X^\top L X)^k\).
* The exterior confocal profile of the scaled comparison potential
  continues analytically as the parameter s decreases below zero
  while every squared axis stays positive. The interior constant
  of the original comparison potential is irrelevant here.
  A first limiting confocal level \(t<1\) cannot meet K because u
  is continuous and equals one on K. Degeneracy at or before level
  one would contradict positive volume of the nested common core.
  These give the continuation and limiting-set step even when
  the charge mass could not have been matched by shifting axes
  alone.
* If the first different multipole has degree \(L\ge3\), scaling
  the potential by \(1/t\) and radii by the monopole radius \(\rho\)
  gives a difference \(\rho^{-L}\) times a nonzero degree-L mode,
  with uniform derivatives on a scaled annulus. The radial derivative
  tends to \(2-n\). The implicit graph difference has the same order
  in \(C^2\), with the constant factor absorbed in the mode.
* The vector polynomial
  \((z\cdot X)^{m-2}A_zX\) is harmonic and tangent on every
  centered sphere. For \(z=e_k+\mathrm i e_i\) the real rotation
  part can realize a chosen nonzero infinitesimal rotation of the
  degree-L mode. The polynomial \(\sum X_i^2\) is irreducible over
  the complex numbers by rank when \(n\ge3\). It divides neither
  the linear power nor the nonzero harmonic rotation polynomial,
  giving the required nonzero top spherical harmonic.
* The space of gradients of all harmonic polynomials through
  degree m is invariant under the change of scale. The projection
  equations on both scaled solids have Gram matrices tending to
  the positive definite sphere Gram matrix. Their coefficients
  differ by \(O(\rho^{-L})\), and both projections themselves
  tend to zero since V is tangential and divergence free on the ball.
  Thus changing the evaluation radius or normal in the base
  projection costs \(o(\rho^{-L})\). The radial component of V
  vanishes exactly at each radius. The remaining product with
  the angular graph difference has top degree \(m+L-2>m\),
  yielding the stated contradiction.

This checks the equality criterion at the sharp bound. It offers
no justification for imposing equality from a single physical
loading.
