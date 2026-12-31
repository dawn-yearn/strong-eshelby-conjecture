> **Release v0.3.0 note.** Earlier ordered-sector separation result (superseded in that sector).
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# Separation of all three moments in the ordered sector

30 December 2026. This note turns order under changes of angle
into an exclusion of **two equal limiting moments**, with no
assumption that the third moment is close to them. The result
is conditional on the cited project arguments for reflection,
regularity, moving planes and local isolation at a spheroid.
All compactness steps between those inputs are given here.

## 1. Statement

Assume the two physical laws at \(0<c<1/2\), aligned response
\(N_z=az\) in the body, and write
\(H_{zz}-cN=Q_0+X^\top C X/2\) there in centroid coordinates.
Assume that **the horizontal block of \(C\) is negative
semidefinite**. There is no assumption on its vertical entry.
Use physical probability covariance \(\Sigma\) normalized to
trace \(3/5\).

For every finite \(L\), a nonellipsoid in this class with
\(\operatorname{cond}\Sigma\le L\) must satisfy
\[
                  \min_{i\ne j}|\lambda_i(\Sigma)
                         -\lambda_j(\Sigma)|\ge\epsilon(L)>0.
                                                               \tag{1}
\]
The indices here count multiplicity. There is no claim of
an effective value for the constant. In addition the class
has a uniform centered inner and outer ball and is precompact
in indicator \(L^1\). We give an elementary proof of the
support part in this sector independent of
general confinement.

The comparison on tensor levels
and its [physical application](schur_estimate.md)
led to this question since those tests alone lose strength
in a sector where the lifted quadratic approaches zero.
The proof of (1) does not require the tensor inequality.

## 2. Order and inner radius

By the reflected comparison
including §6, the body has three orthogonal coordinate reflections,
centered interval sections along each axis, and an ordering of
axes by angular monotonicity. Here the lifted horizontal entries
in that reference are \(-2C_{ii}\). Both are nonnegative, so
for any pair one can use a horizontal entry for the positive
translation test, including when the other entry is vertical.
That reference uses the smooth even lift provided by the two
laws. Diagonalize the horizontal block, retaining the physical
vertical axis. For the next argument relabel the three physical
coordinates in **increasing** order of the entries of the lifted
polynomial (using a single vertical representative).

In an orthant, at fixed \(X_i^2+X_j^2\) and fixed remaining
coordinate, shifting squared radius from axis \(j\) to \(i<j\)
preserves membership. Indeed the generating boundary can only
be crossed outward in the opposite direction by the strict
normal order, with rotational invariance in case of equal
entries. The property at the axes follows by continuity and
openness, or by applying the comparison to a slightly larger
multiple of the point first. The reflections and interval
property make the body downward closed in the absolute
coordinates. In particular the origin belongs, and with
\(D\) the axial intercept on axis 3 the open ball of radius
\(D\) belongs, by successively distributing squared radius
from that axis to the other two. Conversely \(|X_3|\le D\)
on the body. Hence
\[
                   D\ge\sqrt{\Sigma_{33}}\ge 1/\sqrt{5L}.
\]
The covariance is diagonal by reflection. Its entries decrease
in the same index order by swapping the coordinates in the
integral of \(X_i^2-X_j^2\). In particular the bound gives
a lower volume. There is an upper volume by the trace bound,
for at least half the body lies in a fixed ball by Markov's
inequality.

## 3. No escape along an axis

Take a sequence, fixing the permutations and coordinates by
subselection and rigid motions, and take \(c_j\to c\in[0,1/2]\).
We briefly return to the notation \(z\) for the vertical variable.
The indicators have a subsequence converging in \(L^1\) to
a downward-closed indicator \(\chi\). In detail, extract
pointwise limits at all positive rational triples in the
positive orthant. Take the union of open centered coordinate
boxes with those rational radii where membership is eventually
one. Interior points belong eventually, points outside the
closure fail membership eventually by taking a smaller rational
triple, except possibly on coordinate planes. The boundary has
zero volume since in the open orthant every line parallel to
\((1,1,1)\) has at most one boundary point. Use reflection
and the second moment to control the tails. The resulting
open set \(\Omega_*\) is connected, contains the common ball
and is the interior of its closure.

