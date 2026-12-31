> **Release v0.3.0 note.** Candidate proof note: exact positive remainder for harmonic polynomial tests of every order.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# Harmonic polynomial tests of every order via a Clifford trace

30 December 2026. This is the principal derivation following the
[degree two quotient](../notes/harmonic_degree_two.md). It gives an
exact positive remainder with no ellipsoid, alignment or first-law
hypothesis. The relation to the two physical laws is a separate question.

## 1. Static angular estimate

Let \(K\subset\mathbb R^n\), \(n\ge3\), be bounded measurable of
positive volume. Put \(N_j=\binom{n+j}n\) for \(j\ge0\) and zero
otherwise. For \(m\ge1\), let \(H\) consist of gradients of real
harmonic polynomials of degree at most \(m\), with the \(L^2(K)\)
inner product. Its dimension is \(d=N_m-N_{m-2}-1\). For a vector
field \(V\) put
\[
 \mathcal A_K(V)=\int_{\mathbb R^n}
    |\theta\cdot\widehat{\mathbf 1_K V}(\xi)|^2\,d\xi,\qquad
          \theta=\xi/|\xi|
\]
using the unitary transform. It is the energy of the orthogonal
gradient projection on the whole space. In particular it vanishes
precisely when \(\operatorname{div}(\mathbf1_K V)=0\).
For any orthonormal basis of \(H\) we have
\[
 \boxed{\quad\sum_{h\in{\rm ONB}(H)}\mathcal A_K(h)
 \ \le\ N_{m-1}-N_{m-2}=\binom{n+m-2}{n-1}.\quad}                \tag{1}
\]
For a smooth solid the left side is exactly
\(\operatorname{tr}(AB^{-1})\) in the linked matrix calculation,
by the distributional source of a harmonic gradient.

Use the real Clifford algebra with \(e_i e_j+e_j e_i=-2\delta_{ij}\),
orthonormal ordered square-free monomials and unit scalar. Equip its
polynomials with the componentwise volume inner product. Put
\[
 \mathcal D=\sum e_j\partial_j,\qquad
 \mathcal M=\ker\mathcal D\ \text{on degree at most }m-1 .
\]
The operator acts on the left and squares to \(-\Delta\), so is
onto the polynomials of degree at most \(m-2\). Indeed scalar
Laplacian preimages of degree at most two higher follow by twice
integrating in one coordinate and iterating the correction from
the transverse Laplacian, which lowers transverse degree. Hence
\(\dim\mathcal M=2^n(N_{m-1}-N_{m-2})\). A pure vector belongs to
\(\mathcal M\) exactly when it is divergence free and curl free,
so the pure vector subspace is \(H\), via polynomial integration.
Every \(F\in\mathcal M\) has divergence free vector part \(F_1\),
by taking the scalar component.

Take an orthonormal basis of \(\mathcal M\). At each fixed
\(\xi\ne0\), right multiplication by the unit vector \(\theta\)
is an isometry preserving this space. In fact right multiplication
by a generator is a signed permutation squaring to \(-I\), and
the anticommutation rules give the assertion for a unit vector.
The scalar part of \(F\theta\) is \(-F_1\cdot\theta\). Thus summing
squared Fourier evaluations over this basis replaces the longitudinal
component by the scalar one. This change of basis is made separately
at each frequency, before integration. Right multiplication by any
ordered monomial similarly replaces the scalar by any component.
Consequently the scalar trace is \(2^{-n}\) times the full trace
at each frequency. Plancherel now gives the identity
\[
 \boxed{\quad N_{m-1}-N_{m-2}-\operatorname{tr}(AB^{-1})
   =\sum_{F\in{\rm ONB}(\mathcal M\ominus H)}
          \mathcal A_K(F_1) .\quad}                              \tag{2}
\]
For general measurable sets interpret the trace by (1).
In three dimensions one can equivalently use real quaternions,
with scalar and three vector entries and factor \(1/4\).

