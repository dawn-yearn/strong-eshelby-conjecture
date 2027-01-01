# A single scalar cubic detects every nonellipsoidal far field

1 January 2027. Conditional theorem with a finite symbolic certificate.
It applies in particular at all repeated loads left open in the project.
The outstanding step for the original conjecture is a global constraint
on this one scalar. Neither its zero trace nor its zero total integral
is known to supply the needed constraint.

## 1. Criterion

Center the body at its centroid. Let \({\cal R}\) be the spin
polynomial in [mixed.md](mixed.md), evaluated on
\(X=D^2 N_e,\ B=2D^3(H_{ee}-cN)-\mathscr E D^3N\).
The scalar \({\cal R}/i\) is real. It uses just the determining pair,
has degree three, and is also a constant-coefficient Jacobian
three-form. It vanishes for any ellipsoid in the entire exterior,
and on smooth exterior faces of a two-law body. It is odd under
reflection in a plane containing e.

**Theorem.** Suppose \(c\notin\{-2,1/2\}\). For a bounded connected
Lipschitz body with affine \(N_e\), either the body is an ellipsoid
or it is invariant under rotations about the line through the centroid
in direction e, provided the following hypothesis holds.

* In spherical coordinates with polar axis e there are radii
  tending to infinity on which, on each latitude in a fixed open
  interval of polar angles, \({\cal R}/i\) has one weak sign as a
  function of azimuth. The sign may depend on the radius and latitude.

In particular \({\cal R}=0\) on **one exterior open set** suffices,
by analyticity and connectedness of the exterior. The conclusion
also holds assuming \({\cal R}\) is independent of azimuth on those
circles. For the full two laws the rotational case is already covered
by the axisymmetric theorem (working reference not included: research/20261226_principal/AXISYMMETRIC_RIGIDITY.md).
The excluded loads lie in known parameter ranges. No axial alignment,
convexity, reflection or boundary analyticity is used for the stated
first-law dichotomy. In the rotational case \({\cal R}\) vanishes
regardless of whether the horizontal second law holds.

**Principle of the proof.** The linearization about the monopole
detects every positive and negative angular frequency in the first
unmatched multipole. It cannot detect the frequency zero. However,
two orders later any nonaxial quadrupole mixes that error back into
the same scalar. Five Taylor coefficients near the axis already
make this impossible. If the quadrupole itself is axial we obtain
rotation invariance, including the passage from the exterior to the
actual body.

## 2. Fields and expansion

Use [far.md](far.md) for normalization, convergence at infinity and
the Laplacian recursion. Normalize total mass to \(4\pi/3\). Write
the pair of homogeneous potentials of order l as \(N_l,H_l\)
with degrees \(-l-1,1-l\). The angular frequencies of these
terms satisfy \(|m|\le l\). Indeed \(N_l\) is an exterior harmonic of
degree l and
\[
           H_l=|x|^2 N_l/(2-4l)
                    +\text{an exterior harmonic of degree }l-2
\]
for \(l\ge2\), by applying the Laplacian. The decomposition follows
also from expanding the two kernels in homogeneous powers. The
dipole is absent.

For a fixed \(m\ge0\), with \(\xi=x+iy,\eta=x-iy\), \(L=l+m+1\),
\(L_j=L+2j\), the order-l fields have the expansion near the pole
\[
 \begin{split}
 N_l&=\sum_{j\ge0}p_j\alpha\,\xi^{m+j}\eta^j z^{-L_j},\\
 2\partial_{ee}H_l&=\sum_{j\ge0}p_j(\beta-2j\alpha)
                                 \xi^{m+j}\eta^j z^{-L_j},\\
 p_0&=1,\qquad p_{j+1}=-p_j L_j(L_j+1)/(4(j+1)(m+j+1)).
 \end{split}                                                   \tag{1}
\]
Here \(l\ge3\) until the use of the quadrupole below. Both amplitudes
are allowed to be complex and \(\alpha=0\) is permitted. The same
formulas apply to the monopole with \((\alpha,\beta)=(-1/3,0)\)
and to the two positive quadrupole modes \(m=1,2\) with
\(\beta=-2m\alpha\). For the latter assertion only the particular
term \(|x|^2 N_2/(2-8)\) contributes.

Work on \((s,0,1)\) at large dilation, putting \(q=s^2\).
The functions of direction are analytic on the entire sphere
before selection of a meridian. Changes between the unit sphere
and this section multiply each homogeneous coefficient by a
positive factor independent of azimuth. In the spin slots of
[mixed.md](mixed.md), a mode in (1) contributes to the \(-r\)
slot of \(D^3N_l\) at this point the sum over j of
\[
 p_j\,2^r(m+j)^{\underline r}(-1)^{3-r}(L_j)_{3-r}
                      s^{m+2j-r}\alpha                         \tag{2}
\]
where the underlined factorial is falling, the other rising.
In the \(+r\) slot replace \(m+j\) by j in the falling factorial.
For B replace the last factor \(\alpha\) in either slot by
\(\beta-(2j+3-r+2c)\alpha\). Slots of X are those of the first
cubic for \(r\le2\). The nonzero azimuthal phases follow by
rotation covariance. In a scalar of weight zero the phases of
the derivative slots cancel, leaving the sum of the input
frequencies. Thus at a rotationally invariant base the derivative
separates the m modes.

