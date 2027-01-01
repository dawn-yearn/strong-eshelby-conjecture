# Two crossing families and a four-equation exterior criterion

Principal, 1 January 2027. Conditional theorem, using elementary real
analysis and the [exact certificates](README.md). The criterion uses
the same four equations at all loads. No hypothesis on the global
algebraic variety cut out by the model is used.

## Statement

Consider a bounded connected Lipschitz first-law body, so that
\(F=N_e\) is affine inside. Write \(G=2H_{eee}\),
\(E=ee^t,\ X=D^2F,\ Y=D^2G-X-EX-XE\), as in the
[projected far-field criterion](../../cubic/axial.md). Both matrices
are trace-free in the exterior. Use a fixed right-handed orthonormal
frame ending in e. For each matrix use the five slots \(j=-2,\ldots,2\)
obtained by evaluation on \(|j|\) copies of \(e_x+\mathrm{sgn}(j)i e_y\)
and \(2-|j|\) copies of e. In the file convention X has indices 0 through
4 and Y has 6 through 10. Reflection in the xz plane reverses j,
denoted by \(\sigma\), and acts as complex conjugation on real data.

Take D in order from the **first three** forms of [weight zero](axial8s0.json)
and the unique form of [weight one](axial8s1.json). Define the four real
octics \(P_D=(D-\sigma D)/i\), and let P be this vector. They vanish
on every projected model value. Under both interior laws they vanish
at every classical exterior face value.

**If P vanishes on any open exterior set, the body is an ellipsoid
or is invariant under every rotation around a line parallel to e.**
Under both interior laws the latter alternative is itself an ellipsoid
by the axisymmetric theorem (working reference not included: research/20261226_principal/AXISYMMETRIC_RIGIDITY.md).
The hypothesis on an open exterior set has not been proved from the
zero boundary data.

## 1. Real intersection at a monopole

Use the normalized [chart](chart.py) with c set to zero for the two
projected matrices. Denote its image by \(M(u,\lambda)\) where
\(u=(k,r,b,s,\theta)\) gives overall multiplier, ratio \(t/z\)
of vertical to horizontal normal component, second diagonal entry,
rescaled confocal parameter, and azimuth. The remaining variable is
\(h=i\lambda\), \(\lambda\in\mathbb R\). The physical off-diagonal
entry is \(ih/z\). In this section z only denotes the horizontal
normal length. Multiplication by \(z^{-5}\) is absorbed in k.
The monopole is represented by \(b=s=1,\lambda=0\), up to overall
nonzero scale. Take \(k=1,\theta=0,r=1\) for the computation.

The second family consists of X,Y with a common reflection plane
containing e. It has six even coordinates and the azimuth. All eight
stored and reflected octics vanish on this family by grouping monomials
after identifying reversed slots (function mirror in [crossing.py](crossing.py))
and rotating by the spin weight. The model belongs to this family
whenever \(\lambda=0\).

Let \(E_1,E_2\) be unit change in slot \(X_0\) and simultaneous unit
change in \(X_1,X_{-1}\), respectively, and rotate these columns by
the current azimuth \(\theta\) to form the real map U. Let W have the
two fixed columns for change by \(+1,-1\) in the pairs
\((X_{-2},X_2),(X_{-1},X_1)\), so iW is real in the physical sense.
Set
\[
 Z=M(u,\lambda)+U(\theta)v+iW y,\qquad v,y\in\mathbb R^2.
\]
The [integer test](crossing.log) gives the following at the base point.

* The six model columns have rank six. The six even columns and the
  rotation have rank seven. Together the two spaces have rank eight.
  The actual ten columns \(DM,U,iW\) are independent.
* With \(T=M_\lambda\), the four columns of
  \[
         [\,DP(iW)\ \ D^2P(T,U)\,]
  \]
  have determinant \(1356756247885351150638342676972953136077761178904024842240\).
  Here \(D^2P(T,U)\) uses U one column at a time. The test differentiates
  with respect to h and drops the i on W. These factors cancel the
  division by i in P. Multiplying the rotation column by i likewise
  leaves ranks unchanged.

All tests use exact integers. In particular, the same nonvanishing tests
apply for arbitrarily large finite r since the determinants are polynomials
in r nonzero at 1. This allows the choice of a fixed direction in an
arbitrarily small cap about e. Rescaling the data by a nonzero constant
also preserves the local result.

By the inverse function theorem these are analytic coordinates. In them
\[
            P(Z)=A(u,\lambda,v,y)y+\lambda B(u,\lambda,v)v .
\]
Indeed, subtract the value at \(y=0\) and integrate the derivative
along y. The remaining function vanishes when \(v=0\) (model)
and when \(\lambda=0\) (mirror), so integrate the mixed derivative
along both segments. At the base point \([A\ B]\) is exactly the
invertible matrix above because U is independent of \(\lambda\).
After shrinking the neighborhood we get
\[
        |P(Z)|\asymp |y|+|\lambda|\,|v| .
\]
Consequently the local zero set is precisely the union of the two
families \(y=v=0\) and \(y=\lambda=0\). The linear equations alone
miss this structure. No approximation of the defining equations is used.

