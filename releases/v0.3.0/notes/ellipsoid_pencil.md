> **Release v0.3.0 note.** Internal note: ellipsoid pencil; Sections 10-12 provisional.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# Polynomial decomposition of the complete clamped pencil on ellipsoids

30 December 2026. This strengthens the kernel check for the
[prolate examples](prolate_branch.md). It diagonalizes the clamped
shape derivative by finite polynomial blocks on **every** ellipsoid
in dimension five. A separate first-law condition is needed for a
physical perturbation. No rigidity conclusion is drawn from a
relaxed resonance.

Sections 1–3 give the general decomposition, §§4–7 the axisymmetric
spectrum and the obstruction to higher horizontal common modes.
For long rods the explicit estimate is (15), the transfer of the
actual first law is (16)–(17), the sharp asymptotics are (19),
and (24) retains the logarithmic corrections. See the
[index and numerical checks](signed_index.md) and
run log.

## 1. Result and notation

Let \(E\) have squared axes \(s_i>0\), \(1\le i\le5\), and use
\[
  X_i(t,\omega)=\sqrt{s_i+t}\,\omega_i,\quad
  D_t=\sum_i\omega_i^2/(s_i+t),\quad
  A(t)=\prod_i(1+t/s_i)^{-1/2},\quad
  k=\tfrac12\int_0^\infty A(t)\,dt .
\]
The reference surface is \(t=0\), \(X=X(0,\omega)\). Its
equilibrium density, measure and squared reciprocal density are
\[
    g=(k\sqrt{D_0})^{-1},\qquad
    d\mu=g\,dS=\frac{\prod_i\sqrt{s_i}}{k}\,d\omega,\qquad
    w=g^{-2}=k^2D_0 .
\]
Use \(G(X)=(3|\mathbb S^4||X|^3)^{-1}\), the positive layer
\(S P=G*(P\mu)\) with its trace also denoted \(S\), and the
decaying exterior harmonic Dirichlet extension \(\mathcal H\).
In \(\mathcal H^*\) the face measure is \(\mu\) and the
exterior measure is Lebesgue volume.

Write \(\mathcal P_m\) for the restrictions of polynomials
of degree at most \(m\) and \(\mathcal P_{-1}=\{0\}\). Let
\[
    \mathcal V_m=\mathcal P_m\ominus\mathcal P_{m-1}
                \quad\text{in }L^2(d\mu/w).
\]
Then the positive compact self-adjoint operator
\[
            \mathcal T=2\mathcal H^*\mathcal H w^{-1}
                    \quad\text{on }L^2(d\mu/w)
\]
preserves every \(\mathcal V_m\). The clamped linearized
kernel in the mean-zero shape variables of (2)–(3) of the
prolate note, with the same normalization at a general
ellipsoid, consists exactly of
\[
    f=w^{-1}P,\qquad
    P\in\bigoplus_{m\ge1}\ker (I-\lambda\mathcal T|_{\mathcal V_m}) .
                                                               \tag{1}
\]
Only finitely many summands can be nonzero at fixed \(\lambda\).

For clarity about spaces, \(\mathcal H\) is compact from the
face \(L^2(d\mu)\) to the exterior volume \(L^2\). Green's
identity at the fixed surface gives, initially for smooth data,
\[
        2\mathcal H^*\mathcal H f
          =2S^{-1}\left.(G*(\chi_{E^c}\mathcal H f))\right|_{\partial E}.
                                                               \tag{2}
\]
Alternatively one can first prove the block identities as
pairings on polynomials alone. Here is an elementary compactness
check for the \(L^2\) assertion. In a fixed bounded collar,
\(|\mathcal H f|^2\le\mathcal H(f^2)\) by positivity and
\(\mathcal H1\le1\). To integrate on a collar of thickness
\(\epsilon\), put \(r=\operatorname{dist}(X,E)\), and use the
function \(2\epsilon r-r^2\) there, extended by
\(\epsilon^2\) farther away. For small enough \(\epsilon\) it
vanishes on the face, is \(C^1\) across the join and has
negative Laplacian at least one in the collar by bounded
curvature. Green's formula against the positive exterior
harmonic extension of \(f^2\) bounds the collar integral by
\(2\epsilon\int_{\partial E} f^2\,dS\). Indeed the outer
term from the constant value at infinity has nonpositive
sign by the decaying positive monopole. The interior harmonic
estimates therefore bound all derivatives on a fixed surface
inside this collar in terms of \(\|f\|_2\). Comparison in
the remaining exterior gives a uniform \(O(|X|^{-3})\)
bound there, with the same factor. Thus bounded sets have
uniformly small \(L^2\) mass near the face and infinity, and
are relatively compact on every intervening closed annulus
by the derivative estimates. This proves compactness by
density. Formula (2) follows by testing against the charge
of any decaying harmonic extension, as in the prolate note.
The \(w^{-1}\) factor in \(\mathcal T\) makes self-adjointness
hold for the stated weighted measure.

## 2. The trace layer preserves ordinary polynomial degrees

First \(S\mathcal P_m=\mathcal P_m\). Here the degree
statement uses ordinary polynomial spaces, without changing
the integration weight. The argument uses a confocal
first-order identity.

At level \(t\) the trace space of the polynomials is the same
space of spherical polynomials in \(\omega\). Each trace in
it has an interior harmonic polynomial extension \(H\) of
degree at most \(m\). To see this, let
\(F_t(X)=\sum X_i^2/(s_i+t)-1\). On polynomials of degree
at most \(m-2\) the map \(R\mapsto\Delta(F_t R)\) is
injective by the maximum principle and hence onto by finite
dimension. Subtracting \(F_t R\) removes the Laplacian of
the initial polynomial. For \(m\le1\) no adjustment is needed.
Define \(L_t\) on the trace space by
\[
      H(X(t,\omega))\longmapsto
      \nabla H(X(t,\omega))\cdot\partial_t X(t,\omega).
\]
Here \(H\) is held fixed when taking the directional derivative.
The image again lies in the trace space. Since
\(\partial_t X=(\sqrt{D_t}/2)n_t\) and
\(dS_t=(\prod_i\sqrt{s_i+t})\sqrt{D_t}\,d\omega\),
the map \(L_t\) is symmetric positive semidefinite in
\(d\omega\) by the interior Dirichlet pairing.

