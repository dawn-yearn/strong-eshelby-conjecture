> **Release v0.3.0 note.** Internal audit note of the convex clock comparison.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# Dual clock audit and a vector slope comparison

30 December 2026. I reviewed [dual_clock](../proofs/dual_clock.md),
SHA-256 prefix 35F0BA25, §§1–3. The signs, coefficients and
equality proof check out. The old pressure and radial estimates
already imply a scalar comparison at the initial level and can be
extended to all levels, as detailed below. The new matrix excess and
its exact decomposition are useful separately. Sections 3–4 give a
vector comparison, including a strictly positive remainder.

## 1. The functional and the matrix comparison

For \({\cal J}(f)=\sup_\theta -\int f\,\partial_z\theta\)
over positive smooth compactly supported probability tests,
a dilated test tends to zero in derivative \(L^2\), hence
\({\cal J}\ge0\). Convolution of the positive compactly supported
\(\pi_r\) gives admissible tests with strong convergence of the
vertical derivatives in \(L^2\). Thus
\(w_r=-\partial_z\pi_r\) is a global linear minorant and
\(\langle F_s,w_r\rangle=t(s)\) for \(r\le s\) by nesting in
**outward** time. This is the required subgradient, including
zero as an initial time of the trajectory. Since
\(2\dot F=-w\) and \(\int_r^s\|w\|_2^2=2(t(r)-t(s))\),
the integrated subgradient inequality gives exactly the
minimization in (1) there, with the stated squared-distance
remainder. For two paths with the same distinguished direction,
\[
 -(\|F-\bar F\|_2^2)^{\displaystyle\cdot}
    =\langle F-\bar F,w-\bar w\rangle
    =\int\pi\bar D+\int\bar\pi D .
\]
The last two deficits are nonnegative. The fields go to zero
in \(L^2\) by \(\|F\|_2^2\le\|\nabla U\|_2^2\) and the
lower-level estimates.

With J the probability covariance and
\(E=\{x:x^\top J^{-1}x<5\}\), the reference pressure
\(\pi=(5-x^\top J^{-1}x)_+/(2|E|)\) has integral one,
since the mean quadratic in the uniform ellipsoid equals
three. Its Laplacian divided by two is exactly the derivative
of the uniform law under \(J\mapsto J+r\,\mathrm{Id}\), as in
[OPEN_SECTOR §7](open_sector.md). In a unit direction u the
slicing formula for \(-\partial_{uu}\Delta^{-2}\nu_J\) uses
the coefficient \((8\pi^2)^{-1}\) times the projection
parabola coefficient \(3/4\). If \(x_\theta=x\cdot\theta\)
and \(b_\theta^2=5\theta^\top J\theta\), the derivative of
the active excess is
\[
       \partial_r \frac{x_\theta^2-b_\theta^2}{b_\theta^3}
       =\frac52\frac{b_\theta^2-3x_\theta^2}{b_\theta^5}<0.
\]
The exceptional directions form a null set at each x since
the quadratic \(xx^\top-5J\) is nonzero. Differentiation on
bounded x sets and continuity of the resulting integral use
dominated convergence. The convolution sign is
\(-2\dot W=\partial_{uu}\Delta^{-1}\pi\). Thus for every
compact centered probability \(\rho\) of covariance J,
\[
 \mathcal D=\int D^2\Delta^{-1}\pi\,d\rho-M_J
       =\frac{15}{32\pi^2}
          \int d\rho(x)\int_{|x_\theta|>b_\theta}
                \theta\theta^\top
                   \frac{3x_\theta^2-b_\theta^2}{b_\theta^5}\,dS_\theta
           \succeq0.                                            \tag{1}
\]
Here \(M_J=D^2N_{\nu_J}|_E\). The quadratic continuation drops
out by matching moments. If \(\rho\) charges the open exterior,
the integral matrix is positive definite since each exterior
point activates an open set. If \(\rho\) is supported in
\(\overline E\), this matrix is zero. When using an axial
entry of a level measure with bounded weak \(F_z\), convolution
of \(\pi\) justifies the usual integral \(\int\pi F_z\).
For an arbitrary measure the left pairing in (1) has a
continuous kernel, which avoids assigning pointwise values to
its own weak Hessian.

