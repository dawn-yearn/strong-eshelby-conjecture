> **Release v0.3.0 note.** Derived diagnostic: a simultaneous single-layer test equivalent to both laws at the continuum level, with a finite-sample lower bound.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# A simultaneous test for all axes and all repeated loads

30 December 2026. This is a direct physical alternative to the
[energy Gram](../proofs/nonharmonic_bulk_column.md) for computational discovery. It
uses only single layers. It requires no interior differentiation,
exterior extension solves or assumed graph of the original body.
It builds on the polynomial jump in
[the harmonic comparison §5](harmonic_degree_two.md)
and the earlier volume gradient method.
Quantitative stability of the inverse problem does not follow
from exact determination.

## 1. One set of layer evaluations

Work at unit density. On the boundary of the Lipschitz body let
n be the outward normal. Use the positive Newtonian layer
\(S\sigma(x)=\int_{\partial\Omega}\sigma(y)/(4\pi|x-y|)\,dS_y\).
Compute just
\[
    F_i=S n_i,\qquad Y_{ij}=S(y_i n_j),\qquad
    u=\tfrac12(x\cdot F-\operatorname{tr}Y)-|x|^2/6.
\]
Then \(F=\nabla N,\ Y_{ij}=x_i F_j-2H_{ij}\),
\(u=N-|x|^2/6\), using \(\Delta H=N\). These follow directly
by integrating against \(-\partial_j 1_\Omega\) and the
linear commutator in the bulk note. All these fields are
harmonic inside the body and continuous up to its boundary.

Select any sphere whose closed ball lies in the body. Alternatively
use the whole physical boundary. Use a finite positive measure
with full support on the selected surface and denote by \(P_j\)
the scalar orthogonal projection onto traces of harmonic
polynomials of degree at most j. The spaces have dimensions
4 and 9 for \(j=1,2\), respectively, by interior uniqueness.
Let
\[
  A=(1-P_1)F,\qquad B=(1-P_2)\operatorname{sym}Y,\qquad
  b=(1-P_2)u .
\]

Then the **exact** repeated-load equations for axis e are
\[
             Ae=0,\qquad B(ee^\top)+2c b=0,                   \tag{1}
\]
viewing the columns as operators on vectors and symmetric
matrices with their Euclidean and Frobenius norms. In fact
\(e^\top Y e=(e\cdot x)(F\cdot e)-2H_{ee}\), so under the
first law the second test is the assertion that this plus
\(2c u\) is a harmonic quadratic or lower. The trace tests
extend to the ball or the whole body by continuity and the
maximum principle. In the ball case, harmonic continuation on
the connected body suffices. The converse is immediate since
the interior polynomial is harmonic.

If \(b=0\) the body is an ellipsoid by the inverse theorem.
If \(\dim\ker A\ge2\), two independent columns of the Newtonian
Hessian are constant. Symmetry and trace one give a constant
Hessian and an ellipsoid again. Thus every nonellipsoid has
\(\operatorname{rank}A\ge2\) and \(b\ne0\). In the rank two case
there is just one candidate axis up to sign. Its only possible
load is
\[
            c=-\frac{\langle B(ee^\top),b\rangle}{2\|b\|^2}.
\]
The rank condition for the second test is important. Matching
the least-squares coefficient by itself does not give (1).

## 2. A lower bound without an angular or load grid

Choose a fixed length \(\ell>0\) and divide A by \(\ell\)
and B,b by \(\ell^2\), keeping the same symbols. Use probability
surface weights. Write \(\sigma_1\le\sigma_2\le\sigma_3\)
for the singular values of A, pick any unit right singular
vector \(e_1\) for the smallest, and put
\[
  d=\sigma_2^2-\sigma_1^2,\quad L=\|B\|_{\rm op},\qquad
  r=\min_{-1\le c\le1/2}\|B(e_1 e_1^\top)+2c b\| .
\]

The minimizing c is the clipped coefficient above when \(b\ne0\).
Then, with the fraction interpreted as zero when both d and L vanish,
\[
 \boxed{\quad
 \min_{|e|=1,\,-1\le c\le1/2}
       \big(\|Ae\|^2+\|B(ee^\top)+2c b\|^2\big)
          \ \ge\ \sigma_1^2+\frac{d\,r^2}{d+2L^2} .
        \quad}                                                  \tag{2}
\]
Indeed for \(s^2=1-(e^\top e_1)^2\) the first term is at least
\(\sigma_1^2+d s^2\), while the other is at least
\((r-\sqrt2 Ls)_+^2\) by the Frobenius distance of the two
rank-one projectors. Minimize their sum over \(s\ge0\).
At the continuum level a zero right side for a nonellipsoid is
**equivalent** to an actual counterexample, since then
\(\sigma_1=0,\ d>0,\ r=0\), and the chord comparison already
rules out every load outside this interval and its endpoints.

Formula (2) holds for finite probes with positive weights too.
For a fixed domain exact evaluation at even finitely many points
can certify exclusion by a positive right side. A zero in a finite
test has no such interpretation. For certified quadrature with
operator errors \(\epsilon_A,\epsilon_B,\epsilon_b\), subtract
\(\sqrt{\epsilon_A^2+(\epsilon_B+2\epsilon_b)^2}\) from the
square root of the computed lower bound, truncating at zero.
This follows by the triangle inequality **before** minimizing.
One must also bound algebraic errors in that lower bound.
No interval enclosure is claimed for the floating-point checks.

## 3. First implementation and limits

[The CPU prototype](../numerics/joint_trace_prototype/joint_smoke.py) evaluates all twelve scalar
layers on two internal spheres, using a Gauss rule in height
times a shifted periodic rule in longitude. A surface given by
\(y=Lr(\theta)\theta\), for diagonal positive L and
\(r=1+\epsilon\operatorname{Re}(\theta_1+i\theta_2)^m\),
has oriented area vector
\(\det(L)L^{-\top}(r^2\theta-r\nabla_{\mathbb S^2}r)dS\).
This is evaluated analytically. The two quadratures have orders
42 and 64 in height. For every body both receiver spheres are
strictly interior by the lower radius bound in the script.

In [the run](../numerics/joint_trace_prototype/joint_smoke.log) the largest listed RMS for the
ellipsoid is below \(10^{-15}\). For the degree-three perturbation
at radius .60, the joint RMS lies between empirical values
\(8.5784\,10^{-5}\) and \(8.5835\,10^{-5}\) by (2) and a trial.
For the degree-five triaxial perturbation the corresponding pair
is \(8.5875\,10^{-5}\) and \(8.7936\,10^{-5}\).
The largest absolute layer change on these examples is below
\(8\,10^{-14}\). The least-squares c at the first singular
axis on the degree-five example shifts from .1583 to .1321
when changing the receiver sphere. Do not promote such a fit
to a physical load. This run tests the method on elementary
shapes only. They already fail the first law numerically.

(Run command omitted; see `numerics/joint_trace_prototype/`.)
