> **Release v0.3.0 note.** Candidate proof note: linear estimate behind the exterior escape.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# Direct passage of the linear exterior estimate to Lipschitz bodies

30 December 2026. This is an extension of the principal's
linear gap estimate. It
uses the [vertical lemma](vertical_first_law.md)
under its original Lipschitz hypotheses, and the
geometric estimate, Section 1. It does not use an
upgrade of the boundary class. The key point is that the differential
inequality on a high superlevel persists at a boundary blowup, and
an equality case there has a prescribed distributional jump.

## 1. Claims

Take a bounded connected Lipschitz body \(\Omega\) as in the
problem, write \(\chi=\mathbf1_\Omega\), and take
the volume centroid as origin. Let \(\mathcal H\) be the biharmonic
potential, \(N=\Delta\mathcal H\) the Newtonian potential, and
\(e\) the distinguished direction. In the first assertion suppose
only the two scalar interior laws
\[
          N_e=A\cdot X,\qquad \mathcal H_{eee}=B\cdot X .
\]
With the notation
\[
 V=A\cdot X-N_e,\quad W=B\cdot X-\mathcal H_{eee},\quad
 g=\nabla V,\quad P=e\cdot g,\quad q=P-|g|^2,\quad
 \delta={\rm dist}(X,\bar\Omega)
\]
there is a universal \(C\) such that in the open exterior
\[
 R=W-PV:\qquad |\nabla R|+|R|/\delta\le Cq .                     \tag{1}
\]
In the second assertion suppose the two full interior laws,
\(N_e=A\cdot X,\ \mathcal H_{ee}-cN=Q\) with \(Q\) quadratic.
At every tilt and every \(c\in\mathbb R\), with
\(\Phi=Q-\mathcal H_{ee}+cN,\ U=\Phi-V^2/2\),
\[
                  |D^2U|+|\nabla U|/\delta\le C(q+|c|).          \tag{2}
\]
The second scalar law follows by differentiating the second full
law and using the first. Centering removes the constants from
the affine derivatives by oddness of the kernels. The determinant
consequence in the principal note then applies on the open exterior
with the same universal large shift.

## 2. Whole-space equations and individual bounds

The vertical lemma gives a globally Lipschitz \(V\) with \(V=0\)
on \(\bar\Omega\), \(|g|^2\le P\le1\), and \(q>0\) in the open
exterior. On \(\Omega\), \(g=P=q=0\). Globally
\[
 \Delta V=-\partial_e\chi,\qquad
 \Delta(V^2/2)=|g|^2,\qquad \Delta W=\partial_e P .
\]
For the middle identity use the product rule with the surface
measure \(-\partial_e\chi\), which is multiplied by the continuous
zero trace of \(V\). Equivalently test the equation for \(V\)
with \(V\) times a smooth compactly supported function by first
mollifying this Lipschitz test, uniformly and in local \(H^1\).
In the full case \(\Delta Q=A\cdot e-c\) by restriction to the
interior, hence \(\Delta\Phi=P-c(1-\chi)\).

Consequently in either case the following exact global equation
holds:
\[
  \Delta f=\partial_a\{q-c_*(1-\chi)\},\qquad f=0\text{ on }\Omega,
  \qquad
  \begin{cases}
     f=R,\quad a=e,\quad c_*=0,\\
     f=\partial_a U,\quad |a|=1,\quad c_*=c .
  \end{cases}                                                  \tag{3}
\]
In the scalar case use \(PV=\partial_e(V^2/2)\).
These identities require no assertion about pointwise traces of
the Hessians of the potentials.

