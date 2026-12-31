> **Release v0.3.0 note.** Internal check note: envelope variance identities and endpoint rate.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# Intercept variance on the moving vertical gaps

30 December 2026. This supplements the
[physical envelope calculation](../proofs/flow_square.md).
The new identity eliminates the derivative of the Newtonian energy
by imposing the known vertical slope in a fit of the moving field.
It requires no smooth gap endpoints, event disintegration, or
assumption that every intermediate intercept is affine.

## 1. Notation and inputs

Use the setup and notation of §§1–3 of the linked calculation,
in particular \(e=e_3,\ x=(p,z)\), the gap potential \(U_t\),
\(F_t=\partial_zU_t,\ \rho_t=\Delta U_t\ge0\), and the gap
parabola \(P_t\) and centered height \(V_t\). When the level is
understood suppress t. Put
\[
 \begin{gathered}
 I=\int P,\quad A=\int|\nabla U|^2,\quad
 J_t=\int xx^\top d\rho_t=J+s(t)\,\mathrm{Id},
 \quad s(t)=2\int_t^a I(r)\,dr,\quad B=J_t^{-1},\\
 b=\int xF\,d\rho,\quad
 \omega=I^{-1}\int P\nabla F,\qquad v=B e.
 \end{gathered}
\]
In particular \(\omega_e=t\), and
\(b=Ae/2-\int F\nabla U\).
Use \(\mathfrak m=|\Omega|\) for the fixed mass of \(\rho_t\).

Here are the relevant inputs from
[ENVELOPE_EVENTS §§1–3](envelope_events.md).
On any compact positive time window the gap sets are in one ball,
\(U_t,F_t\) are uniformly spatially Lipschitz and Lipschitz in
time in the supremum norm. Outside the ball they are the physical
potentials \(N,N_z\). Their pointwise time derivatives a.e. are
\(-P_t,V_t\). The vertical concavity gives
\(\partial_z F_t\le t\) everywhere in distributions, with equality
on the open gaps. Finally
\[
 \langle F_i,F_j\rangle_{\dot H^1}
     =\mathfrak m\min(i,j)\qquad(0<i,j\le a).                  \tag{1}
\]
The indices i and j here denote levels. The pairing follows by
testing the equation for \(F_j\) against spatial mollifications
of \(F_i\) if \(i<j\), since the earlier gap carries \(\rho_j\),
and then by weak continuity also when \(i=j\). In particular
\(\|\nabla F_i-\nabla F_j\|_2^2=\mathfrak m |i-j|\).

## 2. A cubic derivative with no product at a contact

