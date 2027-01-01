# A finite-order divergence obstruction for the determining pair

1 January 2027. The [scalar cubic](angular.md) is an exact exterior
divergence. Its square is not, even if one permits arbitrarily high
finite derivatives and explicit spatial dependence in the flux.
This explains a limit of local algebraic searches. It gives no
obstruction to a nonlocal identity, a sign on a restricted class
of physical fields or the use of other variables.

## The statement

Consider a local solution \(\Delta^2 H=0\) on an open set in
three dimensions. Put \(N=\Delta H,\ K=H_{ee}-cN\) and take
\(Z=(X,B)\) from [pair.md](pair.md), with five and seven real
entries. Write \(J_{\le r}H\) for the derivatives through order r,
including H itself. Suppose a smooth identity on open jet sets
holds for all these local solutions,
\[
 \Phi(x,J_{\le4}H,Z)=\operatorname{div}_x I(x,J_{\le M}H)       \tag{1}
\]
for some finite M. The derivative on the right is the total
derivative. Then at fixed x and lower derivatives, the fourth
differential of \(\Phi\) in Z is zero. Thus on any connected
open fiber it is a polynomial in Z of degree at most three.
Both Z and the lower data are subject only to the indicated
local system. The assertion is also valid for scalar fields
built from a linear projection of Z.

In particular no local identity (1) has
\(\Phi=|{\cal R}|^2\) on an open jet set.
If (1) holds on a jet set projecting onto all Z, and \(\Phi\)
depends only on Z, is nonnegative for every Z and zero on every
exterior ellipsoid jet, then it is identically zero.
The latter statement uses the small extra check in §3.

## 1. Independent null waves and total frequency

Fix any base solution and point with allowed jets. Take four
independent directional derivatives of (1) in arbitrary biharmonic
solutions. The resulting identity of four-linear expressions
can be complexified and evaluated over the finite algebra
\[
             {\cal A}=\mathbb C[\epsilon_1,\ldots,\epsilon_4]/
                             (\epsilon_i^2:1\le i\le4).
\]
No analyticity of the flux is needed. Choose four nonzero complex
null directions \(d_i\) such that every three form a basis and
\(e\cdot d_i\ne0\). These conditions hold on a dense open subset
of the product of null cones. Pick vectors \(b_i\) with
\(2d_i\cdot b_i=1\), all dots complex bilinear. Set
\[
 p_i=a_i(d_i+\epsilon_i b_i),\qquad
                   \sum p_i=w .
\]
Here w is a free complex three-vector, \(a_4=1\), and the first
three coefficients are solved by the invertible three-column
matrix over \({\cal A}\). Each is affine in w, and at \(w=0\)
all have nonzero constant part modulo the nilpotents. Also
\(p_i^2=a_i^2\epsilon_i\), where the square denotes the bilinear
length squared.

Use the four variations \(\lambda^{-5}\exp(\lambda p_i\cdot x)\),
\(\lambda>0\). Each is biharmonic and means a finite collection
of ordinary complex exponential-polynomial solutions. Remove the
common exponential \(\exp(\lambda w\cdot x)\) after differentiating.
The identity has the form
\[
       L(x,w,\lambda)
        = \sum_{k=1}^3(\partial_{x_k}+\lambda w_k)
                                  J_k(x,w,\lambda).
\]
Both sides are polynomials in w of bounded degree with coefficients
smooth in x and Laurent polynomial in \(\lambda\). Apply
\[
 {\cal E}_\lambda\!\left(\sum_\nu A_\nu(x)w^\nu\right)
                  =\sum_\nu(-1/\lambda)^{|\nu|}\partial_x^\nu A_\nu .
\]
It kills each right-hand summand exactly by cancellation of two
adjacent coefficients. This is why dependence of the flux on x,
or on higher derivatives, causes no exception. The leading power
of \(\lambda\) on the left is at most zero since \(\Phi\) involves
order at most five. Its constant term after this operation uses
only the order-five variations and \(w=0\). Thus
\[
  0=D_Z^4\Phi\,[\zeta(p_1),\ldots,\zeta(p_4)]\quad (w=0),       \tag{2}
\]
where
\[
 \zeta(p)=\left(p^2(e\cdot p)p^{\otimes2},
       2((e\cdot p)^2-cp^2)p^{\otimes3}
                         -p^2\mathscr E(p^{\otimes3})\right).
\]
Traces vanish because \((p^2)^2=0\). This argument is local,
requiring the differentiated identity only in a neighborhood
of the point.

