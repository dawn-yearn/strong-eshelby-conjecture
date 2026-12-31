> **Release v0.3.0 note.** Candidate proof note (two-number criterion and the sharp obstruction for the relaxed path class). Internally checked.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# A stronger orientation test from the entire family of later increments

30 December 2026. This strengthens §§1–5 of the
[inertia theorem](archived_inertia_criterion.md) beyond its sharp path
threshold. It uses a spatial condition discarded in its §6.
The starting observation, also obtained independently in the
sector review, is that the same vertical-mean test can be
paired at **every** later time. There is no assumption on
the number or smooth evolution of the intervals.

## 1. Statement

With \(e\) unit and \(J\) the volume inertia at the centroid, put
\[
  p=e^\top J^{-1}e,\quad
  \Lambda=(e^\top Je)p,\quad
  k=\frac{e^\top J^{-2}e}{p^2}-1 .
\]
These two dimensionless parameters need no diagonalization.
If there exists a real b such that
\[
 \boxed{\qquad
        b^2-4b+1+k\le0,\qquad \Lambda b^2-4b+1\le0,
                     \qquad}                                    \tag{1}
\]
then the first law implies \(T>0\) unless the body is an ellipsoid.
Here T denotes the trace **difference** of the inertia theorem.
Consequently \(c\le0\) and the two physical laws imply an
ellipsoid under (1). Equivalently one can check
\[
     k\le3,\quad \Lambda\le4,\quad
       2-\sqrt{3-k}\le(2+\sqrt{4-\Lambda})/\Lambda .
\]
Indeed the lower root of the second quadratic is at most \(1/2\)
and the upper root of the first is at least two.
This includes the simple rectangle \(k\le3/4,\ \Lambda\le4\)
by \(b=1/2\).

## 2. Keep the spatial constraint

Use the notation of the inertia theorem, with \(\psi_s,Q_s\)
indexed now by **outward** time \(s\ge0\), so the top is
\(\psi_0\). Define a vector of energy fields and its moments
\[
    L_s=R_s+2v_s\psi_s,\qquad
    l_s=[L_s,\psi_s]=G_s+2v_s Q_s=J_s\dot f_s+3v_s Q_s .
\]
Expanding gives \(T=\int_0^\infty(\|L_s\|^2-2v_s\cdot l_s)ds\).
The decisive fact is
\[
                [L_s,\psi_r]=l_s\qquad(0\le r\le s).             \tag{2}
\]
Indeed
\(L_s=W_s-B_s X_s-B_s Z_s-2v_s(U_s-\psi_s)\)
in the notation of [the physical flow §5](flow_square.md).
Each of the last two fields before multiplication by the
matrix or vector has affine vertical derivative on the gaps.
They annihilate all later increments by the zero integral of
the increment and each of its spatial derivatives on every
earlier interval, using vertical integration by parts in the
vertical component. For these two fields the horizontal
derivatives consist of functions constant along that interval
plus a common constant vector times z. For the latter term,
\(\int z\nabla_p g\) need not vanish when \(\int g=0\);
instead integrate also in p, using the common coefficient
and the compact support of the later increment. Likewise
\(\int z\partial_z g=-\int g=0\).
Equivalently subtract a global quadratic with the prescribed
vertical derivative, for which the pairing is a constant
times the integral of the increment, and treat the remaining
gradient, which is constant in height.

The W and X pairings are integrals of \(\nabla g\) against
\(V=z-m\) and \(F=t z+\beta\), up to scalar factors. The
same calculation applies. For precision first separate the
starting levels strictly. The compact later increment is
Lipschitz on positive windows by its expression in terms of
the static tests and \(zF+U\). Its vertical integral is zero
on each earlier interval because its integrand is a scalar
constant on each child times the centered height. The same
property for its horizontal derivatives follows by the
rational cuts in [the Hilbert argument](../notes/hilbert_speed.md)
or by the compact cutoff argument below. Then pass to the
time endpoints by strong energy continuity of the static
tests and of \(zF+U\) on positive windows. See the norms in
[the sector audit](sector_audit.md).
This proves (2).

