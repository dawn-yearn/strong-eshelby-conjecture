# Energy cancellation without affine row closure

> Selected AI-assisted working note. Not an independently verified proof. Unreleased dependencies are explicitly marked; the selection is not a complete proof archive. Original source SHA-256: `19A096230296933C6E230E1807203B286B7361C72972E7C3D1AD54FC1C08D690` (before public link formatting).

28 December 2026. Analytic derivation for review. This is a classification
of a sufficient test, not a classification of bodies.

## Test and conclusion

Use a centered physical domain, `J=∫Ω xxᵀ`, `U=J⁻¹`, axial unit e,
`P=X·X`, `z=e·X`, `D=z²−cP`. In this note `c≠0`, `c<1/2`. Let L be symmetric
with entries in the span of `1, zX_i/P, D X_i X_j/P²` and `LX=0`. Write

$$
     d_U L=\operatorname{div}_X(LU)\quad\text{(row by row)},\qquad
     b=z b_0/P + D W X/P^2,
$$

with constant real coefficients. The relaxed test requires only

$$
    r=d_U L-b,\qquad X\cdot r=0,\qquad \operatorname{div}_X(Ur)=0.       \tag{1}
$$

It includes every symmetric part of a directly closed nonsymmetric symbol
with both radial null conditions: the skew part has zero trace against U
and zero double divergence after sandwiching by U. Taking the scalar
product of X with `d_U L` always gives `−tr(UL)` by differentiation.

**Energy implication.** For an exact body, the Fourier multiplier L on
`Uxχ` equals the sum of an affine interior field and the field of symbol
`−i r` applied to χ. Indeed use the product rule on `i L U∇χ̂`.
The entries of `Lχ` are constant inside by the two fields; `−i bχ̂`
gives known affine forces. The total and the remainder are divergence
free by tangency. Thus the affine part has trace zero inside, and its
pairing with `Uxχ` vanishes by `UJ=I` and centering. The real part of the
remaining pairing is `−(1/2)∫ Ur·∇|χ̂|²=0` by (1). The order −1 singularity
is locally square integrable against bounded χ̂, and radial cutoffs at
zero and infinity have errors `O(ε)` and `O(R⁻²‖χ̂‖₂²)`, respectively.
Consequently `∫(U∇χ̂)* L (U∇χ̂)=0`. Positivity on a.e. tangent plane
implies ellipsoidality by the radial argument in Findings *(unreleased working reference: `research/opencode_astra/FINDINGS.md`)*.

**Classification of nonzero positive semidefinite certificates.**

* Scalar U: precisely `c<0` or `1/3≤c<1/2`.
* Three distinct eigenvalues: none (even dropping positivity gives L=0).
* `U=uI+ηkkᵀ`, `η≠0`, `u,u+η>0`, k unit: for c positive none. For c
  negative there is a rank-one certificate if k is parallel to e, and
  a certificate positive on almost all tangent planes if additionally
  `2ηc=u+η`. For k perpendicular to e a nonzero certificate occurs
  precisely when `2ηc=−u`, and then has full tangent rank a.e.
  For genuine tilt there is none.

The rank-one statement describes this certificate alone. The proof below
also rules out full tangent rank in the axial case off the exceptional
equality, since averaging preserves full tangent rank almost everywhere.

## Normal form and cone

Here `K_X a=X×a`. Use the symmetric normal form (3) in
AFFINE_MULTIPLIERS *(unreleased working reference: `research/20261227_disproof/AFFINE_MULTIPLIERS.md`)*:

$$
 L=A+zB/P+DC/P^2,\quad A=(et^T+te^T)/2,\quad T=K_h=(et^T-te^T)/(2c),
$$
$$
 B=-tX^T-Xt^T+(t\cdot X)I-(TX)e^T-e(TX)^T,\quad
 C=(TX)X^T+X(TX)^T+K_X^T G K_X,\quad G=G^T.
$$

For completeness, reducing `LX=0` modulo the irreducible P gives
`CX=P T X`; the symmetric part of T is absorbed by the lower terms.
At z=0, `(A−cT)X=0`, giving the stated t. The linear symmetric B is
unique by alternating index symmetries. The space of quadratic symmetric
matrices killing X has dimension six: the map to cubic vectors is onto,
since `(Df+Dfᵀ)/2−D²(X·f)/6` sends X to f for cubic f. The displayed G
terms lie in this kernel and are independent by testing all tangent planes.

Clear `P⁴` from the last equation of (1). On the complex cone `P=0` only
the double differentiation of `P⁻²` contributes. With `s=X·UX` and
`p=X×UX`, after removing the nonidentically zero factor `24 z²`, this says

$$
                        p^T Gp+2s(h\cdot p)=0.                    \tag{2}
$$

Removal is valid in the integral domain modulo P. At a cyclic pair of
principal axes `X=i_a+√(−1)i_b` with distinct eigenvalues one has
`p=−√(−1)s i_j`, `s≠0`. Thus `G_jj=h_j=0` by reality. For three distinct
axes, h=0 and the remaining off-diagonal terms in (2) have the form
`X₁X₂X₃ times a linear form` with nonzero eigenvalue-difference factors.
Divisibility forces all of G to vanish. For two equal axes `h` is parallel
to k and `G|_{k⊥}=0` as a bilinear form, by all choices of principal pair.

## Three distinct axes

Only a multiple of
`L₀=eeᵀ+(z²I−z(eXᵀ+Xeᵀ))/P` remains. Suppose its coefficient is one.
Set `H=eᵀUe/c`. A particular force giving `X·b=−tr(UL₀)` is