## 2. Equality and the exterior field

At any finite level \(t-\bar t=\int\pi(t-F_z)+
e^\top\mathcal D e\), all terms nonnegative. At zero difference
\(F_z=t=\bar t\) a.e. throughout E. The cross Dirichlet product
of F with the reference axial field is therefore \(\bar t\),
the common squared norm by nested testing. Hence the fields
coincide, and so do the measures since
\(\partial_z(\rho-\nu_J)=0\) and their supports are compact.

I checked the continuation step in the principal §3. Equality
at a finite outward time gives coincidence of the original
and a confocal reference axial field near infinity. The
Newtonian fields themselves agree there since a vertical
primitive tending to zero on an exterior half-ray is unique.
This fixes the centroid by the first moment term. The tight
enclosing member among all the reference confocals with
\(J+r\,\mathrm{Id}>0\) exists at a finite interior parameter
because a limiting flat member cannot contain an open ball.
The exterior potential is common to nested members by the
derivative formula in §1. The exterior axial field extends
analytically through a patch of the enclosing member at any
contact y. Indeed \(x^\top (J+r\,\mathrm{Id})^{-1}x=5\) has
strictly negative parameter derivative there, and evaluating
the interior affine formula at its analytic root gives the
exterior field. The parameters of that affine formula are
analytic, also by the confocal derivative formula on a common
interior ball. Harmonic continuation on the exterior side of
the local Lipschitz chart identifies this extension with the
actual field there. Hence the extension minus the actual
affine function vanishes on the whole graph patch.

For an alternative tangency proof, blow up the Lipschitz graph
at y and pass to a locally uniform graph limit. If the gradient
of the preceding difference at y is nonzero, the limiting
graph lies in the plane orthogonal to this gradient. Since
the graph projects onto the whole chart plane, the containing
plane must be a graph over that plane and the two coincide.
It lies in the closed supporting half-space of the enclosing
ellipsoid, so it is the tangent plane. If the gradient was
zero, the required tangential vanishing is automatic. The
difference between the ellipsoid and physical axial slopes
is consequently normal to the ellipsoid and has zero scalar
product with y. As \(y\cdot n>0\), the slopes are equal.
Testing the common slope against the contained physical
probability gives the same Dirichlet cross product as both
squared norms. This proves equality with a confocal member,
and the covariance trace fixes that member. The proof uses no
smoothness of the unknown contact graph beyond Lipschitz.

## 3. Verifying the unit coefficient in the vertical lemma

Let \(\mu=\chi_\Omega/V\), \(N=N_\mu\),
\(F=\partial_e N=A\cdot x\) on the physical body and
\(a=e\cdot A\). Use the individual Lipschitz domain hypothesis.
The [vertical lemma](vertical_first_law.md)
gives, in this normalization,
\[
  |A-\nabla F|^2\le\frac1V(a-\partial_e F)
\]
everywhere a.e., with strict inequality throughout the open
exterior. Here is a check of the coefficient and regularity.
Return temporarily to unit material density and write
\(W=V(F-A\cdot x)\). The Fourier energy relation and the
nonzero exterior dipole give \(|VA|^2<Va\). In particular
\(|VA-e/2|<1/2\). The boundedness of \(\nabla W\) for this
fixed body follows from bounded mean oscillation of the Hessian
of the indicator potential and the affine interior column.
For the mean oscillation split the sources at twice a ball,
use the \(L^2\) multiplier bound on the near part and the
integrable kernel difference on the far part. The mean in
a ball of radius twice the distance of an exterior point to
the boundary is bounded because a definite volume fraction
there has the prescribed value, by interior density. The mean
value inequality on the half-distance ball then bounds the
pointwise harmonic derivative. This initial bound can depend
on the chart constants.

