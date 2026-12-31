> **Release v0.3.0 note.** Candidate implication: volumetric overlap near the negative endpoint (not separately independently reviewed).
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# A volumetric overlap with the negative endpoint

30 December 2026. Additional candidate implication after
[the field matching audit](field_match_audit.md), with the same
original Lipschitz hypotheses and exact laws. This note uses the
archived Song v1.0.0 source
9B0FAB14 for the enclosing contact identity and the moment
argument in lines 125–134 and 187–206. It also assumes the
uniform exterior ball conclusion of
[Escape](exterior_escape.md) 9CDAD789 and the nested
criterion (10) from the audit. The additional arguments
below have not had separate independent review.

Let \(E\) be the open least-volume enclosing ellipsoid and
normalize its center to zero and its semiaxes to \(1\ge b\ge s>0\).
Write \(G\) for its squared-axis matrix, \(C=\sqrt G\),
\(e\) for the unit loading direction, \(g=\operatorname{tr}G-e^TGe\),
and
\[
 D=E\setminus\Omega,\qquad V=|D|,\qquad
 \eta=V/|E|,\qquad \delta=\tfrac23(1+c),\qquad
 \Lambda=\operatorname{diam}(\Omega)/|\Omega|^{1/3}.
\]

In particular \(g\ge b^2+s^2\).
The following bounds use only numerical constants including
the numerical exterior ball constant. For \(0<\delta\le\delta_0\)
with a sufficiently small absolute \(\delta_0\), I obtain
\[
                     V\lesssim\frac{\delta^4}{s^2 b g^2}.        \tag{1}
\]
Consequently there is a numerical \(\epsilon>0\) such that
\[
   0<1+c\le\epsilon s^{3/2} b^{1/2}\sqrt g
          \quad\Longrightarrow\quad \Omega=E.                   \tag{2}
\]
In particular \(0<1+c\le\epsilon'\Lambda^{-9/2}\) suffices
for some numerical \(\epsilon'>0\).
These assertions are about the indicated overlap near \(-1\).

## 1. A local mass bound

Choose \(\delta_0\le1/3\), so \(t=-c\ge1/2\) and
\(W=-K/(1+t)\) has kernel between \(1/(12\pi|x|)\)
and \(1/(4\pi|x|)\). On \(\bar\Omega\), the polynomial
\(p=q+\tau_G-x^TP_Gx/2\) of the field matching audit satisfies
\[
                   0\le W\chi_D=p\lesssim s\eta\asymp V/b .
\]
Here and below \(\Omega\subset E\) since \(\Omega\) is open.
For small \(\eta\) use (2) of that audit with the absorption
argument on the full ellipsoid. For \(\eta\) bounded below
use simply \(\int_E k(x-y)\,dy\le s\) for all \(x\).
Thus no prior small volume estimate is required.
It follows that
\[
             |D\cap B_r(x)|\lesssim r V/b
                         \qquad (x\in\bar E,\ r>0).             \tag{3}
\]

For \(x\in\bar\Omega\), use the lower kernel bound in the
preceding display. If \(d=\operatorname{dist}(x,\bar\Omega)>0\)
choose \(x'\in\bar\Omega\) realizing it. For \(r\ge d\) use
\(B_r(x)\subset B_{2r}(x')\), up to a null boundary. For
\(0<r<d\) put \(S=E\cap B_r(x)\). For \(0\le u\le1/2\)
consider the sets
\[
            S_u=(S/2)+(1/2-u)x+u x'.
\]
Convexity and \(S\subset E\), \(x,x'\in\bar E\), give
\(S_u\subset E\). They lie in balls of radius \(r/2\)
centered at \(x+u(x'-x)\), hence in \(B_d(x)\) since
\((r+d)/2<d\). In particular all of them are in \(D\).
Use \(u=j r/d\), \(0\le j\le\lfloor d/(2r)\rfloor\).
These balls have pairwise disjoint interiors and there are
at least \(d/(2r)\) of them. Thus
\[
       \frac{d}{16r}|S|
          \le |D\cap B_d(x)|
          \le |D\cap B_{2d}(x')|\lesssim d V/b .
\]
This proves (3) also at the opposite endpoints of chords
of the reference. These endpoints need not be in the
closure of the actual body.

## 2. Contact directions and deep points

Use Song's contact points \(p_i\), weights \(\alpha_i>0\)
of sum one, \(q_i=C^{-1}p_i\), \(n_i=G^{-1}p_i\).
The \(q_i\) have mean zero and second moment \(I/3\)
under the weights. Set
\[
 R_i=|p_i-y|,\quad \omega_i=(p_i-y)/R_i,\quad
 b_i=n_i\cdot(p_i-y),\quad k_i=b_i/R_i^3,\quad
 w_i=1-(e\cdot\omega_i)^2 .
\]
All kernels are integrable on the bounded reference since
\(0<b_i\le R_i/s\). The contact identity and the moment
inequality give
\[
 \mathcal I:=\sum_i\alpha_i\int_D w_i k_i
        =\delta\sum_i\alpha_i\int_D k_i,\qquad
                  \mathcal I\ge\frac{g}{18\cdot2^5}V .           \tag{4}
\]
Indeed with \(v=C^{-1}y\), \(b_i\ge |q_i-v|^2/2\).
For any unit \(u\), the weighted fourth moment of
\(u\cdot(q_i-v)\) is at least \(1/9\) by its second
moment. Diagonalize \(C(I-ee^T)C\) of trace \(g\) to
obtain \(\sum_i\alpha_i b_i R_i^2 w_i\ge g/18\) at each
\(y\). Now \(R_i\le2\).

Fix \(i\) and omit this subscript temporarily. Choose
\(L\ge3\) large enough below and then \(\delta_0\) so
\(L\sqrt\delta\le1/8\). For each \(y\in D\) put
\(\rho_y=L\sqrt\delta R(y)\). Call it deep for this
contact if \(\operatorname{dist}(y,\partial E)\ge\rho_y\).
I claim
\[
                \delta\int_{\rm deep} k_i
                           \le \tfrac14\int_D w_i k_i .         \tag{5}
\]
At each such \(y\) the ball \(B(y,\rho_y/2)\) lies in \(E\).
It contains an exterior ball for \(\Omega\) of radius
\(\kappa\rho_y/4\) by Escape, since \(y\) is in the closure
of the exterior by Lipschitz regularity. This in turn contains
a ball of radius \(\kappa\rho_y/16\) at distance at least
\(\kappa\rho_y/16\) from the line \(p_i+\mathbb R e\).
In \(B(y,\rho_y/2)\), \(R(z)\) is comparable to \(R(y)\)
and \(b_i(z)\ge b_i(y)/2\). For the latter inequality,
the supporting half-space at \(p_i\) gives
\(b_i(y)\ge |n_i|\operatorname{dist}(y,\partial E)\).
On the smaller ball \(w_i(z)\gtrsim\kappa^2 L^2\delta\).
It follows that
\[
 \delta k_i(y)\le C\kappa^{-5}L^{-2}\rho_y^{-3}
         \int_{D\cap B(y,\rho_y/2)} w_i(z) k_i(z)\,dz .
\]
The integral of \(\rho_y^{-3}{\bf1}_{|z-y|<\rho_y/2}\)
in \(y\) for fixed \(z\) is bounded by a numerical constant,
since \(\rho_y\asymp \rho_z\) there and all such points
lie in \(B(z,2\rho_z)\). Fubini and a sufficiently large
\(L\) depending only on \(\kappa\) give (5).

The part of \(\delta\int_D k_i\) on \(w_i\ge4\delta\)
is also at most \(\int_D w_i k_i/4\). Thus, with
\(S_i=\{y\in D:\operatorname{dist}(y,\partial E)<\rho_y,\ w_i(y)<4\delta\}\), (4) implies
\[
                 \tfrac12\mathcal I
                     \le\sum_i\alpha_i\delta\int_{S_i} k_i .     \tag{6}
\]
The deep set and the radius here are defined separately
for each contact. There is no overlap loss in summing the
weighted estimates.

## 3. The shallow angular sector

Fix \(i\) again. Use \(y=p_i-R\omega\) and set
\[
  A=n_i\cdot\omega,\qquad K=|C^{-1}\omega|,\qquad
  B=L\sqrt\delta/s .
\]
Here \(A\) is a directional coefficient. We have
\(0<A\le K\), \(|n_i|\le1/s\), \(k_i=A/R^2\), and
\[
 1-|C^{-1}y|^2=2RA-R^2 K^2,\qquad
       0<A-RK^2/2\le B \quad (y\in S_i).                        \tag{7}
\]
Indeed \(A=q_i\cdot C^{-1}\omega\). For a nearest boundary
point \(z\) of the reference the first left side is at most
\(2|C^{-1}(z-y)|\le 2\operatorname{dist}(y,\partial E)/s\).
This is the geometric loss \(1/s\) in (7). The angular set
\(w_i<4\delta\) has area \(O(\delta)\) on the unit sphere,
and each of its two caps has \(|\omega-e'|\le3\sqrt\delta\)
for the corresponding \(e'=\pm e\).

First take \(A\le10B\). On a dyadic shell \(r<R\le2r\)
the cone volume is \(O(\delta r^3)\), while the mass bound
(3) at \(p_i\) gives \(O(rV/b)\). The contribution to
\(\delta\int_{S_i}k_i\) on this part is at most
\[
         C\delta B\sum_{r\ {\rm dyadic}}
                        \min\{\delta r,V/(br)\}
          \lesssim \delta B\sqrt{\delta V/b}.                   \tag{8}
\]
Both geometric tails are summable by splitting at
\(r=\sqrt{V/(b\delta)}\) if \(V>0\).

On the part \(A>10B\), use one of the two caps and put
\[
 A_0=n_i\cdot e',\qquad K_0=|C^{-1}e'|,\qquad
 R_* = 2A_0/K_0^2 .
\]
Each of \(|A-A_0|,|K-K_0|\) is at most \(B\) by \(L\ge3\).
In a nonempty cap portion, \(K_0\ge A_0>9B\),
\(A\asymp A_0\) and \(K\asymp K_0\).
Condition (7) gives \(R\asymp R_*\) and
\[
              |R-R_*|\lesssim B/K_0^2 .                         \tag{9}
\]
For the latter first replace \(R\) by \(2A/K^2\)
at cost \(2B/K^2\), then bound the denominator change by
\(C A_0 B/K_0^3\le C B/K_0^2\). The angular shift is
\(O(R_*\sqrt\delta)\lesssim B/K_0^2\) since \(A_0\le1/s\).
Thus the whole portion lies in a single ball of radius
\(C B/K_0^2\) centered at \(p_i-R_*e'\in\partial E\),
the opposite endpoint of the exact axial chord.

The mass there is at most
\[
         C\frac{B}{K_0^2}\min\{\delta R_*^2,V/b\},
\]
using polar area times the length in (9), and (3) for
the ball. Consequently its weighted integral is at most
\[
  C\delta\frac{A_0}{R_*^2}\frac{B}{K_0^2}
              R_*\sqrt{\delta V/b}
       \lesssim \delta B\sqrt{\delta V/b},                      \tag{10}
\]
where the last constant is independent of both aspect ratios
because \(A_0/(R_* K_0^2)=1/2\). No lower bound on the cap
angle to the principal axes was used. If \(B\) is so large
that \(A>10B\) is impossible, (8) already covers the sector.

## 4. Combining the estimates

Equations (4), (6), (8) and (10) give
\[
   g V\lesssim\delta B\sqrt{\delta V/b}
          \lesssim\frac{\delta^2}{s}\sqrt{V/b}.
\]
For \(V>0\) division by \(\sqrt V\) and squaring proves
(1), also immediate at zero volume. Since \(|E|=4\pi bs/3\),
\[
                 \eta\lesssim\frac{\delta^4}{s^3 b^2 g^2}.
\]
Thus (2) makes \(\eta\le c_2s^3\) for the numerical
threshold in the nested criterion (10) in
[the audit](field_match_audit.md). Choose \(\epsilon\) small
enough first to ensure \(\delta\le\delta_0\), using \(g\le2\).
That criterion applies since \(t\ge1/2\) and \(\Omega\subset E\).
The conclusion is an ellipsoid, which must be its own enclosing
ellipsoid by minimality.

Finally \(s^{3/2} b^{1/2}\sqrt g\ge(bs)^{3/2}\).
For \(A_E=\operatorname{diam}(E)/|E|^{1/3}\),
\(A_E^{-3}=\pi bs/6\). The first two normalized contact
moments give \(\operatorname{diam}(\Omega)\ge2/\sqrt3\)
in these units. Indeed the range of the longest-axis
coordinates of the contact points has length at least twice
the standard deviation \(1/\sqrt3\). Together with
\(|\Omega|\le |E|\), this gives
\(A_E\le\sqrt3\Lambda\), establishing the claimed
\(\Lambda^{-9/2}\) sufficient condition.

The new estimate does not give a parameter interval of fixed
positive width without a bound on \(\Lambda\). Its key inputs
are the one-sided, unsigned mass control in (3), the quantitative
exterior ball constant used in (5), and isolation at the
one-sided relative volume threshold \(c_2s^3\).
