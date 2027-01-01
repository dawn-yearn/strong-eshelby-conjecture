# Two scalar exterior fields suffice for the far-field criterion

1 January 2027. We remove the load exceptions and the two unobserved
slots of the material derivative from [far.md](far.md). A meridian
calculation gives an unexpectedly small test. Of the four conormal
components for the reduced model it uses just two.

## Statement

Let \(F=N_e,\ G=2H_{eee}\). Use only the trace-free pair
\[
 X=D^2 F,\qquad Y=D^2G-X-EX-XE,\qquad E=ee^t .
\]
Indeed \(\Delta G=2 F_{ee}\) on both open phases and
\(Y=(\dot A)(e,\cdot,\cdot)\) in [pair.md](pair.md).
The interior measurements vanish under the two laws for any c.
The projected six-parameter model is
\[
       {\cal P}(n,S,\ell)=(C(e,\cdot,\cdot),D(e,\cdot,\cdot)),
\]
in the notation of [far.md](far.md). Thus \(C\) is the cubic in
(3) of [pair.md](pair.md), and D is its material derivative as
specified by (4) there. This model still contains all exterior
ellipsoid values and all classical exterior face values under
the two laws, with \(\ell=0\) on the face.

**Proposition.** For a bounded connected Lipschitz body with
affine F in its interior, if the rescaled pair \((X,Y)\) belongs
at infinity to the local monopole branch of \({\cal P}\) on an
open patch near the load axis, then the body is an ellipsoid.
The rescaling and the alternative hypothesis of vanishing graph
defects to all orders are as in [far.md](far.md). In particular
there is no restriction on c. Even the interior hypothesis
on G is unnecessary for this conditional statement.

As before, comparison is with the mass and covariance matched
ellipsoid. We retain (1) of [far.md](far.md) only in the slots
containing e. The local graph over X and \(Y[e,e]\) exists by the
same pole calculation. The following proves injectivity of this
reduced test for every moment order \(l\ge3\).

## 1. Meridian transport

Evaluate the homogeneous difference on the meridian \((s,0,1)\)
with \(R=(1+s^2)^{1/2},\ t=1/R,\ w=s/R\) and use the frame
\[
 n=(w,0,t),\qquad g=(t,0,-w),\qquad j=(0,1,0).
\]
The two tangent vectors are parallel along the meridian in the
sphere connection. In their coordinates \(v=e-tn=(-w,0)\).
The monopole parameters before multiplying by \(R^4\) are
\(n,\ R^{-4}P_n,\ R^4\). These are legitimate base values
because the model is homogeneous under joint scaling of the
outputs (rescale S and inversely rescale \(\ell\)).

Fix a Fourier component \(m\ge0\) as in (2) of [far.md](far.md).
Let \(X^*\) be \(D^2\partial_e N_l\) for the mode with Newtonian
coefficient one. Then the two physical leading entries are
\[
        \delta X=\alpha X^*,\qquad
        \delta Y=(\beta+(m-3)\alpha)X^*-\alpha s(X^*)' .       \tag{1}
\]
The prime in (1) is taken in the fixed Cartesian frame. In fact
in a cubic slot with r horizontal derivatives each term has
power \(s^{m+2i-r}\) for series index i. The material derivative
replaces \(\alpha\) by \(\beta-(2i+3-r)\alpha\) by the Laplacian
recursion. The argument includes \(\alpha=0\).

Recover the unique variation producing \(X^*\) in the first
projection by changing n by u and \(R^4 S\) in a parallel frame
by \(aI+Z\), with Z traceless. Let \(x=R^4 X^*\), and label its
normal slot by 0 and tangent slots by 1,2. Direct differentiation
of C gives
\[
 \begin{split}
 x_{00}&=2ta+4u\cdot v,\\
 x_{0T}&=4tu-(aI+Z)v,\\
 x_{TT}&=-t(aI+Z)-uv^t-vu^t-(u\cdot v)I .
 \end{split}                                                   \tag{2}
\]
In particular
\[
 \begin{split}
 u_1&=(t x_{01}+w x_{11})/(3+t^2),\qquad
 u_2=(t x_{02}+w x_{12})/(1+3t^2),\\
 Z_{12}&=(w x_{02}-4t x_{12})/(1+3t^2),\\
 a&=(x_{00}+4wu_1)/(2t),\qquad
 Z_{11}=(w u_1-(x_{11}-x_{22})/2)/t .
 \end{split}                                                   \tag{3}
\]
This works for all finite real s. Let q denote the actual variation
of \(\ell\operatorname{tr}(S)/2\), so \(dn=\alpha u\) and
\(d\ell=R^4(q-\alpha a)\).

With \(\mathcal T=\beta+\alpha(m-s\partial_s)\), tangency forces
\[
 \begin{split}
 \mathcal T u&=\alpha[(u\cdot v)v-t^2u+2tZv]+2t qv,\\
 \mathcal T a&=\alpha[-8t (u\cdot v)+2v^tZv]+(2-6t^2)q,\\
 \mathcal T Z&=\alpha(1-3t^2)Z+2q(vv^t-w^2 I/2).
 \end{split}                                                   \tag{4}
\]

