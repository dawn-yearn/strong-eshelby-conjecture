> **Release v0.3.0 note.** Internal note: coordinate energy inequality for a solid.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# A level inequality for coordinate Dirichlet energies

30 December 2026. Independent derivation after the question
[FINITE §14](finite_parameter_pencil.md) about
\(T:A+\operatorname{tr}W^2>2V^2\). The relevant prior ingredients
are the Schur pairings
and the moving coordinate energies.
The level quotient below uses the differences between those energies
and the capacitary second moments. Its consequence for the clamped
system can be proved without first proving the proposed inequality.

## 1. Statement

Let \(K\subset\mathbb R^5\) be a bounded solid of positive volume
with smooth boundary and connected exterior. Let \(u=1\) on \(K\)
be its equilibrium potential, harmonic in the exterior and zero
at infinity. Use the positive Newtonian kernel
\(G(X)=1/(3|\mathbb S^4|\,|X|^3)\), charge \(\mu=-\Delta u\),
mass \(m=\int d\mu\) and origin at the capacitary centroid.
For a fixed orthonormal coordinate system put
\[
 \begin{split}
 P_i&=\int X_i^2\,d\mu,\qquad
 T_i=\tfrac12\iint G(X-Y)(X_i-Y_i)^2\,d\mu(X)d\mu(Y),\\
 C_i&=\min\left\{\int_{\mathbb R^5}|\nabla Z|^2:
               Z\in\dot H^1(\mathbb R^5),\ Z=X_i\ \text{on }K\right\}.
 \end{split}
\]
The constraint means equality a.e. inside the solid. At a smooth
boundary this also fixes the trace. The minimum is attained by the
coordinate inside and its decaying harmonic extension outside.

**Theorem.** For every such coordinate system \(C_i>P_i\), and
\[
                    \boxed{\quad \sum_{i=1}^5
                       \frac{T_i}{C_i-P_i}\ge3 .\quad}            \tag{1}
\]
The inequality is strict for every nonellipsoid. At equality \(K\)
is a centered ellipsoid in the chosen axes. Conversely such
ellipsoids have equality. In particular there is no need for a
hypothesis of convexity, star-shapedness, or simultaneous principal
axes of independently specified tensors.

**Clamped consequence.** Suppose that for a real symmetric matrix
\(Q\succeq0\), scalar \(\lambda\) and constant \(c_0\) one has
\[
 \psi=c_0+\tfrac12 X^\top QX-N_K+\lambda J_K,\qquad
 N_K=-G*\mathbf 1_K,\qquad J_K=-2G*u,\qquad
                         \nabla\psi=0\quad\text{on }\partial K . \tag{2}
\]
Then \(K\) is an ellipsoid. A constant term in the gradient is
automatically zero in the centered frame by the charge pairing
below. No exterior sign of \(\psi\) is required in this implication.
The passage to the original physical laws is conditional on the
aligned [radial lift](radial_lift.md) and the
[clamped reduction](two_contacts.md). In
particular (2) is an extra restriction on the general physical
problem.

## 2. Level identities

For \(0<t\le1\) put \(v=\min(u,t)\), \(K_t=\{u\ge t\}\),
\(V=|K_t|\). At regular levels take \(g=|\nabla u|\),
\(n=-\nabla u/g\) the outer normal, \(D_i=n_i/g\), and
\(d\mu_t=-\Delta v=g\,dS\) on \(\Sigma=\partial K_t\).
At the top use exterior traces. Write \(\langle f,h\rangle=\int fh\,d\mu_t\)
and \(Sf=G*(f\mu_t)\), restricted to \(\Sigma\) in such pairings.
In the level calculations use \(P_i,T_i,C_i\) for the quantities in
§1 with \(\mu_t,K_t\) in place of \(\mu,K\). In particular \(T_i\)
uses the unnormalized charge giving potential \(t\) on \(K_t\).
The mass and centroid are constant across levels by testing
\(-\Delta(u-t)_+\) against constants and coordinates. Similarly
\[
                  P_i(t)=P_i(1)+2\int_t^1 V(r)\,dr .
\]
All charges here are supported on compact surfaces at a regular
level. We have \(S1=t\), \(S\) strictly positive in quadratic form
by the full-space energy of its layer, and
\[
  \langle f,(t-S)f\rangle
      =\tfrac12\iint G(X-Y)(f(X)-f(Y))^2\,d\mu_t(X)d\mu_t(Y).
\]
Here \(t-S\) denotes \(t\,\mathrm{Id}-S\). It is nonnegative with
nullspace exactly the constants. Consequently
\[
  T_i=\langle X_i,(t-S)X_i\rangle>0,\quad
  A_i=\langle D_i,S D_i\rangle,\quad
  W_i=\langle D_i,(t-S)X_i\rangle.
\]

