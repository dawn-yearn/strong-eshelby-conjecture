> **Release v0.3.0 note.** Internal audit of the uniform exterior ball theorem.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# Exterior escape audit and positive load

30 Dec 2026. Independent recalculation of
[ESCAPE](exterior_escape.md), SHA-256 prefix 9CDAD789.
I obtain the quantitative comparison, paths and stated consequences.
I use the Lipschitz estimates with the independent proof in
[LINEAR_GAP](linear_gap.md), which also gives the value bound
in its §6, and the first-field gradient disk. The constants do
not require regularity of a limiting domain.

## 1. Harmonic and geometric hypotheses

For the bound on \(V\), let \(r\) be distance to one fixed nearest
point at the positive maximizing receiver of
\((\pm V-\varepsilon)/(\delta\sqrt P)\). Such a point is needed
only when the supremum exceeds one, by the far and face bounds.
Put \(n=\nabla r,\ b=r\nabla\log P/2\). Since
\[
  \frac{r}{\sqrt P}\Delta(r\sqrt P)=2+2n\cdot b-|b|^2,
\]
comparison with the smooth upper test gives \(|b-n|\le\sqrt3\)
and \(M|n+b|\le1\). Hence \(M\le1/(2-\sqrt3)=2+\sqrt3\).
Using \(r\ge\delta\) avoids differentiability of distance.
Together with LINEAR_GAP §6 this gives at *every* \(c\)
\[
              |\Phi|\le C\delta^2(P+|c|) .                     \tag{1}
\]
The alternative derivation in ESCAPE §2 for \(c\le0\) also checks.

In the purely geometric argument take a positive harmonic
\(d\) on the open set and a smooth \(w\) with
\[
      \Delta w\ge d,\qquad
       -C_-\delta^2d\le w\le C_+\delta^2d .                     \tag{2}
\]
Exact equality for the Laplacian is unnecessary for the paths.
In ESCAPE use \(w=\Phi,\ d=P-c\) for \(c\le0\). I track the
two constants separately since only \(C_-\) enters access.

## 2. Access to positive values