Let \(Q(t)=\int F_t^2\,d\rho_t\). Then Q and A are locally
Lipschitz on positive windows and
\[
          \boxed{\qquad
          Q'=t A'-2\int P|\nabla F|^2 .
            \qquad}                                            \tag{2}
\]
In particular the coefficient of \(A'\) is the current level.
The tempting formal product \((\partial_z F_t)\rho_t\) need not
be defined by a pointwise trace.

Here is a finite-difference proof. For smooth functions f,g,h set
\[
 \mathcal T(f,g,h)=\tfrac13\int
       (f_zg_z\Delta h+g_z h_z\Delta f+h_zf_z\Delta g).
\]
Integration by parts and cancellation of the two third derivatives
give
\[
 3\mathcal T(f,g,h)=\int f\big(
   2\nabla g_z\cdot\nabla h_z-g_{zz}\Delta h-h_{zz}\Delta g\big).
                                                               \tag{3}
\]
Use common spatial mollification with a nonnegative smooth kernel
of mass one. Take \(f=U_s-U_t,\ g=U_i,\ h=U_j\) with \(i,j\)
each s or t. Here f is compactly supported, and all integrals
in (3) are on a fixed bounded set after mollification for small
mollifier radius. Denote mollification by a superscript r.
The left side converges to the defining expression since the
mollified vertical derivatives converge uniformly and the
Laplacians are weakly convergent measures of bounded variation.
For the gradient term on the right use strong convergence in
\(L^2\) for fixed i,j.

For a source term use the pointwise bound
\(i-\partial_z F_i^r\ge0\). Integration by parts on all space
and (1) give
\[
   \lim_{r\downarrow0}\int(i-\partial_zF_i^r)\,d\rho_j^r
      =\mathfrak m(i-\min(i,j)).
\]
Indeed \(\int\partial_z F_i^r\,d\rho_j^r
=\langle F_i^r,F_j^r\rangle_{\dot H^1}\).
Consequently replacing \(g_{zz}^r\) by i in its pairing
against \(f^r\rho_j^r\) costs at most
\(\|f\|_\infty\,\mathfrak m |s-t|=O(|s-t|^2)\) in the limit.
The analogous replacement for the other source has the same
bound. We can replace both coefficients by t within the same order.
No values of a weak second derivative on a newly split interval
are used.

Sum (3) over \((i,j)=(s,s),(s,t),(t,t)\) and divide by three.
By trilinearity the left side gives \(Q(s)-Q(t)\).
The combined source terms give
\[
    -t\int (U_s-U_t)\,d(\rho_s+\rho_t)+O(|s-t|^2)
                          =t(A(s)-A(t))+O(|s-t|^2).
\]
This also proves local Lipschitz continuity of A by bounded mass,
and \(A\) is nondecreasing since \(U_s\le U_t\) for \(s>t\).
The combined gradient terms are locally Lipschitz by (1).
After division by \(s-t\) they converge a.e. in t to
\(-2\int P_t|\nabla F_t|^2\) by (1), the bounded difference
quotient and its pointwise a.e. limit. This proves (2).

## 3. The two variances

For an absolutely continuous trial slope \(\zeta(t)\) on any
compact positive window put
\(L_\zeta=\int(F-\zeta\cdot x)^2\,d\rho\).
Using (2), \(b'=A'e/2-2I\omega\) from the physical calculation,
and \(J_t'=-2I\,\mathrm{Id}\), one has
\[
  L_\zeta'=(t-\zeta_e)A'
    -2\int P|\nabla F-\zeta|^2+2\zeta'\cdot(J_t\zeta-b).       \tag{4}
\]
The unconstrained minimizer is \(\lambda=B b\). Thus
\[
       L_\lambda'=(t-\lambda_e)A'
                                  -2\int P|\nabla F-\lambda|^2.
\]
The more useful choice is the minimizer **with vertical slope t**.
Write
\[
  d=t-\lambda_e,\quad d_0=1/v_e,\quad
  \widehat\lambda=\lambda+d_0 d v,\qquad
  \widehat L=L_{\widehat\lambda}=L_\lambda+d_0d^2 .
\]
Indeed \(\widehat\lambda_e=t\) and
\(J_t\widehat\lambda-b=d_0d e\). All these slopes are locally
Lipschitz. Formula (4) now reads
\[
        \boxed{\quad
          \widehat L'=2d_0 d-2\widehat E,\qquad
          \widehat E=\int P|\nabla F-\widehat\lambda|^2 .
                         \quad}                               \tag{5}
\]
The A derivative has disappeared. The left side tracks the squared
distance of the piecewise intercept \(F-tz\) from a single
horizontal linear form against \(\rho\). Its derivative contains
the horizontal gradient cost on the right.

Both variances vanish at the physical level a by the first law.
Here are useful estimates at zero. A chord with endpoints at
\(z=\pm t^{-1/3}\) shows \(-C t^{1/3}\le U_t\le0\) when the
point is between these endpoints. Outside them use \(U_t\ge N\).
Vertical semiconcavity gives
\(|F_t|^2\le2t\,{\rm osc}\,U_t\), by using the quadratic upper
support at displacement \(-F_t/t\). Thus \(Q(t)=O(t^{4/3})\).
The radius estimate and fixed mass give \(t^2\|J_t\|=O(t^{4/3})\).
Choosing the trial slope \(t e\) gives
\(0\le L_\lambda\le\widehat L=O(t^{4/3})\).
Moreover the gap contains a ball of radius \(c_* t^{-1/3}\)
for small t with fixed \(c_*>0\), by the lower bound on U
and \(-N\gtrsim(1+|x|)^{-1}\). Together with the radius bound
this gives \(I\asymp t^{-5/3},\ s\asymp t^{-2/3}\) and
\(|v|\asymp v_e\asymp t^{2/3}\). In particular
\(I|v|^2\widehat L\to0\). Constants here may depend on the body.

## 4. Separation of the horizontal error

Write \(J_{hh,t}\) for the horizontal block of \(J_t\),
\(j=J_{he}\) for the time-independent mixed column and
\(\ell_t=J_{hh,t}^{-1}j\). Horizontally let
\(\widehat u=\omega-\widehat\lambda\), with zero e component.
Then
\[
 \begin{gathered}
     v_h=-v_e\ell_t,\qquad
     \widehat\lambda_h'=-\ell_t-2 I J_{hh,t}^{-1}\widehat u_h,\\
     2I v_h\cdot\widehat u_h
            =v_e j^\top(\widehat\lambda_h'+\ell_t).
 \end{gathered}                                                  \tag{6}
\]
Differentiate \(J_{hh,t}\widehat\lambda_h=b_h-tj\) to obtain
the first line. Thus in the principal square identity (6) the
whole cross term, with the factor two used in its integrated
identity (8), satisfies
\[
  \boxed{\quad
     2I v\cdot(\omega-Bb)
         = I|v|^2\,\widehat L'
              +2 I|v|^2\widehat E
              +2I v_h\cdot\widehat u_h .
             \quad}                                             \tag{7}
\]
Indeed \(\omega-Bb=\widehat u+d_0 d v\). In particular a bound
on \(I|v|^2\) as a nonincreasing level weight controls the first
term by integration by parts. The mixed horizontal term still
requires control. No sign of the two terms is presumed here.

## 5. Audit of the projected square

I checked [oblique_flow.md](../proofs/flow_square.md),
SHA-256 prefix D209B463, including (6) and the moving projections
in §5. The sign and the matrix weight in (11) check out.
In detail, \(L=\nabla\Delta^{-1}\) obeys
\(\langle(Lf)_i,g\rangle=\int f\partial_i g\).
Thus with \(W=L V/I,\ Y=xF+eU-2LF\) and \(R=W-BY\),
\[
 [LV,Y]=tI\,{\rm Id}+2I\omega e^\top-2[LV,LF].
\]
Expansion with the Gram of Y in the principal (2) gives
\(\Phi'-2I\|R\|^2=4I v\cdot(\omega-Bb)\). The factor two
multiplying \(\omega\) in the preceding pairing includes one
copy from \(xF\) and one from \(eU\).

In the outward time s, the tests with affine vertical derivative
on some strictly larger gap have that property on the current
gap. It persists in the energy closure by restriction of the
derivative in \(L^2\) and closedness of the finite-dimensional
space of common affine slopes on that fixed set. For a Sobolev
test g with this property the W pairing follows from
\(\partial_z\partial_i g=\lambda_i\) on each gap by Fubini,
since \(\int V=0\) on a vertical interval. For the Y pairing
use mollifications of the Lipschitz tests on strictly larger
gaps as in §1 of the principal calculation, and then energy
closure. At \(s=0\) the source density is an indicator and
the pairing is a direct volume integral for all the stated tests.

The projections \(Q_s\) on the orthogonal complements are nested
increasing, including at zero. The annihilation of
\(Z_s=xF_s-eU_s\) follows by approximating from larger r by
\(Z_r\), cut off at infinity. The energy weak convergence here
uses local uniform Lipschitz bounds and the common tail.
For \(X_s=-2LF_s\), \(\dot X_s=W_s\) in outward time, and
\(\dot B_s=-B_s^2\). Consequently
\[
 (B_r X_r)^{\displaystyle\cdot}=B_r(W_r-B_r X_r).
\]
Apply the **fixed** projection \(Q_s\) to this derivative for
\(r>s\). Since \(Q_sQ_r=Q_s\) and
\(\widetilde R_r=Q_r(W_r-B_r X_r)=R_r+2v_rQ_r U_r\),
the result is \(B_r Q_s\widetilde R_r\). The integrated identity
and its limit at infinity hold by the principal square estimates
and Cauchy with \(B_r\) square integrable. At zero, multiply
on the left by \(e^\top J\), obtaining the exact weight
\((B_r J e)^\top=(e-r v_r)^\top\), because
\(e^\top Q_0 X_0=0\) by the second law.
There is no derivative of the moving projection in this proof.

## 6. A stronger criterion allowing nonsmooth and multiple gaps

Return to increasing t for differentiation, evaluating \(Q_s\)
at the corresponding outward time s. Let
\[
  w_0=I v_e^2,\qquad T_0=Q_s U.
\]
Here \(T_0\) is an energy field at the current level, unrelated
to the trilinear form. The new weight satisfies
\[
 \frac{w_0'}{w_0}=\frac{I'}I+4I\frac{|v|^2}{v_e}
             \le\frac{(I|v|^2)'}{I|v|^2}
\]
at differentiability levels by Cauchy for B and \(B^{-1}\).
Both weights have nonpositive singular derivative because I
decreases. With the unconstrained residual vector \(u_*=\omega-Bb\),
we have \(d=(u_*)_e\). The axial part of \(2I v\cdot u_*\)
is exactly \(w_0(\widehat L'+2\widehat E)\) by (5).
Unlike (7), keep the horizontal entry of \(u_*\) unchanged.
Thus
\[
 \boxed{\quad
    \Phi'/2=I\|R+v_h T_0\|^2+
        w_0\big(\widehat L'+2\widehat E
                          -|\ell_t|^2\|T_0\|^2\big).
               \quad}                                         \tag{8}
\]
The horizontal vector \(v_h\) has zero vertical component.

**Criterion.** For \(c\le0\) the body is ellipsoidal if
\[
       |\ell_t|^2\|Q_sU\|^2+
          (w_0'/w_0)_+\widehat L\ \le\ 2\widehat E
                             \quad\text{a.e.}                  \tag{9}
\]
No one-interval condition on the moving gaps is needed.
Indeed integrate (8) by parts on positive windows, as in
TILTED_SECTOR §2. The boundary values of
\(w_0\widehat L\) vanish at both endpoints. Thus
\(c\int\delta\ge\int I\|R+v_h T_0\|^2\ge0\), and equality
forces \(R_e=0\) a.e. Hence \(d=0\), so
\(\widehat L'=-2\widehat E\) a.e. by (5). The zero initial
value and nonnegativity imply \(\widehat L=\widehat E=0\).
By (9), \(v_h T_0=0\), hence \(R=0\) a.e., and the principal
endpoint argument applies.

In the single-interval setup of TILTED_SECTOR
the same criterion holds with \(\|Q_s U\|^2\) replaced by
the energy of the explicit tent G. This version follows directly
by using \([R,U]=[R,G]\) in the square, so it requires no density
theorem for approximating G on enlarged gaps. In particular
the two profile tests there can be weakened to
\[
       C_*|\ell_t|^2+3q_+ C_0(w_0'/w_0)_+\ \le\ 2 .             \tag{10}
\]