Here is a direct version of the cut argument. For almost every
fixed p the endpoints of a given earlier gap are exterior
points, using inclusion of the physical closed section for
almost every p. The vertical exterior function is real analytic.
Its second derivative cannot be constant along a positive
interval by decay and strict negativity of N. At any contact
the slope inequality for the later level is strict, because
the later level is strictly higher and the earlier supporting
line works globally with a strict quadratic margin then.
Near that exterior point the later contact persists in a
neighborhood by the strict small-chord inequality and the
uniform margin for longer chords. Thus one can choose fixed
rational heights just inside both endpoints where the later
increment vanishes on neighborhoods. Differentiate its zero
integral between those fixed heights in p. The countable choice
gives the assertion a.e. and the omitted strips have zero
gradient. This also follows directly from the gap threshold
formula of [the elementary envelope](../notes/envelope_events.md).

Set \(m(s)=\min_{0\le r\le s}Q_r\), a continuous nonincreasing
function bounded by \(Q_0\). This m is unrelated to an interval
midpoint. By (2), completing a square with whichever test has
least norm gives for any vector \(a_s\)
\[
        \|L_s\|^2-2v_s\cdot l_s
            \ge 2(a_s-v_s)\cdot l_s-|a_s|^2m(s).                \tag{3}
\]
In fact one can use the squared distance from zero to the
closed affine span of the entire test family in place of m.
No choice of a measurable minimizing field is required in (3).

## 3. Integration and the two endpoints

Put \(\beta=bp>0,\ a_s=v_s+\beta B_s J e\). The derivative
term in (3) integrates to
\(2\beta(Je)\cdot\int\dot f_s ds=0\) by the endpoints of f.
The remaining linear coefficient of \(Q_s\) is
\(6\beta v_s\cdot B_s Je>0\). Hence
\[
     T\ge 6\beta\int_0^\infty v_s^\top Jv_s(Q_s-m(s))ds
                  -\int_0^\infty g(s)m(s)\,ds,\qquad
     g(s)=|(\mathrm{Id}-\beta J)v_s|^2
                     -2\beta v_s^\top Jv_s .                   \tag{4}
\]
In the eigenframe write \(g_i=1-4\beta j_i+\beta^2 j_i^2\).
For every \(r>0\)
\[
        \frac1r\int_0^r g(s)ds
             =\sum_i\frac{e_i^2 g_i}{j_i(j_i+r)}\le0.           \tag{5}
\]

Indeed (1) is exactly
\(\sum e_i^2 g_i/j_i^2\le0,\ \sum e_i^2 g_i/j_i\le0\),
respectively. Take \(x_i=1/j_i\) and interpolate
\(x\mapsto x/(1+rx)\) by its secant at the two positive
reciprocal roots of g as a polynomial in j. Both coefficients
of this line are nonnegative, and the function lies above it
between the roots and below outside. Multiplying by
\(e_i^2g_i/j_i\) proves (5). Integration against the
nonincreasing m gives the required sign in (4).

For equality one must have \(Q_s=m(s)\) at all finite s and
\(L_s=a_s\psi_s\) almost everywhere by the equality in (3)
using the test at the current level. Thus
\(G_s=(\beta B_s Je-v_s)Q_s\). Passing to zero, \(G_0=0\)
forces either \(Q_0=0\) or \(v_0=\beta e\). The latter also
gives \(Q_0=-q^\top\gamma(0)=0\) since the mixed column q
vanishes. Then \(Q_s=0\) at all levels, and the original
square gives rigidity.

Condition (1) contains the constant multiplier test (8) of
[the inertia theorem](archived_inertia_criterion.md), taking \(\beta=2\alpha\).
Indeed there g is nonpositive pointwise. The improvement is
strict. Take \(J=\operatorname{diag}(1,K,1)\) and
\(e=(\sqrt{1-2/K},\sqrt{2/K},0)\) for sufficiently large K.
Then \(k\to0,\ \Lambda\to3\), so (1) holds. In the older
test the first quadratic keeps \(\alpha\) away from zero and
the second is impossible as \(|Je|^2\to\infty\) with j bounded.
These are examples of inertia data, without any assertion
that a nonellipsoid realizes the laws.