## 3. The monopole derivative at all positive frequencies

Let \(l\ge3,\ 1\le m\le l\). We claim that a zero derivative of
\({\cal R}\) at the monopole on a mode (1), identically in direction,
forces \(\alpha=\beta=0\). For reproducibility here is the algebra.
Multiply each monopole input by \((1+q)^{7/2}\). The slots of
\(D^3N_0\) are \(v_r=(2-3q,s(4-q),5q,5s^3)_r\), and those of B
are \((7q/(1+q)-3-2c)v_r-s\partial_s v_r\), for both signs of r.
At this scaled input the partials of \({\cal R}\) in the negative
slots \(X_{-r},B_{-r}\) are \(-8s^r A_r,-8s^r D_r\) with
\[
\begin{split}
 A_1&=2(2c(q+1)-q+4)^2,\\
 A_2&=4c^2(q+1)^2+c(-6q^2+8q+14)+2q^2-q+22,\quad A_3=0,\\
 D_1&=4c(q+1)^2-2q^2-19q+8,\\
 D_2&=2c(q+1)^2-q^2-7q+14,\qquad D_3=5 .
\end{split}                                                    \tag{3}
\]
Positive slots have opposite sign, zero slots give zero. This follows
by direct differentiation of the cubic. The common multiplication
of the monopole inputs affects only a nonzero overall factor.

Write \(k=m+2j,\ U=k+l+1\). The three differences of slot
coefficients from (2) after removing the common \(2m p_j\)
and matching their powers with (3) are
\[
       K_1=U(U+1),\quad K_2=-2(k-1)U,\quad
       K_3=3k^2+m^2-12k+8.
\]
Thus up to common factors the equation is
\(\sum_j p_j q^j (D\beta+A\alpha)=0\), where
\[
 D=\sum D_r K_r,\qquad
 A=(A_1-2D_1)K_1+(A_2-D_2)K_2-(k-m+2c)D .
\]
To compare coefficients for \(j\ge2\), put
\[
 b(k)=-\frac{k^2-m^2}{(k+l-1)(k+l)},\qquad
 T f=(k+l)(k+l-1)(k+l-2)\big(
 f_0(k)+b(k)f_1(k-2)+b(k)b(k-2)f_2(k-4)\big),
\]
where \(f_i\) is the coefficient of \(q^i\) in f. Here
\(b(k)=p_{j-1}/p_j\). After cancellation \(F=TD,\ G=TA\)
are polynomials of degree at most three in k. Therefore
\(F\beta+G\alpha=0\) identically in k. In particular for \(r=1,2\)
\[
 \begin{split}
 F(r-l)&=2(2c-1)(l+3)((l-r)^2-m^2)((l+2-r)^2-m^2),\\
 G(r-l)&=(l+m+1-r)F(r-l).
 \end{split}
\]
These are evaluations of the polynomial identity after clearing
denominators. When \(m\le l-3\) both are usable and give distinct
ratios, proving the claim.

At \(m=l,l-1,l-2\) respectively the surviving evaluation gives
\(\beta/\alpha=-2l,-2l+2,-2l+2\), or both entries zero.
Discarding nonzero constant factors in l, the remaining polynomials
\(G+(\beta/\alpha)F\) are respectively
\[
\begin{split}
 &(2c-1)(k+l)(k+l-1)(k+l-2),\\
 &(k+l-2)(k+l-1)
 \{(4cl-4c-2l+7)k+4cl^2-16cl+6c-2l^2+13l-3\},\\
 &(k+l-2)(k+l-1)
 \{(2cl-4c-l+7)k+2cl^2-12cl+26c-l^2+11l-8\}.
\end{split}
\]
In the second line the braces at \(k=-l\) give
\(-3(2l-1)(2c-1)\). In the third a vanishing k coefficient gives
\(c=(l-7)/(2(l-2))\), leaving \(25(l-3)/(l-2)\) at \(k=-l\).
The only new exceptional pair is \(l=3,c=-2\).
See [angular.py](angular.py) and [exact output](angular.log).

## 4. Transfer through the quadrupole

Suppose the mass-normalized quadrupole has a nonzero azimuthal
amplitude \(\gamma\) at \(m=1\) or \(m=2\). Compare to the ellipsoid
matching the full covariance and mass. If there is a first unmatched
pair of homogeneous potentials, let its order be \(l\ge3\).
The scalar on the comparison field vanishes. The order-l term
after removing the overall dilation power \(-12\) in the cubic
is its monopole derivative applied to the difference. This has zero
azimuthal average because the m=0 input is invariant under meridian
reflection, while \({\cal R}\) is odd. If this term were nonzero
at some latitude of the specified interval it would take both signs
there after division by i, contradicting the hypothesis for large
radii. Thus it vanishes identically by angular analyticity.
The same conclusion holds under azimuthal constancy. By §3
only the m=0 error can remain. At order \(l+1\) repeat the
argument since the order-one pair is zero.