We next verify that \(f\) is globally Lipschitz for each individual
body. Uniformity across bodies is not needed here. The components of
\(\nabla W\) and \(D^2\Phi\) have bounded mean oscillation on
balls, by the same elementary argument as in the vertical lemma.
In detail, the nonconstant terms are convolutions of \(\chi\)
with second derivatives of the Newtonian kernel or fourth
derivatives of the biharmonic kernel. The Fourier multipliers
are bounded, and off the pole the derivative of either order-zero
kernel is \(O(|X|^{-4})\). On a ball split the source at twice
the radius, use the \(L^2\) estimate on the near part, and sum
the oscillation of the far part over doubling annuli. This bounds
the mean oscillation. All derivatives used here are the distributional
ones represented by the multiplier fields. Equivalently one may
use the explicit fundamental solutions, since these derivative
operators have the stated multiplier by differentiation.

Both indicated tensors vanish a.e. inside the body. At an exterior
point \(X\) near the boundary, the ball \(B(X,2\delta)\) has an
interior fraction bounded below by a positive constant for this
body. Thus its mean absolute values of those tensors are bounded.
This also bounds their mean absolute values on \(B(X,\delta/2)\).
For a component \(T\) of the tensors in the exterior,
\(|\Delta T|\le C/\delta^2\) throughout this smaller ball, because
the Laplacians are components of \(D^2P\), and \(P\) is harmonic
and bounded there. Therefore \(T(X)\) is bounded too, by the ball
mean inequality with a quadratic barrier. Away from the boundary
use interior smoothness and the differentiated far expansions.
It follows that \(W,\nabla\Phi\) have Lipschitz representatives
vanishing on \(\bar\Omega\).

Finally \(Vg\) extends by zero to a globally Lipschitz field. It
has zero continuous trace, and its derivative off the body is
bounded by \(|g|^2+|V||D^2V|\le C\) from \(|V|\le\delta\)
and the interior harmonic estimate for \(g\). For segments meeting
the body use the first and last contact as in the geometric lemma.
This also applies to \(VP\), proving the claim for \(f\).

## 3. High superlevel in the open exterior

Put \(d=q+\eta\) with \(\eta>|c_*|\), and
\(M=\sup_E |\nabla f|/d\) on \(E=\mathbb R^3\setminus\bar\Omega\).
This is finite by Section 2. The far bounds of the principal note
remain valid: the gradient at infinity is
\(({\rm Cov}(t\theta)-c_*\mathbb E[\theta\theta^\top])a\)
under its Fourier probability, \(t=e\cdot\theta\), so its norm is
at most \(q_\infty+|c_*|\). This uses the averages of the constant
interior derivatives and Parseval, independent of boundary regularity.

For fixed \(x\in E\) the harmonic majorant
\[
 h_x(y)=\eta+P(y)-2g(x)\cdot g(y)+|g(x)|^2
        =d(y)+|g(y)-g(x)|^2
\]
is constant plus a derivative of \(V\), hence has zero sphere flux.
It has lower bound \(\eta\); \(f/h_x\) has zero continuous trace.
The two suprema in the geometric lemma are finite: the first is
at most \(M\), and for the other use \(f=O_\Omega(\delta)\)
and \(\delta|\nabla h_x|\le3h_x\) by positivity and the ball
mean formula. By the lemma \(|\nabla(f/h_x)|\le C M\).
Integrate to a nearest boundary point to get
\[
                       |f(x)|\le C M\delta(x)d(x).
\]
Thus every open-exterior estimate in Sections "Derivative bounds"
and "Test on the high superlevel" of the principal note is valid.
Specifically write
\[
 H=D^2V,\quad L^2=|\nabla d|^2/d^2+|H|^2/d,\qquad
 \mathcal B=d^{-2}(|\nabla f|^2-fd_a+\alpha f^2 L^2).
\]
If \(M\) is unbounded over the examples, take \(\alpha\downarrow0\)
and examples with \(M\ge\alpha^{-3}\), with \(\alpha\) here an
auxiliary parameter. For each sufficiently advanced example
the supremum of \(\mathcal B\) is finite, greater than \(M^2/2\),
and on the open set \(\mathcal B>M^2/2\) one has
\[
 \Delta\mathcal B+C L|\nabla\mathcal B|\ge c_0 M^2 L^2,
                       \qquad c_0>0 .                           \tag{4}
\]
The supremum cannot escape to infinity, where the upper bound is
one. Nor can it be attained in \(E\), since the strong maximum
principle would make its set of maximizers open as well as closed
in the connected exterior.