After scaling let \(d(0)=\delta(0)=1\), and suppose \(u=-w\)
is nonnegative on the component of
\(B_{R+1}\cap\{\delta>\eta\}\) containing zero. In particular
\(-\Delta u\ge d,\ u\le C_-\delta^2d\) there. For
\(4\eta\le\epsilon\le1/8\), the component \(D\) of
\(B_R\cap\{\delta>\epsilon\}\) containing zero has closure
in the component \(D'\) at radius \(R+1\), clearance
\(\epsilon/2\). Indeed the connected closure satisfies both
strict weaker inequalities. The same holds for the closure
of \(D'\) in the nonnegative region except possibly on its
outer sphere, where \(u\ge0\) by continuity inside the
original open set. Each boundary point of either domain
is on its outer sphere or distance level. In the latter
case a nearest complementary point is the center of an
exterior tangent ball. This suffices for continuous Dirichlet
regularity and Green comparison without chart estimates.

Write \(H\) for the harmonic extension on \(D\) of the cutoff
in ESCAPE §4. Take \(a_0>0\) numerical with \(d\ge2a_0\)
on \(\overline B_{3/4}\) by Harnack in \(B_1\).
Comparison on \(D\setminus\overline B_{1/2}\) with
\(a_0(|X|^{-1}-R^{-1}-2H)\) is valid on all three parts of
the boundary. Thus \(d\ge a_0/R-2a_0H\) on \(D\cap B_{R/2}\),
including the central ball by its original estimate. With
\(L=R/2,\ T=2L^2-|X|^2\), I obtain
\[
 -\Delta(T\sqrt H)=
  \left(6-\frac{4|X|^2}{T}\right)\sqrt H+
  \frac{T}{4H^{3/2}}\left|\nabla H+\frac{4H}{T}X\right|^2
  \ge2H
\]
where \(H>0\), with the identically zero case immediate.
Hence \(a_0(L^2-|X|^2)/(6R)-a_0 T\sqrt H\) is below \(u\)
by boundary and negative Laplacian comparison. Evaluating
at zero gives \(C_-\ge a_0 R/24-(a_0 R^2/2)\sqrt{H(0)}\).
Choose \(R>2\) with \(C_-\le a_0R/48\), obtaining
\(H(0)\ge(24R)^{-2}\) for every allowed \(\epsilon\).

For \(G\) the positive Green kernel of \(D'\), the comparison
\(u(Y)\ge c_2 G(0,Y)\) on \(D'\setminus B_{1/2}\) follows
from \(u\ge (a_0/3)((3/4)^2-|Y|^2)\) in \(B_{3/4}\) and
the free-space upper estimate for \(G\). The latter estimate
is needed only on \(\partial B_{1/2}\). All the layer patches
lie in that comparison region since \(\delta(Y)\le2\epsilon\)
implies \(|Y|\ge1-2\epsilon\).

Disjointize the maximal separated cover of
\(\partial D\cap\{\epsilon\le\delta\le2\epsilon\}\)
as in ESCAPE, with count \(N\) and harmonic measures \(p_i\)
seen from zero. For \(Y\) in patch \(i\), the ball
\(B(Y,\epsilon/2)\) lies in \(D'\) by both strict inequalities,
connectedness and \(Y\in D'\). On the patch the centered
ball Green function is at least
\((8-2)/(4\pi\epsilon)\), since its diameter is at most
\(\epsilon/8\). The minimum of \(G(\cdot,Y)\) with that
constant extends continuously across its pole and is
superharmonic. Comparing with its harmonic replacement on
\(D\) yields \(G(0,Y)\ge c_3 p_i/\epsilon\). Thus
\[
  1=\int_{\partial D}d\,d\omega_D^0
   \ge \frac{c_4}{C_-\epsilon^3}\sum_i p_i^2 .
\]
Here \(d\) is continuous on \(\bar D\) and the estimate uses
only \(u\le C_-\delta^2d\). One may increase \(C_-\) to at
least one. Cauchy and packing at radius \(\epsilon/32\) give
\[
  (24R)^{-4}\le H(0)^2\le N\sum_i p_i^2
   \le C C_-|B_{R+1}\cap\{\epsilon/2<\delta<3\epsilon\}|.
\]
Distinct levels \(\epsilon=8^{-j}\) have disjoint layers,
so at most \(C C_-R^7\) can occur. Choosing \(\eta\)
accordingly contradicts the assumed absence of positive
values. This proves the quantitative access claim using
only \(C_-\).

## 3. From access to escape

The normalized access path has clearance at least \(\eta/2\)
and length \(A\le C R^3/\eta^2\) by packing and a simple
overlap chain. At a positive vertex set
\(\sigma=1/(2\sqrt{\max(1,C_+)})\),
\(r=\sigma\sqrt{w/d}\). By (2), \(r\le\delta/2\).
Integrating \(\Delta w\ge d\) over concentric balls gives
\(\fint_{\partial B_r}w\ge w+r^2d/6\). The spherical mean
of the denominator is \(d\) itself, so a point on that
sphere has ratio at least \((1+\sigma^2/6)w/d\). Consequently
step lengths grow by a factor \(\lambda=\sqrt{1+\sigma^2/6}\)
or more. At any arclength \(s\) on the tail its clearance
is at least \((1-\lambda^{-1})s\) and at least \(\eta/2-s\).
Taking the larger gives a lower bound
\((1-\lambda^{-1})(s+\eta/2)/3\). Thus the total path works
with, for example,
\[
 \kappa=\frac{\eta}{6(1+A)}(1-\lambda^{-1})
        \ \gtrsim_{C_-}\ \frac1{1+C_+} .                       \tag{3}
\]
Use the upper bound for \(A\) when choosing a common constant.
The component access and first segments need no positive sign
of the initial \(w\). The boundary start, escape to infinity
and corkscrew conclusions follow by compactness of paths
and continuity of distance as in ESCAPE.

## 4. The positive-load extension and other bounds

For \(c>0\) the principal's proposed field
\[
             w=-\Phi+V^2/(4c),\qquad d=(P+c)/5
\]
satisfies (2). Indeed
\[
  \Delta w=c-P+\frac{|g|^2}{2c}\ge c-P+\frac{P^2}{2c}
          \ge (P+c)/5 ,
\]
since \(5x^2-12x+8>0\) for \(x=P/c\).
The simpler bound \(\Delta w\ge c/2\) also follows.
By (1) and the \(V\) bound, \(C_-\) is numerical and
\(C_+\le C(1+c^{-1})\). Hence (3) gives
\[
               \kappa\ge\kappa_0\,c/(1+c)
\]
for some numerical \(\kappa_0>0\). Only positive steps
lose uniformity in this comparison. Also
\(\Delta w\le C(1+c^{-1})d\) by \(|g|^2\le P\), enough
for the gradient estimate producing positive balls for
this \(w\). This does not assert positive balls of
\(\Phi\) at positive load.

The tube and barrier statements use only continuity and
the clearance inequality. In the boundary estimate for
Hausdorff-close sets, distance \(2s\) from \(K_1\) suffices
to leave \(K_2\). The packing estimate for boundary
neighborhoods uses one missing closed child on each cube
at a fixed subdivision depending only on \(\kappa\). Its
exponent in ESCAPE (10) is positive. For \(s\) comparable
to or larger than \(R\) use the trivial volume upper bound.
These consequences allow collapsed contacts.

Finally, the Fourier variance lower bound in ESCAPE (11)
uses \(\mathbb E_{\rm sphere}[\theta_e\theta]=e/3\) and
\(\mathbb E_{\rm sphere}|\theta_e\theta|^2=1/3\).
The low-frequency volume times this variance gives a
numerical multiple of \(|\Omega|/R^3\), and the far error
is bounded by \(C|\Omega|/\delta^3\). The harmonic tangent
to \(q\) gives \(|\nabla\log q|\le3/\delta\). Integrating
on the John path gives precisely the stated logarithmic
loss, including the exponent \(3/\kappa\). The positive-ball
test in ESCAPE (12) uses the mean at radius \(\eta r/2\)
at an access vertex, so the increment in \(w/d\) is at
least \(\eta^2 r^2/24\). A bounded chain of clearance balls
and the interior gradient estimate suffice. These quantitative
estimates leave the global sign of the field open.

## 5. Logarithmic path argument with a harmonic threshold

The [positive escape argument](positive_escape.md)
also gives a sharper aperture after changing the threshold in
its §3. Write \(\rho=\min(c,1)\), \(L=1+|\log\rho|\), \(f=w\)
from §4, and rescale the starting clearance to one. I obtain a
path reaching clearance two in length at most \(C L^{3/2}\) with
clearance at least \(k\sqrt\rho\) throughout. In particular
\[
                   \kappa\gtrsim \sqrt\rho\, L^{-3/2}.           \tag{4}
\]
One may take the better of (3) and (4). This is a lower bound
on the available John aperture. No optimality is asserted.

Here is my check of the Poincaré input. When the diameter is
less than one, moving distance two on the ray from a nearest
point through the start reaches clearance at least two by the
triangle inequality. The path has clearance at least one
because all material is behind the plane through the start
normal to that ray. Otherwise each unit cube meeting
\(\{\delta<2\}\) has a material point within three and a
material path from that point out to radius \(1/4\), by
connectedness and the diameter lower bound. The first hitting
times are monotone in the radius, so pushing uniform probability
on the radius interval to the path gives ball masses bounded
by \(8s\) at radius \(s\). Mollifying at \(\epsilon/2\) gives
the bound \(C\min(1,s,s^3/\epsilon^2)\), and its inverse-distance
energy is \(O(1+|\log\epsilon|)\) by integrating against
\(ds/s^2\) on the three ranges separated by \(\epsilon,1\).
For a compactly supported Lipschitz function \(v\) zero at
\(\delta\le\epsilon\) and \(\delta\ge2\), pair its oscillation
from the enlarged cube mean with the mollified measure and a
cutoff supported inside the enlarged cube. The Dirichlet
inequality, followed by ordinary cube Poincaré for the cutoff
derivative, bounds the squared mean by \(C(1+|\log\epsilon|)\)
times the enlarged Dirichlet integral. Another cube Poincaré
and bounded overlap give
\[
          \int v^2\le C(1+|\log\epsilon|)\int|\nabla v|^2 .
\]

Unless the first access path already reaches clearance two,
its terminal vertex \(y\) satisfies \(k_0\le\delta(y)<2\)
and \(f(y)>0\) for numerical \(k_0>0\). Fix \(s_0<k_0/4\).
By the spherical estimate in §3 integrated in radius,
\[
   \fint_{B(y,s_0)} f\ \ge\ f(y)+\frac{s_0^2}{10}d(y).
\]
Set \(a_0=s_0^2/20\) and take
\[
        u=\frac{\rho}{1+c}(f-a_0d)_+,\qquad
                           \epsilon=k_1\sqrt\rho .
\]
Harmonicity of \(d\) preserves the lower Laplacian bound before
taking the positive part, so \(u\) is subharmonic in \(E\).
The ball mean is at least \(a_0\rho d(y)/(1+c)\gtrsim\rho^2\),
whence \(\int_{B(y,s_0)}u^2\gtrsim\rho^4\). The upper estimate
in (2) gives \(u\lesssim\delta^2\) and, more importantly,
\(u=0\) at \(\delta\le2\epsilon\) for fixed small \(k_1>0\).
The latter uses \(f/d\lesssim\delta^2/\rho\); division by the
variable denominator is avoided in the subharmonic test.

Let \(s\) be intrinsic distance from \(y\) in
\(\{\delta>\epsilon\}\), infinite elsewhere, and suppose
\(\delta<2\) at \(s<T\). For \(s_0\le t<t+l<T\) cut off
linearly in \(s\) over \([t,t+l]\) by \(\zeta\).
The product \(\zeta u\) extends by zero to a compactly
supported Lipschitz function, since \(u\) vanishes near the
internal boundary of this component, and \(s\) dominates
Euclidean displacement. Testing subharmonicity with
\(\zeta^2u\) gives
\(\int|\nabla(\zeta u)|^2\le\int u^2|\nabla\zeta|^2\).
Thus \(M(t)=\int_{\{s<t\}}u^2\) satisfies
\(M(t)\le C L l^{-2} M(t+l)\).
For \(l=C'\sqrt L\) this gives growth by factors at least two,
starting at \(M(s_0)\gtrsim\rho^4\). Since \(M(t)\lesssim t^3\)
for \(t<T\), at most \(O(L)\) steps are possible. This proves
the clearance doubling claim by the definition of intrinsic
distance and concatenation with the access path.

Repeat from each first point of doubled clearance, undoing
the initial scaling. Through the step starting at clearance
\(r\), the accumulated length is at most \(2C L^{3/2}r\),
and the current clearance is at least \(k\sqrt\rho\,r\).
This proves (4); the boundary start follows by path limits.
As in the principal note the exterior ball radius bound
inside \(B(x,r)\) is \(kL^{-3/2}r\), by stopping the successive
doublings at a fixed small multiple of \(L^{-3/2}r\).