There is an intrinsic description of equality in (1). Every
divergence-free harmonic vector polynomial \(V\) of degree at most
\(m-1\) is the vector part of an element of \(\mathcal M\).
Indeed identify vectors with one-forms, so \(\mathcal D=d+\delta\),
where \(\delta=-\sum\iota_{e_i}\partial_i\). On a homogeneous
summand of degree \(k\ge1\), \(\beta=dV\) is closed and coclosed,
and
\[
 d(x^\flat\wedge\beta)=0,\qquad
 \delta(x^\flat\wedge\beta)=-(n+k-3)\beta .
\]
These follow by differentiating the linear one-form \(x^\flat\),
using the degree of \(\beta\), which is \(k-1\).
Thus \(V+x^\flat\wedge\beta/(n+k-3)\) suffices, and constants
require no correction. Conversely the vector component of a
monogenic polynomial also has harmonic components since
\(\mathcal D^2=-\Delta\). Orthogonal projection onto \(H\)
only sees that component. For a smooth solid, (2) vanishes iff
every such V admits a harmonic polynomial p of degree at most m with
\[
                         \partial_\nu p=V\cdot\nu.            \tag{3}
\]
Necessity follows by subtracting the \(H\)-projection. Sufficiency
uses the divergence theorem to see that \(V-\nabla p\) is
orthogonal to H. No assertion that an arbitrary single static
equality at high degree forces an ellipsoid is needed below.

## 2. Monotone hierarchy

Take the solid and levels of [coordinate monotonicity](aligned_positive_sector.md)
and the centered harmonic basis and matrices of
[HARMONIC §§1–2](../notes/harmonic_degree_two.md), now in any
dimension and through degree m. For clarity, use
\(d\mu_t=g\,dS,\ S f=G*(f\mu_t),\ D=\partial_\nu f/g\)
on a regular surface, and the column convention
\(\langle a,S b\rangle_{ij}=\int a_i S b_j\,d\mu_t\).

