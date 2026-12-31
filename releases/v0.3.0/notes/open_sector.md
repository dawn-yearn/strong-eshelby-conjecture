> **Release v0.3.0 note.** Independent audit: compactness from a nearly saturated inertia criterion.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# Compactness from a nearly saturated inertia criterion

30 December 2026. Independent audit of the proposed open extension
of [the nested criterion](../proofs/nested_criterion.md),
version 167CDBC0. I obtain the claimed sequential result. Section 5
gives a direct physical-space argument replacing the Fourier step.

Use a volume-centred probability \(\mu=\chi_\Omega/V\),
\(V=|\Omega|\), \(J=\int xx^\top d\mu\),
\(\operatorname{tr}(5J)=3\). Assume the original Lipschitz and
connectedness hypotheses and the two physical laws. The notation
for the vertical envelope now uses this probability as the source
of N. In particular the physical axial slope and coefficient
matrix in the second law are divided by V, and the level at the
physical top is the probability slope a. The envelope clock,
\(J_s=J+s\,\mathrm{Id}\), the static and moving fields and their
identities use this normalization throughout. This also follows
by changing the inward level by the factor \(1/V\) in the
indicator formulas. In particular the trace difference is
\(T=2(c/V)\int\delta\).

**Claim.** Consider a sequence of nonellipsoids with bounded
condition number of J, either \(c\le0\) or \(c>0,\ c/V\to0\).
Assume the inertia and direction converge to a pair satisfying
(1) of the nested criterion. Then the normalized probabilities
converge weakly to the uniform probability on the limiting
covariance ellipsoid. This contradicts the existing probability
isolation theorems, taken as external inputs in §6. The weak
convergence part below does not use those theorems.

## 1. Uniform bounds at the physical end

By the nonellipsoid chord exclusion we can use
\(-1<c<1/2\). Rotate so \(e=e_3\) throughout, and use a fixed
compact positive definite family of J. All constants may depend
on that family. The volumes are bounded above by the second
moment, e.g. by the mass inside a common ball and the density
\(1/V\). Thus on the small positive branch \(c\to0\).

Use the normalizations of
[probability_gap (2)–(5)](probability_gap.md).
To avoid conflict with the moving field W denote the quadratic
law by \(\mathscr W=-H_{zz}+cN=q_0-x^\top Cx/2\) in the body.
The trace and virial identities are
\[
 \operatorname{tr}C=a-c/V,\quad
 \int\mathscr W\,d\mu=2C:J,\quad q_0=\tfrac52 C:J .
\]
In the Fourier convention of that proof, suppressing the fixed
factor on frequency integrals,
\[
 C=\int(\theta_z^2-c)\theta\theta^\top|\widehat\mu|^2,\qquad
 a=\int\theta_z^2|\widehat\mu|^2,\qquad
 \int\mathscr W\,d\mu=\int
       \frac{\theta_z^2-c}{|\xi|^2}|\widehat\mu|^2 .
\]
Uniformly at low frequencies \(\Re\widehat\mu\ge
1-\xi^\top J\xi/2\), so the matrix with c set to zero is
bounded below by a fixed positive multiple of the identity.
The subtracted matrix on the positive branch has norm bounded
by \(c/V=o(1)\). Consequently \(C\succeq c_*\mathrm{Id}\)
on either branch, eventually. For fixed large M,
\[
  2\lambda_{\min}(J)\operatorname{tr}C
      \le 2C:J
      \le C_1 M+M^{-2}(a+(-c)_+/V) .
\]
Absorb the last term using the trace formula. This bounds
\(a,\operatorname{tr}C,q_0\), and the same splitting bounds
\(K_a=\|N_z\|_2^2\). Also a is bounded below away from zero
by the low-frequency calculation. In space \(-H_{zz}\ge0\)
and \(\|N\|_\infty\le C_2 V^{-1/3}\) by the mass and density
bounds. Therefore \(\mathscr W\ge-C_2 c_+ V^{-1/3}\), which
is nonnegative for nonpositive c and bounded below by
\(-o(1)\) otherwise. Its quadratic formula and \(C\succeq
c_*\mathrm{Id}\) now confine all bodies to a common ball.

