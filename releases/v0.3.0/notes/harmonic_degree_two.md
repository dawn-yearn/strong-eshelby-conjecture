> **Release v0.3.0 note.** Internal note: harmonic degree-two quotient estimate.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# Matrix level comparison through degree two in dimension three

30 December 2026. This develops the [coordinate comparison](coordinate_energy_inequality.md)
on the original three-dimensional solid. The first four sections are
independent of either Eshelby law. The last section records how the
specific loading enters. No alignment assumption is made.

## 1. Quotient for harmonic tests

Use a smooth bounded solid \(K\subset\mathbb R^3\) of positive volume
and connected exterior. The equilibrium potential is \(u=1\) in
the solid and decays at infinity. Let \(G=1/(4\pi|X|)\).
As before \(v_t=\min(u,t)\), \(K_t=\{u\ge t\}\),
\(\mu_t=-\Delta v_t=g\,dS\) at regular levels,
\(g=|\nabla u|,\ n=-\nabla u/g,\ S f=G*(f\mu_t)\).
Use \(t=1\) from the exterior side. Inner products on the
surface use \(d\mu_t\), and for vector-valued inputs
\(\langle a,S b\rangle\) denotes the matrix with entries
\(\langle a_i,S b_j\rangle\).

Take any fixed finite column \(f\) of real harmonic polynomials
linearly independent modulo constants. Add constants to make each
one centered against \(\mu=\mu_1\), hence against every \(\mu_t\)
by testing \(-\Delta(u-t)_+\). Define the matrices
\[
 \begin{split}
 P&=\langle f,f\rangle,\quad
 T=\langle f,(t-S)f\rangle,\qquad
 B_{ij}=\int_{K_t}\nabla f_i\cdot\nabla f_j,\\
 D_i&=\partial_n f_i/g,\quad A=\langle D,S D\rangle,\quad
 W=\langle D,(t-S)f\rangle,\\
 C_{ij}&=\int_{\mathbb R^3}\nabla Z_i\cdot\nabla Z_j,\qquad
 M=t^2 C-tP .
 \end{split}
\]
Here \(Z_i\) minimizes the Dirichlet energy with values \(f_i\)
a.e. inside \(K_t\); on the exterior it is the decaying harmonic
extension. The number of polynomials is \(d\).
At any regular level put \(H_i=\partial_n(f_i-Z_i^+)\),
\(z=tH/g-f\) and \(N=\langle z,S z\rangle\). Then
\[
    S z=(t-S) f,\qquad M=T+N,\qquad W=\langle D,S z\rangle.
\]
The first uses harmonicity of the polynomials in the solid, so the
extension has only the jump source. The second follows by expanding
\(N\). All of \(B,P,T,N,M\) are positive definite by independence
modulo constants, the strict positivity of \(S\), and the fact
that constants are the only null functions of \(t-S\).

## 2. Differential identity

On a regular level,
\[
 P'=-2B,\qquad M'=2tB-\langle z,z\rangle,\qquad
                   T'=2tB-2(W+W^\top).
\]
The first identity tests \(-\Delta(u-t)_+\) against \(f_i f_j\).
The second is [DIPOLE (6)](coordinate_energy_inequality.md) polarized with identical
shape derivative, since the interior and exterior tangential
gradients agree. To see the third without integrability of \(u^2\)
at infinity, first take a scalar \(f\), writing
\(k(X,Y)=G(X-Y)(f(X)-f(Y))^2\).
In the difference of the quadratic pairings for \(T\) at \(s,t\)
one factor is \(-\Delta(v_t-v_s)\) and the other \(\mu_t+\mu_s\),
with an overall factor \(1/2\). Transfer that Laplacian to \(k\).
The kernel is locally Lipschitz and its second derivatives are
\(O(|X-Y|^{-1})\) locally, with no surface or point mass.
The support of \(v_t-v_s\) stays in a fixed compact set on
a compact positive level interval. Thus one can mollify first,
then use the locally uniform integrability in the volume variable.
Division by \(t-s\) gives
\[
 T'=-\int_{K_t}\int\Delta_X k(X,Y)d\mu_t(Y)\,dX
    =-2tB+4\int_{K_t}\nabla f\cdot\nabla S f .
\]
Indeed \(S1=t\) inside and \(S f,S[f^2]\) are harmonic there.
The last integral equals \(tB-W\) by Green's formula. Polarizing
gives the displayed matrix identity. The same difference formula
gives local Lipschitz control of \(T\) at all positive levels,
as in the three-dimensional Schur calculation.

