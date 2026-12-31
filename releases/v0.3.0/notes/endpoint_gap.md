> **Release v0.3.0 note.** Earlier endpoint proof using covariance matching.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# The loading endpoints force a quantitatively full ellipsoid

29 December 2026. Principal research. This bypasses support control
and indicator compactness in the parameter endpoint question. The
geometric estimates are self-contained given the directional
identity in [chords](chords.md). The isolation
consequences use separate results with the review status noted below.

## 1. Inequality

Center the volume centroid, write \(\Sigma\) for the covariance of
the uniform probability measure, \(T=5\Sigma\), \(A=T^{1/2}\),
\(E=A B_1\), \(r=(|\Omega|/|E|)^{1/3}\), and
\[
 \Lambda=\frac{\|A\|_{\rm op}^3}{\det A}\le\operatorname{cond}\Sigma .
\]
Let \(\mu_D\) denote uniform probability on \(D\). For any
solution in the repeated branch that is not an ellipsoid, one has
\(-1<c<1/2\) and
\[
 \boxed{\quad
 1-r^2\ \le\ \Lambda\min\left\{
        \sqrt{1-2c},\ h(c)\right\},
 \quad h(c)=\begin{cases}
       (3-\sqrt{1-8c})/2,& -1<c\le0,\\
       1,&0\le c<1/2 .
 \end{cases}\quad}                                             \tag{1}
\]
The following holds for every bounded open body, regardless of
the field conditions,
\[
                 W_2^2(\mu_\Omega,\mu_E)
                   \le \tfrac65\|A\|_{\rm op}^2(1-r).            \tag{2}
\]
Here \(W_2\) is the minimum quadratic transport cost to the power
\(1/2\). We need just one coupling.

Write \(\delta(n)\in[0,1]\) for the chord deficit and let
\(m=\int\delta\) with spherical probability measure. By the
loading identity,
\[
           (1-2c)m=3\int(e\cdot n)^2\delta(n).
\]

The scalar \(|e\cdot n|\) is uniform on \([0,1]\). The smallest
and largest possible right sides are obtained by filling \([0,m]\)
and \([1-m,1]\), respectively. Thus
\[
             m^3\le(1-2c)m\le 3m-3m^2+m^3 .
\]
For \(m>0\) these bound \(m\) by the minimum in (1).

Put \(B=A^{-1}\Omega,\ v=|B|\), with covariance \(I/5\).
The chord deficit transforms by
\(\delta_B(u)=\delta_\Omega(Au/|Au|)\). Indeed the directional pair
integral under this map acquires a factor \(\det A\,|Au|^2\)
cancelled by the inverse inertia quadratic. The spherical Jacobian
is \(\det A/|Au|^3\), as follows by polar integration of a cone.
Thus \(m_B\le\Lambda m\). But the trace formula gives
\[
        1-m_B=\frac5{8\pi v}\int_B\int_B
                         \frac{dX\,dY}{|X-Y|}\le r^2 .            \tag{3}
\]
The bound uses the ball of equal volume, radius \(r\), whose
double integral is \(6v^2/(5r)\) by spherical integration.
This proves (1).

For completeness, polarize \(B\) towards zero in an arbitrary
plane with positive distance from zero. Of two reflected points
keep a single occupancy on the side containing zero, and leave
double and zero occupancies unchanged. The double integral cannot
decrease, since for two points on the favored side their direct
distance is no greater than the crossed distance. Grouping the
four pairs proves the assertion. A common enclosing ball \(B_R\)
centered at zero is preserved and the missing mass
\(b=|B_r\setminus B|\) cannot increase.

There is such a plane giving a decrease at least
\(b^2/(64\pi R^3)\) if \(b>0\). In fact integrate the gain
in overlap over unit normals \(n\) with ordinary area and offsets
\(t\in(0,R)\). For each excess point \(X\) and missing point
\(Y\) there is the plane sending \(X\) to
\(Y=X-2(n\cdot X-t)n\) with \(n\cdot X>t>0\).
The Jacobian from \((n,t)\) to \(Y\) is \(2|X-Y|^2\).
The integrated gain is therefore at least \(b^2/(8R^2)\).
Iteration gives convergence in measure to \(B_r\), and the
interaction energy converges by the uniform local integrability
bound on \(B_R\). This proves the comparison in (3).

## 2. A transport estimate

Map the uniform ball \(B_r\) to \(B\) by the increasing triangular
map \(T_*\), first matching the first-coordinate distribution,
then conditional distributions in coordinate two, then in coordinate
three. At every step use the inverse cumulative distribution on
the target. This gives the desired pushforward by successive
one-dimensional changes of variable. For almost every \(x\)
in the ball the diagonal derivatives are positive and their product
is one. Indeed each is the ratio of the corresponding conditional
densities at input and output. To justify this with gaps in a
section, a one-dimensional target distribution with a density
has, for almost every quantile, a unique inverse point with
positive finite derivative of its cumulative distribution.
This follows by pushing the density forward by its cumulative
distribution and excluding flat intervals and non-Lebesgue points.
At those quantiles the inverse derivative is reciprocal.
The ratios telescope to the ratio of the constant joint densities.

On almost every coordinate line the relevant component is
nondecreasing, so its singular derivative is nonnegative. Using
one-dimensional integration by parts with weight
\((r^2-|x|^2)/2\), zero at the endpoints, yields
\[
       \int_{B_r} x\cdot T_*(x)\,dx
          \ \ge\ \int_{B_r}\tfrac12(r^2-|x|^2)
                            \sum_i \partial_i T_{*,i}\,dx
          \ \ge\ \tfrac35 r^2 v .
\]
Both \(x/r\) and \(T_*(x)\) have mean square \(3/5\) under
uniform probability on the ball. Thus \(r\le1\) and their
mean square difference is at most \(6(1-r)/5\).
Applying \(A\) to this coupling gives (2).

## 3. Consequences for the full question

With \(\operatorname{tr}T=3\) and \(\operatorname{cond}T\le k\),
every nonellipsoidal solution obeys
\[
 W_1^2(\mu_\Omega,\mu_E)
 \le W_2^2(\mu_\Omega,\mu_E)
 \le \frac{18}{5} k\min(\sqrt{1-2c},h(c)).
\]
In particular, conditional on uniform isolation
with its indicated proof and exact computations, there is a
positive gap from both endpoints for every fixed covariance bound.
No restrictions on tilt, projection or normalized diameter enter
the reduction. In the negative branch one can also use the earlier
[probability gap](probability_gap.md).
Combining that gap and [the negative strip reduction](negative_reduction.md)
at \(c_0=1/2\) gives a **universal gap above \(-1\)** subject
to those proofs. The positive endpoint still permits degenerating
covariance. These conclusions do not give numerical sizes for the
isolation constants.
