# Two scalar boundary traces detect all nonquadratic analytic bodies

1 January 2027. Principal. Here is a rigidity criterion involving
two quartics, extracted from the [exterior ideal](README.md).
The criterion is exact. The implication from the field equations
to the extra trace identities remains open.

## 1. Statement

Assume the two potential laws on a bounded connected body in the
[original problem](../../../GOAL.md), with real analytic boundary.
Use \(e=e_3\) and \(-1<c<1/2\). At nonzero c one can use the project
proof of [boundary flatness](../../../../v0.3.0/notes/boundary_flatness.md)
and [analyticity](../../../../v0.3.0/notes/analytic_boundary.md)
if those inputs are accepted. At zero c the project has a separate
candidate bootstrap to analyticity (working reference not included: research/20261227_global_obstacle/UNIAXIAL_ANALYTIC.md).
The theorem as stated here takes analyticity as a hypothesis.
[The local continuation theorem](patch.md) avoids global boundary
regularity if the tested patch satisfies the rank condition.
No geometric axis or convexity is assumed.

Use [the cubic pair](../cubic/pair.md) \(X=D^2 N_e\),
\(B=2D^3(H_{ee}-cN)-{\mathscr E}D^3N\) on the exterior, in
[spin coordinates](../cubic/mixed.md) using \(h_\pm=e_1\pm i e_2\).
Write
\[
 U=(X_{-2},\ldots,X_2,B_{-3},\ldots,B_3).
\]
Let \(Q_m\), for \(m=0,1\), be the integer polynomials in
[quartic.json](quartic.json). Entry \([I,[r,s,w]]\) of list m means
\((r+s c+w c^2)\prod_{i\in I} U_i\) with zero-based indices.
Under rotation of the physical data by angle \(\theta\) around e,
\(Q_m\) acquires the factor \(\exp(i m\theta)\).
Index reversal negates \(Q_0\), so it is imaginary on real data.
With the exterior unit normal n write \(n_-=n_1-i n_2\).

**Theorem.** Both \(Q_0,Q_1\) vanish on the exterior trace. The
following condition is equivalent to the body being an ellipsoid.
On a nonempty relatively open boundary patch the two real functions
\[
       \frac1i\partial_n Q_0,\qquad
       2\operatorname{Re}(n_-\,\partial_n Q_1)                     \tag{1}
\]
vanish. Here the derivatives use the exterior fields and fixed
Cartesian spin frame, differentiating the polynomials before taking
the trace. It suffices that their common zero set have positive
surface area on a component. No derivative of a moving frame is
required.

## 2. Exact algebra

The chart of [the pair](../cubic/pair.md) uses
\(n=(z,0,t)\), \(z^2+t^2=1\), tangent basis
\(g=(t,0,-z), j=(0,1,0)\), matrix
\(S=\left(\begin{smallmatrix}a&if\\if&b\end{smallmatrix}\right)\)
and extra variable \(\ell\). A physical off-diagonal entry is real,
so f then lies on the imaginary axis. This convention is convenient
for integer polynomials. [quartic.py](quartic.py) reconstructs both
coefficient lists using exact finite field samples at three primes.
For independence it verifies the polynomial identities for
*all* \(a,b,f,t,z,\ell,c\) by substitution over the integers modulo
\(t^2+z^2-1\). See [output](quartic.log).
No rank inference from finite samples or interpolation degree
assumption is used for this conclusion. Weight and index reversal
are checked directly. Thus both polynomials vanish in the exterior
of each ellipsoid and at \(\ell=0\) on every smooth two-law face.
The first fact gives the easy direction of the theorem.

For the converse, at a point use a normal graph over the tangent
plane with upward coordinate q pointing out. Its Taylor expansion
begins with \(-S[y,y]/2\). Let \((L,iM,H,iT)\) denote the four
components 111,112,122,222 of the **negative** cubic derivative of
the graph. Here H in this tuple is unrelated to the potential.
The derivative of each polynomial along n is a linear function
of this cubic with coefficients depending on \(n,S,c\).

To justify linearity, the [Cauchy recurrence](jets.md) shows the
dependence is affine with linear part the contraction of the
polynomial differential with the first variation \(C_1\) on a
graph cubic. For positive definite S, a quadratic surface
\(q+S[y,y]/2+d q^2=0\) with \(d>0\) is an ellipsoid with zero
cubic, so the constant term vanishes. Extend to all S by polynomial
dependence. Including the cross term \(q\lambda\cdot y\) and
taking d large gives the two-dimensional kernel subspace of
cubics \(S[y,y]\lambda\cdot y\) whenever \(S\ne0\), by the same
polynomial extension. This argument uses affine dependence on graph
jets, not deformations through actual two-law bodies.

For \(z>0\), rotate the first horizontal axis to the projection
of n and take the rows corresponding to \(Q_0,Q_1+\overline Q_1\)
in that frame. Their simultaneous vanishing after differentiation
is exactly (1), since \(n_-=z\) there. In the four cubic columns
retain just H and T. Let D be the determinant of these two columns
with this row order, before multiplying row one by \(1/i\).
pick.py (working reference not included: research/20270101_principal/ideal/pick.py) evaluates the two differentials and proves the
following facts over the integral chart. See output (working reference not included: research/20270101_principal/ideal/pick.log).

