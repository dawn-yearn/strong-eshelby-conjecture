> **Release v0.3.0 note.** Candidate proof note: the non-harmonic quadratic column with a positive bulk term.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# The actual nonharmonic quadratic column in the level formula

30 December 2026. In the [harmonic matrix proof](../notes/harmonic_degree_two.md)
the physical jump at \(c\ne0\) is a jump for a polynomial with
\(\Delta q=2c\). Using the harmonic correction of that polynomial
as a moving test costs a sign. Here one can retain the fixed
polynomial throughout and keep the interior source in the energy.
All the extra linear terms cancel and a **positive** bulk term
appears. This removes that particular sign loss. The lower bound
from the angular trace is then different. The current calculation
does not imply that the two physical jumps force equality.

## 1. Charges and a derivative rule

Work on a regular level of the exterior potential as in that
proof in dimension \(n\ge3\), at value t. Put \(K=K_t\),
\(\mu=g\,dS,\ \chi=1_K\), let G denote the positive Newtonian
kernel, and write \(S h=G*(h\mu)\). For any compactly supported
finite-energy charges use the inner product
\((\sigma,\tau)_G=\int(G*\sigma)d\tau\).
A bare surface function represents a density relative to
\(\mu\). Define \(L=t-S\) on surface functions.

Take a column of fixed real polynomials \(f_i\) independent
modulo constants. All arguments are local on regular bands and
apply to smooth fixed data with the same local independence.
Denote the minimum energy extension agreeing on K by \(Z_i\)
and the exterior normal jump by \(H_i=\partial_n(f_i-Z_i^+)\).
Introduce three columns of charges and one of surface functions,
\[
 \begin{aligned}
  b_i&=(\Delta f_i)\chi\,dx,\qquad
  D_i=(\partial_n f_i/g)\,\mu-b_i=-\operatorname{div}(\chi\nabla f_i),\\
  h_i&=t H_i/g-f_i,\qquad
  z_i=h_i\mu-t b_i=-t\Delta Z_i-f_i\mu .
 \end{aligned}
\]

With matrix notation for all pairings, put
\[
 \begin{gathered}
 B=\int_K\nabla f\cdot\nabla f^\top,\quad
 C=\int_{\mathbb R^n}\nabla Z\cdot\nabla Z^\top,\quad
 P=\langle f,f\rangle_\mu,\quad T=\langle f,L f\rangle_\mu,\\
 M=t^2 C-tP,\quad N=(z,z)_G,\quad A=(D,D)_G,\quad
 W=(D,z)_G,\quad U=(b,b)_G,\quad E=(b,z)_G.
 \end{gathered}
\]
The potential of z on the solid is \(t f-S f\), and
\[
                   M=T+N,\qquad 0\preceq T\preceq M .
\]
Indeed \((f\mu,z)_G=T\), and expanding N gives the result since
\((-\Delta Z,f\mu)_G=P\). Equality \(M=0\) on a scalar
combination would give \(z=0\), constant boundary data on
the whole level by the positive kernel of S and \(\Delta f=0\)
inside by the bulk source. This contradicts independence.
The matrix T on its own can be singular. Adding a constant to
any column changes neither M nor T nor the charges D,z,b.

At a regular level,
\[
  \boxed{\quad
    M'=2t B-\langle h,h\rangle_\mu,\qquad
    T'=2t B-2(W+W^\top)-(E+E^\top).
           \quad}                                                \tag{1}
\]
Here and in the rest of the proof the data are frozen when
taking the derivative. In particular no orthonormal frame is
differentiated. To see the first identity use the scalar formulas
\[
 P'=-2B-2\int_K f\Delta f,\qquad
 C'=-\int(H/g)^2d\mu,\qquad
 C=\int f H/g\,d\mu-\int_K f\Delta f .
\]