Define
\[
 \begin{split}
 B&=\int_{K_t}(\nabla f)(\nabla f)^\top,\quad
 P=\langle f,f\rangle,\quad T=\langle f,(t-S)f\rangle,\\
 C_{ij}&=\int_{\mathbb R^n}\nabla Z_i\cdot\nabla Z_j,\quad
 M=t^2C-tP,\quad A=\langle D,S D\rangle
 \end{split}
\]
with \(Z_i\) the minimum-energy extension equal to \(f_i\) inside.
Put \(z=tS^{-1}f-f\), defined by the jump of that extension,
\(N=M-T\), \(e=D-tBM^{-1}z\), \(r=z-NT^{-1}f\). Then the function
\[
 R_m=t\left[\operatorname{tr}(TM^{-1})-
                     \left(\binom{n+m-2}{n-2}-1\right)\right]  \tag{4}
\]
is nondecreasing from zero. On regular levels its derivative is
\[
 2\!\!\sum_{F\in{\rm ONB}(\mathcal M\ominus H)}
          \mathcal A_{K_t}(F_1)
 +2\operatorname{tr}(B^{-1}\langle e,S e\rangle)
 +\operatorname{tr}(M^{-1}TM^{-1}\langle r,(t-S)r\rangle).      \tag{5}
\]
Here (2) is used separately at each level, whereas the harmonic
polynomials defining the matrices stay fixed. Indeed the polarized
formulas for \(P',M',T'\) and the square expansion of
[HARMONIC (1)](../notes/harmonic_degree_two.md) are dimension
independent. The pair kernel for two tests is
\(G(X-Y)(f_i(X)-f_i(Y))(f_j(X)-f_j(Y))\). On bounded sets its
second derivatives are bounded by a constant times G, with
no diagonal mass by excision. Thus the compact difference and
mollification justification of [coordinate (3)](aligned_positive_sector.md)
applies even when this kernel is unbounded.

The constant in (4) is \(d-2(N_{m-1}-N_{m-2})\) by Pascal's
identity. At critical levels \(C\) is nonincreasing in matrix order,
\(P,T\) are locally Lipschitz, and \(M\succeq T\succ0\) uniformly
on any compact positive level interval by the same argument as
[HARMONIC §4](../notes/harmonic_degree_two.md). Thus \(R_m\)
can have only nonnegative singular increments. Finally
\(0\le\operatorname{tr}(TM^{-1})\le d\) suffices at zero.
In particular the lower bound on the quotient is **m in dimension
three** and is independent of the body's diameter and shape.

## 3. Sharpness on all ellipsoids

For a centered ellipsoid \(x^\top Lx\le1\), \(L>0\), traces of
polynomials of degree at most m are the traces of harmonic ones
of that degree. Indeed the map
\(p\mapsto\Delta((1-x^\top Lx)p)\) on degree at most \(m-2\)
is injective by Dirichlet uniqueness, hence bijective. The map
\(p\mapsto(Lx)\cdot\nabla p\) on harmonic polynomials modulo
constants is onto the mean-free polynomial trace space for
\(dS/|Lx|\), by Neumann uniqueness, zero flux and dimension.
This proves (3) and vanishing of the first term in (5).
At every confocal level \(D\) is a nonsingular linear transform
of f, since \(\nu/g\) is a fixed matrix times x, the flux is
centered, and \(\langle D,f\rangle=B\). The confocal formula and
the volume-potential property used next both follow from
\[
 G*(1-x^\top Lx)_+^k =
 \frac{\sqrt{\det L^{-1}}}{4(k+1)}
 \int_0^\infty
     \frac{(1-x^\top(L^{-1}+sI)^{-1}x)_+^{k+1}}
          {\sqrt{\det(L^{-1}+sI)}}\,ds,\quad k=0,1,\ldots,     \tag{6}
\]
where the zeroth power on the left means the solid indicator.

Taking the Laplacian gives \(4(k+1)\) times the s derivative
with exponent lowered by one, distributionally also at \(k=0\),
and decay gives (6). Differentiating the \(k=0\) case for the
solid \(x^\top Lx\le b\) in b at one (replace the 1 in the
integrand by b) gives a potential constant inside with exterior
level surfaces \(x^\top(L^{-1}+sI)^{-1}x=1\). Its layer density
is \(1/(2|Lx|)\). Normalizing gives the asserted capacitary facts.

The potentials of polynomial densities of degree at most \(k\)
on the solid have interior degree at most \(k+2\).
To verify the spanning step, the derivatives of order k of
\((1-x^\top Lx)_+^k\) have no boundary distributions and are
polynomials of degree at most k times the indicator. They are
orthogonal to lower degrees, and pairing against monomials of
degree k by parts gives a nonsingular diagonal matrix. Induct on k
and differentiate (6). Consequently each \(SD_i\), the potential
of \(-\operatorname{div}(\mathbf1_K\nabla f_i)\), is a harmonic
polynomial inside of degree at most m, centered against the charge.
Thus S preserves the span of f. Both \(z,D\) are linear combinations
of f. The two remaining squares vanish since
\(\langle z,(t-S)f\rangle=N,\ \langle z,f\rangle=M/t\) and
\(\langle D,f\rangle=B\). This proves equality at every order.

## 4. Equality forces an ellipsoid

For \(m\ge2\) it even suffices that the static deficit (2) vanish
on a sequence of levels tending to zero. The argument uses the first
nonmatching far-field moment and the full space of tangent tests.

Take the charge centroid to be zero, total mass \(b>0\), and
\(P=b^{-1}\int xx^\top\,d\mu\). To match the charge mass and
traceless second moment, take a centered ellipsoid with squared
axes matrix \(A=nP+\sigma I>0\). By the
surface density in §3 the normalized charge is the pushforward
of uniform sphere probability under \(A^{1/2}\), so its second
moment is \(A/n\). The capacity is
\[
     2|\mathbb S^{n-1}|
          \left(\int_0^\infty\det(A+sI)^{-1/2}ds\right)^{-1}.
\]
At the lower endpoint of the admissible shifts a flattened ellipsoid
might still have positive capacity. The following comparison
does not require solving for \(\sigma\) at level one.

Choose any fixed sufficiently large \(\sigma\) and **multiply**
the ellipsoid's equilibrium potential by b divided by its capacity.
Call the result \(u_*\). Its monopole, dipole and quadrupole
are the prescribed ones, and all small levels are ellipsoids.
The exterior expansion of either potential in spherical harmonics
of degrees \(j=0,1,\ldots\) has radial powers \(r^{2-n-j}\).
This follows by Taylor expansion of the kernel at infinity,
uniformly with derivatives on each scaled annulus far enough out.
The STF moments through order two match, since the Taylor tensors
of the Newton kernel are traceless.

If the expansions agree identically, the small levels coincide.
One can then continue the confocal surfaces inward until level one.
More precisely at a common level below one every point of the
surface has a harmonic collar for u, with nonzero gradient there
by equality from outside. The confocal formula is harmonic across
the surface as long as its squared axes are positive. Unique
continuation gives equality in the collar. On the inside the
minimum principle and \(u=1\) on K give the full solid superlevel.
A first limiting confocal surface before or at level one cannot
degenerate, since all preceding ellipsoids contain the positive
volume K. At a limiting level strictly below one it is still a
regular surface, with exterior equality by the same nesting and
continuity, so the continuation proceeds. At one the intersection
is precisely K by the strict exterior maximum principle. Thus K
is an ellipsoid.

Otherwise let \(L\ge3\) be the first different degree. Put
\[
 \rho=\left(\frac{b}{(n-2)|\mathbb S^{n-1}|t}\right)^{1/(n-2)},
                     \qquad \epsilon=\rho^{-L}.
\]
After division of space by \(\rho\), the radial graphs \(r_t\)
of \(K_t\) and \(r_{*,t}\) of the comparison ellipsoid have
\[
 r_{*,t}\to1,\qquad (r_t-r_{*,t})/\epsilon\to Y_L
                                                    \quad\text{in }C^2,
\]
where \(Y_L\) is a nonzero degree L spherical harmonic.
Indeed scale the potentials by \(1/t\) and use the implicit
equation near the sphere, with limiting radial derivative \(2-n\).
All sufficiently small levels consist of such a single graph
since the interior of a fixed ball has a positive potential
minimum and the far-field radial derivative is negative.

Choose a homogeneous harmonic divergence-free vector polynomial V
of degree \(m-1\), tangent to the sphere, for which
\(V\cdot\nabla_{\mathbb S}Y_L\) has a nonzero spherical harmonic
component of degree \(m+L-2\). To see existence, take i,j with
\((x_i\partial_j-x_j\partial_i)Y_L\ne0\), using the homogeneous
harmonic extension. Choose a third index k. Put \(z=e_k+\mathrm i e_i\),
let \(A_z x\) be \(z\times x\) on this coordinate triple and zero
in all other slots, and take
\[
               V=(z\cdot x)^{m-2}A_z x .
\]
The identities \(z\cdot z=0,\ A_z z=0,\ A_z^\top=-A_z\) verify all
the field properties. The homogeneous product
\((z\cdot x)^{m-2}(A_z x\cdot\nabla Y_L)\) is not divisible by
\(\sum x_i^2\). Indeed that quadratic is irreducible over the
complex numbers for \(n\ge3\), and the last factor is a nonzero
harmonic polynomial (its real part is a signed chosen rotation).
The top harmonic component therefore does not vanish by the
homogeneous harmonic decomposition. One can take the real or
imaginary part with this property.

On each of the two rescaled solids subtract the \(L^2\) projection
of V on H. By (3) on the sequence and §3 on the ellipsoid this
leaves two tangent fields \(V-\nabla p_t,\ V-\nabla p_{*,t}\).
The two projections tend to zero and differ by \(O(\epsilon)\)
in coefficients. Indeed the projection equations use only a
fixed invertible limiting Gram matrix and polynomial volume
moments differing by \(O(\epsilon)\). The sphere projection
vanishes by tangency and zero divergence.

Subtract the tangency equations with normals
\(\omega-\nabla_{\mathbb S}\log r(\omega)\), divide by \(\epsilon\)
and take a subsequential limit, writing p for a coefficient limit
of \((p_t-p_{*,t})/\epsilon\) modulo constants. Since V is tangent
to every centered sphere the evaluation difference in the radial
component vanishes. The variations of the base projection contribute
\(o(1)\) because its coefficients tend to zero. This gives
\[
          -V(\omega)\cdot\nabla_{\mathbb S}Y_L
                         =\omega\cdot\nabla p(\omega).
\]
The right side has degrees at most m. The left has a nonzero
degree \(m+L-2>m\) component, a contradiction.

This proves rigidity at equality of (4) at the top for \(m\ge2\),
by selecting regular small levels with zero derivative. For \(m=1\)
the angular remainder is identically zero. The last square alone
then implies S preserves the space of linear centered traces,
since \(r=0\) (centered and constant), and hence \(S^{-1}f\)
lies in that space. The first energy square gives D linear in x.
As \(S D=\nabla(-G*\mathbf1_{K_t})\) inside by harmonic uniqueness,
the volume potential is quadratic. Alternatively diagonalize
\(D=Lx\) using \(L P=|K_t|I\). Every boundary component lies on
a level of \(x^\top Lx\) by tangency and equals that full connected
ellipsoid by compactness. Connected exterior excludes inner shells.
A sequence of such levels tending to one gives K as an ellipsoid.

**Scope.** These sharp inequalities are independent of the two
Eshelby laws. At fixed order, attaining the lower bound suffices.
Deducing the reverse bound from the physical equations remains
open in general. In particular \(x_e n_e\) has a nonharmonic
quadratic jump datum when \(c\ne0\). Treating its harmonic layer
as a harmonic polynomial would already assume rigidity.
