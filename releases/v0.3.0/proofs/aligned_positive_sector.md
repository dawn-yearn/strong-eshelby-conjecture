> **Release v0.3.0 note.** Candidate proof note: coordinate monotonicity in arbitrary dimension and aligned rigidity for 0<c<1/2 under a horizontal Hessian bound.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# Coordinate monotonicity and rigidity of an aligned loading

30 December 2026. This is my independent proof and extension of
[the coordinate energy inequality](../notes/coordinate_energy_inequality.md)
found by an internal companion after [the tensor question](../notes/finite_parameter_pencil.md).
I use a positive square identity and a direct kernel calculation.
In particular the argument works in **every dimension \(n\ge3\)**
without a square-integrable equilibrium potential, a single smooth
foliation, reflection planes or a sign assumption on a pressure field
in the exterior. The application in §5 uses both original interior
equations. It resolves a sector with no shape proximity condition.
It does not establish the conjecture at general tilt or signs.

## 1. A comparison intrinsic to a solid

Let K be the closure of a nonempty bounded smooth open solid in
\(\mathbb R^n,\ n\ge3\), with connected exterior. Write
\[
 G(x)=\frac{|x|^{2-n}}{(n-2)|\mathbb S^{n-1}|},\qquad
 u=G*\mu,\quad u=1\ {\rm on}\ K,\quad
 \Delta u=0\ {\rm off}\ K,\quad u(\infty)=0 .
\]
Here \(\mu=-\Delta u\) is the positive equilibrium charge. Choose
its centroid as origin, and choose **any** fixed orthonormal frame.
For \(0<t\le1\) put
\[
 v=\min(u,t),\quad K_t=\{u\ge t\},\quad V=|K_t|,\quad
 \mu_t=-\Delta v,\quad
 P_i=\int X_i^2\,d\mu_t,\quad
 T_i=\frac12\iint (X_i-Y_i)^2 G(X-Y)\,d\mu_t(X)d\mu_t(Y).
\]
Let \(Z_i\) be the minimum-energy extension of the coordinate \(X_i\)
from \(K_t\) to all space in \(\dot H^1\), with constraint imposed
a.e. on \(K_t\), and put \(C_i=\|\nabla Z_i\|_2^2\).
This minimum exists by projection onto a nonempty closed affine
subset, by the local Sobolev bound. Define
\[
 M_i=t^2 C_i-tP_i,\qquad
 \mathcal R(t)=t\left(\sum_i T_i/M_i-(n-2)\right).
\]

**Theorem.** The denominators are positive and \(\mathcal R\) is
nondecreasing from zero. In particular
\[
          \sum_i\frac{T_i(1)}{C_i(1)-P_i(1)}\ge n-2.             \tag{1}
\]
Equality holds precisely on ellipsoids with the chosen coordinate
directions as principal axes.

## 2. Derivatives with no low-frequency loss

At a regular level let \(g=|\nabla u|,\ \nu=-\nabla u/g,\ D=\nu/g\)
on \(\Sigma=\partial K_t\), with exterior limits at the top.
Thus \(d\mu_t=g\,dS\). Use \(\langle\ ,\ \rangle\) for integration
against this measure, and \(S f=G*(f\mu_t)\) restricted to the surface.
We have \(S1=t\), \(S>0\) in the quadratic form sense by the single
layer energy, and
\[
 \|f\|_{t-S}^2
  =\frac12\iint G(X-Y)(f(X)-f(Y))^2d\mu_t(X)d\mu_t(Y).
\]
Its nullspace consists of constants. Set
\(W_i=\langle D_i,(t-S)X_i\rangle\). Then
\[
 \langle D_i,X_i\rangle=V,\qquad
 \sum_i\|D_i\|_S^2=V,\qquad \sum_i W_i=2tV.                    \tag{2}
\]
These follow from the divergence theorem, the Dirichlet energy
of the layer with source \(D_i\mu_t=-\partial_i\chi_{K_t}\)
summed by Plancherel, and
\[
 W_i=\int_{K_t}\partial_i[(x_iG)*\mu_t]\,dx,\qquad
             \operatorname{div}(xG)=2G .
\]
Here \(x_iG\) denotes the kernel evaluated at the difference.
The divergence formulas hold by excision or approximation since
the derivatives are locally integrable and the flux at a deleted
point tends to zero.