The shape formula for C follows as for
[coordinates](aligned_positive_sector.md) because the data in
the entire solid are fixed and only the exterior field varies
at fixed exterior points. The last two volume terms cancel
in \(M'\). For the second identity differentiate the pair
kernel \(G(X-Y)(f(X)-f(Y))^2\) by the same compact difference
argument. The scalar result is
\[
 T'=-2t B+4\int_K\nabla f\cdot\nabla S f
                  -2\int_K(\Delta f)(tf-S f).
\]
The middle integral is \(tB-W\), and the last is E before its
factor. Polarize. Bounds on smooth data and their first two
derivatives on bounded windows suffice for the kernel estimate.

## 2. Exact cancellation

At the chosen level change coordinates in the column by a constant
matrix so \(M=\mathrm{Id}\) and \(T=\operatorname{diag}(\tau_i)\).
Thus \(N_{ii}=1-\tau_i\). If \(\tau_i>0\) put
\[
  r_i=h_i-(1-\tau_i)f_i/\tau_i,\qquad
  P_i^*=\tau_i\left(\langle r_i,Lr_i\rangle_\mu+t^2U_{ii}\right).
\]
If \(\tau_i=0\), put \(P_i^*=1\). The exact formula, with d
the number of columns, is
\[
 \boxed{\begin{aligned}
  \frac{d}{dt}\left(t\operatorname{tr}(T M^{-1})\right)
        ={}&d-2\operatorname{tr}(B^{-1} A)\\
          &+2\operatorname{tr}
             \big(B^{-1}(D-tBz,D-tBz)_G\big)+\sum_i P_i^* .
 \end{aligned}}                                                  \tag{2}
\]
All terms on the last line are nonnegative. The matrix products
and all entries on the right use the normalized frame.

Indeed expand the first square and use (1). The term still
required from each i, with the index suppressed, is
\[
       t\tau\|h\|_\mu^2-(1-\tau)-2tE .                           \tag{3}
\]
Now \(h\mu=z+t b\), so
\[
  \langle h,L f\rangle_\mu=1-\tau+tE,\qquad
  \langle h,S h\rangle_\mu=1-\tau+2tE+t^2 U .
\]
These two identities turn (3) exactly into \(P^*\) by expanding
the square. When \(\tau=0\), subtract a constant so \(f=0\) on
the entire boundary. Then \(C=B\), \(t^2 B=1\) and
\(E=t\int_K f\Delta f=-1/t\), giving one as claimed.
This part of the formula is important even on a sphere, where
the pure radial direction has zero boundary variance.

There is no loss on passage through critical values for a bound
with fixed right side from below. On compact positive bands,
\(P,T\) are Lipschitz by the same difference calculation.
C decreases in the matrix order by the variational definition.
There is a uniform positive lower bound on M there. Indeed at
regular levels the charges z control the \(H^{-1}\) norm of
\(t\Delta f\) on a fixed ball in the original interior.
If a sequence of normalized coefficient vectors had vanishing
M, a limiting nonconstant polynomial would thus be harmonic.
The charges have subsequential weak limits by fixed mass and
common support. T passes to the limit by the uniform truncation
argument for the pair kernel, or directly by its continuity
in t. More explicitly the limiting measure is
\(\mu_*=-\Delta\min(u,t_*)\) at the limiting level and has
potential \(\min(u,t_*)\). Hence the limiting harmonic polynomial
is constant \(\mu_*\)-a.e. by the positive pair kernel.
The vanishing energy of z also gives \(t_* f=S_* f\) in the
fixed interior by Sobolev convergence and the weak measure limit
away from its support. Thus f is constant there, a contradiction.

This argument uses strong convergence of the z potentials to zero
in the homogeneous energy norm. The pair convergence follows
also from \(G(f(X)-f(Y))^2\le C|X-Y|^2 G(X-Y)\) and the uniform
potential bound. The same identities at irregular levels can be
interpreted using the energy charge \(-\Delta Z\) and its pairing
with \(\mu_t\). Alternatively compare only regular endpoints.
The matrix change in M satisfies
\(M(t_2)-M(t_1)\preceq C_*(t_2-t_1)\mathrm{Id}\) for regular
\(t_2>t_1\) on a compact band by the order of C. Thus the
quotient has a one-sided Lipschitz bound from below there.
Adding a fixed linear function makes it monotone on the regular
levels. Extend by one-sided limits on the critical values, which
are null by Sard. As in the coordinate argument, the singular
derivative cannot decrease a lower bound. At zero the factor t
forces the quotient to zero since the trace ratio is in \([0,d]\).

## 3. A comparison for the physical column

On the complete degree-two space in dimension three, modulo
constants, \(d=9\) and \(\operatorname{tr}(B^{-1}A)\le4\).
Indeed the longitudinal energy on the larger space of affine
vector fields has trace four, one contribution for each scalar
affine basis element. Removing the three weighted rotations
only lowers the trace. Hence (2) has a universal lower derivative
bound of one, with no need to correct the nonharmonic column
by a moving Newtonian potential. The stronger static bound
\(\operatorname{tr}(T M^{-1})\ge2\) already follows by retaining
the eight harmonic columns and using the
[sharp trace theorem](harmonic_hierarchy.md). In that comparison
the ninth diagonal entry in an M-orthonormal basis with last
column perpendicular to the harmonic space is nonnegative.
On ellipsoids the defining quadratic has zero boundary variance
and is M-orthogonal to every harmonic polynomial by zero boundary
values and Green's identity, so the sharp bound is still two.

## 4. Exact finite test of both laws and elimination of c

Here use the actual three-dimensional solid \(\overline\Omega\)
with the unit-density source, \(G=1/(4\pi|x|)\),
\(N=-G*1_\Omega\) and \(H=\Delta^{-2}1_\Omega\).
Use the full polynomial spaces of degrees at most one or two,
now **including constants**. Let \(\Pi_j\) be the Dirichlet
projection onto the minimum-energy extensions \(Z_f\) of these
polynomials, specified almost everywhere on the solid. All Gram
identities in this section hold on a bounded Lipschitz body
without an equilibrium foliation.

Write \(z=x\cdot e,\ p=z^2/2,\ L_f=G*D_f\) with
\(D_f=-\operatorname{div}(1_\Omega\nabla f)\).
Then
\[
          L_z=N_z,\qquad L_p=zN_z-2H_{zz}+N .
\]
The second follows by differentiating
\(\Delta^{-1}(z1_\Omega)=zN-2H_z\).
Thus the following are **jointly equivalent** to the two
physical laws,
\[
 \boxed{\qquad
  (1-\Pi_1)L_z=0,\qquad
  (1-\Pi_2)L_p=(1-2c)(1-\Pi_2)N.
 \qquad}                                                       \tag{4}
\]
Indeed the potential on the left before projection in the
second test, after subtracting \((1-2c)N\), equals
\(q=z F-2(H_{zz}-cN)\) in the solid. All the potentials
on both sides are orthogonal to every energy function that
vanishes a.e. in the solid by their defining sources. They
therefore give the minimum-energy extensions of their interior
values. In particular if q is a polynomial then
\[
       C(q,h)=B(p,h)+(1-2c)\int_\Omega h
\]
for any h, since \([N,Z_h]=-\int_\Omega h\). The sign of
the bulk term changes if one uses a positive Newtonian potential.

For reproducibility let \(C\) now be the positive definite
extension matrix on the full basis \((f_i)\), let
\(u_i=\int_\Omega f_i,\ b_i=B(f_i,p)\) and put
\[
  n=[N,N]-u^\top C^{-1}u,\quad
  d=A_{pp}-b^\top C^{-1}b,\quad
  k=\int_\Omega zN_z+u^\top C^{-1}b .
\]
These are precisely the entries of the Gram of the two
unprojected remainders in (4), in the order N then \(L_p\).
For the first test use
\(A_{zz}-b_z^\top C_1^{-1}b_z\), with \(b_z\) defined using
the linear space. Zero residual there checks the first law.
When \(n=0\) the Newtonian potential is quadratic in the
body, giving the classical inverse theorem or the
[all-direction chord proof](../notes/chords.md).
Otherwise (4) after the first test is equivalent to
\[
                  nd-k^2=0,\qquad c=(1-k/n)/2 .                 \tag{5}
\]
For an unknown load in the remaining range it is necessary
that \(0<k<3n\). Thus one can use a single smooth quadratic
residual \(d-2(1-2c)k+(1-2c)^2 n\), or check all c at once.
Keep the unnormalized Gram for near-ellipsoids. Dividing by
a tiny n is ill-conditioned. This is a finite list of exact
energy measurements requiring global potential solves. It is
not a reduction to finitely many geometric moments.

The missing structural inequality would be strict positivity
of the determinant in (5) on the nonellipsoidal first-law
locus with the admissible coefficient. Positive semidefiniteness
alone is just Gram positivity. In particular (2) by itself does
not yet rule out a common line of remainders. This is a
candidate computational test for the joint physical laws,
distinct from a search for the exterior stationary equation.
