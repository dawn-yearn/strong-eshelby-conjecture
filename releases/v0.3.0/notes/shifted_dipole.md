> **Release v0.3.0 note.** Internal note: variable-shift dipole estimate.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# Audit and a signed extension of the dipole inequality

30 December 2026. This note independently checks the proof of the
[dipole inequality](coordinate_energy_inequality.md). It develops
the variable shift of the coordinate densities, also obtained
independently by the principal. Sections 4 and 6 give an explicit
extension through a small negative interval of the far quadratic.
The [prolate branches](prolate_branch.md) show why a condition
is still needed for the relaxed clamped problem.

## 1. Data and conclusion

Take a bounded smooth solid \(K\) in dimension five with connected
exterior, capacitary centroid zero, unit equilibrium potential \(u\)
and charge mass \(m\). Put \(r_c=(m/(3|\mathbb S^4|))^{1/3}\).
For any enclosing ball of radius \(R\) set \(\eta=(r_c/R)^3\le1\).
Consider a real symmetric \(Q\), constant \(\lambda>0\), and
\[
  \psi=C+\tfrac12 X^\top QX-N_K+\lambda J_K,\quad
  N_K=-G*\mathbf1_K,\qquad J_K=-2G*u,\qquad
  G(X)=(3|\mathbb S^4||X|^3)^{-1}.
\]
Assume \(\nabla\psi=0\) on the face and
\(\operatorname{tr}Q=1-2\lambda\). The latter also follows from
the former by the divergence theorem inside the solid. No exterior
sign hypothesis on \(\psi\) or angular order is needed.

**Claim.** The solid is an ellipsoid if
\[
   Q\succeq -\lambda\max\{\eta^2/64,\ \eta/(320+81\eta)\}\,{\rm Id}.
                                                               \tag{1}
\]
Only active directions require this bound, as explained in §4.
Section 6 gives the second threshold and the uniform linear
consequence \(\eta/336\).
The argument makes no assertion that every physical loading can
be reduced to this clamped hypothesis.

## 2. Check of the original inequality