For \(0<a<b\le1\), \(v_b-v_a=\int_a^b\chi_{K_r}\,dr\) has
compact support. Testing its negative Laplacian gives constant mass,
zero first moments and \(P_i'=-2V\). Write \(L_i(x)=x_i^2G(x)\).
The pair difference at the two levels is exactly
\[
 T_i(b)-T_i(a)
  =\frac12\int_a^b\int_{K_r}
      [(-\Delta L_i)*(\mu_b+\mu_a)]\,dx\,dr .                 \tag{3}
\]
Indeed use the bilinear polarization of the symmetric kernel and
move the Laplacian in distributions. There is no point mass in
\(-\Delta L_i=-2G-4x_i\partial_iG\), bounded absolutely by \(C_nG\).
To justify (3) one can first mollify \(L_i\). The potential of
each charge is bounded by one and each has finite energy. The
mollified kernels are dominated on the bounded difference set
by a constant times G, by scaling on \(|x|\) within twice the
mollifier radius and direct comparison outside. Dominated convergence
applies to both integrals. This proves local Lipschitz continuity
of \(T_i\) up to the top. Taking derivatives on a regular band gives
\[
                     T_i'=2tV-4W_i.                            \tag{4}
\]
The limiting volume integral is continuous there by weak charge
continuity and local integrability of \(\Delta L_i\). For example
one can first freeze the volume at the limiting set using the
uniform potential bound. Its convolution with the kernel is
continuous by translation in local \(L^1\). Formula (3) avoids
the divergent integral of \(v^2\) in dimensions three and four.

At the regular surface set
\[
 H_i=\partial_\nu(X_i-Z_i)^+,\qquad z_i=tH_i/g-X_i,\qquad
 N_i=\|z_i\|_S^2 .
\]
The superscript indicates the exterior trace. The single layer
jump gives \(S(H_i/g)=X_i\), \(\langle X_i,H_i/g\rangle=C_i\).
Consequently \(\langle z_i,1\rangle=0\) and
\[
 S z_i=(t-S)X_i,\quad \langle X_i,z_i\rangle=M_i/t,\quad
 N_i=M_i-T_i>0,\quad T_i=\|X_i\|_{t-S}^2>0.                   \tag{5}
\]
In particular \(z_i=0\) is impossible since \(X_i\) is nonconstant.

The normal speed of the boundary is \(-1/g\). The energy derivative
is \(C_i'=-\int_\Sigma H_i^2/g\,dS\). For clarity, differentiating
the exterior harmonic field at a fixed point gives trace
\(H_i\) times the normal speed. The bulk shape derivative of the
energy gives \(1-|\nabla Z_i^+|^2\) times speed at the boundary.
Integration by parts on the exterior adds
\(-2\partial_\nu Z_i^+ H_i\) times speed. The tangential gradient
matches that of \(X_i\), so the sum is \(H_i^2\) times speed.
This calculation can be performed by pulling back along a compactly
supported smooth flow of the regular levels. Subtract a smooth
compactly supported extension of the trace data. The pulled-back
Dirichlet form is uniformly coercive with differentiable bounded
coefficients, so its solution is differentiable in energy by the
difference quotient equation. Local boundary regularity supplies
the traces above. Thus
\[
                   M_i'=2tV-\langle z_i,z_i\rangle.            \tag{6}
\]

## 3. Exact square identity

On every regular band,
\[
 \boxed{\displaystyle
 \mathcal R'(t)=
  \frac2V\sum_i\left\|D_i-\frac{tV}{M_i}z_i\right\|_S^2
    +\sum_i\frac{T_i}{M_i^2}
       \left\|z_i-\frac{N_i}{T_i}X_i\right\|_{t-S}^2 .}         \tag{7}
\]
Indeed the second squared norm before its coefficient is
\(t\langle z_i,z_i\rangle-N_iM_i/T_i\), by (5).
The constant from the first squares is 2 by (2), the mixed term
is \(-4t\sum W_i/M_i\), and the quadratic term is
\(2t^2V\sum N_i/M_i^2\). The remaining constant is
\(2-\sum N_i/M_i=\sum T_i/M_i-(n-2)\). These terms give exactly
the derivative by (4),(6).

Here is a check at critical values. The positive measures \(\mu_t\)
at such values follow from the truncated superharmonic potential, or
by weak limits at regular levels. They give potential \(v\)
distributionally and pointwise, the latter by ball averages and
continuity of \(v\). On any \([a,1]\), \(a>0\), all supports are
bounded and \(P_i\) has a positive lower bound. The pair kernel G
has a strictly positive lower bound on that bounded difference set,
so \(T_i\) is bounded below by a positive multiple of \(mP_i\),
with \(m=\int d\mu_t\), by centering. The minimum \(C_i\) is
nonincreasing by nesting. Regular levels have full measure by Sard,
with a regular collar at one by Hopf. Thus \(M_i\ge T_i>0\)
also at a critical value, using the right limit for \(C_i\).
The positive part of \(M_i(b)-M_i(a)\) is bounded by a constant
times \(b-a\) on any fixed compact positive interval by monotonicity
of \(C_i\) and the Lipschitz estimate for \(tP_i\). Therefore
\(\mathcal R(t)+Lt\) is nondecreasing there for some finite L.
Its increments dominate the integrated a.e. derivative. Applying
(7) gives monotonicity of \(\mathcal R\) itself. Since each
quotient is in \([0,1]\), the limit at zero is zero.

At equality in (1) the squares vanish on the whole regular collar.
In the second square the constant is zero by centering. Thus \(D_i\)
is a multiple of \(X_i\), necessarily \(V/P_i\) by (2), at the top.
Every component of the boundary has normal parallel, with positive
orientation, to the gradient of \(\sum X_i^2/P_i\). The origin
cannot lie on it. Each component is a closed and open part of one
regular ellipsoidal level and hence that full level. The positive
orientation rules out distinct nested components. Conversely on
an ellipsoid in its own frame \(D_i=(V/P_i)X_i\) by the confocal
formula and \(S X_i\) is proportional to \(X_i\) by the quadratic
Newtonian potential inside and \(S D_i=\partial_i N_K\), with
\(N_K=-G*\chi_K\). At one this gives \(W_i/V=N_i/M_i\) by (5)
and hence equality by (2).

## 4. The pressure identity

Suppose at the top that for a real symmetric matrix Q and scalar
\(\lambda\), in a Q eigenframe, one has
\[
                  S D_i=Q_i X_i+\lambda(1-S)X_i .               \tag{8}
\]
A constant on the right disappears upon integration against \(\mu\).
Since \(S^{-1}X_i=X_i+z_i\) in the layer sense, this gives
\(D_i=Q_i X_i+(Q_i+\lambda)z_i\). Pairing with \(X_i\) and
\(S z_i\), respectively,
\[
 V=Q_i P_i+(Q_i+\lambda)M_i,\qquad
 W_i=Q_i T_i+(Q_i+\lambda)N_i.
\]
It follows that
\[
 \boxed{\displaystyle
      V\mathcal R(1)=-\sum_i Q_i B_i,\quad
 B_i=\frac{P_iN_i}{M_i}-T_i
     =\frac{(P_i-T_i)N_i-T_i^2}{M_i}\ \ge0.}                    \tag{9}
\]
The last numerator is the Gram determinant of \(X_i,z_i\)
in S. In particular \(B_i=0\) if \(z_i\) is proportional to \(X_i\).
For \(\lambda>0\), \(Q_i+\lambda=(V+\lambda P_i)/C_i>0\),
so this holds whenever \(D_i\) is proportional to \(X_i\).

An equivalent version makes the role of the pressure scalar clear.
Let \(L_i=P_i-T_i-P_i^2/C_i\ge0\). Then \(B_i=C_i L_i/M_i\),
and
\[
                \mathcal R(1)=\sum_i(\lambda/V-1/M_i)L_i .
\]
This identity holds even if \(Q_i+\lambda=0\). For \(\lambda\le0\)
it implies an ellipsoid with no sign restriction on Q. For
\(\lambda>0\) it suffices to have \(Q_i\ge0\) in every direction
in which \(D_i\) need not be proportional to \(X_i\).

## 5. Return to the original physical equations

Use the normalization in the original problem.
Suppose \(0<c<1/2\), \(N_z=az\) in a centroid frame, and let
\(\mathsf C\) be the Hessian of \(H_{zz}-cN\) in the material.
Assume its restriction to the plane perpendicular to z is
negative semidefinite. **Then the material body is an ellipsoid.**
The smooth version follows below. The original Lipschitz version
uses the earlier [flatness](../notes/boundary_flatness.md)
and [analytic regularity](../notes/analytic_boundary.md)
arguments for nonzero c. No size of an ellipsoidal neighborhood,
convexity of the planar projection or sign of the vertical entry
of the lifted Q is imposed.

Here are the reductions, for which compare
[vertical uniqueness](../notes/vertical_first_law.md),
[the lift](../notes/radial_lift.md) and
[clamped normalization](../notes/two_contacts.md).
The body is symmetric across \(z=0\) and consists of intervals
\(|z|<R(p)\) over its planar projection. The squared height vanishes
simply at the smooth rim. Let K be the closed lift \(|y|\le R(p)\)
in \(\mathbb R^2\times\mathbb R^3\). Its exterior is connected by
radial escape in the y variables. For the physical potential
\(N_3\) evaluated at \((p,|y|)\) and the lifted volume potential
\(N_5\), one has
\[
 u=\frac1a\frac{\partial_r N_3}{r},\quad
 \mu=\frac{n_r}{ar}\,dS,\qquad J=(N_3-N_5)/a=-2G*u,
 \qquad r=|y|.
\]
Indeed the first field is one inside, harmonic outside by the
radial derivative identity, and has the indicated source.
Oddness of the first derivative at zero and the lifted weak
formulation give the identity across the codimension-three axis.
The normal formula continues at the rim by smoothness.
The equation \(\Delta_5(N_3-N_5)=2a u\) and decay give J.
The centroid of \(\mu\) is zero by symmetry and integration
over the fibers, since its horizontal marginal is \(4\pi R\,dp/a\).
In every vertical direction \(D_i=aX_i\).

Write \(\alpha=2c,\ d=1-\alpha,\ \lambda=da/\alpha>0\).
In each interval \(N_3=f(p)+az^2/2\), and
\(H_{zz}=k(p)+cf(p)+\ell z^2/2\), where k is the horizontal
restriction of the interior quadratic and \(\ell\) is constant.
The mixed terms vanish by reflection. Integrating in z and using
\(N_5=N_3-2H_z/z\), from the lifted commutator, shows that
\[
 \frac{N_5-dN_3}{\alpha}=N_5-\lambda J
    =\mathrm{constant}+\tfrac12 X^\top QX,\qquad
 Q_h=-2\mathsf C_h/\alpha,\qquad
 Q_v=(a-2\ell/3-da)/\alpha\ \mathrm{Id}_3 .
\]
A linear term, if retained in the calculation, disappears by the
charge integral in §4. Since
\(\partial_i J=X_i u-S X_i\) and \(\partial_i N_5=S D_i\)
at the boundary, its derivative is precisely (8).
The sign on the horizontal subspace gives \(Q_h\succeq0\),
and the three vertical residuals \(B_i\) vanish. Equations (7)
and (9) give equality in (1). Taking a meridional section gives
the claimed three-dimensional ellipsoid. This supersedes the
[ordered-sector separation result](../notes/ordered_gap.md) in that sector.

For a quick necessary condition in physical notation, the averaged
horizontal Hessian of \(H_{zz}\) is the horizontal block of
the average of \(\hat\xi_z^2\hat\xi\hat\xi^\top\) against the
power probability of the physical indicator, while that of N
uses \(\hat\xi\hat\xi^\top\). Therefore a nonellipsoid at aligned
positive loading needs a horizontal unit direction h with
\[
      \int(\hat\xi\cdot h)^2(\hat\xi_z^2-c)
                             |\widehat{\chi_\Omega}(\xi)|^2\,d\xi>0 .
\]
The sign genuinely varies on the family of ellipsoids, so it is
unsafe to extrapolate it to the rest of the conjecture.
