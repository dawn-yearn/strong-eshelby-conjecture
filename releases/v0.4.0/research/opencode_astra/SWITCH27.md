# Using the intermediate constraint: a uniform active ratio of 27

31 December 2026. Independent Astra branch, candidate theorem pending external review. The proof uses [SKEW_NESTED](SKEW_NESTED.md) §§2–3 and the projection construction in §4, with a new multiplier. It does not need the ratio-21 table. The exact algebra verifier is [check_switch27.js](src/check_switch27.js). Dependencies of the further open-set conclusion are in [COERCIVITY](COERCIVITY.md).

## 1. Result and main change

Under the [original hypotheses](../../GOAL.md) in the repeated eigenstress case, let \(e\) be the loading axis and \(J\) the centered volume second moment matrix. Denote by \(j_-,j_+\) the least and greatest eigenvalues among the eigenspaces where e has nonzero projection. Then
\[
     \boxed{\qquad c\le0,\qquad j_+/j_-\le27
                  \quad\Longrightarrow\quad\Omega\text{ is an ellipsoid}.\qquad}       \tag{1}
\]
In probability normalization \(\mu=\chi_\Omega/V,\ J=\operatorname{Cov}\mu,\ \operatorname{tr}(5J)=3\) there is also a constant \(\delta>0\) such that
\[
     \boxed{\qquad c\le\delta V,\qquad \operatorname{cond}J\le27+\delta
                  \quad\Longrightarrow\quad\Omega\text{ is an ellipsoid}.\qquad}       \tag{2}
\]
The condition in (2) uses all eigenvalues. The normalized volume V may be very small; no positive uniform interval in c alone is obtained. Both claims allow arbitrary tilt and triaxial inertia. Neither covers the unrestricted conjecture.

The constrained vector \(f_s\) satisfies \((J_se)\cdot f_s=0\) at **each** outward time s. Using it at one extra time lets the endpoint multiplier adapt to the cutoff u. The required cost is the variance of that multiplier in a precise matrix metric. It is scalar, independent of the eigenvalues and the tilt. This permits the same spectral averaging argument as before. Earlier [variance multipliers](../../../v0.3.0/proofs/variance_certificate.md) also use the moving constraint; here it is essential to keep the skew term coupling different times.

## 2. The one-jump criterion

Use the notation and conventions of SKEW_NESTED §§2–3. In particular, \(B_s=(J+s\mathrm{Id})^{-1},\ v_s=B_s e,\ p=e^\top v_0,\ L_s=R_s+2v_s\psi_s,\ Q_s=\|\psi_s\|^2,\ Z=\int B_sL_s ds,\ C=SJ-JS\) for a real skew matrix S. Let \(k=e-2JSv_0\), and set
\[
  H=\int_0^\infty\|L_s\|^2 ds+C:[Z,Z],\qquad l_s=[L_s,\psi_0]=[L_s,\psi_s].
\]
The first-law inputs from the [static calculation](../../../v0.3.0/proofs/sector_audit.md) §§2–3 and the integrated identity are
\[
 \begin{gathered}
   T_S= H-2\int_0^\infty (B_s k)\cdot l_s ds,\qquad
   B_s l_s=\dot f_s+3 B_s^2 e Q_s,\\
   f_\infty=0,\quad (J_s e)\cdot f_s=0,\qquad e\cdot f_0=pQ_0 .
 \end{gathered}                                                    \tag{3}
\]
The two-law upper bound is SKEW_NESTED (3). To use (3) here, fix positive \(h,\beta,\tau\), a scalar \(\lambda\), and put
\[
   \alpha_s=\beta Je-he-\lambda\mathbf1_{s\ge\tau}J_\tau e,\qquad
   b_s=k+\alpha_s,\qquad w_s=6\alpha_s^\top B_s^2 e .
\]
Then
\[
 D=2hpQ_0+\int_0^\infty w_s Q_s ds=2\int_0^\infty(B_s\alpha_s)\cdot l_s ds,
 \qquad T_S=H-2\int_0^\infty(B_sb_s)\cdot l_s ds+D .              \tag{4}
\]
Indeed the extra endpoint at \(\tau\) contributes \(2\lambda(J_\tau e)\cdot f_\tau=0\). The integration uses local absolute continuity of f and integrability of its derivative by (3), Cauchy and bounded Q.