The full Newtonian energy is bounded even if \(V\to0\).
Indeed contract
\(J A_0=(A_a/2)e-\int N_z\nabla N\) with \(J^{-1}e\),
where \(N_z=A_0\cdot x\) on the body and
\(A_a=\|\nabla N\|_2^2\). This gives
\[
  (e^\top J^{-1}e) A_a/2\le a+C_3\sqrt{K_a A_a}.
\]
Hence \(A_a\le C_4\), and all moving energies \(A_t\) share
this bound by monotonicity. In particular the Nash argument
alone need not bound the full energy in the equatorial
directions. The additional contraction does so here.

## 2. Uniform clock estimates and the normalized monopole limit

With R bounding the support of \(\mu\), one has
\[
   -N(x)\ge(4\pi(|x|+R))^{-1},\qquad
  |N(x)|+|x|^2|N_{zz}(x)|\le C/|x| \quad(|x|>2R).
\]
Constants in the elementary gap radius bound can consequently
be taken uniform. More explicitly, on a gap of length L greater
than \(8R\), a point in its middle half with \(|z|\ge L/4\)
has \(-N\gtrsim tL^2\) by the improving chord and \(N\le0\).
Thus \(L\lesssim t^{-1/3}\). Each gap also contains points
where \(N_{zz}>t\) on the line, so the exterior estimate gives
\(D_t\subset B_{C(1+t^{-1/3})}\). For small t use chords
between heights \(\pm t^{-1/3}\) and use \(U_t\ge N\) outside
that slab. This yields \(U_t\ge-Ct^{1/3}\) globally, hence
\(B_{c_0 t^{-1/3}}\subset D_t\) with some fixed \(c_0>0\).
The two inclusions show \(I(t)\asymp t^{-5/3}\) for small t.
Thus
\[
        s(t)\asymp t^{-2/3},\qquad
        Q(t)\le\int_0^t(j+s(r))dr\lesssim t^{1/3}
                     \lesssim s(t)^{-1/2}
\]
near the lower end. For the upper bound on s one can also use
the second moment of \(\rho_t\) and its support. In particular
all \(Q_s\) are uniformly bounded and decay uniformly at
infinity in outward time. On \(0\le s\le S\) all supports of
\(P_s,\rho_s\) lie in a ball depending only on S and the fixed
family. The Gram formula (2) of
[oblique_flow](../proofs/flow_square.md)
bounds \(\|Y_s\|\) there using \(tJ_s,A_t,K_t\).

Here is the common limit at \(s\to\infty\), along arbitrary
sequences from this family. Rescale by \(r=t^{-1/3}\),
\(\widetilde U(y)=rU_t(ry)\), \(\widetilde N(y)=rN(ry)\).
This is the vertical envelope with parameter one. Its obstacle
converges to \(N_*(y)=-1/(4\pi|y|)\) uniformly off any ball
about zero, by the common support bound. The envelope is
bounded below by \(-C\), also for the limiting monopole by
the same chord bound. Replacing the obstacles below \(-2C\)
by \(-2C\) changes neither envelope, by minimality. The
clipped obstacles converge **uniformly** on all of space
because \(-\widetilde N\ge (4\pi(|y|+R/r))^{-1}\).
The envelope map is a contraction in sup norm by monotonicity
and commutation with addition of constants.

Writing \(R_*=(4\pi)^{-1/3}\), the limiting envelope is
\[
  U_*(y)=
  \begin{cases}
      |y|^2/2-3R_*^2/2,&|y|<R_*,\\
      N_*(y),&|y|\ge R_* .
   \end{cases}
\]
Indeed the vertical derivative of \(N_*-z^2/2\) equals
\(z(R_*^3/|y|^3-1)\), with the two equal maxima on the
sphere whenever the line cuts its interior. The exterior
pieces are concave and the inserted constant is the chord
between those maxima. Thus \(\Delta U_*=3\chi_{B_{R_*}}\)
has mass one. The measures \(\Delta\widetilde U\) are the
pushforwards by \(x\mapsto x/r\) of \(\rho_t\). They converge
weakly by positivity, distributional convergence and uniform
scaled support. Their second moments also converge, giving
\(r^{-2}J_s\to(R_*^2/5)\mathrm{Id}\). It follows that
\[
       (J_s^{-1/2})_\#\rho_s
         \longrightarrow {\rm Unif}(B_{\sqrt5})                \tag{1}
\]
uniformly in the sequential sense just specified.