At order \(l+2\), the only terms are the monopole derivative
applied to that order's difference and the second derivative at
the monopole applied to the order-l difference and the common
quadrupole. Indeed \(2l>l+2\), and there is no dipole. The new
sum again has zero azimuthal average since the frequency-zero
parts of both terms vanish by reflection. Consequently the sum
must vanish by the same sign argument. We prove that its m
component already forces the two order-l amplitudes to vanish.

Here is a small exact certificate over \(\mathbb Q[l,c]\).
Let \(P\) be the monopole input, \(Q\) the order-two frequency-m
input with amplitudes \((1,-2m)\), and \(Z_{r,a}^{u,v}\) the
order-r frequency-a input with amplitudes \((u,v)\), all via (2).
Make four columns by taking first \((u,v)=(1,0),(0,1)\) in
each of the two expressions
\[
  d{\cal R}_{P}(Z_{l+2,m}^{u,v}),\qquad
  d^2{\cal R}_{P}(Q,Z_{l,0}^{u,v}).
\]
The five rows numbered 0 through 4 are the coefficients of
\(s^{m+2j}\), \(0\le j\le4\). They annihilate the column of unknowns
\((\alpha_{l+2,m},\beta_{l+2,m},\gamma\alpha_{l,0},
\gamma\beta_{l,0})^t\). In forming these entries each cubic monomial
with spin slots \(r_1,r_2,r_3\) only requires series indices adding
to \(j+\sum |r_i|/2\le j+3\). Sum all six assignments of the
three inputs to its three factors, with multiplicity. For the first
expression use \(P,P,Z\) and divide by two. This defines the
entire matrix by rational polynomial arithmetic.

Let \(d_3,d_4\) be minors with rows \(0,1,2,3\) and \(0,1,2,4\).
With \(C=l^3(l-2)^2(l-1)(l+1)^2(l+2)^2(l+3)^2(l+5)^2\), their
common factors to remove are
\[
 D_1=C(c+2)(l+1)(l+4)^2,\qquad D_2=C(l+5)
\]
for \(m=1,2\), respectively. The resultant in c of \(d_3/D_m\)
and \(d_4/D_m\), made primitive with positive leading coefficient,
has the following checks.
| m | degree in l | shift h giving all strictly positive coefficients in \(l-h\) | integer roots \(3\le l<h\) |
|---|---|---|---|
|1|7|11|10|
|2|30|5|none|

For \(m=1,l=10\), \(d_3\) and the minor in rows \(0,1,3,4\) are
nonzero constant multiples of \((c+2)(4c+3)\) and
\((c+2)(111519c+83686)\), respectively. These have no allowed
common root. Thus rank four holds for every required l and c.
The two order-l errors vanish, a contradiction.
Matrix generation (working reference not included: research/20270101_principal/cubic/mix_order.py), certificate (working reference not included: research/20270101_principal/cubic/mix_check.py)
and output including all primitive coefficients (working reference not included: research/20270101_principal/cubic/mix_check.log)
permit an exact replay. This is a finite computation in indeterminates,
not extrapolation in the order or the material parameter.

The potentials therefore agree with the comparison near infinity.
Use the confocal adjustment and the first-law recovery (working reference not included: research/20270101_principal/cubic.md)
to obtain equality of bodies.

## 5. Axial quadrupole

If the quadrupole has no nonzero angular frequency, compare the
potentials to their own rotational averages. The averages need not
come from an indicator. They have \({\cal R}=0\) by symmetry, and
the two pairs agree to order two. Any first difference has no
frequency zero. The sign argument and §3 eliminate it at once.
Thus the Newtonian potential is rotationally invariant near infinity.

For clarity, let \(L=(e\times x)\cdot\nabla\). The infinitesimal
rotation \(LN\) vanishes near infinity and is harmonic off the
closed body, hence zero throughout the exterior. Exterior connectedness
follows from the first law, for example by the vertical interval
property or the cavity argument (working reference not included: research/20270101_pair/CUBIC_AUDIT.md).
By continuity \(LN=0\) also on the boundary. In each vertical
interval of the body,
\(\partial_e LN=L\partial_e N\) is constant along that interval
because \(N_e\) is affine. Its primitive LN has zero endpoint
values, hence vanishes throughout. Thus \(LN=0\) everywhere.
Taking the distributional Laplacian gives \(L\chi=0\). Rotation
invariance almost everywhere is upgraded to equality of open sets
by the one-sided Lipschitz boundary convention.

## What remains

Every nonellipsoidal full candidate in the open material range
would have to develop both signs of the scalar on a distant
latitude despite its zero boundary trace and its zero exterior
integral. The local six-parameter representation need no longer
be propagated in full. An argument just from a vanishing integral
would be insufficient. It is also possible to seek a different
constraint ruling out the sign-changing leading harmonics directly.