At a cutoff \(0<u\le\infty\), set
\[
  z=1/u,\quad v=(1-\tau z)_+,\quad m=\beta-\lambda v,
  \quad \bar b=k+mJe-he,\quad M_u=B_0-B_u,
  \quad g_u=2hp+6(mJe-he)^\top M_u e .
\]
Here v without a subscript is scalar. Suppose that, for \(0<\eta,\epsilon\le1,\ \kappa>0\),
\[
 \begin{gathered}
      J+C\succeq\eta J,\qquad w_s\ge\kappa |v_s|^2,\\
      \boxed{\quad \bar b^\top(J+zJ^2+C)^{-1}\bar b+
               \lambda^2\tau v\le(1-\epsilon)g_u\quad}            \tag{5}
 \end{gathered}
\]
for all s and u respectively. Then the first law gives
\[
      T_S\ge (\epsilon/2)(H+D),\qquad
      \int\|R_s\|^2ds\le(2/\epsilon)\max(2/\eta,8/\kappa)T_S .    \tag{6}
\]

To prove the test observe first that
\[
 \int_0^u B_s^2 b_s ds=M_u\bar b,\qquad g_u=2hp+\int_0^u w_s ds,
 \qquad \int_0^u |B_s(b_s-\bar b)|^2 ds=\lambda^2\tau v.          \tag{7}
\]
For \(u>\tau\), use \((B_\tau-B_u)J_\tau=v M_uJ\). For the variance, the matrix to contract with \(\lambda^2 ee^\top\) is
\[
 J_\tau (B_\tau-B_u)J_\tau-v^2 J M_u J
   =v M_uJ(J_\tau-vJ)=\tau v\,\mathrm{Id} .
\]
The other case has v zero and no jump. All formulas extend to infinity.

Take the finite orthogonal projections \(E_i\) of SKEW_NESTED §4, with cutoff \(u=s_i\) and \(E_i L_s=0\) for \(s\ge u\) at finite cutoffs. Write \(Z_i=E_i Z,\ \xi_i=E_i\psi_0\). In \(L^2([0,u];(\dot H^1)^3)\) decompose
\[
 E_i L_s=B_s M_u^{-1} Z_i+U_{i,s},\qquad \int_0^u B_s U_{i,s}\,ds=0 .
\]
The two terms are orthogonal, as are \(B_s\bar b\,\xi_i\) and \(B_s(b_s-\bar b)\xi_i\), with the same splitting into the range of constant vectors of fields multiplied by \(B_s\) and its orthogonal complement. Thus the contribution to \(H-2\int (B_sb_s)\cdot l_s\) is bounded below by
\[
 -(\bar b^\top(M_u^{-1}+C)^{-1}\bar b+\lambda^2\tau v)\|\xi_i\|^2 .
\]
This is completing the square separately in \(Z_i\) and \(U_i\), using (7). Summing, \(\sum_i g_{s_i}\|\xi_i\|^2\) has limsup at most D under refinement, exactly as in SKEW_NESTED (10), since w is integrable and nonnegative. The same estimate holds for every scalar multiple of L in the quadratic and linear terms, keeping D fixed. The discriminant gives \(|\int(B_s b_s)\cdot l_s ds|^2\le (1-\epsilon)HD\). Equation (4) and [the coercivity argument](COERCIVITY.md) §1 yield (6).

## 3. Pair data and spectral lift

Normalize \(j_-=1\). To undo the normalization multiply \(\tau\) by \(j_-\), divide \(\beta,\lambda\) by \(j_-\), and keep \(S,h\) fixed. Both sides of the cutoff test then scale by \(1/j_-\). Split the active eigenvalues into \([1,7]\) and \((7,27]\), let d be the sum of squared components of e in the upper group, and put \(c_-=1-d\). In this section use a and b for a lower and upper eigenvalue. Fix \(\tau=5\). Interpolate linearly in d with **every entry divided by 1000**:

| d | \(\beta\) | h | \(r_0\) | \(\lambda\) |
|---:|---:|---:|---:|---:|
|0|350|30|300|10|
|300|288|15|320|50|
|500|256|15|310|66|
|600|244|30|337|72|
|700|231|32|346|81|
|750|222|48|369|85|
|800|212|90|400|84|
|850|201|130|438|81|
|900|170|160|530|68|
|1000|136|110|550|50|

For lower i and upper j take \(S_{ij}=-r e_i e_j,\ r=r_0(b-a)/26\), reversing by skew symmetry and setting all other entries to zero. Define
\[
 \begin{gathered}
 A=1+az,\quad F=1+bz,\quad
 X=1+ma-h+2rd\,a/b,\qquad Y=1+mb-h-2r c_- b/a,\\
 G=2h(c_-/a+d/b)+6c_-(m-h/a)/A+6d(m-h/b)/F,\\
 D_2=abAF-c_-d r^2(b-a)^2,\qquad
 N=c_-bFX^2+daAY^2+2c_-d r(b-a)XY .
 \end{gathered}                                                   \tag{8}
\]
For a pair the left side in (5) is \(N/D_2+5\lambda^2v\), and \(g_u=G\). We claim (5) with
\[
              \eta=1/20,\qquad \kappa=1/1000,\qquad \epsilon=1/1000 .
\]
First \(c_-d r^2(b-a)^2/(ab)\le c_-d r_0^2\,26^2/27<9/10\). On each table segment take the larger endpoint value of \(r_0\) and the largest \(d(1-d)\), attained at an endpoint since 1/2 is a knot. Thus the normalized off-diagonal magnitude is below \(\sqrt{0.9}<0.95\).

