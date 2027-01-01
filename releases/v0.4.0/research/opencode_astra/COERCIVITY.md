# Coercivity and an opening across zero

31 December 2026. Astra branch. This is a consequence of [the stopped-field calculation](SKEW_NESTED.md), including its strict finite certificate. The extension to positive parameters also depends on the project's [global bridge](../../../v0.3.0/proofs/global_bridge.md) and [isolation through zero](../../../v0.3.0/notes/through_zero_inputs.md). It has the same domain and physical hypotheses as those notes. The neighborhood and positive interval are not effective here.

## 1. Estimate using only the first law

Use the notation of SKEW_NESTED. In this section take the **left** side defining \(T_S\) in (3), without assuming the chord formula for its value. Suppose for constants \(\eta,\kappa,\epsilon>0\) that
\[
  J+C\succeq\eta J,\qquad w_s\ge\kappa |v_s|^2,\qquad
  b^\top(J+J^2/u+C)^{-1}b\le(1-\epsilon)g_u
\]
for all finite s and all positive cutoffs u including infinity. Here \(0<\eta,\epsilon\le1\), \(h>0\). The sign condition on w replaces the sufficient restriction \(\beta j_-\ge h\); the rest of the proof uses only w itself. Set
\[
  H=\int\|L_s\|^2ds+C:[Z,Z],\qquad D=D_Q=2hpQ_0+\int w_s Q_s ds .
\]
Then \(H\ge\eta\int\|L_s\|^2ds\) by \(J:[Z,Z]\le\int\|L_s\|^2ds\). Apply the projection estimate (10) to a real multiple of L, scaling Z and its pairing with \(\psi_0\) accordingly, and keeping the tests, D and the matrices fixed. The proof of (10) needs only nesting for this step. Taking the discriminant gives
\[
  |b\cdot m_*|^2\le(1-\epsilon)H D,\qquad
  T_S=H-2b\cdot m_*+D\ge (1-\sqrt{1-\epsilon})(H+D).
\]
The original unscaled endpoint identity (9) is used only in the second formula. In particular
\[
  \boxed{\quad \mathcal E:=\int_0^\infty\|R_s\|^2ds
     \le \frac{2}{\epsilon}\max\{2/\eta,8/\kappa\}\,T_S .\quad}      \tag{1}
\]
Indeed \(R=L-2v\psi\) and \(\int |v|^2 Q\le D/\kappa\). The integrated field formula (4) and the f identities are first-law calculations.

For the table at active ratio at most 21 one can take \(\eta=2/25,\ \kappa=3/50,\ \epsilon=1/1000\). In each pair the normalized off-diagonal absolute value is at most \(\sqrt{0.84}<0.92\), and the bound survives averaging. Also \(\beta j_i-h\ge1/100\) on the active spectrum, so \(w_s=6\sum_i (\beta j_i-h)e_i^2/(j_i+s)^2\) gives the assertion. Thus \(\mathcal E\le (800000/3) T_S\). No uniform support estimate is required for (1).

## 2. Persistence under arbitrary small perturbations of the data

Use the mass-one normalization of the bridge, with volume V, probabilities \(\mu=\chi_\Omega/V\), \(J=\int xx^\top d\mu\), \(\operatorname{tr}(5J)=3\), centroid zero. All matrices in the test now use this J. The correspondences from the unit-density formulas are division of \(J,s,t,a,A_0,U,F,Y,X,\psi\) by V, multiplication of B and v by V, and no change in \(L,R,Z,M,S,h\), with \(\beta\) multiplied by V. The weighted trace, D, H and \(\mathcal E\) are divided by V. Consequently the two laws give
\[
    T_S=2(c/V)\int\frac{y^\top(J+C)y}{n^\top y}\delta(n)\,d\omega(n),
    \qquad y=J^{-1}n .                                           \tag{2}
\]
The directional deficit is still the one for the physical indicator. In this formula \(0\le\delta\le1\).

Fix any positive definite normalized pair \((J,e)\) admitting the strict test in §1, in particular any with active ratio at most 21. Freeze \(S,h,\beta\) in a fixed spatial frame, varying \(C=SJ-JS\) with J. All three inequalities persist with half the respective positive constants on an open neighborhood. Indeed the quotient \(w_s/|v_s|^2\) extends continuously to \(s=\infty\) by replacing \(B_s\) by \((1+s)B_s\) in numerator and denominator. Also \(g_u=2hp+\int_0^u w_s ds\ge2hp>0\); its formula using \(M_u\) is continuous on the compactified interval. The inverse in the cutoff inequality tends uniformly to zero at \(u=0\) locally in positive definite J, by factoring out \(1/u\). Thus continuity on compact parameter intervals applies even near a change of active subspace, or of the spectral split at 3. No continuity of the choice of eigenvectors or table parameters is needed.

## 3. Two-law consequence

For **any compact family** of normalized positive definite pairs admitting these strict tests there are an open neighborhood and \(\epsilon_*>0\) on which \(c\le\epsilon_* V\) implies exact ellipsoidality. In particular some \(\epsilon_0>0\) satisfies
\[
   \boxed{\qquad \operatorname{cond}J\le21+\epsilon_0,\qquad
       c\le\epsilon_0 V\quad\Longrightarrow\quad
       \Omega\text{ is an ellipsoid}.\qquad}                      \tag{3}
\]
Here the condition number in (3) is **full**. The compact-family statement permits inactive eigenvalues outside the certified interval if a separate full compactness bound is available.

Indeed, in case of failure take nonellipsoidal solutions approaching the compact set with \(c/V\le1/n\), passing to a limiting pair in the set. Use the frozen test there. Nonpositive c is excluded directly by (1), (2) and the limiting parabola. For positive c the Rayleigh quotient in (2) is uniformly bounded, so \(\mathcal E=O(c/V)\). The bridge §§2–3 supplies common support and slope bounds and yields
\[
         W_1(\mu,\nu_J)\le C\mathcal E^{1/4}=O((c/V)^{1/4}),
\]
where \(\nu_J\) is the uniform probability on \((5J)^{1/2}B_1\). This contradicts [positive annulus (1)](../../../v0.3.0/notes/positive_annulus.md), with its [core step](../../../v0.3.0/notes/positive_core.md): V is bounded above since a fixed ball holds half the mass by the second moment, so \(c\to0\), and the full covariances stay in a compact positive definite family. This argument requires no lower volume bound. Only convergence in the bridge is needed for the contradiction. The normalized set at full condition at most 21 is compact, and by subsequence compactness bounds \(21+o(1)\) approach this set. This proves (3).

This result does not give a positive c interval independent of the normalized volume. The closed nonpositive theorem does not require any of the local isolation inputs.
