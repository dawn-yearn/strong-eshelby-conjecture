# Exact dependence on the common material and an invariant of the spheroidal slice

1 January 2027. A symbolic experiment suggested the results below. All algebra is over formal perturbations of a sphere unless a convergent evaluation is specified. The physical normalization and the degree theorem are in [drop.md](drop.md). The physical scalar \(c\) belongs to a single eigenstress. The auxiliary variable \(x=-1/c\) used below is not a spatial coordinate.

## 1. Which rows can be removed

Use \(X=-U,\ Z(X)=-V(-X)\) in the sense of the inverse map in [the degree note](drop.md). Equivalently \(Z(X)=-\mathcal V(-X)\). Write \(u=|w|^2,\ t=v_3\). For spin \(m\ge0\) and parity \(e=0,1\) use the monic harmonic with leading term \(w^m t^e u^i\), and use the conjugate at negative spin. Denote an output coefficient by \(Z[m,e,i]\). Every occurrence of a negative label is treated as an independent formal variable before restriction to real data. At spin \(m\) the monic first even polynomial is \(u-a_m\), \(a_m=2(m+1)/(2m+3)\). Its squared norm relative to \(w^m\) is \(4(m+1)/[(2m+3)^2(2m+5)]\), by integrating against \((1-t^2)^m\). In particular the material condition reads
\[
 F_m=Z[m,0,1]-b_m(c-c_m)X_m=0,\quad
 c_m=\frac1{2m+3},\qquad b_m=\frac{(2m+5)(2m+3)^2}{2(m+1)(2m+1)}
 \qquad (m\ge3).
\]
Here \(X_m\) is the coefficient on \(w^m\). Use conjugate equations at negative spin. All other independent high outputs are
\[
 \mathcal A=\{Z[m,e,i]: |m|+e+2i\ge5,\ e+2i\ge3\},\qquad \mathcal A=0.
\]
Keep the allowed low input fixed, and define defects
\[
 Y_m=X_m-\frac{Z[m,0,1]}{b_m(c-c_m)}\qquad (c\ne c_m).
 \tag{1}
\]
At resonance leave \(X_m=Y_m\) and retain \(F_m\). Since \(Z=X+X^2+\cdots\), the first term in the numerator of the fraction has order two. The inverse \(X(Y)\) is unique order by order. The low degrees count as formal parameters of degree one. For finitely many sources, all outputs at each order have finite support. The nonresonant material equations are exactly \(Y_m=0\). In particular freely varying a nonresonant Y is studying a response to a prescribed *defect*, not constructing solutions. The fixed-\(c\) experiment preserves the linear defect of each active seed and has zero higher defect at every eliminated spin. A separate resonant experiment also varies \(c\) as one common formal scalar and solves the retained equation, without solving \(\mathcal A=0\).

## 2. A rational function theorem

Allow a high seed of either sign and any degree-two seeds of spin \(0,\pm1,\pm2\). For a multiset \(I\) of seeds put \(n=|I|\), \(s=\sum I\), \(L=\sum_{m\in I}\max(|m|,2)\), \(e=(L-s)\bmod2\) in \(\{0,1\}\), \(H=(L-|s|)/2\) rounded down. All statements in this section concern the rational map away from its resonances. For each \(r\ge3\) put \(d_r(I)=0\) at singletons and otherwise set
\[
 d_r(I)=\mathbf1_{\{|s|=r,\ e=0,\ H\ge n-1\}}
       +\max_{I=J\sqcup K,\ J,K\ne\varnothing}
                (d_r(J)+d_r(K)).
 \tag{2}
\]
Then each coefficient of \(X(Y)\) and \(Z(X(Y))\) on I has the form
\[
 \frac{P(x)}{\prod_{r\ge3}(x+2r+3)^{d_r(I)}},\qquad
 \deg P\le \sum_r d_r(I).
 \tag{3}
\]
In particular the coefficient has no pole at infinity. The maxima need not be attained simultaneously.

Indeed \((c-c_r)^{-1}=-x(2r+3)/(x+2r+3)\). A new correction in (1) carries at most this single new pole. It has spin s by rotation and parity e by reflection, and can occur only when \(|s|\le 2+L-2n\) by applying the degree theorem to the numerator at index 1. More explicitly, a corrected input on a proper block B already has degree at most \(2+\sum_{a\in B}(\ell_a-2)\). In a nonlinear output this gives the bound \(4+L-2n\), so the new sectoral input again satisfies the shifted bound. The correction criterion in (2) follows. Nonlinear terms are products on disjoint proper blocks, with scalar projection coefficients independent of \(c\). A partition into more than two blocks can be refined into binary groupings. The maxima in (2) dominate every such sum by induction. This proves (3), including boundedness at infinity. The raw map is \(x=0\), and \(c=0\) is the value at \(x=\infty\).