Set
\[
 \Phi=\operatorname{tr}(T M^{-1}),\quad
 r=z-NT^{-1}f,\qquad e=D-t B M^{-1} z.
\]
The exact level formula is
\[
 \boxed{
 \begin{aligned}
  (t\Phi)'={}&d-2\operatorname{tr}(A B^{-1})\\
         &+2\operatorname{tr}\!\left(B^{-1}\langle e,S e\rangle\right)
          +\operatorname{tr}\!\left(
            M^{-1}T M^{-1}\langle r,(t-S)r\rangle\right).
 \end{aligned}}                                                \tag{1}
\]
For verification,
\[
 \langle r,(t-S)r\rangle
   =t\langle z,z\rangle-N-NT^{-1}N
   =t\langle z,z\rangle-M T^{-1} M+M .
\]
Thus the last trace in (1) is
\(t\operatorname{tr}(M^{-1}T M^{-1}\langle z,z\rangle)-d+\Phi\).
The other square, including its factor two, expands to
\(2\operatorname{tr}(AB^{-1})-4t\operatorname{tr}(M^{-1}W)
  +2t^2\operatorname{tr}(B M^{-1}N M^{-1})\).
This gives (1) by direct differentiation. Both squares are
nonnegative. No metric or basis is differentiated apart from
the displayed \(M,T\).

## 3. A sharp angular upper bound for the degree-two test space

From now on take a basis of **all** harmonic polynomials of
degrees one and two modulo constants. Thus \(d=8\).
The trace in (1) is basis independent. At the level being examined
center spatial coordinates at the volume centroid of \(K_t\).
This only changes the basis and adds constants, neither of which
matters for \(A,B\). The remaining proof is static and omits
the subscript \(t\).

Let \(J=\int_K XX^\top\) be diagonal with entries \(j_i\) in these
coordinates. Write \(\chi=\mathbf1_K,\ Y=\widehat{X\chi}\), using
unitary Fourier transform, and \(\theta=\xi/|\xi|\).
Then
\[
 \boxed{\quad
   3-\operatorname{tr}(A B^{-1})
     =\sum_{i<j}\left(\frac1{j_i^{-1}+j_j^{-1}}
                        -\frac1{\operatorname{tr}J^{-1}}\right)
       \int\left|\theta_iY_j/j_j-\theta_jY_i/j_i\right|^2d\xi
       \ \ge0 .
 \quad}                                                         \tag{2}
\]
Here the surface definition of \(A\) has been extended to
arbitrary affine vector fields \(U(X)\) **only** through the
Fourier energy of the volume source
\(-\operatorname{div}(\chi U)\), namely
\(\int|\theta\cdot\widehat{\chi U}|^2\).
For harmonic gradients this is precisely the layer definition.
This qualification matters for the trace component.

In the volume \(L^2(K)\) metric on affine vector fields the
constant and linear parts are orthogonal. The constant part
contributes one to the trace of this quadratic form. All linear
fields together contribute three, by the orthonormal basis
\(X_j e_i/\sqrt{j_j}\) and Plancherel. The desired linear subspace
is \(U=L X\) with \(L=L^\top\) traceless. Its orthogonal complement
consists of the three weighted rotations
\[
 \frac{e_i X_j/j_j-e_j X_i/j_i}{\sqrt{j_i^{-1}+j_j^{-1}}}
        \quad(i<j)
\]
and the trace direction \(J^{-1}X/\sqrt{\operatorname{tr}J^{-1}}\).
These are orthonormal by direct integration. The rotations
contribute the first coefficients in (2). The trace direction
contributes one minus the sum with the second coefficients
by the orthogonal decomposition parallel and perpendicular to
\(\theta\). Subtracting from the full trace four proves (2).