## 2. A one-matrix mirror criterion

Center the body at its volume centroid. The first law and
\[
                  I=\operatorname{Im}(X_2\overline{X_1}^{\,2})=0
\]
on any nonempty open exterior set imply rotational symmetry about the
centroid line parallel to e. This includes X with a meridional mirror
that can vary from point to point. In fact, it suffices that I have one
weak sign around each complete latitude circle on arbitrarily large
spheres for an open interval of polar angles. The signs can vary.

To prove this, use cylindrical coordinates \((\rho,\phi,z)\) with z
axial from now on. The [vertical lemma](../../../../../v0.3.0/notes/vertical_first_law.md)
gives a connected exterior. Analyticity extends any open-set identity
for I to this exterior. At infinity the leading term of F is
\(F^0=kz(\rho^2+z^2)^{-3/2}\), \(k=|\Omega|/(4\pi)>0\).
The degree-one source moments vanish. If there is a first non-axisymmetric
part f of some homogeneous term of order \(l\ge2\), it has degree
\(-l-2\) and is harmonic. All entirely axisymmetric terms together
have I zero. Thus the leading possible term involving f is the
linearization of I at \(F^0\) applied to f. The identities
\[
 \begin{split}
 X_1&=e^{i\phi}(F_{\rho z}+iF_{\phi z}/\rho),\\
 X_2&=e^{2i\phi}(F_{\rho\rho}-F_\rho/\rho-F_{\phi\phi}/\rho^2
              +2i(F_{\rho\phi}/\rho-F_\phi/\rho^2))
 \end{split}
\]
show that this linearization has angular mean zero. The sign hypothesis
therefore forces it to vanish, first on an interval and then by
analyticity at every angle. Indeed a nonzero zero-mean leading term
would give both signs at the same arbitrarily large radius. Removing
a common factor \(2F^0_{\rho z}/\rho\) away from its zeros gives
\[
 F^0_{\rho z}(f_{\rho\phi}-f_\phi/\rho)
              -(F^0_{\rho\rho}-F^0_\rho/\rho) f_{\phi z}=0.
\]
Thus the \((\rho,z)\)-gradients of \(h=f_\phi/\rho\) and
\(B=F^0_\rho/\rho=-3kz(\rho^2+z^2)^{-5/2}\) are parallel.
Near the positive pole homogeneity implies
\[
                h=A(\phi)(-B)^{(l+3)/4}.
\]
Indeed the Euler derivatives are \(-(l+3)h,-4B\), respectively,
so the gradient of the quotient is zero. At the pole smoothness gives
zero for each mode of h with frequency at least two, forcing that
mode of A to vanish. For absolute frequency one the amplitude of
h satisfies \((\partial_{\rho\rho}+3\partial_\rho/\rho+\partial_{zz})h=0\)
by the harmonic equation of f. B satisfies the same equation, and
its gradient does not vanish on this patch. The power of \(-B\)
has exponent strictly greater than one, hence cannot satisfy it.
The mean of h is zero, so f has no non-axisymmetric component,
a contradiction.

It follows that \(LF=0\) in the exterior, where \(L=x\partial_y-y\partial_x\).
There \(\partial_z LN=0\), hence LN is zero on the upper far half-space
by decay and on the entire exterior by harmonic continuation.
In the body \(\partial_z LN=L F\) is constant along any vertical
interval since F is affine. LN is continuous across the boundary
and zero at both endpoints. This gives \(LN=0\) globally. Taking the
distributional Laplacian gives rotational invariance of the characteristic
function, hence of the open Lipschitz body.

## 3. Combining the alternatives

An open exterior identity \(P=0\) extends by analyticity. On a small
connected far cone around a good direction from Section 1, multiply
both matrices by the fourth power of the radius and a common fixed
normalization. The pair is uniformly near the corresponding monopole
value. The local coordinates are analytic in space, \(y=0\) and
\(\lambda v=0\). Either \(\lambda\) vanishes throughout the cone,
giving the mirror criterion in Section 2, or v vanishes on an open set
and hence throughout the cone. In the latter case we have the local
projected model branch at infinity. The [meridian argument](../../cubic/axial.md)
applies, yielding an ellipsoid. Its graph at a near-polar direction is
the branch at the monopole by local uniqueness and the common scale
action. This proves the assertion.

The analysis separates the remaining problem. The joint identities
are automatic on the smooth boundary and on ellipsoid exteriors.
An argument that forces them in an exterior open set, or a different
condition suppressing the leading non-axisymmetric terms, remains
necessary. This is a conditional reduction of the original problem.