For a nonzero direction p, the target upper bound on
\(\partial_p W\) is \(s(p)=(|p|-p\cdot e)/2\). At infinity it
holds strictly by the strict vector bound on \(VA\). A larger
supremum M must be approached at a boundary blowup. Use nearest
points, scale by the distance, and extract a Lipschitz graph
limit and a locally uniform limit of the scaled W. The exterior
harmonic derivative in the limit attains M at an interior point
and therefore equals M on the entire exterior side. In the
interior it equals zero. Thus, with \(\chi_*\) the limiting
indicator,
\[
   \partial_p W_*=M(1-\chi_*),\qquad
   \Delta W_*=\partial_e\chi_*,\qquad
   (M\Delta+\partial_p\partial_e)\chi_*=0 .
\]
There is no extra surface term in the first equation by
Lipschitz regularity. The smallest eigenvalue of the symmetric
part of \(p e^\top\) is \((p\cdot e-|p|)/2\). Hence the last
operator is elliptic for \(M>s(p)\), impossible for a two-sided
graph indicator. The strict maximum principle gives strictness
in the open exterior, which is connected by the cavity argument
of the vertical lemma. This proves \(|\nabla W+e/2|\le1/2\).
Squaring and dividing by \(V^2\) gives exactly the asserted
coefficient \(1/V\), with no dependence on boundary constants.

## 4. The vector comparison

Now take \(\rho=\mu\) in (1), and define
\[
  \Delta A=A-M_J e,\qquad h=e\cdot\Delta A,\qquad
  m=V^{-1}-|E|^{-1},\qquad d=\operatorname{tr}\mathcal D.
\]
The reference volume dominates V by filling a centered ball
in covariance-normalized coordinates. The Hessian pairing
is ordinary here since the two densities are bounded and
compactly supported for each individual body. Consequently
\[
  d=\int\pi\mu-|E|^{-1},\qquad
  m-d=V^{-1}\int_{\Omega^c}\pi,\qquad
  \Delta A-\mathcal D e=\int_{\Omega^c}\pi(A-\nabla F).
\]
Cauchy with weight \(\pi\), the vertical bound and spectral
positivity of \(\mathcal D\) therefore give
\[
 \begin{split}
   |\Delta A-\mathcal D e|^2
                &\le (m-d)(h-e^\top\mathcal D e),\\
   |\mathcal D e|^2&\le d e^\top\mathcal D e .
 \end{split}                                                   \tag{2}
\]
Adding the norm bounds and applying scalar Cauchy yields
\[
   \boxed{\qquad
       |\Delta A|^2\le m h,\qquad
       |\Delta A-\tfrac12 m e|\le \tfrac12 m .
          \qquad}                                               \tag{3}
\]
For a nonellipsoid the first inequality in (2) is strict.
Indeed otherwise \(\Omega\) contains E up to null sets,
since \(\pi>0\) on E and the vertical bound is strict on
the exterior. Then \(V\ge|E|\) forces equality, and Lipschitz
regular openness yields the actual ellipsoid. Hence both
bounds in (3) are strict for a nonellipsoid. No assertion of
strict positivity of the matrix excess in (1) is necessary.

A useful restatement of (3) is that the unnormalized physical
slope \(V A\) is a convex combination of the matched ellipsoid
slope \(|E|M_J e\) and a point in the open response ball
\(|x-e/2|<1/2\), with the ellipsoid weight \(V/|E|\).
It is the actual density excess, not the energy norm of a
density difference, that occurs in (2)–(3).

## 5. Relation with the earlier pressure test

The scalar initial slope comparison has a direct antecedent.
See PRESSURE_CAP §1
with \(\beta=0,\alpha=0,Q=0\) and
angular_test (3).
Only axial pressure is needed in that specialization. One
can bypass the second angular identity and extend the bound
to the moving measures. Here is the derivation.