We recall the identities needed from the Schur calculation:
\[
     \langle D_i,X_i\rangle=V,\quad
     \sum_i A_i=V,\quad \sum_i W_i=2tV,\qquad
                           T_i'=2tV-4W_i .                       \tag{3}
\]
Primes refer to increasing \(t\). The first is the divergence
theorem. In the second use \(D_i\mu_t=-\partial_i\mathbf 1_{K_t}\)
and Plancherel. For the last two let \(\mathcal P_i\) be the
multiplier with symbol \(\xi_i^2/|\xi|^2\). The kernel identity
\(G*G=|X|^2G/2\) gives
\[
    \partial_i(-2G*v)=X_i v-SX_i,\qquad
    W_i=2\int_{K_t}\mathcal P_i v .
\]
The symbol of \(X_i^2G/2\) in angular frequency is
\(|\xi|^{-4}-4\xi_i^2|\xi|^{-6}\), hence
\(T_i=\int v^2-4\int v\,\mathcal P_i v\).
One may first mollify the charge. Its potentials converge in
\(L^2\) and the mollified pair kernel is bounded by \(C/|X-Y|\),
integrable against the charge pair. Both differentiated Fourier
symbols are locally integrable in dimension five with vanishing
integration by parts errors at zero. Since \(v'=\mathbf 1_{K_t}\)
in \(L^2\) at exterior levels of zero volume, (3) follows.
In particular the Fourier expression supplies a locally Lipschitz
extension of \(T_i\) through all positive levels up to one.

## 3. The quotient

Let \(Z_i\) be the minimizing extension for \(K_t\) and
\(H_i=\partial_n(X_i-Z_i)\) at the exterior side. The jump gives
\(Z_i=S[H_i/g]\) with trace \(X_i\), hence
\(\int_\Sigma X_i H_i\,dS=C_i\). Define
\[
 z_i=t H_i/g-X_i,\qquad M_i=t^2 C_i-t P_i,\qquad
 N_i=\langle z_i,S z_i\rangle .
\]
Three identities and two positive signs are essential:
\[
 \boxed{\quad
       S z_i=(t-S)X_i,\qquad
       W_i=\langle D_i,S z_i\rangle,\qquad
       N_i=M_i-T_i>0,\quad T_i>0.\quad}                          \tag{4}
\]
For the third identity expand the squared layer norm and use
\(\langle X_i,SX_i\rangle=tP_i-T_i\).
If \(z_i\) were zero, \(X_i\) would be constant on the charge by
the first identity. This is impossible. Notice also
\(\int z_i\,d\mu_t=0\) by \(S1=t\), and
\(\langle z_i,X_i\rangle=M_i/t\).

By Cauchy in the nonnegative form \(t-S\),
\[
 N_i^2=\langle z_i,(t-S)X_i\rangle^2
  \le T_i\,\langle z_i,(t-S)z_i\rangle .
\]
Equivalently
\[
               \boxed{\quad t\int z_i^2\,d\mu_t
                           \ge N_i M_i/T_i .\quad}               \tag{5}
\]
Equality requires \(z_i\) proportional to \(X_i\), since constants
are the only null vectors and both functions are centered.

The exterior Hadamard formula in the present convention is
\[
 C_i'=-\int_\Sigma H_i^2/g\,dS,\qquad
                  M_i'=2tV-\int z_i^2\,d\mu_t .                  \tag{6}
\]
Indeed the outer normal velocity is \(v_n=-1/g\).
The exterior Eulerian derivative of the harmonic extension has
boundary data \(H_i v_n\). In the interior plus exterior energies,
the moving boundary terms are
\((1-|\nabla Z_i^+|^2)v_n\), and the exterior field derivative
contributes \(-2\partial_n Z_i^+ H_i v_n\) by Green's formula.
The sum is \(H_i^2v_n\) since the tangential trace is that of
\(X_i\). For differentiability one can pull back by a smooth
flow supported in a collar of the regular level. The pulled-back
exterior Dirichlet form has uniformly coercive coefficients
smooth in the level parameter, with affine trace data admitting
a smooth compactly supported lifting. Difference quotients in
the weak equation give differentiability in energy and the
usual local boundary regularity gives the indicated Eulerian
trace. The exterior decay gives no far boundary term. Now use
\(P_i'=-2V\) and \(\int_\Sigma X_i H_i=C_i\) in \(M_i'\).
This proves (6) with the negative square indicated.

Put
\[
       \Phi(t)=\sum_i T_i/M_i,\qquad q(t)=\sum_i N_i/M_i^2 .
\]
At a regular level \(0<\Phi<5\). From (3), (5) and (6),
\[
 \begin{aligned}
 \Phi'&=2tV q-4\sum_i W_i/M_i+
                   \sum_i\frac{T_i}{M_i^2}\int z_i^2\,d\mu_t\\
      &\ge 2tV q-4\sqrt{Vq}+(5-\Phi)/t.
 \end{aligned}
\]
Here \(\sum_i W_i/M_i\le\sqrt{Vq}\) is Cauchy for the direct sum
of the five positive layer forms, applied to \(D_i\) and \(z_i/M_i\).
Thus
\[
              \boxed{\quad [t(\Phi-3)]'\ge
                          2(t\sqrt{Vq}-1)^2\ge0.\quad}           \tag{7}
\]
The argument uses only diagonal entries in a frame **fixed**
through all levels. It does not diagonalize moving tensors.

## 4. Critical levels and equality

For strictly star-shaped \(K\) the exterior has no critical levels
because \(-X\cdot\nabla u\) is positive harmonic there by Hopf,
the normal sign and the monopole at infinity. There is also a
short extension to arbitrary smooth solids in §1.

At any positive level retain the Dirichlet minimum definition of
\(C_i\) on \(K_t\). It is finite and nonincreasing by inclusion of
the constraint sets. Use the continuous extensions of \(P_i,T_i\)
from §2. On \([a,1]\), \(a>0\), \(T_i\) has a positive lower bound.
Indeed on regular levels,
\[
 T_i\ge
   \frac{m P_i(1)}{3|\mathbb S^4|\,\operatorname{diam}(K_a)^3}
\]
by centering and the positive pair kernel. The bound extends by
density, since exterior critical values have measure zero by Sard
and the boundary has a smooth regular collar by Hopf.
At any interior critical level the possible values of \(C_i\) lie
between its one-sided limits. Hence \(M_i\ge T_i>0\) everywhere by
(4) and the continuity of \(P_i,T_i\).

The function \(R(t)=t(\Phi(t)-3)\) has only a possible *upward*
singular variation. More explicitly there is \(B_a<\infty\) such
that for \(a\le t_1<t_2\le1\),
\[
                  R(t_2)-R(t_1)\ge-B_a(t_2-t_1).
\]
In fact the nonincrease of \(C_i\) and Lipschitz properties of the
other factors imply \(M_i(t_2)-M_i(t_1)\le C_a(t_2-t_1)\).
The positive uniform lower bound on \(M_i\) and Lipschitz numerators
give the stated estimate. Therefore \(R+B_a t\) is nondecreasing,
and its increments dominate the integral of its a.e. derivative.
By (7) this derivative is at least \(B_a\) a.e., proving that
\(R\) itself is nondecreasing. This proof allows even a possible
jump of the Dirichlet minimum at a critical level.
Since \(0\le\Phi\le5\), \(R(0+)=0\). The top inequality (1)
follows.

Equality at one forces \(R=0\) throughout. At almost every regular
level all inequalities above are equalities. In particular (5)
forces \(z_i\) proportional to \(X_i\) for each \(i\), and the
direct-sum Cauchy step forces \(D_i\) proportional to \(z_i/M_i\)
by a common positive scalar. Consequently \(D_i=(V/P_i)X_i\).
The normal is parallel with positive orientation to the gradient
of \(\sum_i X_i^2/P_i\), so every component is an entire centered
ellipsoid with those axis ratios. Distinct nested components
cannot all have this positive outward orientation. Taking such
levels up to one yields the same conclusion for \(K\), for
instance by the smooth collar. Conversely on an ellipsoid in
its axes \(D_i=(V/P_i)X_i\) at every regular level, and the
ellipsoid single layer maps \(X_i\) to a scalar multiple of
\(X_i\) by differentiation of its quadratic interior Newtonian
potential. Then \(z_i\) is proportional to \(X_i\).
At \(t=1\), \(W_i/V=N_i/M_i\) by (4) and
\(\langle D_i,X_i\rangle=V\). Summing gives equality in (1).

## 5. Direct clamped argument and an exact signed obstruction

At the top choose a fixed eigenbasis of \(Q\), and use the
coordinates above. We need no prior diagonalization of \(P\).
The clamped gradient in (2) gives
\[
             S D_i=Q_i X_i+\lambda (1-S)X_i
                  =Q_i S(X_i+z_i)+\lambda S z_i .
\]
Here \(\partial_i N_K=S D_i\) by the divergence theorem, and
\(\partial_i J_K=(1-S)X_i\) on the face. An added constant in the
gradient must vanish on integration, since \(S1=1\),
\(\int D_i\,d\mu=\int n_i\,dS=0\), and \(\int X_i\,d\mu=0\).
Strict positivity of the layer form yields
\[
            D_i=Q_i X_i+(Q_i+\lambda)z_i .
\]
Pair first with \(X_i\), then with \(S z_i\), to get
\[
       V=Q_iP_i+(Q_i+\lambda)M_i,\qquad
       W_i=Q_iT_i+(Q_i+\lambda)N_i .
\]
By Cauchy in the positive layer form,
\[
     T_i^2=\langle X_i,Sz_i\rangle^2
            \le (P_i-T_i)N_i,\qquad
     B_i:=\frac{P_i N_i}{M_i}-T_i\ge0 .
\]
Thus on any clamped solid there is an exact identity
\[
       \boxed{\quad V(3-\Phi(1))=
         \sum_i(VN_i/M_i-W_i)=\sum_i Q_i B_i .\quad}              \tag{8}
\]
For \(Q\succeq0\) the right side is nonnegative. Inequality (1)
and its equality case prove the clamped consequence. More generally
any clamped nonellipsoid must have \(\sum_i Q_i B_i<0\).
The identity does not divide by \(Q_i+\lambda\).
For \(\lambda>0\) the first pairing also gives
\((Q_i+\lambda)C_i=V+\lambda P_i>0\), so the entries are
strictly above \(-\lambda\).

For example, if \(D_i\) is already proportional to \(X_i\) in an
eigendirection of \(Q\), then \(B_i=0\) for \(\lambda>0\).
Indeed the gradient identity forces \(z_i\) proportional to
\(X_i\). Hence it suffices to have nonnegative \(Q_i\) in the
remaining directions. This applies to the three vertical axes
of the physical aligned lift with
\(n_i/g=aX_i\). In that class the horizontal block of \(Q\)
being positive semidefinite suffices, regardless of the vertical
entry. The same result covers \(\lambda<0\) on the vertical block
whenever \(Q_i+\lambda\ne0\). This last statement alone gives
no information on signs of the horizontal entries.

## 6. The pressure-free tensor inequality

At the top let \(A,W,T\) be the full tensors of
[FINITE §14](finite_parameter_pencil.md). For the inequality choose
a fixed eigenbasis of the top \(T\). The potential formulas make
\(W\) symmetric. Cauchy in \(S\) gives \(W_i^2\le A_i N_i\).
Using (1) in this frame, and writing \(V=|K|\), gives
\[
 \begin{aligned}
 T:A+\operatorname{tr}(W^2)
 &\ge \sum_i (T_i A_i+W_i^2)
     \ge\sum_i W_i^2 M_i/N_i\\
 &\ge 2V\sum_iW_i-V^2\sum_iN_i/M_i
     =V^2(\Phi(1)-1)\ \ge\ 2V^2 .
 \end{aligned}
\]
The last square completion uses
\(\sum_i W_i=2V,\ \sum_i N_i/M_i=5-\Phi(1)\).
Thus the inequality is strict on every nonellipsoid. Ellipsoids
have equality by taking their axes as the common diagonal frame,
using \(D_i,z_i\) proportional to \(X_i\) and \(W_i/V=N_i/M_i\).
The new step applies even in the absence of angular order. The
sign in (8) already gives the required implication for (2)
without a tensor commutativity argument.