Before the jump \(\beta-h\ge2/1000\). After the jump \(w_s/(6|v_s|^2)\) is the weighted average of \((\beta-\lambda)j-h-5\lambda\) with weights proportional to \(e_i^2/(j_i+s)^2\). It is nondecreasing since \(\beta>\lambda\) and the weight ratio at two increasing times is increasing in j (or differentiate and use nonnegative covariance). At \(s=5\),
\[
     w_5/6=c_- f(a)+d f(b)>1/200000,\qquad
     f(x)=\frac{(\beta-\lambda)x-h-5\lambda}{(x+5)^2} .
\]
Indeed f has at most one stationary point, a maximum, so only the four endpoint pairs need checking. For each pair the expression minus the lower bound is quadratic in the interpolation parameter. Check the two endpoints and the sum of the two cross evaluations, bilinearly mixing the weights at one endpoint and parameters at the other; these are precisely the coefficients in the basis \((1-t)^2,t(1-t),t^2\). Since \(|v_5|^2\le1/36\), the stated \(\kappa\) follows. These finite comparisons are included in `auxiliary` in the script.

Finally §4 verifies \(N+5\lambda^2vD_2<(999/1000)G D_2\). To lift, draw the two eigenvalues independently within their groups using weights proportional to \(e_i^2\). For any test vector x use the two coordinates \(\sqrt{c_-}x_i/e_i,\sqrt d x_j/e_j\) in the dual quadratic inequality, exactly as in SKEW_NESTED §5. The linear term averages to \(2\bar b\cdot x\), the quadratic term to \(x^\top(J+zJ^2+C)x\), and G to \(g_u\). The variance \(5\lambda^2v\) is common to every pair. Both lower bounds on the metric and w survive averaging. As before, use a dummy eigenvalue with zero coordinate in an empty group and extend by zero skew on inactive coordinates. This proves (5) in the full dimension.

## 4. Exact finite verification

Set \(S_0=1000, K=26\). The polynomial used is
\[
 K^3 S_0^7 abAF\{999GD_2-1000N-5000\lambda^2 v D_2\} .           \tag{9}
\]
On each segment take \(t\in[0,1]\) as its linear interpolation coordinate. Use separate polynomials \(v=1-5z\) on \([0,1/5]\) and \(v=0\) on \([1/5,\infty)\). In `val` the variables `m,X,Y,g,det` equal \(S_0m, KS_0^2 bX, KS_0^2 aY, S_0^2 abAFG, K^2 S_0^4D_2\), respectively. The degrees in \((a,b,t)\) are at most \((7,7,7)\): `X,Y,g` have separate degrees at most two there, `det` at most four, and the cross term contains the extra factor \(c_-d r_0\). In z the degree is at most five on the first interval (`X,Y` are affine) and four on the second. Thus the integer interpolation in [the verifier](src/check_switch27.js) recovers the entire cleared polynomial. It uses the factorial-scaled projective transformation proved in SKEW_NESTED §6 on the first three intervals \([1,7],[7,27],[0,1]\) and the successive z intervals with endpoints
\[
       0,\ 1/40,\ 1/12,\ 1/8,\ 1/6,\ 1/5,\ 1/3,\ 1/2,\ 2/3,\ 1,\ \infty .
\]
All \(9\cdot 8^3(5\cdot 6+5\cdot5)=253440\) integer coefficients are strictly positive. Node replay from the branch directory: `node src/check_switch27.js`, minimum **321121026653525583593472000000000000000000**. This proves the algebraic inequality including endpoints, subject to the specified elementary arithmetic check. The script tests the two auxiliary bounds separately.

## 5. Conclusion

Equation (6) now gives \(\int\|R_s\|^2ds\le16000000 T_S\). The two laws with \(c\le0\) force \(T_S\le0\), so the limiting parabola in [oblique_flow §4](../../../v0.3.0/proofs/flow_square.md) gives (1), including equality as open sets. For (2) use [COERCIVITY §§2–3](COERCIVITY.md) with the new test. In converting to probability normalization also divide \(\tau\) by V and multiply \(\lambda\) by V. Then freeze both in the neighborhood argument. The formulas for \(v,m,g_u\) are continuous across the cutoff \(u=\tau\), and for the inequality on w one uses the two closed s ranges separately, including both one-sided values at the jump. The same compactness proof applies. In particular no positive-side isolation input enters (1).