For equality every displayed angular integral vanishes. Thus
\(J^{-1}\nabla_\xi\widehat\chi\) is parallel to \(\xi\) away from
zero. Since \(\chi\) has compact support, the derivatives are
continuous and the assertion extends from a.e. points. The
transform is constant on the connected ellipsoids
\(\xi^\top J\xi=\mathrm{const}>0\). Fourier inversion makes
\(J^{-1/2}K\) rotationally invariant up to null sets, hence
as a regular closed solid. Connected exterior then forces a ball.
This criterion can equivalently be read as the impossibility of
a positive-volume missing radial shell between occupied shells.

## 4. The resulting quotient

Combining (1),(2) gives
\[
          \boxed{\qquad
       \operatorname{tr}(T M^{-1})\ge 2\quad\text{at }t=1 .
                 \qquad}                                        \tag{3}
\]
The inequality is strict on nonellipsoids. Indeed
\(R=t(\Phi-2)\) has nonnegative derivative on every regular interval
and tends to zero at \(0+\), since \(0<\Phi<8\) there.
To justify crossing critical levels, \(C\) is nonincreasing in
matrix order by the minimum property. Also \(P,T\) are locally
Lipschitz. The positive lower bound on \(T\) over \([a,1]\) follows
from the centered pair integral just as in [DIPOLE §4](coordinate_energy_inequality.md),
using \(P(t)\succeq P(1)\succ0\). Thus \(M\succeq T\) on this
interval by density of the regular values and monotonicity of \(C\).
For \(a\le t_1<t_2\le1\),
\(M(t_2)\preceq M(t_1)+C_a(t_2-t_1)\mathrm{Id}\).
Order reversal for inverses yields
\(M(t_2)^{-1}\succeq M(t_1)^{-1}-C'_a(t_2-t_1)\mathrm{Id}\)
with bounded constants. Therefore \(R(t)+C''_a t\) is nondecreasing.
Its increments dominate the integral of its a.e. derivative, as
needed. At equality, (2) is an equality on almost every regular
level. Regular superlevel solids have connected exterior by the
minimum principle, and a sequence of these ellipsoids increasing
in level to one determines \(K\).

For an ellipsoid, the entire calculation has equality. Here is
one verification of the polynomial invariance used in that check.
With squared axes \(S_0\), put \(\rho=(1-X^\top S_0^{-1}X)_+\)
so \(X_i\chi=-(S_0)_{ii}\partial_i\rho/2\) in its axes.
The Newtonian potential of \(\rho\) is quartic or lower degree
in the ellipsoid. Indeed for \(S_s=S_0+s\,\mathrm{Id}\),
\[
  G*\rho=\frac{\sqrt{\det S_0}}{8}
     \int_0^\infty
        (1-X^\top S_s^{-1}X)_+^2\,\frac{ds}{\sqrt{\det S_s}} .
\]
Taking the Laplacian of the integrand gives eight times the
\(s\)-derivative of the first-power integrand, so the formula
follows by decay. The volume potential of \(X_i\chi\) is therefore
cubic inside. Hence each \(S D_i\) in the harmonic test basis is
a polynomial of degree at most two on the solid, by writing
\(D_i\mu=-\operatorname{div}(\chi\nabla f_i)\).
It is harmonic there and centered on the charge.
Moreover on the face \(n/g\) is linear through the center.
Thus the \(D_i\) themselves are centered polynomial traces of
degree at most two. They are traces of harmonic polynomials by
subtracting a multiple of the defining ellipsoid quadratic.
They span the centered test space because \(\langle D,f\rangle=B\)
is invertible. It follows that \(S\) preserves this trace space,
and \(z,D\) are linear combinations of \(f\). The two squares in
(1) vanish by their defining projections. This works on every
confocal level, where (2) also has equality. This proves sharpness.

## 5. Actual linear and quadratic jump data at arbitrary tilt

Return to the physical \(K=\bar\Omega\), \(e=e_3\), \(x_e=e\cdot X\).
Here write \(N_0=\Delta^{-1}\mathbf1_\Omega,\ H_0=\Delta^{-2}\mathbf1_\Omega\)
for the physical potentials, with kernels \(-G,-|X|/(8\pi)\).
Use the two laws in the form
\[
      F=\partial_e N_0=A_0\cdot X+b,\qquad
      \partial_{ee}H_0=c N_0+\mathcal Q(X)
                             \quad\text{in }\Omega ,
\]
where \(\mathcal Q\) is quadratic. For a polynomial \(q\) let
\(\mathcal Z_q\) be its minimum-energy extension and
\(H[q]=\partial_n(q-\mathcal Z_q^+)\).
For a quadratic or lower degree polynomial,
\[
       S[H[q]/g]=q-(\Delta q)N_0\quad\text{in }\Omega .
\]
Indeed the extension has source \(-(\Delta q)\mathbf1_\Omega\)
as well as the normal jump. The commutator with multiplication
by \(X_i\) gives
\[
 S[n_e/g]=F,\qquad
 S[X_i n_e/g]=X_i F-2\partial_{ie}H_0.
\]
For the latter, convolve \(\partial_i(-|X|/(8\pi))=-X_i G/2\)
with the source \(n_e\,dS=-\partial_e\mathbf1_\Omega\).
Consequently, if
\[
 q=x_e(A_0\cdot X+b)-2\mathcal Q(X),\qquad \Delta q=2c ,
\]
the exact boundary identities are
\[
      n_e=H[A_0\cdot X+b],\qquad
                     x_e n_e= H[q] .                           \tag{4}
\]
The implications are reversible by uniqueness of the layers.
With the capacitary centroid at zero, \(b=0\) by integration.
The volume centroid need not coincide in all coordinates.

For \(c\ne0\), (4) is not an identity solely within the harmonic
test space of (3). Indeed (4) involves \(q-2c N_0\) as the
actual harmonic layer value in the solid. This agrees with a
harmonic polynomial of degree at most two only if \(N_0\) itself
is quadratic. Sending \(q\) through (1) as a fixed harmonic test
would therefore be circular.

## 6. The extra term for the corrected quadratic test

There is an explicit obstruction to using the corrected value
as a moving test. At level \(t\) take \(d_0=\Delta q\) constant,
\(N_t=-G*\mathbf1_{K_t}\), \(f_t=q-d_0 N_t\), harmonic inside
the current level. For this paragraph take one scalar test and
any regular interval on which its variance is positive.
With \(D^0=n/g\), the Eulerian test derivative on the solid is
\[
                        \dot f=-d_0 S[|D^0|^2] .
\]
The layer for \(H[q]\) is harmonic inside and outside and agrees
with \(f_t\) on the solid, so the fixed-level definitions still
apply. The derivatives in §2 acquire the terms
\[
       M'_{\rm extra}=2t\langle z,\dot f\rangle,\qquad
       T'_{\rm extra}=2\langle \dot f,S z\rangle .
\]
Indeed the first term is the derivative of the imposed values
in the minimum energy minus the derivative of \(tP\), and the
second follows from the pair formula. The fixed-test parts of
§2 use only harmonicity inside the current solid and the boundary
gradient. One may extend the inside data smoothly in a local
collar before taking the shape derivative. A time-dependent
centering constant gives no contribution because \(\int z\,d\mu_t=0\).

In the derivative of \(tT/M\) the additional term is therefore
\[
        -\frac{2tT}{M^2}\langle \dot f,(t-S)r\rangle ,
                   \quad r=z-(N/T)f_t .
\]
This follows from \((t-S)r=t z-(M/T)S z\). Combined with the
last square of (1) the result is
\[
    \frac{T}{M^2}
       \left[\|r-t\dot f\|_{t-S}^2-t^2\|\dot f\|_{t-S}^2\right],
       \qquad \|w\|_{t-S}^2=\langle w,(t-S)w\rangle .
\]
Thus simple square completion loses a nonnegative error on the
nonharmonic column. This identifies a specific missing estimate
in the direct transfer of the harmonic quotient to (4).