## 2. All four-linear coefficients vanish

At \(w=0\), \(\zeta(p_i)=a_i^5\zeta(d_i+\epsilon_i b_i)\).
Cancel the four units in (2). Modulo all nilpotents we get
only B arguments, proportional to \(d_i^{\otimes3}\). Such
tensors span the complex trace-free cubics, since any annihilating
harmonic cubic vanishes on the null cone and is therefore zero
by division by the squared length. The same fact holds for
quadrics. Independence of the four directions here is in the
sense of varying them freely on a dense open set. The choice
of the \(a_i\) imposed no further restriction.

Next take the coefficient of a product of distinct \(\epsilon_i\).
At each indicated argument the X component of the first variation
is \((e\cdot d_i)d_i^{\otimes2}\). Terms with any other choice
have fewer X arguments and vanish by induction. The same spanning
argument now gives every component of \(D_Z^4\Phi=0\).
It also shows that the fifth-order variations span Z independently
of lower jets. One may take homogeneous degree-five Taylor terms
at the test point to see this independence directly.
This proves the degree bound. The cubic in [mixed.md](mixed.md)
is nonzero, so its nonzero homogeneous square cannot agree locally
with such a polynomial.

## 3. No quadratic vanishes on all ellipsoid jets

For every fixed c the six-parameter model is a cone under
\((S,\ell)\mapsto(\mu S,\ell/\mu)\) for \(\mu>0\). An open
parameter set is realized by actual ellipsoids. For example
take confocal inverse \(R=(T+sI)^{-1}\) diagonal in a frame
of n and two tangent principal directions. Let the eigenvalues be
\(u/s,u_1/s,u_2/s\), all \(u_i,u\in(0,1)\). Choose the receiver
\(x=n\sqrt{s/u}\). Then \(h^2=(1-u)(1-u_1)(1-u_2)\),
\(\ell=\sqrt{su}/h\), and \(\ell S_i=u_i\). The normal,
principal frame, \(u_1,u_2\) and \(\ell>0\) vary freely.
Thus a polynomial identity on actual ellipsoid jets must hold
on the full parametrization by analytic continuation.

For a homogeneous quadratic relation, first compare the coefficient
of \(\ell^2\). It is the pure B quadratic evaluated on
\(B_1=\partial_\ell D\) in [pair.md](pair.md), independently of c.
Once this part is eliminated, the coefficient of \(\ell\) gives
the \(X\otimes B_1\) terms, leaving the pure X part. The three
evaluation spaces have full ranks 28,35,15. Here is a finite
characteristic-zero verification by reduction. Split each space
into weights under rotations fixing e. Using the rational circle
and tangent entries \(a,if,b\) of model.py (working reference not included: research/20270101_principal/cubic/model.py), take
the ten circle parameters \(1,\ldots,10\) and the five triples
\((a,b,f)=(1,1,0),(2,5,3),(3,1,-2),(1,8,3),(7,2,-3)\).
All denominators are invertible modulo 1009. The script
quadrics.py (working reference not included: research/20270101_principal/cubic/quadrics.py) performs integer row reduction on these
50 rational evaluations modulo that prime. The ranks (working reference not included: research/20270101_principal/cubic/quadrics.log)
equal the column counts in every weight. Each nonzero minor
modulo the prime is a nonzero rational minor. Here full column rank,
unlike a measured nullity, suffices for a rigorous exclusion.
A linear relation would imply a quadratic one by multiplication.

Finally a real globally nonnegative cubic polynomial has zero
homogeneous cubic part, by comparison of opposite directions.
On the model cone every homogeneous part of a vanishing polynomial
vanishes separately. This proves the remaining consequence.
Dependence on lower fields changes the saturation requirement,
since ellipsoids may no longer realize arbitrary Z at fixed
lower data. That possibility has not been excluded.
