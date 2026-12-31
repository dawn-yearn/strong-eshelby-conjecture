> **Release v0.3.0 note.** Candidate proof note (variance-corrected criterion) with an explicit obstruction for a multiplier family. Internally checked.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# A clock correction to the nested inequality

30 December 2026. This combines the
[variance identity (5)](../notes/envelope_variance.md)
with [the nested argument](nested_criterion.md). In particular
it supplies a test **beyond** the obstruction \(\Lambda=4\)
using only data of the original body. Auxiliary inequalities in
the second half avoid computing the gap evolution. As with the
closed inertia criterion, the proof uses just the first law
until the final sign.

## 1. Data and test

Use the outward mass-one coordinates of [the bridge](global_bridge.md),
or equivalently use all unnormalized coordinates consistently as
in [the square](flow_square.md). Write
\[
 w(s)=-\dot t(s)=1/(2I_s),\quad
 p_s=e^\top B_s e=1/d_s,\quad p=p_0,\quad
 r_s=d_s-s=j-q^\top(H_0+s\,\mathrm{Id})^{-1}q .
\]
Here \(j=e^\top Je,\ q=J_{he}\) and \(H_0=J_{hh}\).
The function \(r_s\) is nondecreasing and concave, with
\(r_0=1/p\), \(r'_0=k\) in the notation of the nested argument.
Let
\[
    R_*=\|F_0\|_2^2/a,\qquad
    C_*=\left(d_0/\sqrt{2 I_0}+(1+k)\sqrt{2a R_*}\right)^2 .
\]
Here \(a=t(0)\) and \(I_0\) is the integral of the physical
section parabolas, i.e. one twelfth of the integral of cubed
section lengths. In particular these quantities are positive.
Choose a constant \(\beta>0\) and put
\[
 A_*=p^2(1+k)-4\beta p+\beta^2,\quad
 B_*=p-4\beta+\beta^2 j,\quad
 D_*=1-\beta r_{R_*}.
\]

**Criterion.** Suppose that
\[
 \boxed{\qquad A_*\le0,\quad D_*>0,\quad
      (B_*)_+\max(2,\beta R_*)<aD_*^2/C_* .\qquad}             \tag{1}
\]
Then \(T>0\) unless the body is an ellipsoid. Thus under the
two physical laws with \(c\le0\) it is an ellipsoid.
The uncorrected criterion works for \(A_*,B_*\le0\) without
either of the extra conditions. The gain here occurs when
\(B_*>0\).

## 2. Taking advantage of the constraint on the vertical slope

In the notation of [the inertia proof](archived_inertia_criterion.md),
\[
     \int_0^\infty w(s)d_s G_{s,z}\,ds
                      =\int_0^a \widehat E(t)\,dt\ \ge0 .       \tag{2}
\]
This is the integrated variance identity in the cited proof,
where \(G_{s,z}=t-v^\top b\), the constrained vertical discrepancy
there. Both variance endpoints vanish. The left side is absolutely
convergent by bounded Q, square integrability of R, and
\(w d\in L^2(ds)\) as shown below. Thus endpoint passage in the
nonnegative term also follows by monotone convergence.

Put \(\zeta_s=\alpha d_s w(s)\) for any constant \(\alpha>0\).
Subtract \(2\zeta_s G_{s,z}\) from the integrand of T for
a lower bound by (2). In (3) of the nested comparison take
\[
          a_s=v_s+\beta B_s J e+\zeta_s e.
\]
Indeed \(G=l-2vQ\) and \(l=J_s\dot f+3vQ\).
The new term linear in l cancels before integration and the
remaining derivative integrates to zero. With \(m(s)\) the
nonincreasing minimum of Q as there, the result is

\[
 \begin{split}
    T&\ge\int_0^\infty
        (6\beta v^\top J v+4\zeta p_s)(Q-m)\,ds
                       -\int_0^\infty g_{\rm new} m\,ds,\\
    g_{\rm new}&=g_\beta-2\alpha w(1-\beta r_s)
                                       +\alpha^2d_s^2 w^2 .
 \end{split}                                                    \tag{3}
\]
For the second equality use \(e^\top B_s J e=1-s p_s=p_s r_s\).
In particular a sharper test is strict negativity of the primitive
of \(g_{\rm new}\) over every finite interval starting at zero.
The primitive at infinity may be zero. In fact \(m\to0\), so
if \(m(0)>0\) there is positive mass of \(-dm\) at finite
positive times, proving strictness in (3) by integration by parts.
If \(m(0)=0\) then \(m=0\) and equality forces \(Q=0\) at all
levels. The original square forces \(R=0\), hence an ellipsoid.

## 3. A bound on every initial interval

The secant proof in the nested comparison actually gives for \(u>0\)
\[
 \int_0^u g_\beta(s)\,ds
       \le\frac{u(A_*+\beta^2 u B_*)}{1+4\beta u+\beta^2u^2}
       \le (B_*)_+\min(1,\beta u/4).                            \tag{4}
\]
The first bound uses the line
\((x+u\beta^2)/(1+4\beta u+\beta^2u^2)\) through the values of
\(x/(1+ux)\) at the roots of \(x^2-4\beta x+\beta^2\).
The second uses \(A_*\le0\).

Since w is a nonincreasing density of total mass a and
\(\int s w(s)\,ds=\int t(s)\,ds=\|F_0\|_2^2\), we have
\[
 \begin{gathered}
 w(s)\le1/(2I_0),\qquad s^2w(s)\le 2a R_*,
                   \qquad d_s^2 w(s)\le C_*,\\
 W(u)=\int_0^u w\,ds\ \ge\
                     a\min(1/2,u/(4R_*)).
 \end{gathered}                                                 \tag{5}
\]
Here monotonicity follows from nesting because the integral
of a section parabola is proportional to cubed length. The
energy identity follows from (1) of [the clock](dual_clock.md)
or the static F pairings. For the third bound use
\(d_s\le d_0+(1+k)s\), and for the last use the mass bound past
\(2R_*\) followed by concavity of W. In particular \(d w\) is
square integrable. As \(1-\beta r_s\) is nonincreasing, its
w-weighted average on an initial interval is at least its global
one, which by concavity of r is at least \(D_*\). Taking
\(\alpha=D_*/C_*\) in (3) gives
\[
     \int_0^u(g_{\rm new}-g_\beta)\,ds
                   \le -D_*^2 W(u)/C_* .
\]
Use \(\min(1,\beta u/4)\le
     \max(2,\beta R_*)\min(1/2,u/(4R_*))\) in (4)–(5).
This proves the assertion with the strict inequality in (1).

## 4. Comparison with the old plateau obstruction

In mass-one coordinates before trace rescaling, take
\[
 J=\operatorname{diag}(1,L,1),\qquad
 e=(\sqrt{1-\delta},\sqrt{\delta},0),\qquad
 \delta=(3+(\log L)^{-3})/L
\]
with L large. Then \(p=1-O(1/L)\), \(k=O(1/L)\),
\(\Lambda=jp=4+(\log L)^{-3}+O(1/L)>4\).
The old criterion is impossible. Take \(\beta=p/2\).
Then \(A_*<0,\ B_*=p(\Lambda/4-1)>0\). Here (1) holds for
any fixed implicit bounds \(1/(aI_0)=O(1)\) and
\(R_*=O(\log L)\), when L is sufficiently large. Indeed
\(r_{R_*}\le 1/p+k R_*\) makes \(D_*\to1/2\), and
\(C_*/a=O(\log L)\). Thus the left side of (1) is
\(O((\log L)^{-2})\) and the right side is at least
a positive constant times \(1/\log L\).

These orders are realized by the comparison ellipsoids. They have
\(I_0=|E_J|d_0\) and
\[
 w(s)=\frac{p_s}{2 |E_{J_s}|}
      \asymp (1+s)^{-2}(L+s)^{-1/2}.
\]
Integrate from zero and use the first moment of w, splitting at L.
This also gives a stronger comparison in the actual profile test.
For \(\delta=(3+\epsilon)/L\) with any sufficiently small
**fixed** positive \(\epsilon\), the ellipsoid profiles have
\(W(u)\gtrsim a\min(1,u)\) and \(\sup d^2w\lesssim a\).
Applying (4) and the last estimate of §3 with this sharper
constant gives strict negativity for all u, uniformly in large L.

This is a strict extension at the level of input tests, including
realizable data. It is not a construction of a nonellipsoidal
solution in either regime. Neither auxiliary bound has been proved
uniformly for arbitrary nonellipsoidal first-law candidates.

## 5. General multiplier form for discovery

Here is a larger test space that can be searched without
sampling interior field residuals. Take any smooth real b with
\(b(0)=0\), initially with bounded derivative and affine tail,
and any bounded nonnegative nondecreasing \(\alpha(s)\).
Use \(\zeta=\alpha(s)d_s w(s)\). The same sign (2) holds with
the extra weight \(\alpha\), because integration of the derivative
of the constrained variance in **inward** t gives a nonnegative
term against the nonincreasing weight. Approximation or Stieltjes
integration gives this for jumps. Put
\[
   a_s=(1+b)v_s+(\zeta-\dot b)e,\qquad
   \eta_s=b e-\dot b J_s e.
\]
Then \((a_s-v_s-\zeta e)=B_s\eta_s\),
\(\dot\eta_s=-\ddot b J_s e\). Consequently
\(\int\eta_s\cdot\dot f_s=0\) by the constraint
\(e^\top J_s f_s=0\) and the endpoints. The same lower bound
works with the coefficient of \(Q-m\) and the kernel replaced by
\[
 \begin{aligned}
 H&=6 b|v|^2-6\dot b p_s+4\zeta p_s,\\
 g&=|a_s|^2-H\\
  &=2(b p_s)^{\displaystyle\cdot}
      +(1-b)^2|v_{s,h}|^2
      +(\zeta-\dot b-(1-b)p_s)^2 .                             \tag{6}
 \end{aligned}
\]
For affine tails one should group terms before integrating.
Then \(\eta\) is constant in the tail, \(B_s\eta=O(1/s)\),
and \(\zeta\in L^2\). Choosing \(b=-\beta s\) gives (3).

One sufficient test is \(H>0\) a.e. and a strictly negative
primitive of g on every initial interval. The proof is that of
(3). This strategy, even with **arbitrary** \(\zeta\) and
discarding the constraint on H in the search, has an intrinsic
limitation. Nonpositivity of the primitive would force
\[
       M(s):=-b(s)p_s\ \ge\
           Z(s):=\tfrac12\int_0^s|\ell_r|^2(p_r+M(r))^2 dr .
\]
For nonzero q and \(s>0\), \(Z(s)>0\) and
\(Z' >|\ell_s|^2Z^2/2\). Integrating the reciprocal from s to
infinity and using \(M\ge0\) gives
\[
 \boxed{\qquad
      (q^\top H_s^{-1}q)\int_0^s |v_{r,h}|^2\,dr < 4
                        \qquad (s>0) .\qquad}                    \tag{7}
\]
Here \(H_s=J_{hh}+s\,\mathrm{Id}\) as before, distinct from H
in (6). The two factors are respectively
\(\int_s^\infty|\ell_r|^2dr\) and at most \(2 Z(s)\).
For inertia eigenvalues \(1,L\) in the active plane with equal
squared projections, take \(s=1\). The first factor is
\((L-1)^2/(2(L+3))\), the second is
\[
       \int_0^1\frac{(L-1)^2}{4(1+r)^2(L+r)^2}dr
                   \ \ge\ \frac{(L-1)^2}{8(L+1)^2}.
\]
At \(L=128\) the product of the lower bounds already exceeds
four, and both bounds increase thereafter. Even exact ellipsoids
in these orientations fail this necessary test of the multiplier
scheme. It would be wasteful to run a large search aimed at an
all-inertia result in this family. A new input could use the
discarded positive gradient variance or restrictions on the
realizable stopped fields.

[Exact coefficient matching](../numerics/symbolic_checks/coupling_check.py) recovered the
coefficients \(2,1,1\) of (6), checked the constant multiplier,
the secant identity and the rational lower bound at 128. It also
checks the bulk cancellation and the moving cap derivative.
See the [run log](../numerics/symbolic_checks/coupling_check.log). Those are algebra checks,
separate from the analytic use of the variance and the admissible
field class.