For a compact centered probability \(\rho\) of covariance J
with \(\partial_{ee}N_\rho\le t\) in distributions, write
\(g_\theta\) for its one-dimensional projection,
\(b_\theta^2=5\theta^\top J\theta\), and
\(f_\theta(s)=b_\theta g_\theta(b_\theta s)\), so the
normalized variance is \(1/5\). Start with a smooth density.
Denote its radial probability dilation by \(\rho_r\).
The pressure bound gives
\(\int \partial_{ee}N_\rho\,d\rho_r\le t\).
Polar Plancherel turns this pairing into
\((8\pi^2)^{-1}\int(e\cdot\theta)^2
\langle g_\theta', (g_\theta)_r'\rangle\,dS_\theta\),
where the one-dimensional dilation is
\(f_r(s)=f(s/r)/r\). Multiply by \(5r^4\) and integrate from
zero to one. Subtract the corresponding uniform ellipsoid
identity, exact since dilations stay in that ellipsoid.
Thus
\[
  t-e^\top M_J e\ \ge\
      \frac5{16\pi^2}\int_{S^2}
          \frac{(e\cdot\theta)^2}{b_\theta^3}
                        H(f_\theta)\,dS_\theta,                \tag{4}
\]
where \(H(f)=2\int_0^1r^4\langle f',f_r'\rangle dr-3/5\).
Equivalently the coefficient in whitened sphere coordinates
of PRESSURE_CAP is \(5/(4\pi\sqrt{\det(5J)})\) times the
probability average of \(pH\) there.