## 3. Saturation of the nested test

From here use outward time s, with \(s=0\) at the physical
top. Write \(B_s=J_s^{-1}\), \(v_s=B_s e\), and use \(L_s\)
from §2 of the nested criterion. Choose a fixed \(\beta>0\)
corresponding to a feasible parameter in (1) of that note
at the **limiting** pair. Use the same \(\beta\) along the
sequence even if the criterion fails on the approaching pairs.
Require
\[
      b(s)=e^\top B_s(2\mathrm{Id}-\beta J)e
\]
to be nonidentically zero at the limit. Indeed in a spectral
basis its residue at each active eigenvalue j is
\((2-\beta j)|\Pi_j e|^2\). Thus the only possible exception
is a single active eigenvalue with \(\beta=2/j\). In that
case the dimensionless parameters in the criterion are
\(k=0,\ \Lambda=1\), so choose \(\beta=1/j\).

Write \(m(s)=\min_{0\le r\le s} Q_r\) and
\(g(s)=|(\mathrm{Id}-\beta J)v_s|^2-2\beta v_s^\top Jv_s\).
Use a subscript * for the limiting pair when needed. The
cumulative sign from (5) of the nested criterion gives
\(\int g_* m\le0\) for every member of the sequence, since
its own m is nonincreasing. All unmarked integrals here
are over \(0<s<\infty\). Since \(g\to g_*\) in \(L^1\) by a
uniform \(C/(1+s)^2\) bound, \(\int g m\le o(1)\).
The physical relation gives \(T\le o(1)\), using
\(0\le\int\delta\le1\) in the small positive case.
The lower bound (4) in the nested criterion consequently gives
\[
         \int v_s^\top Jv_s (Q_s-m(s))\,ds=o(1).
\]
Since \(|g|\le C v_s^\top Jv_s\), this implies
\(\int g Q\le o(1)\). The square **at the current test**
is the exact identity
\[
  T=\int\|R_s-(\beta J-\mathrm{Id})v_s\psi_s\|^2 ds
              -\int g(s) Q_s\,ds.                              \tag{2}
\]
The dropped total derivative in (2) integrates to zero by the
plane constraint on f at zero and \(f(\infty)=0\).
It follows that the square integral tends to zero.

## 4. The limiting coefficient cannot carry interval variation