* On the rim \(t=0,z=1\),
  \[
  \begin{pmatrix}
   0 & -576a^3 c^2\\
   -1152 a^3 c(1+c) & 0
  \end{pmatrix},\qquad
   D=-663552a^6c^3(1+c).                                      \tag{2}
  \]
* At \(c=0\), using \(z^2=1-t^2\),
  \[
           D=-221184 z a^6 t^6 + O(t^7).                     \tag{3}
  \]
  This is polynomial divisibility with coefficients polynomial in
  \(a,b,f\), uniform on their compact sets.

For reproduction, the matrix of coefficients in pick.json (working reference not included: research/20270101_principal/ideal/pick.json)
has the earlier cubic first, followed by the two quartics and the
index reversal of the weight-one quartic. Monomials are in variable
order \(t,z,a,b,f,c\) followed by the integer coefficient.
The program also checks that its Cartesian variation is \(-C_1\)
on four spanning repeated covectors, and checks both directions
of the subspace \(S[y,y]\lambda\cdot y\) in the kernel. When \(a\ne0\),
the H and T columns form a complement to that subspace, by matching
the 111 and 112 entries successively.

## 3. Propagation on the surface

Work on the compact connected boundary component containing the patch.
The two traces are real analytic there by the local graph formulas,
in local orthonormal frames or in fixed coordinates. They therefore
vanish on that component under either hypothesis. A rim point
\(e\cdot n=0\) exists by maximizing a horizontal linear functional
on the component. By the [vertical inequality](../../../../v0.3.0/notes/vertical_first_law.md)
\(V_e>0\) in the exterior for \(V=A\cdot x+\beta-N_e\).
On the face \(\nabla V=t n\), hence \(V_e=t^2\).
At a rim point the Hopf lemma and differentiation in the tangent
direction e yield
\[
                   0<\partial_n V_e=e\cdot(d n)e=a .
\]
In particular t is a regular coordinate there. By (2) or (3) the
determinant is nonzero on an open patch arbitrarily near this rim.
Both traces being zero implies the cubic lies in the subspace of
products with S throughout that patch.

There is a point with invertible S in the patch. Otherwise Gaussian
curvature would vanish identically on the component by analyticity.
An enclosing tangent sphere gives a point of strictly positive
Gaussian curvature by comparison of graphs. Shrink about a point of
invertibility. In fixed graph coordinates write the surface as
\(q=g(y)\), \(J=D^2g\). The condition on the cubic becomes
\[
         \partial_k J_{ij}
            =\alpha_i J_{jk}+\alpha_j J_{ik}+\alpha_k J_{ij}.    \tag{4}
\]
Indeed changing from fixed to tangent coordinates multiplies the
second and third derivatives by a common normal factor and applies
an invertible tangent substitution. The remaining third derivative
terms are products of the Hessian with a linear form. Explicitly,
subtract the tangent affine function, giving a residual \(r(y)\)
starting in degree two. In the new tangent plane the coordinate
change is \(L y+v r(y)\), and the new height is a nonzero constant
times \(r(y)\). Its quadratic correction in the inverse coordinate
map contributes a product of the quadratic and a linear form.
Invertibility of J gives \(\alpha=\tfrac14 d\log|\det J|\).

Here is an elementary integration of (4). Commuting two derivatives
of J and using symmetry of \(d\alpha\) in coordinates gives
\[
  T_{il}J_{jk}+T_{jl}J_{ik}=T_{ik}J_{jl}+T_{jk}J_{il},
  \qquad T_{il}=\partial_l\alpha_i-\alpha_i\alpha_l .
\]
Contract in j,k by \(J^{-1}\) to get \(2T=(\operatorname{tr}J^{-1}T)J\).
Write \(T=\lambda J\). Commuting derivatives of \(\alpha\) now gives
\((\partial_l\lambda-\lambda\alpha_l)J_{ik}
 =(\partial_k\lambda-\lambda\alpha_k)J_{il}\), so
\(d\lambda=\lambda\alpha\). These equations with (4) and
\(J=D^2g\) form a first order system for \(g,Dg,J,\alpha,\lambda\).
Local uniqueness with prescribed values at a point follows along
line segments by ordinary differential equation uniqueness.
After subtracting the value and linear term there, a solution with
these data is the graph defined implicitly by
\[
       g=\tfrac12 y^\top J_0 y+g\,\alpha_0\cdot y+
                              \tfrac12\lambda_0 g^2 .
\]
Direct differentiation gives
\(\alpha=(\alpha_0+\lambda_0 Dg)/(1-\alpha_0\cdot y-\lambda_0g)\)
and \(\lambda=\lambda_0/(1-\alpha_0\cdot y-\lambda_0g)\).
Consequently the patch lies on a single quadric.

The quadric equation holds on the component by analyticity.
The homogeneous four-variable quadratic matrix is invertible
because \(J_0\) is invertible and the term linear in g is nonzero.
Thus the affine quadric is regular, the component is open and closed
in it, and compactness forces an ellipsoid by diagonalization.
There are no bounded exterior components, by the vertical inequality
(or by the positive harmonic derivative of a harmonic function with
zero boundary values). A connected bounded body with a smooth
ellipsoid boundary component and no bounded complementary component
is its interior. Indeed that surface separates, and the only side
available to the exterior is the unbounded one. Any missing open
set on the inside would be a bounded complementary component.
This proves exact equality of open sets.