$$
 b_*=(z/P)[2Ue-(\operatorname{tr}U+H)e]+ H D X/P^2 .
$$

All others add `D W X/P²` for skew W: reduction modulo P gives a scalar
symmetric part for the difference, and setting z=0 then kills that scalar
since c is nonzero. For `R=P²r` the divergence requires `(UX)·R=0` modulo P.
Differentiating L₀ and dividing out z on the cone gives

$$
   -2z|UX|^2+4s(e\cdot UX)-H z s-z(UX)\cdot W X=0,              \tag{3}
$$

where the complex squared norm is bilinear. At the same principal pairs,
multiply by the conjugate of z and take real parts. For every pair with
`e_a²+e_b²>0`, writing `λ_a` for the principal values, this gives

$$
      H=2(\lambda_a-\lambda_b)(e_a^2-e_b^2)/(e_a^2+e_b^2).
$$

If only one component is nonzero, its two pairings disagree. If exactly
two are nonzero, their pairings with the zero component disagree. If all
are nonzero then the squares must be strictly monotone in the eigenvalues,
as H is nonzero. The absolute ratio of difference to sum for the outer
pair strictly exceeds that for either adjacent pair, as does the eigenvalue
gap. This is impossible.

## Two equal axes

Average a hypothetical nonzero PSD L, together with b, under reflection
in the plane spanned by e and k (choose one containing them if parallel).
Nonzero integrated trace is preserved. The axial vector h parallel to k
changes sign, hence vanishes. Choose orthonormal positive coordinates
`i,j,k`, write `e=ρ i+δ k`, `ρ≥0`, `δ≥0` by choosing the sign of k,
`X=(x,y,t)`, `v=k×X`. The averaged G has form `sym(ℓ kᵀ)`, `ℓ=a i+b₃ k`.
We can add a skew part killing X on both sides, preserving (1), and use

$$
 L=\alpha L_0+D(\ell\times X)v^T/P^2.
$$

A force is `α b_*+uD(ℓ×v)/P²+D w(j×X)/P²` with real w; the last term is
the general allowable skew correction invariant under this reflection.
Compute

$$
 R=P^2 r=\alpha\{\eta[-P\delta(zk+te)+2(-z^2tk+zt^2e+zt\delta X)]
       +H(zPe-z^2 X)\}+2uz(e\cdot v)(\ell\times X)-Dw(j\times X).
$$

Reducing `(UX)·R` modulo P and dividing by `ηtz` gives

$$
   \alpha t[(-2\eta-H)z+4\eta\delta t]-2u\rho a y^2+wzx=0
                                     \pmod P .                     \tag{4}
$$

The three square coefficients must agree, and the xt coefficient vanishes:

$$
  \alpha(2\eta-H)\delta=\rho w=-2u\rho a,
  \qquad \delta w=\alpha(2\eta+H)\rho .
$$

For `ρδ>0` this gives `w=4αηδρ`, `a=−w/(2u)` and
`αH=2αη(δ²−ρ²)`. Substitution gives

$$
 R=-2\rho yz C v+\alpha\delta\eta\rho(4c-1)P(j\times X),\quad
 C=u b_3-\alpha(2\rho^2-1)\eta.
$$

The divergence, times P², is
`−2ρu C(zx−ρ y²)+2αη²δρ(4c−1)xt`. Thus C=0 and either α=0 or c=1/4.
The latter cannot hold for α nonzero, since it would give
`u+ηδ²=η(δ²−ρ²)/2`, i.e. `2u+η=0`. So L vanishes.

At `δ=0`, (4) gives `a=w=0`, `αH=−2αη`. The same simplified R and
divergence apply, forcing `u b₃=αη`. A nonzero solution requires
`2ηc=−u`, possible in our range only for η positive and c negative.
Then α=1 gives `L₀+(η/u)Dvvᵀ/P²`, positive on a.e. tangent plane and
with R=0. At `ρ=0` average also over rotations fixing e to obtain `a=w=0`.
Equation (4) forces `α(2η−H)=0`. The remaining axial term has R=0, and
so does αL₀ under this condition. For c positive the exceptional equality
is impossible and the axial term changes sign; for c negative choose
`b₃>0` or use L₀ at the exceptional equality. This proves the claims.

## Scalar inertia

Normalize U to I. Average under all orthogonal symmetries fixing e. Then
r on the unit sphere is a smooth meridional vector field by reflection
and equivariance. Its spherical divergence vanishes by (1). In polar
angle its meridional component times the sine is constant, necessarily
zero at the pole. Thus the averaged certificate has direct row closure.
It is of the form

$$
 \alpha L_0+(z^2/P-c)[g(I-XX^T/P)+l(e\times X)(e\times X)^T/P].
$$

The divergences of L₀ and the g basis are `−(ze+X)/P` and
`2ze/P−2(2z²−cP)X/P²`; the l basis already closes. Hence `g=−α/(2c)`.
At positive c the circle `z²=cP` requires α≥0, and α=0 forces l=0 by
sign change. At the poles the eigenvalues are `α(3c−1)/(2c)`.
Conversely α=1, l=0 works for c≥1/3 or c<0. At unit X the tangent form
is `(e·v)²+[1/2+(1−1/(2c))z²]|v|²`, positive almost everywhere.

Checks: exact residuals *(unreleased working reference: `research/opencode_astra/src/check_identities.py`)*, [independent rank
construction](src/weak_closure.py). The zero parameter was sampled but
is excluded from the classification: extra tangential forces occur there.