## 4. A supremum at a nonsmooth face

Fix **one** sufficiently advanced example and fix \(\eta,\alpha,M\)
for it. Let \(x_j\) maximize \(\mathcal B\) in the limit. After
a subsequence it approaches a boundary point. Choose nearest
points \(y_j\in\partial\Omega\), and write \(r_j=|x_j-y_j|\to0\).
In coordinates \(X=y_j+r_j z\) set
\[
      V_j(z)=V(X)/r_j,\qquad f_j(z)=f(X)/r_j,\qquad
      \chi_j(z)=\chi(X).
\]
In a fixed Lipschitz chart near the cluster point, a subsequence
of the scaled graphs converges locally uniformly to an entire
Lipschitz graph. The indicators converge in \(L^1_{\rm loc}\)
to the indicator \(\chi_*\) of one side. Let \(E_*\) be the
opposite open side. Both sides are connected and every compact
subset of either is eventually in the corresponding open side.
A subsequence of \((x_j-y_j)/r_j\) converges to \(z_*\in E_*\)
at distance one from the graph.

Both \(V_j,f_j\) have fixed Lipschitz bounds and value zero
at zero, and converge locally uniformly along a subsequence to
\(V_*,f_*\) vanishing on the closed inner side. Convergence is
smooth on compact subsets of \(E_*\) by harmonic interior
regularity for \(V_j\) and then the interior equation (3)
for \(f_j\). Thus \(g_j=\nabla V_j\) converges a.e. throughout
space to \(g_*=\nabla V_*\) and is bounded by one. The same
conclusion holds for \(q_j\to q_*\) with the corresponding
nonlinear formula, using the nullity of the limiting graph.
Equation (3) passes in distributions to
\[
        \Delta f_*=\partial_a\{q_*-c_*(1-\chi_*)\}.             \tag{5}
\]
No weak convergence of a nonlinear product is used here.

The quantity \(\mathcal B\) above is unchanged under this dilation:
\(d_j(z)=d(X),\ L_j(z)=r_j L(X)\). Consequently the limiting
\(\mathcal B_*\) attains the original supremum at \(z_*\).
Inequality (4) scales with the common factor \(r_j^2\) and
passes on every compact subset of its strict limiting superlevel.
By the strong maximum principle the set where \(\mathcal B_*\)
equals this supremum is open as well as closed in \(E_*\).
Thus \(\mathcal B_*\) is constant throughout \(E_*\), and
(4) forces \(L_*=0\) there. In particular \(g_*\) is constant,
and \(q_*\) is a nonnegative constant \(q_o\) on \(E_*\).

Hence \(f_*\) is harmonic there with
\(|\nabla f_*|^2=(q_o+\eta)^2\mathcal B_*\) constant. The
Bochner identity forces \(f_*\) affine there. Write \(p_o\)
for its exterior gradient. Since \(f_*\) is continuous and zero
on the inner side,
\(\nabla f_*=p_o(1-\chi_*)\) distributionally. By (5), at
surface-almost every point of the graph with outward unit normal
\(n\) of the inner side,
\[
             p_o\cdot n=(q_o-c_*)a\cdot n .
\]
The vanishing trace of the exterior affine function also makes
\(p_o\) normal to the graph a.e. Hence
\(|p_o|\le q_o+|c_*|\le q_o+\eta\), giving
\(\mathcal B_*\le1\). This contradicts the strict high
superlevel.

It follows that \(M\) has a universal bound. The estimate for
\(f/\delta\) in Section 3 and passage to \(\eta\downarrow |c_*|\)
give (1) and (2), taking three coordinate directions for (2).
No chart bound survives in these estimates; the boundary
blowup took place on one fixed example **after** the interior
differential inequality was obtained. This avoids a uniform
Lipschitz hypothesis across a family of examples.
