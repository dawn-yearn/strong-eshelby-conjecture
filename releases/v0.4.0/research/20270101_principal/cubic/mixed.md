# A joint cubic relation is a Jacobian

1 January 2027. Use the [coupled tensors](pair.md) X and B in an
orthonormal frame with \(e=e_z,\ h_\pm=e_x\pm i e_y\).
The components \(X_j\), \(-2\le j\le2\), use \(|j|\) slots
\(h_{\operatorname{sgn} j}\) and all remaining slots e.
Likewise \(B_j\) for \(-3\le j\le3\). These are complex bilinear
contractions, with no normalization factors.

## 1. Exact relation

Let \(\sigma\) reverse all indices and define
\[
\begin{aligned}
 \mathcal R(X,B)=(1-\sigma)\big\{
 &X_{-2}(X_{-1}B_3+4X_0 B_2-3X_1 B_1
              +B_{-1}B_3+4B_0 B_2-3B_1^2)\\
 &+X_{-1}(2X_0 B_1-B_{-2}B_3-3B_{-1}B_2-2B_0 B_1)\big\}.
\end{aligned}                                                    \tag{1}
\]
It is purely imaginary on physical jets, invariant under horizontal
rotations and odd under reflection in a vertical plane.

**Proposition.** This polynomial vanishes on every exterior jet of
every ellipsoid, for every load c and arbitrary orientation. Under
the two laws it vanishes on the exterior side of every smooth face
with classical derivative traces. It vanishes in the interior.
A sum of two ellipsoid exterior solutions can have nonzero (1).

Here is an exact finite verification of the first statement.
Rotate to \(n=(z,0,t),\ t^2+z^2=1\), use the two tangent vectors
\((t,0,-z),(0,1,0)\) and write the entries of S in that basis
as \(a,if,b\). Equations (3)–(4) of [the paired model](pair.md)
are polynomial in these parameters, \(\ell,c\). Substitute into
(1) using model.py (working reference not included: research/20270101_principal/cubic/model.py), mixed.py (working reference not included: research/20270101_principal/cubic/mixed.py) and
[mixed_exact.py](mixed_exact.py). Reduction modulo \(t^2+z^2-1\)
in the integer polynomial ring gives [zero remainder](mixed_exact.log).
The use of \(if\) simply absorbs factors of i in the spin components.
The parameters are free in the polynomial check, so the physical
real form is included. The trace assertion follows by the face
calculation in the model note since X and B are zero inside.

An independent test [physics_check.py](physics_check.py) differentiates
the lower endpoint of the confocal integrals in physical coordinates.
It verifies three exact test cases, including two different off-plane
entries of the confocal inverse with the same output. For its sign,
write \(D=1-X^\top R_sX\). The Newtonian integral uses
\(-h_s D/4\), and the integral for \(H_{ee}\) uses
\(s h_s((e^\top R_s X)^2-(e^\top R_s e)D/2)/4\)
from the confocal parameter to infinity. Indeed
\(\Delta(h_s D^2)=8\partial_s(h_s D)\), so one may use
\(\int s h_s D^2/32\) with an additive divergent constant removed.
After two derivatives the integral decays, has Laplacian \(N_{ee}\),
and is fixed by that equation. For cubic derivatives only the
variation of the lower endpoint contributes. With each density
rescaled to normalize its \(h\) at the receiver, and a common
orientation of the material axis, the sum of the first and third
test germs at \(c=2/9\) gives
\[
      -11420629190394883 i/73533418359375\ne0 .
\]
See [direct output](physics_check.log). The two local fields can
be translated to the same receiver. This is a check against a
purely local differential consequence. It is not a body satisfying
the two interior laws.

## 2. Differential forms in physical space

Write \(P_i=\partial_i N_e,\ Q_{ij}=2\partial_{ij}K\).
Use the components
\[
 (p_-,p_0,p_+,b_{-2},b_{-1},b_0,b_1,b_2)
  =(P_-,P_z,P_+,Q_{--},Q_{-z},Q_{zz},Q_{+z},Q_{++}).
\]
Put \(T=b_0-2p_0\). The cubic is exactly the value of the
following real three-form on the ordered vectors \(h_-,e,h_+\),
\[
\begin{split}
 \omega={}&dp_-\wedge (db_{-1}\wedge db_2+3\,dT\wedge db_1)\\
          &+dp_+\wedge (db_1\wedge db_{-2}+3\,dT\wedge db_{-1}) .
\end{split}                                                      \tag{2}
\]
For example the three rows \(dP\) are
\[
 (X_{-2},X_{-1},-X_0),\quad(X_{-1},X_0,X_1),\quad
                      (-X_0,X_1,X_2).
\]
The first three rows \(dQ\) are
\[
 (B_{-3},B_{-2}+X_{-2},-B_{-1}),\quad
 (B_{-2}+X_{-2},B_{-1}+2X_{-1},-B_0-X_0),\quad
 (B_{-1}+2X_{-1},B_0+3X_0,B_1+2X_1).
\]
The other two are conjugates in reversed column order. This uses
\(\Delta K=N_{ee}\) outside. Expanding (2) gives (1).
Exact linear solution (working reference not included: research/20270101_principal/cubic/minors.py) and output (working reference not included: research/20270101_principal/cubic/minors.log)
also give uniqueness amongst all weight-zero constant three-forms
on the eight variables.

For a smooth candidate the oriented integral of (2) over the
exterior is zero. In fact every constant three-form in the eight
components has this property, as does any exact three-form with
smooth primitive on their target. At infinity derivatives of the
components decay as the inverse fourth power and the boundary
term vanishes. On the body surface the outer trace has the form
\[
           P=A-\tau n,\qquad Q=2C_{\rm in}-2(\tau^2-c)nn^\top ,
\]
where \(C_{\rm in}\) is the constant interior Hessian of K. Thus
the pullback of the primitive factors through the Gauss map and
an even map on the normal sphere. A two-form on the sphere obtained
this way has zero integral by orientation reversal of the antipodal
map, hence is exact there, giving zero on every closed boundary
component. Ordinary Stokes on the exterior proves the claim.
This supplies a necessary integral equality with the actual pair
of fields. No one-sided sign of its integrand is known, and
vanishing of this single pseudoscalar would itself need a separate
rigidity argument.