## 4. An exact obstruction for the whole nested comparison

The minimum over later tests rules out the narrow spikes used in
§6 of [the first criterion](archived_inertia_criterion.md). But even retaining
the identity (2) for every pair of times leaves a different
obstruction. Here is a realization in an abstract real Hilbert
space for **every** \(J,e\) with \(\Lambda>4\).

Keep all the reduced identities, including
\(Q_s=\|\psi_s\|^2\), \(G_s=[R_s,\psi_s]\),
\(L_s=R_s+2v_s\psi_s\), (2), \(G_0=0\),
\(Q_0=d(0)f_z(0)=1\), \(J_s\dot f=G-vQ,\ e^\top J_s f=0\).
Use the block notation of the inertia theorem, and put
\[
  \kappa=q^\top H(0)^{-1}q=j-1/p>0,\qquad
  w_*=(-q/\kappa,0),\qquad
  \lambda=\sqrt{\Lambda/(3(\Lambda-1))}\in(0,1).
\]
Away from endpoint transitions take \(w=w_*\), \(f=B_s w\),
\(Q_s=\lambda\). In \(\mathscr H=L^2(0,1)\) put
\[
     \psi_s={\bf1}_{[0,Q_s]},\qquad
     G_s=J_s\dot f+v_sQ_s,\quad R_s=G_s\psi_s/Q_s
\]
with zero fields after the cutoff. For any nonincreasing Q
the nested constraint holds, since
\([\psi_s,\psi_r]=Q_s\) for \(0\le r\le s\). Even the
distance-to-affine-span improvement after (3) gives exactly
\(Q_s\) on this family. All functions w below remain horizontal.

On \([0,\epsilon]\) interpolate Q smoothly and monotonically
from one to \(\lambda\), and put
\(w=w_*+\epsilon h(s/\epsilon)(H(0)^{-1}(w_*)_h,0)\),
where h vanishes near 1 and \(h(0)=0,\ h'(0)=1\).
Then \(y(0)=-\ell(0)\cdot(w_*)_h=1\),
\(\dot w(0)=f(0)-v_0\), hence \(G(0)=0\).
All terms in the integral over this initial interval are
bounded uniformly. On \([R,2R]\), multiply w by a fixed smooth
nonincreasing cutoff \(u(s/R)^2\) from one to zero with bounded
derivative of u, and Q by the same factor. At this end
\(|J_s\dot f|^2/Q=O(R^{-2})\) since \(J_s\dot f=\dot w-B_s w\).
Thus the combined cost of the transitions tends to zero as
\(\epsilon\downarrow0,\ R\to\infty\).

The limit of the trace, using (5) in the inertia theorem with
equality in its first estimate, is
\[
 \begin{aligned}
  \lim T
    &=w_*^\top B_0 w_*/\lambda +3p\lambda-4p\\
    &=p\left(2\sqrt{3\Lambda/(\Lambda-1)}-4\right)<0 .
 \end{aligned}
\]
Here \(\int_0^\infty B_s^2 ds=B_0\) and the block inverse gives
\(w_*^\top B_0 w_*=p+1/\kappa\). The endpoint construction
yields actual negative examples for finite cutoffs. Extra
orthogonal fields of arbitrarily small total cost supported
near zero can also make the initial norm of R positive.

For eigenvalues \(1,K\) with the loading axis at **equal**
angles to the two axes, \(\Lambda=(1+K)^2/(4K)\). This
exceeds four exactly for \(K>7+4\sqrt3\), provided \(K>1\).
Thus even this stronger spatial comparison cannot improve
the uniform threshold without more information. The witnesses
are abstract paths, not domains. Their compatibility with
other exact relations must be checked separately. Compare
the [full overlaps](../notes/stopped_gram.md)
and [the variance dynamics](../notes/envelope_variance.md).