Here is a justification of transport in (4). Write \(f(n,S)\)
for the first projection and let \(b(n,S,\ell)\) be the velocity
in (4) of [pair.md](pair.md), so the second projection is \(df(b)\).
On the base meridian \(b_n=t v=-s n'\) and
\(b_S=(1-4t^2)S\) in a parallel frame, equal to \((-3-s\partial_s)S\)
in that frame. For a family varying n by u and the normalized
matrix by \(aI+Z\), the velocity
\((-s n',-3S-s\nabla_s S)\) always produces
\((-3-s\partial_s)f\) in fixed coordinates, by homogeneity.
Differentiate this identity transversely and subtract it,
multiplied by \(\alpha\), from the predicted \(\delta Y\).
The two velocities agree at the base, so only df times their
velocity difference survives. On the physical side (1) leaves
\((\beta+m\alpha)X^*\). In taking the transverse variation one
may interchange the covariant derivatives of S at the base,
because the curvature acts by a commutator on the identity.
Equivalently the derivative of the connection multiplies a
scalar identity matrix by a commutator and drops out. Finally
df is invertible by (3). In the parallel frame the change of t
is \(\alpha u\cdot v\) and that of v is \(-\alpha t u\).
Inserting these into the formula for b and subtracting the
base amplitude change \((1-4t^2)\alpha(aI+Z)\) gives (4).
This also explains why (4) is valid without dividing by \(\alpha\).

## 2. Every nonzero angular frequency

Only one equation is needed. Put \(b=Z_{12}\). The last line
of (4) gives
\[
                   \mathcal T b=\alpha(1-3t^2)b .              \tag{5}
\]
To compute b, put \(F^*=\partial_e N_l^*\) of degree \(-d\),
\(d=l+2\), and \(h(s)=\partial_y F^*(s,0,1)=im F^*(s,0,1)/s\).
By homogeneity \(X^*_{02}=-(d+1)t h\) and
\(X^*_{12}=R h'+(d+1)w h\). Therefore
\[
            b=-\frac{R^6}{4+s^2}
                         \{4h'+5(d+1)st^2 h\}.                 \tag{6}
\]
Near zero, up to a common nonzero constant,
\[
 h=s^{m-1}\left(1-\frac{(L+1)(L+2)}{4(m+1)}s^2+O(s^4)\right),
 \qquad L=l+m+1.
\]
This follows either from the Laplacian recursion for \(F^*\)
or directly from (2) in [far.md](far.md).
For \(m\ge2\), b starts with \(-(m-1)s^{m-2}\). For \(m=1\),
it starts with \((d+1)(d-3)s/4\). Thus (5) forces
\(\alpha\ne0\) for any nonzero pair. If b starts at power k,
the leading term fixes \(\beta/\alpha+m=k-2\), and (5) gives
\(b=\mathrm{const}\,s^k/R^3\).

For \(m\ge2\), the coefficient of \(s^{m}\) in (6) minus the
required one is
\[
             ((l+m)^2-12m+8)/4>0 ,
\]
since \(l\ge3\) and \((3+m)^2-12m+8=(m-3)^2+8\).
For \(m=1\), (6) is analytic at positive finite s, and
\(h=O(s^{-d-1}),\ h'=O(s^{-d-2})\) at infinity by homogeneity
and angular smoothness. Hence \(b=O(s^{-l})\), incompatible
with nonzero \(s/R^3\). Continued equality along this meridian
uses only the explicit homogeneous expressions, with no exterior
hypothesis away from the initial patch. This excludes every
nonzero frequency and its conjugate.

## 3. Frequency zero

Normalize \(F^*(0,0,1)=1\) by simultaneous rescaling of the mode
and its coefficients. Let \(f=F^*(s,0,1)\). Its harmonic expansion
is
\[
 f=1-d(d+1)s^2/4+d(d+1)(d+2)(d+3)s^4/64+O(s^6).
\]
The unscaled entries of \(X^*\) in the moving frame are
\(d(d+1)t^2 f,\ -(d+1)(f'+dst^2 f),\ f'/s\)
in slots 00,01,22. The remaining diagonal entry follows by trace.
With \(U=u_1,\ Z_0=Z_{11},\ M=d(d-2)(d+1)/8\), (3) gives
\[
 \begin{split}
 U &= M s-M(d^2+d-4)s^3/8+O(s^5),\\
 a &= d(d+1)/2-M(d+1)s^2+O(s^4),\\
 Z_0 &=-M(d-3)s^2/2+O(s^4).
 \end{split}
\]
In the first two equations of (4) the first nontrivial coefficients
give \(\beta M=-2q(0),\ \beta d(d+1)/2=-4q(0)\).
Since \(d\ge5\), \(\beta=q(0)=0\). Unless the whole mode vanishes,
divide by \(\alpha\) and absorb it into q. Write subscripts in
brackets for Taylor coefficients. The same equations at the next
order give
\[
 [q]_2=2M+[a]_2/2,\qquad
        [U]_3=M+[Z_0]_2+[a]_2/2 .
\]
The discrepancy in the latter equation is
\(-M(d-4)(d-3)/8\ne0\). This contradiction uses only the single
combination of the first component of the first line and the
second line of (4) that eliminates q.

Combining the modes leaves no first unmatched order. Agreement
near infinity and recovery of the body follow as in [far.md](far.md).
The direct characteristic-zero checks of the moving-frame
derivatives, inversion, and Taylor coefficients are in
axial_check.py (working reference not included: research/20270101_principal/cubic/axial_check.py) and its log (working reference not included: research/20270101_principal/cubic/axial_check.log).

## Scope

The azimuthally odd conormal (5) detects *every* nonzero Fourier
frequency of the first unmatched multipole. One even conormal
detects the remaining mode. These are tangent tests at monopoles.
We have not shown that the nonlinear defects propagate from the
boundary. The second law has additional purely horizontal
information, which may be essential to that implication.