The kernels of \(N_z,H_{zz}-cN\) are bounded by a constant
times \(|X|^{-2},|X|^{-1}\), respectively. Truncation gives
uniform convergence of the potentials to those of \(\chi\),
and they vanish at infinity. On the common ball this also
gives convergence of the fitted coefficients. The limiting
first-law coefficient is positive. In fact \(N_z=az\)
on the open limit, and by symmetrizing
\[
 a\int z^2\chi=\frac1{8\pi}\iint
            \frac{(z-z')^2}{|X-Y|^3}\chi(X)\chi(Y)\,dX\,dY>0 .
\]
Both sides are finite by the volume and moment bounds.
Thus there is no escaping vertical intercept.

If an intercept along a horizontal coordinate tends to infinity,
the second law holds on that entire limiting ray since its
compact initial segments belong eventually. The fitted
polynomial along it must vanish identically by decay.

Writing \(l\) for this horizontal unit vector gives
\[
        (1-2c)\int\frac{\chi(Y)}{|r l-Y|}\,dY
          =\int\frac{Y_z^2\chi(Y)}{|r l-Y|^3}\,dY
                    \quad(0<r<\infty).
\]
The right side is positive, so \(c<1/2\). Integrate in
\(R<r<2R\). The left side is bounded below independently
of large \(R\) by the common ball. The right side tends
to zero by dominated convergence, since integration of
\(Y_z^2/|r l-Y|^3\) over the whole line gives at most two
for almost every \(Y\). This is impossible. Downward closure
now gives a common outer radius and convergence of all second
moments.

## 4. One small gap forces a spheroid in the limit

Suppose two covariance entries approach each other, say on
axes \(i<j\). Use \(\sigma\) for their transposition. On
\(|X_i|>|X_j|\) we have
\(\chi_k(X)\ge\chi_k(\sigma X)\)
for each indicator in the sequence. Thus the integral of
\[
        |X_i^2-X_j^2|\,|\chi(X)-\chi(\sigma X)|
\]
is zero by the convergence just proved and the swap formula.
On almost every coordinate circle in this plane the indicator
in the first quadrant is monotone as a function of angle.
This follows by Fubini from a.e. convergence, since each
indicator has that property. Invariance under swapping the
two coordinates forces constancy on the circle up to a null
set. With reflections we have full rotational invariance of
the limit in that plane, as an open set by regular openness.

If the plane contains the vertical axis, invariance rotates
the equation \(N_z=az\) into the same equation on a second
coordinate. Then \(\Delta N=1\) gives a constant Hessian
in all the open limit. If the plane is horizontal, write
\(N=f(p)+az^2/2\) there. The planar projection is a disk
by rotation and downward closure. Hence \(f\) is smooth,
radial and has constant Laplacian on a disk, so is quadratic.
Either way the [chord characterization](chords.md)
gives an ellipsoid. Indeed the rank estimate needs just a
bounded open set and regular openness in its equality step.

Convergence in centered probability now holds both weakly and
in first Wasserstein distance to the limiting ellipsoid by
common support and \(L^1\) convergence. The fitted ellipsoids
converge to that same ellipsoid by covariance convergence.
This contradicts local isolation.
In this use only limiting spheroids are needed. Also \(c\)
cannot be zero here. On an ellipsoid the diagonal entries
of the interior Hessian of \(H_{zz}\) are strictly positive,
as follows for instance by averaging \(\partial_{iizz}H\)
over the ellipsoid and using the nonnegative Fourier factor
\(\xi_i^2\xi_z^2/|\xi|^4\), positive almost everywhere.
The limiting horizontal block would then have the wrong sign.
Thus this reduction uses neither the through-zero analysis
nor the high-degree triaxial certificate.

The order is essential. No inequality comparing closeness
of two arbitrary moments to angular symmetry of arbitrary
bodies is asserted.