The needed unconditional sign is just the identity at the
start of UNRESTRICTED_RADIAL,
following from (2)–(3) of
RADIAL_HARDY.
Indeed for \(\eta=f-3(1-s^2)_+/4\) put
\(w(s)=s^{-3}\int_0^s y^2\eta(y)\,dy\). Then
\[
 H(f)=7\int(w')^2+
     \int_{|s|>1}\left[\tfrac92(s^2-1)
                +\tfrac{12}5(1-|s|^{-5})\right]f(s)\,ds .
\]
To check this, add the difference of the squared norms of
f and the parabola to the quadratic form \(Q(f)\) in that
note, use its displayed linear term and subtract the matching
zero and second moments. This argument uses no monotone ray
hypothesis from the later steps of that note. In particular
\(H\ge0\), with equality only for the normalized parabola.

For the moving measures the same argument uses convolution
with a positive centered mollifier. The upper bound t is
preserved and the covariances converge. More explicitly
\(\|\nabla F_s\|_2^2=t(s)\) gives the integrated squared
\(L^2\) bound on \(g_\theta'\) with angular weight
\((e\cdot\theta)^2\), by polar Plancherel. In particular
the projections have \(H^1\) densities for almost every
direction, by their compact support and mass. Mollification
converges strongly in the weighted derivative space by the
same identity. The norm of a dilated derivative is \(r^{-3/2}\)
times its original norm. Hence Cauchy and integration in r
justify passage to the limit in the unscaled radial pairing.
Formula (4) follows at each finite level. Equality makes almost
all projections parabolic, hence the measure is the reference
by the continuity of its Fourier transform. Strictness for
every finite level of a nonellipsoid then uses §2.

For the **initial** bounded density there is also a matrix
version of (4) before applying the pressure bound. Take the
test density \(\pi_R=5\int_0^1 r^4\mu_r\,dr\). Then
\[
  \mathcal D_R=\int \pi_R D^2N_\mu-M_J
      =\frac5{16\pi^2}\int
             \theta\theta^\top b_\theta^{-3}
                         H(f_\theta)\,dS_\theta\succeq0.
\]
This follows by polarization of the radial calculation for
arbitrary directions before the use of the axial upper bound.
The same vector inequalities (2) hold with this matrix and
test density, or any convex combination with (1). The two
matrices arise from different tests. The radial one is strictly
positive definite unless \(\mu=\nu_J\).
Thus the antecedent covers the scalar sign. The direct
decomposition in dual_clock also separates the exterior
reference excess from the pressure term with the simple fixed
test \(\pi\). The vector inequalities use the full strength of
the directional vertical lemma.

## 6. Overlap with the segment test and a second-law check

There is also an earlier route to the **whole** vector ball
(3) at the initial level. This follows from
pressure_chords §1 (2),
taking its sharp segment inequality as an input. Define
\[
  X_\theta=\|g_\theta\|_2^2-\frac3{5b_\theta},\qquad
  L=\frac5{16\pi^2}\int \theta\theta^\top
                               \frac{X_\theta}{b_\theta^2}\,dS .
\]
Write \(g_{*,\theta}\) for the parabolic reference density and
\(P_\theta=\int (s^2-b_\theta^2)_+g_\theta(s)\,ds\).
Then
\[
 X_\theta=\|g_\theta-g_{*,\theta}\|_2^2+
                            \frac3{2b_\theta^3} P_\theta\ge0
\]
by matching moments. For any unit v put \(y=(1-v\cdot e)/2\)
and \(\omega=(v\cdot\theta)(e\cdot\theta)+y\ge0\).
Divide the earlier inequality by V and subtract the reference
equality in its own probability normalization. This gives
\[
    v\cdot\Delta A+y m\ge v\cdot Le+y\operatorname{tr}L .
\]
It is strict on any nonellipsoid. The conversion from spherical
average costs \(1/(4\pi)\). Taking all v gives exactly the first
ball (2) with L replacing \(\mathcal D\). In particular (3) has
this stronger antecedent. For comparison, if \(L_{\rm tail}\)
retains only the second term of \(X_\theta\), then
\[
 \mathcal D=3L_{\rm tail}+
  \frac{15}{16\pi^2}\int\theta\theta^\top b_\theta^{-3}
                      \Pr_\mu(|x_\theta|>b_\theta)\,dS .
\]
Neither comparison here orders the full shifted balls.

The virial formulas can be inserted directly. Let
\(B=(5J)^{-1},\, z=e\cdot\theta,\,p=z^2\). Then
\[
\begin{aligned}
 \Delta A&=\frac5{16\pi^2}\int
                      (Be-2z B\theta)X_\theta\,dS,\\
 h-cm&=\frac5{16\pi^2}\int
     \left((p-c)\operatorname{tr}B+2z\theta^\top Be
                       -(4p-2c)\theta^\top B\theta\right)
                                        X_\theta\,dS .
\end{aligned}                                                     \tag{5}
\]
Indeed in angular_test (3)
only the second line is needed. Its pair symmetrization is
valid on the original Lipschitz body. Use \(w=Bv\) for the
first equation and matrix B for the second, then subtract the
reference. The second equation requires the second field, in
the sign convention \(C=D^2(H_{ee}-cN)\) for probability
sources. In particular the trace is \(a-c/V\). For any
\(c\le0\), \(h-cm\) dominates the contraction of any of
\(\mathcal D,\mathcal D_R,L\) with \(ee^\top-cI\).
The comparison alone does not give a global sign contradiction.

The later two identities in dual_clock (5) check too. Subtract
the second from the first. The difference is
\(2(\langle F_0,\bar F_0\rangle-\|\bar F_0\|_2^2)\), exactly
\(2\int\phi_J\,d\mu\) by the parabolic reference and matching
quadratic moments. This is the same tail part as above with
the energy weight \(p/(8\pi^2)\) on \(X_\theta\).

## 7. Optimizing the comparison over contracted ellipsoids

The fixed pressure test admits an explicit stronger consequence.
Use the same unit vector v, y and \(\omega\) as in §6, and set
\[
   C_v=v\cdot A+y/V,\qquad
   M_v=v\cdot M_J e+y/|E|
       =\frac3{16\pi^2}\int\omega b_\theta^{-3}dS>0 .
\]
In this section the random variable
\(S=x\cdot\theta/b_\theta\) is taken in the product probability
of \(\mu(x)\) and the sphere law proportional to
\(\omega b_\theta^{-3}dS\). Thus \(\mathbb E S^2=1/5\). Put
\[
   \alpha=\Pr(|S|\le1),\qquad
   \beta=5\,\mathbb E[S^2\mathbf1_{|S|\le1}] .
\]
These are positive since the physical probability is absolutely
continuous, the second moment is \(1/5\) and almost no mass
has \(S=0\). Also \(\beta\le\alpha\), strictly if there is
positive tail mass. Then
\[
 \boxed{\qquad
       C_v/M_v\ \ge\ \alpha^{5/2}\beta^{-3/2}.
       \qquad}                                                   \tag{6}
\]

Indeed for each \(0<r\le1\), use the pressure probe
\(\pi_{r^2J}\) instead of \(\pi_J\). The vertical estimate
gives \(C_v\ge\int\pi_{r^2J}(v\cdot\nabla F+y\mu)\).
The differentiated reference kernel from §1, now **before**
subtracting any quadratic continuation, yields
\[
 \begin{aligned}
 \frac{C_v}{M_v}
   &\ge \frac5{2r^5}\,
          \mathbb E[(r^2-3S^2)\mathbf1_{|S|\le r}]\\
   &\ge \frac{5\alpha r^{-3}-3\beta r^{-5}}2 .
 \end{aligned}
\]
The omitted annulus \(r<|S|\le1\) has negative integrand.
In the first line the trace of the Hessian contributes
\(y\mu\), and the cutoff is legitimate since there is no
boundary atom in the directional integral. The optimum of
the last expression is \(r^2=\beta/\alpha\), proving (6).

At \(r=1\) this is exactly the fixed cap comparison, because
\(C_v-M_v=v\cdot\Delta A+y m\), and the lower bound in excess
of one is \((v\cdot\mathcal D e+y d)/M_v\). With any mass
outside \(\overline E\), every unit v sees positive tails,
so the optimized lower bound is strictly stronger. In the
absence of tails the right side in (6) is one. For a
nonellipsoid the first inequality of (2) is then strict
and hence \(C_v>M_v\). The argument also applies to the
axial scalar \(v=e\) along the envelope with the distributional
pressure upper bound replacing the vector lemma. At a moving
level \(\Pr(S=0)=0\) follows from the almost everywhere
absolutely continuous projections in §5.

For \(c\le0\) the scalar combination on the second line of
(5) admits the same test with
\(\omega=p-c,\ C=a-c/V,\ M=e^\top M_J e-c/|E|\).
Indeed the pressure majorant is obtained by adding
\((-c)\mu\le(-c)/V\) to the axial one. This gives the
necessary bound \(h-cm\ge M(\alpha^{5/2}\beta^{-3/2}-1)\)
under both laws, with strict improvement over its fixed cap
version when there are tails. The second field is needed
only to express the left side by that virial.

## 8. Directional refinements

Both the center and shape can improve (6). Keep the probability
in §7, the central event \(U=\{|S|\le1\}\), and put
\(\eta=J^{1/2}\theta/\sqrt{\theta^\top J\theta}\).
Choose a symmetric positive definite H and vector l satisfying
\[
       \sqrt{\eta^\top H\eta}+|l\cdot\eta|\le1
                         \quad\text{for every unit }\eta.
\]
Use the pressure with covariance \(J^{1/2}H J^{1/2}\) and center
\(\sqrt5 J^{1/2}l\). Set \(R^2=\eta^\top H\eta\). The same proof
yields
\[
  C_v/M_v\ge \frac52\mathbb E\Big[
     \mathbf1_U\big(R^{-3}-3(S-l\cdot\eta)^2 R^{-5}\big)\Big].
                                                               \tag{7}
\]
Indeed the active event \(|S-l\cdot\eta|\le R\) lies in U,
and its complement in U contributes negatively.

If there are tails, \(H=r^2I,\ l=0,\ r^2=\beta/\alpha\)
is interior to this feasible set. At that point the derivatives
of the displayed lower bound in directions \(dH,dl\) are
\[
  \frac{15}{4r^7}\mathbb E[
       \mathbf1_U(5S^2-r^2)\eta\eta^\top]:dH
   +\frac{15}{r^5}\mathbb E[\mathbf1_U S\eta]\cdot dl.
\]
Thus either a nonzero central vector or a nonzero central
traceless tensor here permits a strict improvement. The trace
vanishes by choice of r. The expectations require no derivative
of a moving cutoff. All the same improvements are available for
the scalar combination at the end of §7. This is a necessary
pressure test. It gives no exclusion of all nonellipsoids on its
own.