The [implementation](observables.py) uses \(d+1\) integers starting at zero for a bound d, clears the denominator, interpolates by exact forward differences and cancels every removable factor by integer division. The excess points for smaller bounds, \(x=-8,-10\), and infinity must all agree before an output is accepted. The first two extra values straddle the first material pole. A cancelled pole in one output does not define the resonant nonlinear map. The latter has a free coordinate and an extra equation. We keep the resonant computations separate.

## 3. A material-independent quadratic response, to every order in an axial background

Let the low input be \(h(u-2/3)\), with no tilt or horizontal anisotropy. Differentiate only in the **high** seeds and keep h formal. Along this background \(Z[m,0,1]\) has linear high response \(L_{|m|}(h)X_m\) by rotation, where \(L_m(0)=0\). Every forbidden row has zero constant and zero first high derivative. Indeed only spin m and even parity are possible on a single input at m, and its degree is at most \(m+2\) at every power of h. The degree bound for the pure low background is four. Thus for the inverse of (1) the linear high response is diagonal with factors
\[
 T_m(h,c)=\left(1-\frac{L_m(h)}{b_m(c-c_m)}\right)^{-1},
\]
or one if the coordinate is retained. For every forbidden output A the exact two-high coefficient satisfies
\[
 [Y_pY_q]\,A(X(Y),h)=T_{|p|}T_{|q|}\,[X_pX_q]\,A(X,h).
 \tag{4}
\]
The second derivative of the coordinate change drops out because the first high derivative of A vanishes. This works for repeated labels by the ordinary Taylor convention. It also works if different sets of spins are retained. Thus every real scalar combination of these Hessians changes by the same diagonal congruence. In any finite real set of modes where the maps are defined with nonsingular real diagonal factors, inertia is preserved. There is no conclusion about a divergent sum or a singular material pivot. This explains why changing \(c\) at quadratic high order on this slice cannot remove indefinite directions. It points to higher high-order interactions and to backgrounds which produce a nonzero first axial derivative.

## 4. An exact diagnostic found in the samples

Take \(p,q\ge3\). The coefficient of \(hY_pY_{-q}\) in the forbidden harmonic with leading monomial \(w^p\bar w^q\) is
\[
 4\left[2d(p+1,q+1)-d(p,q)-a_p-a_q
       +\frac1{b_p(c-c_p)}+\frac1{b_q(c-c_q)}\right],
 \qquad d(p,q)=\frac{2pq}{2p+2q-1}.
 \tag{5}
\]
Omit the corresponding fraction at each retained spin. To see this, the raw cubic is
\(X D(X^2)-(2/3)D(X^3)\), D denoting spherical degree. On \(w^p\bar w^q\), D has top multiplier \(p+q\) and next coefficient \(-2d(p,q)\). The top cubic cancels, and the next coefficient is the first four terms of (5), including the factor four. Terms from the constant \(-2/3\) in the axial perturbation cancel. Now \(L_m(h)=2h+O(h^2)\) and the raw quadratic coefficient is 2, giving the two remaining fractions by (4).

On the diagonal \(p=q=m\) the raw value is
\[
 A_m=\frac{8m(8m^3+2m^2-7m-2)}{(2m+3)(4m-1)(4m+3)}>0 .
\]
With both high coordinates eliminated, its zero is
\[
 c_*=\frac{8m^4-22m^3-33m^2-4m+2}{m(2m+5)(8m^3+2m^2-7m-2)} .
\]
For \(m=3\) this is \(-23/633\), the unique negative zero in this diagonal family. For \(m\ge4\) the numerator has strictly positive coefficients after replacing m by \(4+z\), and \(0<c_*<c_m\) by \(c_*=c_m-8/(b_m A_m)\). The observed cubic at \(m=3\) was \((5064-184x)/(165(x+9))\), including a sign reversal for negative \(c\). Its sign does not contradict (4), which concerns the entire series in h.

There is also a simple obstruction after removing all additive row and column terms in (5). For a real finite vector \(v=(v_p)\) with zero sum put \(f(t)=\sum v_p t^p\). The quadratic pairing of the array in (5), divided by four, is
\[
 \int_0^1 t^{1/2}\big((2t^2-1)f'(t)^2-f(t)^2\big)\,dt .
\]
Indeed \(d(p,q)\) is the Gram kernel of the derivatives of the monomials for the indicated weight. Expand \(2((tf)')^2-(f')^2\) and integrate by parts using \(f(1)=0\). The values for \(t^3(1-t)\) and \(t^3(1-t)^2\) are respectively \(28178/692835\) and \(-15296/111546435\). This is a test of a particular array across distinct output harmonics. It does not exclude other test weights or positivity on the solution set.