Use a fixed orthonormal frame, also at all lower levels. On the level
\(K_t=\{u\ge t\}\), \(0<t\le1\), write \(V=|K_t|\),
\(g=|\nabla u|,\ D=n/g,\ \mu=g\,dS,\ S f=G*(f\mu)\), and
\(\langle f,h\rangle=\int fh\,d\mu\). The single layer in a
surface pairing is restricted to that surface. Use the notation
of [the dipole calculation](coordinate_energy_inequality.md)
and suppress the coordinate index where unambiguous. For each
coordinate \(X_i\), written \(X\) in one-coordinate formulas,
\[
 \begin{gathered}
  S\sigma=X,\qquad \sigma=H/g,\qquad
  C=\langle \sigma,X\rangle,\quad P=\langle X,X\rangle,\\
  T=\langle X,(t-S)X\rangle,\quad
  W=\langle D_i,(t-S)X\rangle,\quad A=\langle D_i,S D_i\rangle .
 \end{gathered}
\]
In these level formulas \(C\) denotes the Dirichlet energy of
the minimum coordinate extension, not the far constant.
The density \(H\) is the interior minus exterior normal derivative
of that extension, including the derivative of \(X\) itself.
We use the Schur pairings
and energy shape derivative
in the form
\[
 \begin{gathered}
  \langle D_i,X\rangle=V,\qquad
  P'=-2V,\qquad C'=-\|\sigma\|_2^2,\qquad T'=2tV-4W,\\
  \sum_i A_i=V,\qquad \sum_i W_i=2tV .
 \end{gathered}                                                 \tag{2}
\]
In particular the \(C'\) formula has no extra power of \(t\).
The normal speed is \(-1/g\), opposing the outer normal.
The square of the derivative jump gives the shape derivative
of the full-space Dirichlet energy, as in the cited calculation.
The \(T'\) formula follows by differentiating
\(\int\min(u,t)^2-4\int\min(u,t)\mathcal P_{ii}\min(u,t)\),
where the projection multiplier is \(\xi_i^2/|\xi|^2\).

The original proof takes \(z=t\sigma-X,\ M=t^2 C-tP\).
I checked that \(Sz=(t-S)X,\ N=\langle z,Sz\rangle=M-T\) and
\(M'=2tV-\|z\|_2^2\). The Cauchy inequality in \(t-S\) reads
\[
    N^2\le (t\|z\|_2^2-N)T .
\]
Here \(T>0\) since the strictly positive pair kernel makes
constants the only nullspace of \(t-S\). Also \(N>0\), since
\(N=0\) implies \(Sz=0\) and hence \(T=0\). Thus every
denominator is legitimate. Substitution in
\(\Phi=\sum_i T_i/M_i\) with \(q=\sum_i N_i/M_i^2\) yields
\[
  \Phi'\ge 2tVq-4\sqrt{Vq}+(5-\Phi)/t,\qquad
  (t(\Phi-3))'\ge2(t\sqrt{Vq}-1)^2 .
\]
The remaining Cauchy pairing is
\(\sum_i W_i/M_i\le\sqrt{Vq}\) since
\(W_i=\langle D_i,S z_i\rangle\).
The lower boundary term vanishes by \(0\le\Phi\le5\).
At the top, another use of the \(S\) pairing gives
\[
     T_i A_i+W_i^2\ \ge\ W_i^2 M_i/N_i
                   \ \ge\ 2V W_i-V^2N_i/M_i.
\]
Summation proves \(\sum(T_iA_i+W_i^2)\ge V^2(\Phi-1)\).
For the basis-independent inequality of [FINITE §14](finite_parameter_pencil.md)
one may diagonalize the top matrix \(A\) and include the remaining
off-diagonal squares of \(W\), all nonnegative. The equality check
also follows from §3 below.

## 3. Differential identity with a shift

Put
\[
 \begin{split}
       b&=tC/P,\qquad \beta=V/P,\qquad
       r=\langle X,S X\rangle/(tP),\qquad \kappa=br-1,\\
       a&=t\sigma-bX,\qquad v=\|a\|_2^2/P,\qquad e=D_i-\beta X.
 \end{split}
\]
The symbols vary by coordinate. Both \(a,e\) are orthogonal
to \(X\). In particular \(\kappa\ge0\) since
\(\langle a,Sa\rangle=tP b\kappa\).
Use any bounded \(C^1\) scalar functions \(\alpha_i(t)\)
with \(1\le\alpha_i<b_i\), separated from \(b_i\) on compact
positive intervals as specified below. Define
\[
  y=b-\alpha,\qquad \varphi=(1-\alpha r)/y=r-\kappa/y,\qquad
  \mathscr B(t)=t\left(\sum_i\varphi_i-3\right).
\]
The differential identity is
\[
 \boxed{
 \begin{aligned}
 \mathscr B'={}&\sum_i\frac2V
       \left\|e_i-\frac{\beta_i}{y_i}a_i\right\|_{S}^2\\
   &+\sum_i\frac{(1-\alpha_i r_i)v_i-
      [\alpha_i(b_i-1)+t\alpha_i']\kappa_i}{y_i^2},
 \end{aligned}}                                                \tag{3}
\]
with \(\|f\|_S^2=\langle f,Sf\rangle\).
To check this, put \(d_e=\langle e,SX\rangle\).
From (2) and \(T=tP(1-r)\), \(W=tV(1-r)-d_e\),
\[
 \begin{split}
   t b'&=b-b^2-v+2t\beta b,\\
   t r'&=1-r-2t\beta r-4d_e/P,\\
   t\kappa'&=-b\kappa-rv-4b d_e/P .
 \end{split}
\]
The [identity (19)](finite_parameter_pencil.md) gives
\((t(\sum r_i-3))'=2\sum\|e_i\|_S^2/V\).
That proof uses only diagonal pairings in a fixed frame,
whether or not \(P\) is itself diagonal. Differentiating
\(-t\sum\kappa_i/y_i\) and using
\(\langle e,Sa\rangle=-b d_e\) gives (3).

Suppose now \(S\le t/d\) on the orthogonal complement of
constants, \(d>1\). Here \(d\) can depend on \(t\).
The centering gives \(\int X\,d\mu=0\) and
\(\int\sigma\,d\mu=\int X\,d\mu/t=0\), so all spectral
pairings with \(X,\sigma\) may use that restriction.
In the probability spectral measure of \(X/\sqrt P\) for
\(tS^{-1}\) let the spectral variable be \(B\). It satisfies
\[
     B\ge d,\qquad \mathbb E B=b,\quad
     \mathbb E B^{-1}=r,\quad \operatorname{Var}B=v .
\]
Only the single vector \(X\) needs to be in the domain of the
unbounded inverse, which follows from \(S\sigma=X\).
Equivalently the next inequality follows by the same Cauchy
calculation as in §2 in the form \(t-d S\).
Namely Cauchy with weight \((B-d)/B\) on the two functions
one and \(B-d\) gives
\[
                    (1-dr)v\ge d(b-d)\kappa .                  \tag{4}
\]
For example one may instead apply that weight to one and
\(B\), which gives
\((1-dr)(v+b^2-db)\ge(b-d)^2\).
If \(\kappa>0\), strict Jensen gives \(r>1/b\), \(b>d\)
and \(r<1/d\). When \(1\le\alpha<d\), the function
\((1-\alpha r)/(1-dr)\) is strictly increasing in \(r\).
Hence (4) yields the strict lower bound
\[
 \begin{aligned}
  \frac{(1-\alpha r)v}{\kappa}
       -\alpha(b-1)-t\alpha'
  &> d(b-\alpha)-\alpha(b-1)-t\alpha'\\
  &\ge d^2-(2d-1)\alpha-t\alpha'.
 \end{aligned}                                                 \tag{5}
\]
When \(\kappa=0\), \(a=0\) by positivity of the single layer
and in particular \(v=0\). Thus a sufficient choice is
\[
        1\le\alpha<d,\qquad t\alpha'\le d^2-(2d-1)\alpha .     \tag{6}
\]
In this case \(\mathscr B'\ge0\), and equality forces
\(\kappa_i=0,\ a_i=e_i=0\) in all directions.

The inequality propagates past critical levels. Indeed \(P,T\)
are locally absolutely continuous by their volume formulas in (2).
For \(P\) use \(P(t)=P(1)+2\int_t^1 V_s\,ds\). For \(T\) use
the Fourier form above and that truncation is locally Lipschitz
in \(L^2\) away from zero. The energy \(C\) is nonincreasing
in \(t\), by nested admissible sets for the affine extension.
On compact positive intervals this makes \(b\) of bounded
variation with nonpositive singular part. In §4 the bound
\(\alpha<d\) has a uniform gap there. The inequalities
\(b\ge d,\ r\le1/d\) pass to both one-sided values using dense
regular levels and continuity of \(d\). Since
\(\partial_b\varphi=-(1-\alpha r)/y^2<0\), the singular
continuous part of \(\mathscr B'\) is nonnegative, and every
jump is upwards by the same monotonicity. The absolutely
continuous part is controlled by (3) on the open regular
set, which has full measure by Sard's theorem. One can apply
the ordinary one-dimensional bounded-variation chain rule or
approximate the monotone \(C\) by its step and continuous parts
in that rule. In the regular set \(0<\varphi\le r\le1\), so
\(\mathscr B(0+)=0\). This proves
\[
             \mathscr B(1)\ge0,
 \qquad \mathscr B(1)>0\ \text{for every nonellipsoid}.         \tag{7}
\]
For strictness, equality makes \(D_i=\beta_i X_i\) on almost
every regular level. A smooth exterior collar of the top is
regular by Hopf and compactness, so continuity gives the same
on the original face. The positive diagonal coefficients
force the face to be a centered ellipsoid in the chosen axes.
In detail, each component has constant \(\sum\beta_i X_i^2\)
since its gradient is normal. Each therefore fills the
corresponding ellipsoid by openness and compactness. Distinct
nested components cannot all have the required outward
orientation. This argument includes the choice \(\alpha=1\)
of the original unshifted dipole proof.

## 4. Explicit choices and the top-face obstruction

Let the given enclosing ball have center \(x_0\). Outside it,
the equilibrium comparison with the ball gives
\(u(x)\le (R/|x-x_0|)^3\). Directly from the total charge one
also has \(u(x)\le(r_c/(|x-x_0|-R))^3\). Thus two bounds on
the diameter of the levels are
\[
   \operatorname{diam}K_t
      \le 2R t^{-1/3},\qquad
   \operatorname{diam}K_t
      \le 2(R+r_c t^{-1/3}).
\]
The kernel on a level is at least
\(1/(3|\mathbb S^4|(\operatorname{diam} K_t)^3)\).
The pair form of \(t-S\) on mean-zero functions therefore
gives \(S\le t(1-\varepsilon)\), for either choice
\[
    \varepsilon=\varepsilon_0=\eta/8,\qquad
    \varepsilon=\varepsilon(t)=
                 \frac{1}{8(1+(t/\eta)^{1/3})^3}.
\]
Use \(d=(1-\varepsilon)^{-1}\).
With the constant choice, (6) holds for
\(\alpha=d^2/(2d-1)=1/(1-\varepsilon_0^2)\).
With the second choice, set
\[
       f(t)=\frac{4}{5t}\int_0^t \varepsilon(s)^2 ds,\qquad
       \alpha(t)=1+f(t).
\]
Indeed for \(z=(t/\eta)^{1/3}/(1+(t/\eta)^{1/3})\),
\[
    \frac{\int_0^t \varepsilon(s)^2 ds}{t\varepsilon(t)}
       =\frac38\left(\frac13-\frac z2+\frac{z^2}5\right)
       \le\frac18 .
\]
This follows by changing variables first to \((s/\eta)^{1/3}\)
and then to its ratio with one plus itself. In particular
\(0<f\le\varepsilon/10<d-1\). Thus
\[
  t f'+f=\tfrac45\varepsilon^2
       \le(d-1)^2-2(d-1)f ,
\]
which gives (6). Also \(\eta\le1\) yields
\[
   \int_0^1\varepsilon(s)^2ds
     \ge \frac{3\eta}{64}\int_0^1\frac{v^2}{(1+v)^6}\,dv
     =\frac{\eta}{1280}.
\]
The shift at one is therefore at least \(1+\eta/1600\).

Now use the eigenframe of \(Q\) on every level. No assumption
on the eigenframe of the other matrices is required. At the
top, in each coordinate,
\[
     D_i+\lambda X_i=(Q_i+\lambda)\sigma_i,\qquad
     Q_i+\lambda=(V+\lambda P_i)/C_i>0 .
\]
This is the single-layer formulation of the clamped gradient
by injectivity. Write \(\alpha_i^*=\lambda/(Q_i+\lambda)\).
Then \(e_i=(Q_i+\lambda)a_i\) and
\(b_i-\alpha_i^*=\beta_i/(Q_i+\lambda)>0\).
It follows that
\[
     \frac{\kappa_i}{b_i-\alpha_i^*}
        =\frac{\|e_i\|_S^2}{V(\beta_i+\lambda)} .
\]
The sum of the right sides is \(\sum r_i-3\).
For clarity, by testing the clamped equation with \(e_i\)
one gets \(\|e_i\|_S^2=-(\beta_i+\lambda)\langle e_i,SX_i\rangle\).
Also \(\sum\langle D_i,SX_i\rangle=3V\) by (2). This proves
the sum formula without using simultaneous diagonalization.
Consequently
\[
     \mathscr B(1)=
       \sum_i\kappa_i\left[
             \frac1{b_i-\alpha_i^*}-\frac1{b_i-\alpha_i(1)}
                      \right]\le0                              \tag{8}
\]
whenever \(\alpha_i(1)\ge\alpha_i^*\) on each active direction
\(\kappa_i>0\). Combine (8) with (7). Using the larger of
the two endpoint shifts above suffices for the version of (1)
with the second threshold reduced to
\(f(1)/(1+f(1))\ge\eta/(1600+\eta)\). Section 6 gives
the claimed stronger second threshold.

In particular **directions with \(e_i=0\) require no sign
or lower bound on \(Q_i\)**. In the aligned radial lift this
includes all three distinguished vertical directions, because
\(D_i=a_{\rm phys} X_i\) there. Their coefficient equals
\(\beta_i\) by the moment identity \(\langle D_i,X_i\rangle=V\).

## 5. Exact scalar optimization on regular intervals

There is no need to reduce (3) to the uniform bound in (6)
if one knows the level data. On any regular interval with
\(\kappa>0\) the exact differential condition for a nonnegative
second summand in (3) is
\[
   t\alpha'+L(t)\alpha\le F(t),\qquad
   F=v/\kappa,\qquad L=b-1+r F .
\]
Thus the largest continuation from a prescribed lower-end value
at \(t_0>0\) within this scalar argument solves the equality,
with
\[
   \alpha(t)=
       e^{-\int_{t_0}^t L(s)ds/s}\alpha(t_0)
       +\int_{t_0}^t e^{-\int_q^t L(s)ds/s}\,F(q)\frac{dq}{q}.
\]
In fact \(y=b-\alpha\) solves
\(t y'+L y=2t\beta b\) by (3)'s calculation.
Hence \(y(t)>0\) if \(y(t_0)>0\). This continuation need not
obey \(\alpha<d\). On smooth intervals the exact identity
requires only \(y>0\), so the upper control by \(d\) was used
for the uniform estimate and the singular level argument.
Starting at any regular \(t_0\) and using §4 below that level,
the exact continuation is therefore available on a regular
interval leading to the top on which \(\kappa>0\).
For inactive directions keep the explicit shift. This scalar
optimization does not prove that all active directions reach
their required \(\alpha_i^*\).

## 6. A stronger threshold using the second moments

We now prove the second entry in (1). In particular
\[
      Q_i\ge-\lambda\eta/336
               \quad\text{in every active direction}           \tag{9}
\]
suffices. Indeed \(\eta^2/64\ge\eta/336\) for \(\eta\ge4/21\),
and \(320+81\eta\le336\) in the complementary case.
In the aligned physical corollary this suffices under
\(\mathsf C_h\preceq(1-2c)|\Omega|\,{\rm Id}/(2688\pi R^3)\).
This is a sufficient condition, with the order in \(\eta\) tested
by [the relaxed branches](prolate_branch.md) §§6,8.

Write \(\mathbf P(t)=\int XX^\top d\mu\), \(r_t=r_ct^{-1/3}\).
The mass and capacitary centroid remain \(m,0\) by the exterior
monopole and dipole of the truncated potential. On mean-zero
real functions \(h\not\equiv0\), put probability weight
\[
            \frac{(h(X)-h(Y))^2d\mu(X)d\mu(Y)}
                         {2m\|h\|_2^2}
\]
on pairs of the regular level. The expectation of the squared
distance is
\[
 \frac{\int |X|^2 h^2d\mu}{\|h\|_2^2}
     +\frac{\operatorname{tr}\mathbf P(t)}{m}
     +\frac{2|\int Xh\,d\mu|^2}{m\|h\|_2^2}
 \ \le\
 L^2:=\sup_{K_t}|X|^2+
      \frac{\operatorname{tr}\mathbf P(t)+
                         2\lambda_{\max}(\mathbf P(t))}{m}.
\]
Thus Jensen for the power \(-3/2\) gives
\[
       \frac{\langle h,(t-S)h\rangle}{t\|h\|_2^2}
                          \ge (r_t/L)^3 .                       \tag{10}
\]

For the volume estimate \(V_t\le |\mathbb S^4|r_t^5/5\)
one may use the isocapacitary inequality, or derive it as
follows. Write \(\omega=|\mathbb S^4|/5\). At regular levels,
coarea, Cauchy and the isoperimetric inequality give
\[
       -m V_t'\ge |\partial K_t|^2\ge25\omega^{2/5} V_t^{8/5}.
\]
Integrate \((V_t^{-3/5})'\ge15\omega^{2/5}/m\) from zero,
using monotonicity for any singular part. This proves the
volume estimate. By (2) in every direction,
\[
 \mathbf P(t)=\mathbf P(1)+2\,{\rm Id}\int_t^1 V_s\,ds
      \ \preceq\ \mathbf P(1)+m r_t^2\,{\rm Id}/5 .
\]
Let \(p=|x_0|/R\le1\) for the center of the enclosing ball and
let \(x=R/r_t=(t/\eta)^{1/3}\). Centering gives
\(\operatorname{tr}\mathbf P(1)\le mR^2(1-p^2)\), by averaging
\(|X-x_0|^2\le R^2\). The second enclosure in §4 gives
\(\sup_{K_t}|X|\le r_t+(1+p)R\). Hence
\[
 \begin{aligned}
  L^2/r_t^2
    &\le 12/5+2(1+p)x+(4+2p-2p^2)x^2\\
    &\le 17/5+8x^2 .
 \end{aligned}
\]
The last inequality uses \(2x\le1/2+2x^2\) and
\(6+4p-2p^2\le8\). Hölder gives
\((17/5+8x^2)^{3/2}\le 9+32x^3\) since
\((17/5)^3/9^2+8^3/32^2<1\).

Consequently (10) allows \(\varepsilon=1/(9+32t/\eta)\).
Set \(g_*=d-1=1/(8+32t/\eta)\) and
\(\alpha=1+g_*/10\). Then \(1<\alpha<d\) and
\[
       t\alpha'+(\alpha-1)=8g_*^2/10
                              =g_*^2-2g_*(\alpha-1) .
\]
This is (6) with equality. The endpoint
\(1-1/\alpha(1)=\eta/(320+81\eta)\) gives the stated
improvement by (8).