Take a smooth density \(p\perp\mathcal P_m\) in \(d\mu\) and
set \(v=S p\) in full space. For each \(t>0\) Green's formula
with any such \(H\) in the ellipsoid at level \(t\) gives
\[
  \int_{\mathbb S^4}
       (H\,\partial_t v-v\,\partial_t H)\,d\omega=0
\]
because the enclosed source \(p\mu\) pairs to zero with \(H\).
Let \(z(t)\) be the \(d\omega\) projection of \(v(X(t,\cdot))\)
onto spherical polynomials of degree at most \(m\). The last
identity is \(z'=L_t z\), so \(\|z(t)\|_2^2\) is nondecreasing.
But \(v\) tends to zero at infinity. Hence \(z\equiv0\),
including the trace at zero. By symmetry of \(S\) in \(d\mu\)
and density this proves invariance of \(\mathcal P_m\).
Injectivity gives equality with its image. The same argument
in fact works in every dimension at least three.

## 3. Cancellation of the highest two degrees

It suffices to take \(P\in\mathcal P_m\) of fixed parity
\((-1)^m\) under simultaneous inversion. Let \(v=S P\)
and \(H\) be its interior harmonic polynomial, of degree
at most \(m\) by §2. Write \(E_X=X\cdot\nabla_X\) for the
Euler operator and \(h=(E_X H)|_{\partial E}\). The jump
of the normal derivative and the cancellation of the
tangential derivatives give on the face
\[
      h-(E_X v)^+=g(X\cdot n)P=\frac{P}{kD_0}.
\]
The Euler derivative of a harmonic function is harmonic,
so the decaying exterior solution with this trace is
\(\mathcal H h-E_X v\) outside. In the interior the same
difference, using the layer \(S(S^{-1}h)\), is zero.
Applying the Newtonian inverse gives the exact identity
\[
 G*\left(\chi_{E^c}\mathcal H\frac{P}{kD_0}\right)
     =G*G*((S^{-1}h)\mu)
                -(E_X-2)\big[G*G*(P\mu)\big] .                 \tag{3}
\]
For example \(-\Delta (E_X-2)W=E_X(-\Delta W)\)
distributionally, and all the potentials in (3) decay.

In dimension five
\(G*G(X)=\tfrac12 |X|^2G(X)\). Thus the interior potential
\(W[P]=G*G*(P\mu)\) is a polynomial of degree at most
\(m+2\), by expanding
\[
    2 W[P]=|X|^2 S P-2\sum_i X_i S(Y_iP)+S(|Y|^2 P)
\]
and applying §2 in each term, with \(Y\) the source variable.
It has parity \((-1)^m\). Also \(S^{-1}h-mP\)
belongs to \(\mathcal P_{m-2}\), interpreted as zero for
\(m=0,1\), since \((E_X-m)H\) has degree at most \(m-2\).
Consequently the right side of (3) in the interior is
\[
     (m+2-E_X)W[P]+W[S^{-1}h-mP],
\]
of degree at most \(m\). Its trace has this same bound.
Now \(P/(kD_0)=k w^{-1}P\). Formula (2) and one more use
of §2 show that \(\mathcal T\mathcal P_m\subset\mathcal P_m\).
By weighted self-adjointness each \(\mathcal V_m\) is invariant.

Finally the normalized kernel equation is that
\((I-\lambda\mathcal T)P\) be constant, with
\(\int P\,d\mu/w=0\). Invariance of constants and symmetry
therefore force that constant to be zero. Polynomials are
dense in the weighted space. Compactness gives (1), and
all the resulting modes are smooth, so the Hölder and
\(L^2\) kernel descriptions agree.

## 4. Explicit full prolate spectrum

Take \(s_1=N^2>1,\ s_2=\cdots=s_5=1\) and write
\[
     U=1+t/N^2,\qquad B=1+t,\qquad A=N^2+t .
\]
Here \(A\) without argument denotes the longitudinal squared
axis, distinct from \(A(t)\) in §1. Decompose in ordinary
degree-\(s\) harmonics on the transverse \(\mathbb S^3\).
For a fixed transverse harmonic \(Y_s\) the degree-\(m\)
spherical harmonics, \(m\ge s\), have the separated form
\[
      Y_{m,s}(\omega)=c_{m,s}(1-q^2)^{s/2}
        C_{m-s}^{s+3/2}(q)Y_s(\omega_\perp/|\omega_\perp|),
           \qquad q=\omega_1 .
\]
Use positive normalizations in \(d\mu\). This follows by
inserting the transverse harmonic in the spherical Laplacian
or by orthogonalizing in the weight \((1-q^2)^{s+1}\,dq\).
In the weighted space \(d\mu/w\), replace the Gegenbauer
polynomial by the orthogonal polynomial of the same degree
in that weight divided by \(D_0\). Call the result \(P_{m,s}\).
These form a basis adapted to §1. The operators preserve
each fixed transverse harmonic by separation of variables.
Consequently each \(P_{m,s}\) is an eigenvector of
\(\mathcal T\). The eigenvalue depends on \(m,s\) alone.
Write its reciprocal as \(\lambda_{m,s}\).

For \(Y_{m,s}\), its exterior extension is \(R_{m,s}(t)Y_{m,s}\),
where \(R_{m,s}(0)=1,\ R_{m,s}(\infty)=0\) and
\[
 R''+\left(\frac1{2A}+\frac2B\right)R'
   -\frac{m(m+3)+s(s+2)(N^2-1)/B}{4AB}R=0 .                  \tag{4}
\]
Indeed the squared metric factors in \(t,q\) are \(D_t/4\)
and \(AB D_t/(1-q^2)\), and the transverse metric is the
unit three-sphere metric times \(B(1-q^2)\). Multiplying
the Laplacian by \(D_t/4\) separates the angular part since
\(A D_t=1+(N^2-1)(1-q^2)/B\). The ODE comparison with
\(1/B\) used for the zonal case still holds. In particular
each \(R\) is positive and strictly decreases with either
degree index when the other one is fixed.

For \(m\ge s+2\) the formula is
\[
 \boxed{\quad
       \lambda_{m,s}=\frac{k}{I_{m-2,s}},\qquad
       I_{m-2,s}=\int_0^\infty B U^{-1/2}
                            R_{m-2,s}R_{m,s}\,dt .\quad}       \tag{5}
\]
To verify it, the ordinary \(d\mu\) expansion of
\(f=w^{-1}P_{m,s}\) starts at degree \(m\) with nonzero
coefficient by orthogonality. Write
\(B_\lambda=w-2\lambda\mathcal H^*\mathcal H\).
As in (5) of the prolate note, the only entry in row
\(m-2\) acting nontrivially on this vector is the link to
degree \(m\), which equals the corresponding entry of \(w\)
times \(1-\lambda I_{m-2,s}/k\). This follows from the same
volume element and the coefficient of \(q^2\) in \(D_t\).
The entry of \(w\) is nonzero by the leading coefficient
test for \(q^2Y_{m-2,s}\). But
\(B_\lambda f=(1-\lambda/\lambda_{m,s})w f\). Comparison
in this row gives (5).

For the two lowest degrees in each transverse sector write
\(m=s+\delta,\ \delta\in\{0,1\}\). Then
\[
 \boxed{\quad
      \lambda_{m,s}
         = k\frac{\int_0^\infty a(t)\,dt}
                    {\int_0^\infty t a(t)\,dt},\qquad
          a(t)=U^{-\delta-1/2}B^{-s-2} .\quad}                \tag{6}
\]
Here \(m=s=0\) describes the constant weighted block before
normalization, to be omitted from (1). To see the formula
take \(P=Y_{m,s}\), proportional to \(P_{m,s}\) since there
is no lower degree of the same transverse type and parity.
It extends to the homogeneous harmonic polynomial \(H_m\)
proportional to \(X_1^\delta\) times a transverse homogeneous
harmonic. Thus \(H_m(X(t,\omega))=U^{\delta/2}B^{s/2}P\).
The exterior expression for the layer \(v=S P\) is
\[
          v=\frac{H_m(X)}{2k}\int_t^\infty a(\tau)\,d\tau .
\]
This follows by reduction of order in (4) from the growing
polynomial solution and the jump \(gP\), using
\(\partial_n t=2/\sqrt{D_0}\). Inside one sets \(t=0\)
in the integral. Therefore for \(f=P/(kD_0)\),
\[
        \mathcal H f = m v-E_X v
                       =\frac{H_m(X)a(t)}{kD_t}
\]
by (3)'s argument and \(E_X t=2/D_t\).
The volume element is \((k/2)\sqrt U B^2 D_t\,dt\,d\mu\).
It follows that
\[
  \frac{\langle f,w f\rangle}{2\int_{E^c}(\mathcal H f)^2}
     = k\frac{\int P^2/D_0\,d\mu}
                    {\int_0^\infty a(t)\int P^2/D_t\,d\mu\,dt}.
\]
For a random \(\omega\) weighted by \(P^2d\mu\),
\(q^2\) has beta parameters \(\delta+1/2,\ s+2\).
Writing \(M=m+5/2\), this yields
\[
    \mathbb E (1+v D_t)^{-M}=a(t+v)/a(t),\qquad v\ge0 .
\]
For example integrate two independent gamma densities of
these shapes against \(e^{-v(x/A+y/B)}\) and change
variables to their sum and ratio \(x/(x+y)\).
Integrating in \(v\) gives
\(a(t)\,\mathbb E(1/D_t)=(M-1)\int_t^\infty a\).
Substitution gives (6). For \(s=0,m=1\) the formula is
also the translation threshold \(Q_1=0\).
At \(N=1\) both formulas tend to \((2m+1)/6\) by
the spherical solutions \(R_{m,s}=B^{-(m+3)/2}\).

## 5. Strict transverse splitting in a fixed degree

For every \(N>1\) and \(0\le s\le m-2\),
\[
                 \lambda_{m,s}<\lambda_{m,s+2}.               \tag{7}
\]
If \(s+2\le m-2\), both values come from (5) and this is
the strict comparison in (4). Otherwise write \(s=m-2-\delta\)
with \(\delta\in\{0,1\}\). The larger transverse index has
the low-degree formula (6), with
\(a(t)=U^{-\delta-1/2}B^{-m+\delta-2}\).
For \(j=m-2,m\) the following lower barriers hold:
\[
           R_{j,s}\ge B^{-(j+3-\delta)/2}U^{-\delta/2}.
\]
Indeed on a trial \(B^{-p}U^{-q_*}\) with \(p+q_*=(j+3)/2\)
the left side of (4) divided by the trial and multiplied by
\(4B^2\) is
\[
  (1-B/A)\left[4p(p-1)-s(s+2)-4q_*(q_*+1/2)B/A\right].
\]
The bracket is nonnegative with \(q_*=\delta/2\).
For \(\delta=0\) this follows from \(j\ge s\).
For \(\delta=1\) it follows from \(j\ge s+1\), since
\(j(j+2)-s(s+2)\ge3\). The trial agrees at zero and
tends to zero at infinity, proving the lower bound.
Multiplying the two barriers gives
\[
     I_{m-2,s}\ \ge\ L:=\int_0^\infty B a(t)\,dt .
\]
Put \(Z=\int_0^\infty a(t)\,dt\). Integrating the derivatives
of \(B a\) and \(B^2 a\) gives
\[
 \begin{aligned}
  1/Z &=m-\delta+1+(\delta+1/2)\mathbb E_a(B/A),\\
  1/L &=m-\delta+(\delta+1/2)\mathbb E_{Ba}(B/A),
 \end{aligned}
\]
where each expectation normalizes the indicated weight.
Both \(B\) and \(B/A\) strictly increase. Thus the second
expectation is strictly greater than the first by the
positive covariance, so \(1/Z-1/L<1\).
Equivalently \(L>(L-Z)/Z=\int t a/\int a\).
This proves (7) by (5) and (6).

## 6. The oblate comparisons needed for horizontal perturbations

For \(0<N<1\) the same formulas (4)–(6) hold. In the radial
ODE the coefficient \(j(j+3)+s(s+2)(N^2-1)/B\) is
nonnegative for \(j\ge s\), so the same solvability and
comparison apply. The decaying solution is also obtained
by solving the exterior problem and projecting on the
separated harmonic, or by comparison with \(1/B\).
The strict comparison with respect to \(s\) in (4) reverses.
In particular
\[
         \lambda_{m,s}>\lambda_{m,s+2}
                          \qquad(s+2\le m-2).
\]
For \(s=m-2\) the assertion holds as well. In §5 with
\(\delta=0\) the radial barriers reverse since \(1-B/A<0\).
The covariance reverses too, so the same proof applies.
For horizontal perturbations the only other needed comparisons
are \(s=m-3\) with \(m=3,4\), proved next.

Put \(M=m+1/2,\ y=\sqrt{A/B}\in[N,1)\).
For \(j=m-2,m\), upper barriers for \(R_{j,m-3}\) are
\[
        B^{-(j+3)/2}\left(\frac{1+N}{1+y}\right)^{k_j},
\]
with \((k_{m-2},k_m)=(2,4)\) if \(m=3\) and
\((9/4,19/4)\) if \(m=4\). To verify this, in the variable
\(x=\sqrt{A/(1-N^2)}\) equation (4) reads
\[
   (1+x^2)R_{xx}+4xR_x-
           [j(j+3)-s(s+2)/(1+x^2)]R=0 .
\]
Use \(y=x/\sqrt{1+x^2}\) and \(R=B^{-(j+3)/2}f(y)\).
After division by a positive factor the equation becomes
\[
   (1-y^2)f''-(2j+5)y f'-C_j f=0,\qquad
   C_j=(j+3)(j+1)-s(s+2).
\]
On \(f=(1+y)^{-k_j}\) the ratio of the left side to \(f\)
is affine divided by \(1+y\). Its endpoint signs are
nonpositive since \(k_j(k_j+1)\le C_j\) and
\((2j+5)k_j\le2 C_j\) for the four indicated pairs.
This proves the barriers. Their exponents sum to
\(\ell=m+3\).

Write \(C=(1-N^2)^M\) and
\[
      F=\frac{2M}{C}\int_N^1(1-y^2)^{M-1}\,dy,\qquad
      G_*=\frac{2M}{C}\int_N^1(1-y^2)^{M-1}
                          \left(\frac{1+N}{1+y}\right)^\ell dy .
\]
Changing variables in the integral (5), the barriers give
\(I_{m-2,s}\le NG_*/M\). The weight \(a(t)\,dt\) in (6)
for the higher transverse sector is proportional to
\((1-y^2)^M y^{-2}\,dy\), with
\(t=(y^2-N^2)/(1-y^2)\). The integral of this weight after
dropping its constant is \(C(1-N F)/N\), by differentiation
of \((1-y^2)^M/y\). Hence
\[
  \frac{\int t a}{\int a}
             = \frac{N(1-N^2)F}{2M(1-NF)}-N^2 .
\]
The strict inequality \(NG_*/M<\int t a/\int a\)
is equivalent, upon writing \(L=1-N F\), to
\[
             K:=\tfrac12(1-N^2)F-MN L>G_*L .                 \tag{8}
\]

Here is a coefficient proof. Use the variable
\(z=(1-N)/2\in(0,1/2)\) and subscripts for Taylor coefficients.
Both \(F_0=(G_*)_0=1\), and for \(i\ge1\),
\[
 F_i=\frac{i-1+2M}{i+M}F_{i-1},\quad
 (G_*)_i=\frac{i-1+2M-\ell}{i+M}(G_*)_{i-1},\quad
 L_i=\frac{i+1}{i+M}F_{i-1}.
\]
For instance differentiation gives
\(z(1-z)G_*'=M-[M-(2M-\ell)z]G_*\).
The integrals are analytic at \(z=0\) by \(y=1-2zr\),
and the series converge for \(|z|<1\) by these recursions.
We have \(K_0=L_0=0\) and direct substitution gives
\[
   \frac{K_i}{L_i}
       =\frac{i(iM+3M-2)}{(i+1)(i+2M-2)},\qquad
   1-\frac{L_{i-1}}{L_i}
       =\frac{(i+2)(M-1)}{(i+1)(i+2M-2)}\quad(i\ge2).
\]
The first ratio strictly increases in \(i\ge1\) for both
values of \(M\), by differentiation. The second is positive
for \(i\ge2\), with \(L_0=0<L_1\),
so \((G_*L)_i/L_i\le\sum_{j=0}^{i-1}(G_*)_j\).
The full sum is \(M/(\ell-M)\). To see it, let
\(b=2M-\ell>0\). The coefficients \((G_*)_j\) are the
moments of the beta probability of parameters \(b,M+1-b\)
by the recursion. Summing the geometric series in that
integral gives \(M/(M-b)\).

The degree-one coefficients in (8) agree. For \(m=3\)
all ratios \(K_i/L_i\) from \(i=2\) on are at least
\(31/21>7/5=M/(\ell-M)\). For \(m=4\) the ratio at two
is \(41/27>1+4/11=1+(G_*)_1\), and those from three
on are at least \(15/8>9/5=M/(\ell-M)\). This proves
(8) and \(\lambda_{m,m-3}>\lambda_{m,m-1}\) for \(m=3,4\).

## 7. A consequence for the extra vertical law

Suppose the horizontal plane consists of the first two axes,
and the lifted reference ellipsoid has axes \((N,1,1,1,1)\)
with \(N\ne1\). The **linearized** aligned conditions have
only ellipsoidal normal speeds, even when the pressure matrix,
translation, additive constant and load may vary. Specifically,
assume the clamped gradient to first order, together with
affineness to first order of the three vertical derivatives
of \(N_K\) in the interior. This last condition follows from
the extra vertical law \(D_i=a_{\rm phys}X_i\) and the clamped
gradient. Indeed on the face
\[
      (a_{\rm phys}+\lambda) S X_i
           =((Q+\lambda\,{\rm Id})X)_i+\text{constant},
\]
so \(\partial_i N_K=S D_i\) agrees with an affine function
inside by harmonic extension. The argument differentiates
at fixed interior points as in the prolate note. It requires
\(a_{\rm phys}+\lambda\ne0\), automatic at positive load.

The first-order polynomial data allow the right side of
\((I-\lambda\mathcal T)P\) to be in \(\mathcal P_2\)
instead of zero, with \(P=w f\). Indeed the derivative of the
interior potential from the moving shape is \(S B_\lambda f\)
by §3 of the prolate note. The fixed-shape load variation is
quadratic inside the reference ellipsoid, by its matched
pressure formula. Now apply §2. Compactness and the finite
orthogonal decomposition still force \(P\) to be a polynomial.
If its largest degree is \(m\ge3\), then its weighted degree
\(m\) component consists only of resonant modes of the same
parameter \(\lambda\).

The volume potential variation is \(-S P\). Its interior
harmonic polynomial has highest degree exactly \(m\), by
invertibility on both polynomial spaces of degrees \(m\)
and \(m-1\). By the vertical hypothesis its highest homogeneous
term is a nonzero planar harmonic polynomial, hence a real
linear combination of the real and imaginary parts of
\((X_1+\mathrm i X_2)^m\). If the real coefficient is nonzero,
the transverse angular degrees zero and two both occur, by
examining the coefficients of \(X_1^m,X_1^{m-2}\) and the
nonconstant angular part of \(X_2^2\). If the imaginary
coefficient is nonzero, degrees one and three both occur,
using \(X_1^{m-1},X_1^{m-3}\) and the transverse harmonic
degree-three part of \(X_2^3\). The layer and interior
extension preserve transverse angular type by rotation
symmetry. Since lower degrees cannot contribute here, the
same two angular types must occur in the weighted degree
\(m\) block of \(P\).

This contradicts (7) in the prolate case. In the oblate case
the required comparisons are the reversed inequalities of
§6. For \(m\ge5\) both pairs have larger index at most
\(m-2\), and for \(m=3,4\) the remaining pairs are exactly
the low comparisons proved there. Thus \(P\in\mathcal P_2\).
The relative radial speed is \(kD_0 f=P/k\), which is
precisely a tangent to the translated ellipsoid family in
these coordinates. This is a first-order result near a fixed
nonspherical spheroid. It supplies neither a uniform estimate
as the axes degenerate nor the global physical theorem.

## 8. An explicit loss of at most two powers on long prolate rods

The following estimate concerns the operator on the reference,
without a graph remainder estimate. Let \(N>1\) be arbitrary.
Give the face norm the weight \(d\mu/w\), and let
\(\operatorname{dist}_w\) use that norm. Suppose \(S P\)
inside \(E\) is the sum of a quadratic polynomial (degree at
most two) and a harmonic function of \(X_1,X_2\) only. Then
\[
 \boxed{
 \operatorname{dist}_w((I-\lambda\mathcal T)P,\mathcal P_2)
   \ \ge\ \frac{1-\lambda/[k(2-1/(2N^2))]}{93 N^2}
                  \operatorname{dist}_w(P,\mathcal P_2)
 }                                                              \tag{9}
\]
for \(0\le\lambda<k(2-1/(2N^2))\).
In the aligned physical normalization
\(\lambda=k(1-2c)/(2c)\) this applies when
\(1/(6-N^{-2})<c\le1/2\). In particular it includes the
resonant relaxed rod branches as \(N\to\infty\), with the
extra first-law restriction imposed on perturbations. The
proof below can be read for smooth \(P\), sufficient for the
shape derivatives here.

### 8.1 The two lowest transverse angular sectors

Let \(P_{m,s}^{\circ}\) denote the ordinary degree \(m\),
transverse degree \(s\) projection of \(P\) in \(d\mu\);
this is distinct from the weighted polynomials in §4.
For each \(m\ge3,\ s=0,1\), we show
\[
       \|P_{m,s+2}^{\circ}\|_2
          \ \ge\ \frac1{64}\min\{m^2/N^2,1\}
                      \|P_{m,s}^{\circ}\|_2 .                 \tag{10}
\]
First consider the planar harmonic part of \(S P\).
Its degree \(m\) projection lies in the real span of the
real and imaginary parts of the complex zonal harmonic
\[
          C_m^{3/2}(b\cdot\omega),\qquad
          b=(N,\mathrm i,0,0,0)/\sqrt{N^2-1},\qquad b\cdot b=1 .
\]
Indeed this holds for polynomials by expanding in the
Gegenbauer basis of the one complex variable
\((X_1+\mathrm iX_2)/\sqrt{N^2-1}\). Each basis element
restricts to an ordinary spherical harmonic by the
Gegenbauer equation and \(b\cdot b=1\). For general smooth
planar harmonic functions, approximation on the closed
elliptical projection follows by first dilating the argument
inward and then approximating the holomorphic function
whose real part is the dilation. One elementary proof of
the latter approximation expands the holomorphic function
on a confocal ellipse slightly larger than the projection
using \(z=(\sqrt{N^2-1}/2)(v+v^{-1})\). The Laurent series
converges on the smaller closed annulus and is invariant
under inversion, so its symmetrized partial sums are
polynomials in \(z\).

Use normalized real harmonics in the separated form of §4.
The projection coefficients of the complex zonal harmonic
in a degree-\(m\) orthonormal basis are a common constant
times evaluation of the basis functions at \(b\). Indeed
the degree-\(m\) projection kernel is rotation invariant,
therefore is the unique zonal polynomial of this degree up
to normalization (the Gegenbauer equation). The formula
extends to \(b\) by homogenizing in the pole and polynomial
continuation. Within each angular degree \(s\) the transverse
evaluation uses the transverse pole along the \(X_2\) axis.
The norm of the evaluation vector on the probability
three-sphere is \(s+1\), by rotation invariance and the
dimension \((s+1)^2\). The phases in two sectors \(s,s+2\)
are \(\mathrm i^s,\mathrm i^{s+2}\) times real vectors,
so the norm ratio is unchanged by taking a real combination
of the real and imaginary parts, unless both vanish.

Write \(n=m-s,\ \alpha=s+3/2,\ x=N/\sqrt{N^2-1}\) and
\(L=n(n-1)(m+s+3)(m+s+4)\). The resulting norm ratio for
\((S P)_{m,s+2}^{\circ}\) over \((S P)_{m,s}^{\circ}\) is
\[
   \frac{s+3}{s+1}\,
    \frac{(C_n^\alpha)''(x)}
               {(N^2-1)\sqrt L\, C_n^\alpha(x)} .             \tag{11}
\]
To see the normalization, the transverse factor gains
\(-1/(N^2-1)\), and the second derivative of the longitudinal
polynomial is a positive multiple of \(C_{n-2}^{\alpha+2}\).
Its squared orthogonality norm with the shifted weight is
\(L\) times the original squared norm by two integrations
of the Sturm–Liouville equation, one for the polynomial and
one for its derivative. Evaluating that equation and its
first derivative at \(x=1\) gives
\((C_n^\alpha)''(1)/C_n^\alpha(1)=L/[(2s+4)(2s+6)]\).

For the ratio of normalized polynomials use the elementary
integral
\[
 \frac{C_n^\alpha(x)}{C_n^\alpha(1)}
     = x^n\,\mathbb E_\alpha \left(1+\frac{2v-1}{N}\right)^n,
             \qquad v\sim{\rm Beta}(\alpha,\alpha).
\]
This follows, for example, by averaging the homogeneous
harmonic \((X_1+\mathrm i\,\theta\cdot X_\perp)^n\)
over transverse unit directions in dimension \(2\alpha+2\),
then evaluating at first coordinate \(x>1\) by continuation.
The single transverse component has the distribution of
\(2v-1\). Put \(u=1+(2v-1)/N\). The ratio of expectations
in the derivative and original polynomial obeys
\[
        \frac{\mathbb E_{\alpha+2} u^{n-2}}
             {\mathbb E_\alpha u^n}
        \ \ge\
        (1+1/N)^{-2}
        \left(1+\frac{2n}{(N+1)(2\alpha+2)}\right)^{-2}.       \tag{12}
\]
Indeed the density proportional to \(u^n\) times the original
beta density is a mixture of \({\rm Beta}(\alpha+j,\alpha)\).
Expand the binomial with success probability \(2/(N+1)\)
and tilt the \(j\)-weights by the decreasing moments
\(\mathbb E_\alpha v^j\). Hence the mean of \(j\) in the
mixture is at most \(2n/(N+1)\), by negative covariance.
The change to parameter \(\alpha+2\) multiplies the density
by \(v^2(1-v)^2\) divided by its original mean. Under the
component \(j\) its mean multiplier is at least
\((1+j/(2\alpha+2))^{-2}\). In detail the ratio
\[
     \frac{(\alpha+j)(\alpha+j+1)}
          {(2\alpha+j)(2\alpha+j+1)}
\]
increases from its initial value. The remaining factors in
the beta moment ratio are
\((2\alpha+2)(2\alpha+3)/
   [(2\alpha+j+2)(2\alpha+j+3)]\).
Jensen and \(u^{-2}\ge(1+1/N)^{-2}\) now give (12).

Inserting (12) into (11) gives the lower bound
\[
   \frac{s+3}{s+1}
    \frac{\sqrt L}
     {(2s+4)(2s+6)[N+1+2n/(2s+5)]^2}.
\]
For \(s=0,1\) and \(m\ge3\), \(L\ge m^4\).
For \(s=0\) use \(8(1+1/3+2/5)^2<64\), and for
\(s=1\) use \(24(1+1/3+2/7)^2<64\). Thus this proves
(10) with \(S P\) in place of \(P\).

To pass to \(P\), the eigenvalues of \(S\) on ordinary
degree-\(m\) harmonics are nonincreasing in \(s\).
Here is a check. On the interior confocal interval \(-1<t<0\)
the regular radial solutions, continued to \(t>0\), are
\[
     \phi_{m,s}(t)= B^{s/2}
         \frac{C_{m-s}^{s+3/2}(\sqrt{A/(N^2-1)})}
              {C_{m-s}^{s+3/2}(N/\sqrt{N^2-1})}.
\]
They satisfy (4) by substitution and are positive by the
integral formula above. Their products with \(Y_{m,s}\)
are harmonic polynomials throughout the interior. Indeed
the transverse factors combine to the solid transverse
harmonic, and the product of the two equal-degree Gegenbauer
polynomials in \(q,\sqrt{A/(N^2-1)}\) is a polynomial in
the product of these arguments and the sum of their squares,
both polynomials in \(X\). This proves extension through
the confocal focal set. In self-adjoint form the radial
multiplier is \(1/A(t)=\sqrt U B^2\) using §1 notation.
The weighted Wronskian
\[
       \sqrt U B^2(\phi_{m,s}\phi_{m,s+2}'-
                              \phi_{m,s}'\phi_{m,s+2})
\]
vanishes at \(-1\) and has positive derivative by (4).
Thus the interior radial derivative at zero increases in
\(s\) along the pair, whereas the exterior derivative
decreases by the exterior comparison in §4. The layer
eigenvalue is \([2k(\phi_{m,s}'(0)-R_{m,s}'(0))]^{-1}\),
by the jump and \(\partial_n t/g=2k\).
This yields (10).

### 8.2 Weighted estimate and the exterior bound

Subtract the best \(d\mu/w\) quadratic from \(P\), calling the
new function \(P'\). Its potential still has the required
planar form by §2. Use \(Z\) for transverse degrees zero and
one, and \(M\) for the complementary projection. These
projections are orthogonal in both measures and commute with
the polynomial cutoff in either measure. From (10), for
the ordinary degree \(m\) projection \(P'_m\),
\[
      \|ZP'_m\|_2\le64\max\{N^2/m^2,1\}\|MP'_m\|_2
                                  \qquad(m\ge3).
\]
For any ordinary mode \(Y_{m,s}\),
\[
    \int |Y_{m,s}|^2(1-q^2)^{-1}d\mu
                =\frac{m+3/2}{s+1}\int |Y_{m,s}|^2d\mu .
\]
Indeed for its longitudinal polynomial \(p\) of degree
\(m-s\), integrate \(q p'p\) with weight \((1-q^2)^{s+1}\).
Orthogonality gives \((m-s)\|p\|^2\), while integration by
parts gives the stated formula. Since \(D_0\ge1-q^2\),
the triangle inequality and Cauchy yield
\[
  \left\|\sum_{3\le m\le N} ZP'_m\right\|_{w}
     \le\frac{64N^2}{k}
         \left(\sum_{m\ge3}\frac{m+3/2}{m^4}\right)^{1/2}
                                    \|MP'\|_2
     \le\frac{64N^2}{k}\frac{\sqrt3}{4}\|MP'\|_2 .
\]
The series bound uses \(\sum_{m\ge3}m^{-3}\le\int_2^\infty x^{-3}dx\).
For \(m>N,\ m\ge3\), simply use \(D_0\ge N^{-2}\)
and ordinary orthogonality, giving a bound
\((64N/k)\|MP'\|_2\) for the remaining sum. By optimality
of the weighted subtraction one may discard the ordinary
degrees zero through two from \(ZP'\) when taking this
upper bound. Since \(\|MP'\|_2\le k\|MP'\|_w\), it follows
that
\[
              \|P'\|_w\le93 N^2\|MP'\|_w .
\]
Finally on transverse degrees \(s\ge2\) the
[Hardy inequality](prolate_branch.md) §9 gives
\(\|\mathcal T\|\le 1/[k(2-1/(2N^2))]\) in the weighted
norm by the Rayleigh pairing. The operator commutes with
the weighted subtraction and with \(M\). Applying the
positive lower bound for \(I-\lambda\mathcal T\) to \(MP'\)
proves (9).

## 9. The power of \(N\) in this linear test is sharp

Let \(\lambda=\lambda_{4,0}=k/I_{2,0}\), the even resonance
of the prolate note, and let
\[
       P_N=S^{-1}
            \operatorname{Re} C_4^{3/2}
                 ((X_1+\mathrm iX_2)/\sqrt{N^2-1})
\]
using the face trace. Its layer potential has the required
planar harmonic interior. This is a test of the necessary
condition in (9). No assertion that it satisfies the full
first-law linearization is needed. Then
\[
   \boxed{\displaystyle
    N^2\frac{\operatorname{dist}_w((I-\lambda\mathcal T)P_N,
                                             \mathcal P_2)}
                {\operatorname{dist}_w(P_N,\mathcal P_2)}
                    \ \longrightarrow\ \frac{9\sqrt{10}}4 .}    \tag{13}
\]

Indeed \(P_N\) has only ordinary degree four with transverse
degrees zero, two and four. For fixed \(m,s\) the layer
eigenvalue tends to \(1/(s+1)\). By reduction of order
from \(\phi_{m,s}\) the eigenvalue equals
\[
      \frac1{2k}\int_0^\infty \frac{A(t)}{\phi_{m,s}(t)^2}\,dt .
\]
Here \(\phi_{m,s}(t)\ge B^{s/2}\) by positivity and
monotonicity of Gegenbauer polynomials on \([1,\infty)\).
For fixed \(t\) equality is approached as \(N\to\infty\),
and the integrand is at most \(B^{-s-2}\). This proves
the limit by dominated convergence and \(k\to1/2\).
Normalize the ordinary degree-four zonal component of
\(P_N\) to have norm one. Then (11) at \(m=4,s=0\)
and the ratio of the layer eigenvalues show that the
degree-two transverse component has norm
\[
        \left(\frac{3\sqrt{42}}2+o(1)\right)N^{-2}.
\]
The degree-four transverse component is \(O(N^{-4})\),
by the same complex evaluation (the transverse variables
at the pole carry one power of \((N^2-1)^{-1/2}\) each).

The ordinary degree-four modes, after orthogonal subtraction
of lower degrees in \(d\mu/w\), have limiting squared norm
relative to the original \(d\mu\) norm, after multiplying by
\(k^2\), given by
\[
       d_s=\frac{4(4+1/2)(4+3/2)}{(4+s+1)(4+s+2)} .
\]
To see it, the longitudinal weight changes in the limit from
\((1-q^2)^{s+1}\) to \((1-q^2)^s\). The convergence of all
moments and Gram matrices follows by domination by the latter.
Only terms of the same parity are subtracted, so subtracting
degrees at most two has the same effect as subtracting degrees
below four. The ratio above is the quotient of the squared
monic polynomial norms of degree \(4-s\) in these two weights.
For integer exponent \(a\ge0\) the monic degree \(n\) squared
norm for weight \((1-q^2)^a\) is
\[
    \frac{n!(n+2a)!}{(2n+2a)!}\int_{-1}^1(1-q^2)^{n+a}\,dq .
\]
This follows by taking \(n\) derivatives of
\((1-q^2)^{n+a}\), dividing by the weight and normalizing
the leading term, then integrating by parts \(n\) times.
The ratio gives \(d_2/d_0=30/56\).

The weighted degree-four zonal mode is killed by the pencil
at the chosen parameter. On the two remaining transverse modes
the multipliers \(1-\lambda/\lambda_{4,s}\) tend to one by
the Hardy bound and \(\lambda\to0\). This proves (13) since
\((3\sqrt{42}/2)\sqrt{30/56}=9\sqrt{10}/4\).

## 10. Transfer from the actual first law and the sharp rod scale

There is a stronger bound on the **linearized extra normal law**
itself. In this section set
\[
      a=k,\qquad K_*=k(2-1/(2N^2)),\qquad
      B_\lambda^\circ=I-\lambda\mathcal T,\qquad
      \rho=1-\lambda/K_* .
\]
The notation \(B_\lambda^\circ\) differs from the pencil in §4
by precomposition with \(w^{-1}\). Suppose an infinitesimal
graph with variable \(P=w f\) satisfies, in the three vertical
coordinates \(i=3,4,5\),
\[
      \delta(D_i-aX_i)=\dot a X_i,\qquad D_i=n_i/g,             \tag{14}
\]
for some common scalar \(\dot a\). Here \(a\) on the left
is held fixed, \(g\) is the equilibrium density of the
varying body and the variation uses the moving face.
If \(0\le\lambda<K_*\), then
\[
 \boxed{\displaystyle
     \operatorname{dist}_w(B_\lambda^\circ P,\mathcal P_2)
         \ \ge\
       \frac{(a+\lambda)\rho}
            {a\rho+93 N^2\lambda(1+a/K_*)}
                   \operatorname{dist}_w(P,\mathcal P_2) .
       }                                                       \tag{15}
\]
This uses just (14), without imposing any condition on the
vertical derivatives of the moving volume potential.

### 10.1 Exact transfer

For the full-space functions \(N_K,J_K\) of the prolate note
and the moving layer \(S_K\) one has throughout the interior
\[
       \partial_i (N_K+aJ_K)-aX_i=S_K(D_i-aX_i) .
\]
This is the gradient formula (4) in the ball note. At the
reference the vertical right sides vanish because \(D_i=aX_i\).
Differentiate at fixed interior points. The reference zero
density eliminates every variation of the measure or kernel
from the right side. On the left the shape derivatives of
\(N_K,J_K\) are \(-S P,-S\mathcal T P\), respectively, by
the same calculation as (2)–(3) and the prolate shape equation.
Thus
\[
          -\partial_i S P^\flat=S\,\delta(D_i-aX_i),
               \qquad P^\flat=(I+a\mathcal T)P .               \tag{16}
\]
If (14) holds, every vertical derivative of \(S P^\flat\)
is linear since \(S X_i\) is linear inside the ellipsoid.
Consequently \(S P^\flat\) is planar harmonic modulo a
quadratic. Indeed integrate the vertical linear functions,
then choose the horizontal quadratic part to cancel the
resulting constant Laplacian. Conversely, when \(S P^\flat\)
itself is planar harmonic, (16) and layer injectivity imply
(14) with \(\dot a=0\).

For smooth variations preserving the vertical rotational
symmetry this is also the physical linearized first law.
For detail, write \(y\in\mathbb R^3,\ r=|y|\), and let
\(\Omega\) be the three-dimensional meridional domain using
a single vertical coordinate \(z\). Bodies near the given
ellipsoid have a smooth squared radius with simple vanishing
at the rim. Before assuming a first law, the radial derivative
of the physical potential satisfies
\[
        \frac{\partial_r N_{3,\Omega}}r
                       =G_5*((n_r/r)\,dS)
                       =a\,u_K+S_K\left(\frac{n_r}{rg}-a\right).
                                                               \tag{17}
\]
Indeed applying \(\partial_r/r\) raises the scalar vertical
Laplacian to the radial one in three variables and takes the
indicator to \(-(n_r/r)dS\) in the lifted domain. The formula
follows distributionally across the axis by symmetry and the
codimension-three lift, as in the
[physical reduction](../proofs/aligned_positive_sector.md)
§5. Alternatively apply integration by parts away from the
axis and let the excised radius vanish. The scalar quotient
is bounded there by the bounded one-sided Hessians of the
smooth volume potential. Its radial derivative is \(O(1/r)\)
on each side, so the flux on the excision vanishes. The
quotient is continuous through the face at positive \(r\).
The layer density \(n_r/r\) extends smoothly at the rim by
reflection and smoothness. Decay supplies uniqueness.

At the reference \(n_r/(rg)=a\), and \(u_K=1\) at every
fixed interior point under small variations. Differentiating
(17) at such points shows that the derivative of the physical
quotient is the constant \(\dot a\) precisely when
\(\delta(n_r/(rg))=\dot a\) on the face, by injectivity
and \(S1=1\). This is (14) since \(D_i=n_r X_i/(rg)\).
In particular (16) characterizes the fixed-\(a\) first-law
tangents by planar \(S P^\flat\).

### 10.2 Proof and a sequence attaining the order

Let \(P'\) be the weighted subtraction as in §8.2, and
\(M\) its projection onto transverse angular degrees at
least two (as an operator, applied to any face function).
All the operators here commute with both projections.
By (16), §8.2 applied to \(P^\flat\), and the Hardy bound,
\[
 \begin{aligned}
  \|(I+a\mathcal T)P'\|_w
     &\le 93N^2\|(I+a\mathcal T)MP'\|_w\\
     &\le 93N^2(1+a/K_*)\,\rho^{-1}\|B_\lambda^\circ P'\|_w .
 \end{aligned}
\]
Now
\((a+\lambda)P'=a B_\lambda^\circ P'+\lambda(I+a\mathcal T)P'\).
Combining yields (15), including the identity at \(\lambda=0\).

At the even relaxed resonance \(\lambda=\lambda_{4,0}=k/I_{2,0}\)
take \(\widetilde P_N=(I+a\mathcal T)^{-1}P_N\), with \(P_N\)
from §9. This inverse exists by positivity, and preserves every
finite polynomial block. The speeds are even in both horizontal
variables and invariant under vertical rotations. By (16)–(17)
they satisfy the linearized physical first law with \(\dot a=0\).
Their clamped residual obeys
\[
   \boxed{\displaystyle
     \frac{N^2}{\log N}
      \frac{\operatorname{dist}_w(B_\lambda^\circ\widetilde P_N,
                                               \mathcal P_2)}
           {\operatorname{dist}_w(\widetilde P_N,\mathcal P_2)}
            \ \longrightarrow\ 3\sqrt{10}. }                  \tag{18}
\]
To check the constants, the weighted degree-four zonal mode
in §9 acquires the factor
\((1+a/\lambda_{4,0})^{-1}=(1+I_{2,0})^{-1}\sim1/(2\log N)\).
The degree-two transverse part acquires a factor tending to
\(2/3\), since \(I_{2,2}\to1/2\). For this limit use (4)
or reduction of order. At fixed \(j=2,4\) the expression
\[
       R_{j,2}(t)=\phi_{j,2}(t)
        \frac{\int_t^\infty A(v)\phi_{j,2}(v)^{-2}\,dv}
             {\int_0^\infty A(v)\phi_{j,2}(v)^{-2}\,dv}
\]
tends to \(B^{-2}\), by §9. This is also a common upper
bound, since \(B^{-2}\) is a supersolution in (4) for
\(s=2,\ j\ge2\), by substitution. Thus dominated convergence
in (5) gives \(\int_0^\infty B^{-3}\,dt=1/2\).
The smaller degree-four transverse part remains negligible.
Multiplying (13)'s constant by \(4/3\) gives (18).

In this regime (15)'s positive lower factor is of order
\((\log N)/N^2\), so (18) establishes the order on the
linearized first-law class in this norm. These are infinitesimal
tests. Controlling nonlinear graph errors on degenerating rods
or producing nonellipsoidal exact physical solutions does not
follow from them.

## 11. Sharp infimum at every fixed zonal resonance

The constants in (13) and (18) are optimal asymptotically.
The following also gives the neighboring-load formula. Fix
an integer \(m\ge3\) independently of \(N\). Let
\[
       J_m=I_{m-2,0},\qquad
       d_N=1-\lambda J_m/k,\qquad
       L_m=\sqrt{(m-1)m(m+1)(m+2)} .
\]
Suppose \(d_N=o(1/\log N)\), including \(d_N=0\).
For smooth \(P\notin\mathcal P_2\) put
\[
    \mathcal E(P)=
       \frac{\operatorname{dist}_w(B_\lambda^\circ P,\mathcal P_2)}
            {\operatorname{dist}_w(P,\mathcal P_2)} .
\]
With \(N\to\infty\) the sharp formulas are
\[
 \begin{aligned}
   \inf_{S P\ \mathrm{planar\ harmonic\ mod}\ \mathcal P_2}
        \mathcal E(P)
        &=(1+o(1))\sqrt{d_N^2+
                           \left(\frac{3L_m}{8N^2}\right)^2},\\
   \inf_{\text{first-law tangents }(14)}
        \mathcal E(P)
        &=(1+o(1))\sqrt{d_N^2+
                    \left(\frac{L_m\log N}{2N^2}\right)^2}.
 \end{aligned}                                                 \tag{19}
\]
In the second line the same result holds if the infimum
is restricted to vertically invariant tangents with
\(\dot a=0\). For \(m=3,4\) its leading constants at exact
crossing are respectively \(\sqrt{30}\) and \(3\sqrt{10}\).
If horizontal centering of the perturbation is desired,
subtract the infinitesimal horizontal translation. Its \(P\)
is linear and its potential has zero vertical derivative,
so this leaves (14) and the two distances unchanged.
The first line concerns the affine vertical derivatives of
the volume potential variation, a different hypothesis from
the physical first law alone. The two tests are connected
by (16).

### 11.1 Preliminary facts

For this proof rescale the face norm by its common factor,
using
\[
        \|F\|_N^2=\int_{\mathbb S^4} |F|^2 d\omega/D_0,\qquad
        \|F\|_\infty^2=\int_{\mathbb S^4}|F|^2d\omega/(1-q^2)
\]
where the infinity subscript in this section denotes the
limiting weighted **integral** norm. In the variable \(q\)
the limiting measure is constant times \(dq\) times the
transverse spherical probability. All ordinary polynomial
Gram matrices in \(\|\cdot\|_N\) converge to those for
\(\|\cdot\|_\infty\) by domination. Write \(p_N\) for the
positive-leading weighted zonal polynomial of exact degree
\(m\) and norm one. It tends coefficientwise to the Legendre
polynomial \(p\) of degree \(m\) with the limiting normalization.

For fixed \(j\ge3\), the Legendre calculation of
[the prolate note](prolate_branch.md) §6 gives
\[
     J_j=2\mathsf Q_0(N/\sqrt{N^2-1})-2H_j-1+o(1),              \tag{20}
\]
with \(H_j=\sum_{i=1}^j1/i\). Indeed in the Wronskian
calculation use Legendre degrees \(j-1,j+1\).
The constant to be subtracted from \(2\mathsf Q_0\) is
\[
      2H_{j+1}+\frac{2j(j-1)}{4j+2}(H_{j+1}-H_{j-1})
          =2H_j+1 .
\]
The same computation applies at \(j=2\). Thus on the
weighted orthogonal complement of \(\mathcal P_2\) and
\(p_N\) the absolute value of the pencil is bounded below
by \(c_m/\log N\), for a positive constant depending only
on the fixed degree. For the other zonal modes use strict
monotonicity of \(J_j\) and the adjacent gaps in (20), with
only the upper neighbor needed when \(m=3\).
All nonzonal modes have absolute multipliers \(1+O(1/\log N)\)
uniformly, by the transverse Hardy bound in the prolate
note §9. In that statement the sign is positive and the
norm estimate is independent of angular degree.

We use a second consequence of the angular ratio calculation.
Let \(H_N\) be any sequence for which \(S H_N\) is planar
harmonic modulo a quadratic. In the **ordinary** zonal
projection of degree \(j\ge3\), let \(h_{j,N}(q)\) denote
its component as a polynomial, including its coefficient.
Here and below this means the component of \(H_N\), not of
its potential. Let \(Y_2(\theta)=4\theta_1^2-1\) on the
transverse three-sphere, of probability norm one, with pole
along the \(X_2\) axis. For each fixed \(j\ge3\), if the
coefficients of \(h_{j,N}\) remain bounded, then
\[
 N^2 (H_N)_{j,2}^{\circ}
     =-\tfrac38(1-q^2)Y_2(\theta)\,h_{j,N}''(q)+o(1).          \tag{21}
\]
The remainder is coefficientwise in the indicated finite
space. To verify the sign and factor, the normalized angular
ratio for \(S H_N\) in (11) at \(s=0\), after multiplication
by \(N^2\), tends to
\(\sqrt{j(j-1)(j+3)(j+4)}/8\). The sign is negative
since the transverse evaluation introduces \(\mathrm i^2\).
Removing the layer multiplies by three by §9. The norm of
\((1-q^2)Y_2 h_{j,N}''\) divided by that of \(h_{j,N}\)
in ordinary measure is exactly
\(\sqrt{j(j-1)(j+3)(j+4)}\), as in (11). No other angular
vector of degree two occurs because the horizontal part is
a planar harmonic. This proves (21), also when the zonal
component vanishes. For the Legendre polynomial \(p\),
\[
       W=(1-q^2)Y_2(\theta)\,p''(q)
       \quad\text{satisfies}\quad
       \|W\|_\infty=L_m,\qquad W\perp_\infty\mathcal P_2 .      \tag{22}
\]
Indeed \(\int(1-q^2)^2(p'')^2=L_m^2\int p^2\) by Legendre's
equation and its derivative with integration by parts.
The only possible overlap is with transverse harmonics of
degree two. The weight on \(p''\) in that integral is
\((1-q^2)^2\), and \(p''\) is its orthogonal polynomial of
degree \(m-2\ge1\).

### 11.2 Upper bound

Take a polynomial \(H_N\) of degree at most \(m\) whose
ordinary zonal projection is exactly \(p_N\) and whose
potential \(S H_N\) is planar harmonic. It is obtained
one ordinary degree at a time by prescribing a scalar
multiple of the real complex zonal harmonic of §8.1 for
the potential. Its zonal coefficient is nonzero by the
positive Gegenbauer evaluation at \(x>1\). The layer acts
by scalar multiplication on each ordinary angular sector.
Only even transverse degrees occur, and for each \(s\ge2\)
the coefficients are \(O_m(N^{-s})\) by the pole evaluation
and §9. These assertions apply also to the degrees through
two. In particular, if \(H_N'\) denotes the weighted
subtraction of \(\mathcal P_2\), then
\[
       H_N'=p_N-\frac3{8N^2}W+o(N^{-2}) .
\]
Here the displayed leading transverse approximation means
that the difference after subtracting \(p_N\) is estimated
in the limiting norm. Indeed (21) applies to all finitely
many degrees from three up, and the terms of degrees at
most two in differentiating the limiting zonal polynomial
produce only a quadratic after multiplication by
\((1-q^2)Y_2\). Their effect disappears in the limiting
weighted subtraction by (22) and convergence of Gram matrices.

Use \(P=H_N\) in the first line of (19). The weighted
degree-\(m\) zonal direction has multiplier \(d_N\), and
the transverse directions have multipliers tending uniformly
to one. Orthogonality gives the upper bound. For the second
line take \(P=(I+a\mathcal T)^{-1}H_N\), which satisfies
(14) by (16) and preserves vertical invariance. The
zonal direction acquires the factor \((1+J_m)^{-1}\),
and the degree-two transverse part acquires \(2/3+o(1)\).
For the latter assertion, on any fixed finite collection
of degrees with transverse index two,
\(a\mathcal T\to\tfrac12 I\) in weighted operator norm.
For ordinary degree \(j\ge4\) in the formula for the
weighted block, the proof is the same dominated convergence
as in §10.2 with \(j-2,j\) in place of \(2,4\).
For \(j=2,3\) use (6) and the integrals for \(B^{-4}\)
and \(tB^{-4}\). The higher transverse contributions remain
\(O_m(N^{-4})\) by positivity. Thus after normalizing the
zonal coefficient, the transverse norm in the second line is
\((L_m/2+o(1))(\log N)/N^2\). This proves both upper bounds.

### 11.3 Lower bound without a degree restriction on the speed

For either line let \(\epsilon_N=N^{-2}\) or
\((\log N)N^{-2}\), respectively. If
\(|d_N|/\epsilon_N\to\infty\) on a subsequence,
the lower bound follows from the smallest absolute spectral
multiplier, which is \(|d_N|\) by (20). It remains to
consider subsequences with \(|d_N|=O(\epsilon_N)\). It
suffices by the upper bound to take test sequences with
\(\mathcal E(P)=O(\epsilon_N)\). Subtract quadratics in the
weighted norm and rescale to \(\|P'\|_N=1\). Since the
operator preserves the subtraction, (20) implies
\(\|P'-p_N\|_N=o(1)\) after choosing signs. In fact the
orthogonal remainder has norm \(O_m(\epsilon_N\log N)\).
The nonzonal part has norm \(O(\epsilon_N)\).

For the first line put \(H_N=P'\), and for the second put
\[
       H_N=(I+a\mathcal T)P'/(1+J_m).
\]
Both satisfy \(S H_N\) planar harmonic modulo a quadratic,
by the hypotheses or by (16), and by polynomial invariance
in §§1–3. In both cases \(\|H_N-p_N\|_N=o(1)\).
For the second case this also follows directly from
\[
    (I+a\mathcal T)P'=(1+a/\lambda)P'
                                  -(a/\lambda)B_\lambda^\circ P',
    \qquad a/\lambda=J_m/(1-d_N).
\]
Let \(M_2\) be the projection onto transverse degree two
of all longitudinal degrees. The fields \(Z_N=N^2M_2 H_N\)
are bounded in \(\|\cdot\|_N\), in the second case using
the Hardy bound on the transverse part and \(J_m\sim2\log N\).
Take a weakly convergent subsequence in ordinary \(L^2(d\omega)\),
with limit \(Z\). By (21), in **every fixed ordinary degree**
at least three the limit equals \(-3W/8\). Completeness
therefore forces \(Z+3W/8\in\mathcal P_2\). Moreover
\[
       \liminf_N\|Z_N\|_N\ \ge\ \|Z\|_\infty
                                          \ \ge\ 3L_m/8 .     \tag{23}
\]
For the first inequality use weak lower semicontinuity
with each fixed bounded weight \(1/D_0(N_0)\), eventually
dominated by \(1/D_0(N)\), then monotone convergence as
\(N_0\to\infty\). The second uses (22).

In the first case (23) directly gives the required lower
bound on the transverse norm of \(P'\). In the second,
\[
     \|M_2P'\|_N
        \ge \frac{1+J_m}{N^2(1+a/K_*)}\|Z_N\|_N .
\]
The right side is at least
\((L_m/2-o(1))(\log N)/N^2\) in the limit since
\(1+a/K_*\to3/2\). In both cases the absolute multiplier
on that transverse space is \(1+o(1)\) uniformly and the
zonal component along \(p_N\) has norm \(1-o(1)\) before
application of the pencil. Adding the two orthogonal squared
contributions proves (19). All limits here are for fixed
\(m\). This proof does not give a uniform asymptotic when
the resonant degree grows with the aspect ratio.

## 12. A refinement retaining the slow logarithmic corrections

Even at large numerical aspect ratios the factors \(J_m/(2\log N)\)
and \(1-1/(2J_m)\) matter. In the window
\(|d_N|\le C\,(\log N)/N^2\), for fixed \(m,C\), the two
infima in (19) have the more accurate form
\[
 \left(1+O_{m,C}(N^{-1/2})\right)
   \sqrt{d_N^2+
      \left[
       \frac{3L_m}{8N^2}\left(1-\frac{\lambda}{2k}\right)
           \times
           \begin{cases}
                 1 &\text{for the planar potential test},\\
                 2(1+J_m)/3 &\text{for the normal law}
           \end{cases}
          \right]^2}.
                                                               \tag{24}
\]
Here is a quantitative version of the bounds in §11. The constants
in this section may depend on \(m,C\). On every fixed finite
polynomial space the weighted Gram matrices differ from the
limiting ones by \(O((\log N)/N^2)\), since the one-dimensional
change of density is \(-q^2/(N^2D_0)\). In particular
\(p_N-p=O((\log N)/N^2)\) coefficientwise. For fixed \(j,s\)
and \(t\le N^2\) one has
\[
  \phi_{j,s}(t)=B^{s/2}(1+O_j(t/N^2)),\qquad
  \frac{A(t)}{\phi_{j,s}(t)^2}=B^{-s-2}(1+O_j(t/N^2)).
\]
Indeed the two Gegenbauer arguments in §8.1 differ by
\(O(t/N^2)\), remain in a bounded interval and are at least
one. On the tail use the bound \(B^{-s-2}\) for the second
quantity. Thus the eigenvalues in §9 and the ratio in (21)
after scaling have error \(O_j((\log N)/N^2)\). Moreover for
\(s=2\) in the formula of §10.2 one has
\(R_{j,2}=B^{-2}(1+O_j(B/N^2))\) up to \(t=N^2\), by
integrating the last bound from \(t\) to infinity. This gives
\(I_{j-2,2}=1/2+O_j(N^{-2})\) for \(j\ge4\), using the
supersolution on the remaining tail. The two low modes in
(6) have the same error for \(k/\lambda_{j,2}\), by
integration with the additional factor \(t\).
These estimates in the upper construction of §11.2 prove the
upper side of (24), retaining the factors displayed there.

For the lower bound it suffices to consider sequences with
\(\mathcal E(P)=O((\log N)/N^2)\). With either choice of
\(H_N\) in §11.3, we have
\[
     \|H_N-p\|_N=O((\log N)^2/N^2),\qquad
     \|Z_N\|_N=O(\log N).
\]
Here the second bound includes both cases without optimizing
the one for the normal law. We claim
\[
                  \|Z_N\|_N\ge 3L_m/8-O(N^{-1/2}).              \tag{25}
\]
Use the ordinary unweighted pairing against
\(F=Y_2(\theta)p''(q)\). It satisfies
\(\int D_0 F^2\,d\omega=L_m^2+O(N^{-2})\) by (22)
and is orthogonal in ordinary measure to every quadratic.
For \(J=\lfloor\sqrt N\rfloor\) approximate it by
\[
       F_J=(1-q^{2J})F .
\]
This is a polynomial since \(1-q^2\) divides the prefactor.
In ordinary \(L^2(d\omega)\) its error is \(O(1/J)\).
For the pairing against \(Z_N\) one can use instead the dual
norm \((\int D_0(F-F_J)^2d\omega)^{1/2}
             =O(J^{-3/2}+N^{-1}J^{-1})\).
Both estimates follow by integrating \(q^{4J}\) against
one and two powers of \(1-q^2\). To remove the quadratic
projection of \(F_J\), its only possible overlap is the
degree-two transverse polynomial \((1-q^2)Y_2\), and the
coefficient is \(O(J^{-3})\) by direct integration. Thus the
total error in pairing with \(Z_N\) is \(O(N^{-1/2})\).

On the remaining ordinary degrees \(3\le j\le 2J+m\),
the exact map in (21) from zonal component to the scaled
transverse degree two has operator norm \(O(j^2)\) in
ordinary \(L^2\), uniformly in this range. Indeed for
\(x\ge1\), the ratio \((C_j^{3/2})''/C_j^{3/2}\) is at
most its value at one, by the factorization into real
roots in \((-1,1)\) and the sum over distinct pairs of
reciprocal factors. The eigenvalue of \(S\) in transverse
degree two is bounded below uniformly by restricting §9's
integral to \([0,1]\). In this interval the Gegenbauer ratio
in \(\phi_{j,2}\) is bounded by \(\exp(O(j/N))\) by the
integral representation in §8.1. The zonal eigenvalue is
at most one since \(S1=1\). These observations give the
claimed bound in (11).

By orthogonality the replacement of \(H_N\) by \(p\) in
these finitely many zonal coefficients now costs only
\(O((2J+m)^2(\log N)^2/N^2)=O(N^{-1/2})\) in the pairing.
For the fixed coefficients of \(p\) apply the quantitative
version of (21) proved above. Thus
\(\langle Z_N,F\rangle=-(3/8)L_m^2+O(N^{-1/2})\), since
lower-degree ambiguities are orthogonal to \(F\).
Cauchy gives (25). Finally use
\(1+a/K_*=3/2+O(N^{-2})\) and
\(\rho=1-\lambda/(2k)+O(N^{-2})\) in §11.3, with the
zonal projection coefficient \(1+O((\log N)^2/N^2)\).
This yields the matching lower side of (24).