On any fixed \(0\le s\le S\) use the uniform Y and Q bounds,
\(W=R+BY\), and (2). For every subinterval D,
\[
       \int_D \frac{ds}{I}=\int_D\|W_s\|^2ds
                          \le C_S |D|+o(1),
\]
with the same error for all such D. The level derivative of Q
in **inward** time is \(d-A'/2\) with
\(d=1/(e^\top B_s e)\). The static identity for the affine test
\(Z-\ell\cdot G^p\) at each level gives
\(d-A'/3\ge0\) a.e., while \(A'\ge0\) by monotonicity.
Thus \(-d/2\le Q'_t\le d\). Since \(dt/ds=-1/(2I)\),
the Q functions are asymptotically equicontinuous on every
such window. This holds through s equal to zero by continuity
at the physical top. The finitely many initial members are
individually uniformly continuous there. Hence one can pass
to locally uniform limits, including the top.

By (2) and bounded Q,
\(G_s=(\beta J-\mathrm{Id})v_s Q_s+o_{L^2}(1)\).
Use \(J_s\dot f=G-vQ\) and
\(f_z=-e^\top J_s\dot f\) from the differentiated plane
constraint. They give
\[
             f_z=b(s)Q_s+o_{L^2}(1),\qquad
         \dot f_z=\dot b(s)Q_s+o_{L^2}(1).
\]
Here \(b,\dot b\) converge to their limiting versions smoothly
on compact windows. Passing to distributions shows
\(b_*\,\partial_s Q_*=0\). The rational function \(b_*\)
has only finitely many zeros there. The limit \(Q_*\) is
constant between them, so continuity makes it constant on the
whole half-line. Uniform decay at infinity gives \(Q_*=0\).
Every subsequential limit is the same. Using (2) again and
the integrable bound \(C(1+s)^{-2}\) on the squared coefficient,
\[
                        \int_0^\infty\|R_s\|^2ds\to0.           \tag{3}
\]
This step does not require the sign of \(\dot Q\), nor a
uniform lower bound on the original physical volume.

## 5. A direct test in physical space

Let \(\varphi\in C_c^\infty(\mathbb R^3)\) be fixed. On a compact
clock interval \([0,S]\) write
\[
 h_s(x)=\varphi(J_s^{-1/2}x),\qquad
 \mathcal X_s=\nabla P_s/I+B_s x\rho_s .
\]
The vector distribution \(\mathcal X_s\) is supported in a
common ball by §2. The clock derivative of the potential is
\(P_s/(2I)\), and
\(\partial_s h_s=-\nabla h_s\cdot B_s x/2\).
Consequently
\[
    \frac d{ds}\int h_s\,d\rho_s
                       =-\tfrac12\langle\mathcal X_s,\nabla h_s\rangle .
\]
This is an absolutely continuous identity by weak differentiation
of the potential, or directly because
\(\int P_s/I=1\), the smooth test derivatives are bounded,
and the source moments on the window are bounded. Take a fixed
smooth cutoff \(\chi\) equal to one on a neighborhood of the
common support and put
\[
   g_s(p,z)=\chi(p,z)\int_0^z\nabla h_s(p,y)\,dy .
\]
Then \(\partial_zg_s=\nabla h_s\) near the support and
\(\|g_s\|_{\dot H^1}\le C_{\varphi,S}\).
By (9) of the physical flow,
\(-\Delta R_s=\partial_z\mathcal X_s\). Hence the derivative
above is exactly
\[
                        \tfrac12 [R_s,g_s]_{\rm tr}.
\]
In particular the variation of this scalar observable over the
entire interval tends to zero by (3) and Cauchy. There is no
division by a frequency or a shrinking section width.

First let the sequence tend to infinity at fixed S, and then
send S to infinity in (1). This yields
\[
        (J^{-1/2})_\#\mu\ \rightharpoonup\ {\rm Unif}(B_{\sqrt5}).
\]
The common physical support implies convergence also in
\(W_1\) to the corresponding matched ellipsoidal probabilities
before the last linear transformation, allowing J to vary
along the sequence. This proves the asserted convergence.

The proposed alternative Fourier step also works. On compact
s and frequency windows the normalized transforms are uniformly
Lipschitz, by the first moments, \(\int P/I=1\), and the
differentiation formula of the physical flow. Pass to a uniform
subsequential limit there with weak derivative limits. By (12)
of that proof, (3) implies that the product of the limiting
s derivative by \((J_{*,s}^{-1/2}\eta)_z\) vanishes a.e.
The zero set of this factor has zero product measure by
Fubini over s. The limit is therefore independent of s by
continuity. The physical-space argument avoids this limiting
step entirely.

## 6. Scope and dependencies

For \(c\le0\), apply the probability separation consequence of
[probability_gap](probability_gap.md).
For the positive case use
[positive_annulus (1)](positive_annulus.md),
which applies eventually since \(V\) is bounded above and
\(c/V\to0\). The normalizations agree with both results.
These isolation theorems are **inputs**. I give a separate
check and a reduction for exactly the needed parameter range
in [THROUGH_ZERO](through_zero_inputs.md).

By compactness, at any fixed condition bound K this excludes
nonellipsoids in some open neighborhood of the limiting
certificate set in the space of normalized \((J,e)\), for
\(c\le0\) and also sufficiently small positive \(c/V\).
Indeed otherwise choose distance tending to zero and
\(c_+/V\to0\), then take a convergent subsequence. The feasible
set is closed by the two scalar inequalities and boundedness
of their parameter. In particular a nonquantified positive
extension of the all-orientation threshold \(7+4\sqrt3\)
follows by using a slightly larger fixed K and contradiction.
No numerical width or uniform extension to arbitrarily large
condition number is obtained here.

## 7. Quantitative improvement by absorption at one fixed level

There is also a direct bound
\[
   D_2(\mu,\nu_J)\le C\mathcal E^{1/2},\qquad
   W_1(\mu,\nu_J)\le C\mathcal E^{1/4},\qquad
   \mathcal E=\int_0^\infty\|R_s\|^2ds,                        \tag{4}
\]
where \(D_2\) denotes the supremum against smooth tests of
\(C^2\) norm at most one on a fixed large ball containing both
supports. Here \(\nu_J\) is uniform on
\(\{x:x^\top J^{-1}x<5\}\). This requires only the first law
with uniform support and a bounds and compact positive covariance.
The main change to §5 is to compare against the exact matched
ellipsoid at a **finite** far level, estimating the error by the
same unknown \(D_2\).

First check the reference flow. For \(\sigma\ge0\), write
\[
 E_\sigma=\{x:x^\top (J+\sigma\,\mathrm{Id})^{-1}x<5\},\quad
 \nu_\sigma=c_\sigma\chi_{E_\sigma},\quad
 c_\sigma=|E_\sigma|^{-1},\quad B_\sigma=(J+\sigma\,\mathrm{Id})^{-1}.
\]
Under these linear deformations,
\[
  \partial_\sigma\nu_\sigma
   =-\tfrac12\operatorname{div}(B_\sigma x\nu_\sigma)
   =\Delta\left(\tfrac{c_\sigma}{4}
                   (5-x^\top B_\sigma x)_+\right).
\]
The velocity is \(B_\sigma x/2\), and the last identity follows
by weak differentiation of the continuous positive part.
Therefore the Newtonian potential \(N_\sigma\) of \(\nu_\sigma\)
increases with \(\sigma\), agrees with \(N_0\) off \(E_\sigma\),
and exceeds \(N_0\) inside \(E_\sigma\) for \(\sigma>0\).
Its vertical slope \(t_E(\sigma)=(N_\sigma)_{zz}|_{E_\sigma}\)
is constant by the ellipsoid formula and
\(t_E'(\sigma)=-c_\sigma (B_\sigma)_{zz}/2\), by differentiation
near the origin. It tends to zero as \(c_\sigma\to0\)
because the unit-density slope is between zero and one.
The exterior vertical curvature is at most \(t_E(\sigma)\)
by the first-law vertical lemma after rescaling the density.
Thus \(N_\sigma\) is exactly the envelope at \(t_E(\sigma)\)
because it is an admissible majorant after subtracting the quadratic
and is the chord between endpoint contacts on its gap.
Accordingly whitening its source gives the uniform probability
on \(B_{\sqrt5}\) for **every** sufficiently small t. The
allowed upper t is uniform on the compact family, for example
by the low-frequency lower bound on the ellipsoid's slope.

Now choose a large **fixed** S and take \(t=t_\mu(S)\),
\(r=t^{-1/3}\) as in §2. Compare both envelopes at this same t.
The reference uses its own \(\sigma\), which need not equal S.
The small-t estimates give \(r\asymp\sqrt S\), uniformly for
large S. In the scaled obstacle, for \(|y|\ge\delta>0\)
the kernel for source point x is
\[
         k_r(y,x)=-1/(4\pi|y-x/r|).
\]
After subtracting its Taylor polynomial of degree two in x at
zero, its \(C^2_x\) norm on the common physical ball is
\(O_\delta(r^{-3})\). All third source derivatives have that
bound and the remainder and its first two derivatives vanish
at zero. The subtracted polynomial integrates to zero against
\(\mu-\nu_J\) by matching mass, centroid and covariance.
Choose \(\delta\) small and then S large so both obstacles are
below the common clipping height on \(|y|<\delta\) as in §2.
Clipping is 1-Lipschitz, and so is forming the envelope. Thus
\[
       \left\|r(U^\mu_t-U^{\nu_J}_t)(r\,\cdot)\right\|_\infty
                  \le C r^{-3}D_2(\mu,\nu_J).                 \tag{5}
\]

Taking distributional Laplacians in (5), the two scaled
measures are within \(C r^{-3}D_2(\mu,\nu_J)\) on \(C^2\)
unit tests. Indeed both supports are in a fixed scaled ball,
so multiply each test by one fixed cutoff before integrating
against the potential difference. In particular their
covariances differ by the same order. These covariance
matrices are uniformly bounded and uniformly positive
definite by §2, so inverse square roots depend Lipschitzly
on them. Testing the two whitened measures against the same
smooth function costs at most \(C r^{-3}D_2\) times its
\(C^2\) norm. To see this, first use one common inverse
square root and then bound the change of that matrix acting
on the fixed ball by the first derivative of the test.

For a test \(\varphi\) in the definition of \(D_2\), use
\(\varphi(J^{1/2}y)\) in the whitened variables at s equal to
zero and at s equal to S. Choose all test balls initially
large enough for the common support bounds in the normalized
coordinates as well as their images under \(J^{1/2}\).
The derivative estimate in §5 uses only two derivatives of
the test on a common compact ball for the whole path.
Indeed \(\operatorname{supp}P_s\cup\operatorname{supp}\rho_s
\subset B_{C\sqrt{1+s}}\) by §2, so the primitive cutoff
can be taken on that scale for each s. At zero we test
\(\mu\) in the original coordinates. At S the whitened
reference transformed back by \(J^{1/2}\) is exactly \(\nu_J\).
Consequently
\[
   D_2(\mu,\nu_J)
       \le C_S\sqrt{\mathcal E}
                  +C S^{-3/2}D_2(\mu,\nu_J).
\]
Only the first constant depends on the chosen S. Fix S
large enough to absorb the last term, proving the first part
of (4). For the second, subtract a constant from a 1-Lipschitz
test, then smooth at scale \(\epsilon\) on the fixed ball.
The uniform approximation error is \(O(\epsilon)\) and the
\(C^2\) cost is \(O(1+1/\epsilon)\). Taking
\(\epsilon=\mathcal E^{1/4}\) for small positive energy proves
the bound by transport duality. At zero energy use the first
part directly, and for large energy use the bounded supports.
These estimates provide no numerical value of the isolation
radius without corresponding quantitative inputs from §6.

## 8. A quantitative estimate near the certificate set

This alternative to §4 controls the loss from a zero of the
rational coefficient. In the notation of §3 let
\[
    D=\int_0^\infty\|\varepsilon_s\|^2 ds,\quad
    \varepsilon_s=R_s-(\beta J-\mathrm{Id})v_s\psi_s,\quad
    M=\sup_s Q_s,\quad r_s=[\varepsilon_s,\psi_s].
\]
Here r is a three-vector, distinct from the scaling radius in
§7. Set \(x=(1+s)^{-1}\in(0,1]\) and extend Q by zero at
\(x=0\). Under the uniform bounds of §§1–2,
\[
 \begin{split}
     Q_s&\le C\sqrt x,\qquad \|Y_s\|^2\le C\sqrt x,\\
     |r_s|^2&\le M\|\varepsilon_s\|^2,\qquad
     |\dot Q_s|\le C\left(x^{3/2}+x^{-1}\|\varepsilon_s\|^2\right).
 \end{split}                                                   \tag{6}
\]
Indeed \(A_s/2\le\int_0^{t(s)} d\,du\le C\sqrt x\) by
nonnegativity of Q. Also \(t(s)\le C x^{3/2}\) and
\(\|J_s\|\le C/x\), giving the Y bound by the Gram formula.
The last assertion follows from
\(1/I=\|W_s\|^2\le C(x^{5/2}+\|\varepsilon_s\|^2)\),
\(|Q'_t|\le d\le C/x\) and \(dt/ds=-1/(2I)\).
In particular on an x interval of length at most \(C_0\delta\),
\[
           {\rm osc}\ Q\le C(C_0)(\sqrt\delta+D/\delta).        \tag{7}
\]
For intervals in \(x\ge\delta\) integrate the last bound of
(6) using \(|ds|=dx/x^2\). For intervals meeting \(x<\delta\)
use the first bound instead.

Take a compact reference family of certificates at bounded
condition number. Work locally about any limiting pair
\((J_*,e_*)\), fixing a witness \(\beta>0\) at that pair.
If its mixed column is zero choose \(\beta=1/(e_*^\top J_* e_*)\).
In a horizontal basis write \(H_s=H_0+s\,\mathrm{Id}\),
\(j=e^\top J e\), \(q=J_{he}\). The factorization
\[
       b(s)=p_s h(x),\qquad p_s=e^\top B_s e,\qquad
       h(x)=2-\beta\big(j-q^\top H_s^{-1}q\big)
\]
gives \(p_s\asymp x,\ |\dot p_s|\le C x^2\).
In the zero-column case h is bounded away from zero throughout
a neighborhood. Otherwise
\(dh/dx=\beta|H_s^{-1}q|^2/x^2\) is bounded above and below
by strictly positive constants there. In either case, for small
\(\delta>0\) the bad set
\(\{x<\delta\}\cup\{|h|<\delta\}\) consists of at most two
intervals of total length \(O(\delta)\), and
\[
     \int_{\{|h|\ge\delta\}} |h|^{-4}dx\le C\delta^{-3},
      \qquad |\dot b|\le C x^2(|h|+x).                        \tag{8}
\]
All constants can be chosen uniformly on the fixed compact
family by choosing the zero-column rule near zero mixed column.
In detail, for sufficiently small \(|q_*|\), choosing
\(\beta=p_{*,0}\) is feasible since \(k\to0,\Lambda\to1\)
and the dimensionless parameter one then gives strict margins.
It also keeps h close to one. Elsewhere \(|q_*|\) is separated
from zero and the feasible witnesses are bounded above and
below uniformly by the two scalar inequalities.

On the complementary good intervals, the exact relations are
\[
       f_z=bQ-r_z,\qquad \dot f_z=\dot b Q+v\cdot r .
\]
In particular \(r_z\) has a locally absolutely continuous
representative. Integration of
\(b\dot Q=\dot r_z+v\cdot r\) over a good subinterval yields
\[
    \Delta Q=\Delta(r_z/b)+
         \int\big(v\cdot r/b+\dot b\,r_z/b^2\big)\,ds .          \tag{9}
\]
By (8) and \(|v|\le Cx\), the sum of the squared coefficients
in the last integral has integral in s at most
\[
 C\int_{\rm good}\big(x^{-2}|h|^{-2}+|h|^{-4}\big)\,dx
           \le C\delta^{-3}.
\]
For the first term use \(|h|\ge\delta\) and \(x\ge\delta\).
Thus the integral in (9) is bounded in absolute value by
\(C\sqrt{MD}\delta^{-3/2}\).
At the same time
\[
     \int_{\rm good}|r_z/b|^2 dx
             \le C\delta^{-2}\int |r|^2ds
             \le C\delta^{-2} MD .
\]
In any good component of length at least \(\delta\), approximate
each desired endpoint by a point within x distance \(\delta\)
where \(|r_z/b|\le C\sqrt{MD}\delta^{-3/2}\), by averaging.
The cost of the displacement in Q is bounded by (7).
Use (7) directly on the bad components and on shorter good
components. There are only boundedly many pieces, so summing
from \(Q(x=0)=0\) gives
\[
        M\le C\big(\sqrt\delta+D/\delta+
                         \sqrt{MD}\delta^{-3/2}\big).
\]
For \(D>0\) small take \(\delta=D^{2/7}\) and absorb the last
term by Young's inequality, obtaining \(M\le C D^{1/7}\).
The same result for zero D follows by letting \(\delta\to0\).
Larger D is harmless by the uniform bound on M.

Let \(\Delta_*\) be the distance in matrix and direction to
the chosen reference certificate. On a compact family the
resolvent identities give
\(\|g-g_*\|_{L^1(ds)}\le C\Delta_*\). Thus
\(\int gm\le C\Delta_* M\). The inequality (4) of the nested
criterion and \(|g|\le C v^\top Jv\), as in §3, give
\[
       D\le C(T_+ +\Delta_* M),\qquad
       \mathcal E\le C(D+M).
\]
For \(T_+,\Delta_*\le1\) in this regime we conclude
\[
 \boxed{
     \mathcal E\le C\big(T_+^{1/7}+\Delta_*^{1/6}\big),\qquad
     W_1(\mu,\nu_J)\le C\big(T_+^{1/28}+\Delta_*^{1/24}\big) .}
\]
Indeed \(M^7\le C(T_++\Delta_* M)\), and (4) of §7 applies.
For the two physical laws one may use \(T_+\le2c_+/V\).
The exponents here are merely sufficient, with no claim of
optimality. This estimate is independent of local isolation.
