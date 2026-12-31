> **Release v0.3.0 note.** Internal audit note of the field matching argument with stronger thresholds.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# Field matching at zero and a physical Hessian estimate

30 December 2026. Independent audit of
[field match zero](../proofs/field_matching_zero.md),
SHA-256 prefix FF4D872F, in the original class.
No blocking issue found. Sections 1–3 check the given proof.
Sections 4–6 below give an additional estimate and sharpenings.
The volume argument uses the
[exterior ball property](exterior_escape.md) 9CDAD789
as reviewed in [Escape](exterior_escape_audit.md) 9C17E8F4.

## 1. Scope and shared ingredients

The comparison is against the local
Song v1.0.0 TeX
9B0FAB14 accompanying Physics Commons issue 15357. Lines 68–74
give isolation from a reference at \(\kappa(c)A^{-18}\) for
\(c<0\). Lines 87–90 and 284–334 give matching with positive
density, the focal criterion and the energy and confocal
arguments for the same load range. Lines 336–418 already use
a relative Hessian estimate and support functions to control
the focal set. The new note extends matching and focal rigidity
to zero and gives a volume threshold uniform in \(c\le0\).
These comparisons are to that source, without a general priority
or formal-verification claim.

Take \(t=-c\ge0\), \(N=\Delta^{-1}\chi\),
\(H=\Delta^{-2}\chi\), \(\chi=\chi_\Omega\),
\(K\chi=H_{ee}+tN\), \(W=-K/(1+t)\).
For \(t>0\), \(W\) is \(t/(1+t)\) times Song's operator \(T\).
Its Fourier symbol times \(|\xi|^2\) is
\(m(\omega)=(t+(\omega\cdot e)^2)/(1+t)\), in \([0,1]\).
Its kernel is \(k(x)=[t+(1-(e\cdot\hat x)^2)/2]/[4\pi(1+t)|x|]\).
Both the real and Fourier kernels remain positive almost
everywhere at zero. For compact bounded densities the energy
integral is finite by bounded Fourier transform near zero
and Plancherel at infinity. Hessians are \(L^2\) multipliers,
and the locally integrable gradient kernels give continuous
first derivatives. Thus a.e. single-polynomial contact is
enough, extending to the closure by continuity. Connectedness
and the original exact laws supply single polynomials in
the application.

Write \(q=-W\chi\) on \(\Omega\), \(Q=D^2q\).
Plancherel gives \(Q=\langle m\omega\omega^T\rangle\)
under the normalized Fourier power. It lies between zero
and \(I\), and is positive definite since the power is
positive on a neighborhood of zero. The gradient averages
to zero by oddness and Fubini, giving the centroid \(x_*\)
as the unique minimum point. Its value \(-M\) is negative
since \(q<0\) on the body, whether or not \(x_*\in\Omega\).
The section constant from Song lines 157–175 is \(1/(8\pi^2)\)
against unnormalized sphere area. The plane section has
factor \(\pi\sqrt{\det G}/\sqrt{\omega^TG\omega}\), giving
the stated \(\sqrt{\det G}/2\) with probability area
\(d\sigma\). The formula is valid at zero directly by the
great-circle average, or by dominated convergence.

## 2. Excluding every singular optimizer

In the notation of the source take
\[
 B(D)=\int m(\omega)(\omega^TD\omega)^{-1/2}d\sigma,\qquad
 J(D)=2d_0B(D)+Q:D,\qquad d_0>0 .
\]
On the closed positive cone use the extended integral,
ignoring the zero set of \(m\), a null set. Coercivity
follows from \(\operatorname{tr}(QD)\ge\lambda_{\min}(Q)|D|_F\)
there. Lower semicontinuity follows by Fatou and \(J(I)<\infty\).
The interior second variation is strictly positive along every
nonzero symmetric variation. A finite singular minimum would
have an infinite negative right derivative on adding
\(\delta I\) whenever some null direction has \(m>0\),
by the local inverse-cube lower bound in two angular dimensions.
For rank one at zero with null plane \(e^\perp\) the divergent
integral is instead \(\int |\omega\cdot e|^{-1}d\sigma\).
In both cases the right derivative follows by monotone
convergence of the difference quotients. The zero matrix has
infinite value.

Let \(t=0\) and \(D\) have rank two with null vector
\(b\perp e\), \(|b|=1\), and let \(Z\) be the integral
in lines 104–107. In polar angle \(\varphi\) about \(b\),
the weight \(m\) supplies \(\sin^2\varphi\), the area element
\(\sin\varphi\), and the denominator \(\sin^3\varphi\).
This proves integrability and \(Z_{bb}=\operatorname{tr}Z/2\)
by equality of the two remaining polar averages. Thus one
can use the single feasible direction \(X=2bb^T-I\).
For small \(\delta>0\), \(D+\delta X\succeq D/2\) and
the right derivative is justified by that same integrable
bound. Minimality yields
\[
 0\le (Q-Z):X=2Q_{bb}-\operatorname{tr}Q .
\]
For rotations fixing the rank and mixing \(b\) with its
orthogonal plane, change variables to fix the denominator.
Its inverse square root is integrable. The numerator derivative
is odd in \(\omega\cdot b\). Since the positive block is
invertible these variations span the mixed block, giving
\(Qb=Q_{bb}b\). The eigenvector relation is important in
the next step.

Center coordinates at \(x_*\) and put \(f=(b\cdot x)\chi\).
Kernel subtraction for \(N=-1/(4\pi|x|)*\chi\) gives
\(\Delta^{-1}f=(b\cdot x)N-2\partial_b H\) in distributions.
Taking two \(e\)-derivatives introduces no mixed term since
\(b\perp e\). Inside \(\Omega\), \(H_{ee}=q\) and
\(N_{ee}=\Delta q=\operatorname{tr}Q\). Consequently
\[
 0<\int f\,\partial_{ee}\Delta^{-1}f
   =(\operatorname{tr}Q-2Q_{bb})\int_\Omega(b\cdot x)^2 .
\]
Strictness follows from the nonzero \(L^2\) input and the
a.e. positive multiplier. This contradicts the preceding
variation. The zero-load obstruction uses the second law alone.

For the interior optimizer one has \(Q=\theta P_D\),
\(\theta=d_0/\sqrt{\det D}\), since \(P_D=-2\sqrt{\det D}\nabla B(D)\).
Every Hessian match can be rescaled to obey this relation
while preserving \(P_D\), hence has the same density and
shape by strict convexity. Since
\(\tau_D=\sqrt{\det D}\,B(D)/2\) scales linearly in \(D\),
the unique final matrix is \(G_*=[M/(\theta\tau_D)]D\).
A useful exact identity for later estimates is
\[
       Q:D=d_0 B(D),\qquad J(D)=6\theta\tau_D .                 \tag{1}
\]

## 3. Sign and the original relative estimate

Here the first law is used. Write \(F=N_e\), \(\alpha=F_e\)
inside. The [directional bound](vertical_first_law.md)
or Song lines 251–267 gives \(F_e\le\alpha\) outside. This bound
concerns only the first law. The Lipschitz boundary is null,
and there is no singular boundary term since \(D^2W\chi\in L^2\).
Thus \((1+t)\Delta(W\chi+q)=\alpha-F_e+t(1-\chi)\ge0\)
distributionally. Differentiating the smooth confocal average
and integrating by parts yields the stated factor \(1/4\)
against \((1-|y|^2)\Delta(W\chi+q)\) on the unit ball.
Ordinary mollification suffices for the continuous subharmonic
field, including the collapsed endpoint by continuity. The
closed focal set in \(\bar\Omega\) has starting average zero.
The energy then equals
\(-\int_\Omega\Theta_*-\theta\int_{E_*}\Theta\le0\).
Strict positivity for every nonzero compact signed density
gives \(\theta=1\) and equality a.e. Lipschitz domains are
regular open, yielding equality as open sets.

Normalize the arbitrary reference to center zero and axes
\(1\ge b\ge s>0\), \(C=\sqrt G\), \(E=C B_1\),
\(\eta=|E\triangle\Omega|/|E|\). In the remainder \(b\)
is a semiaxis. The source's filling step uses only the
uniform exterior ball constant \(\kappa>0\). Every
\(x\in E\setminus\Omega\) is in the closure of the open
exterior by Lipschitz regularity. At depth \(d\) it
supplies an exterior ball of radius \(\kappa d/2\) in \(E\).
Hence \(d\le2(bs\eta)^{1/3}/\kappa\). For
\(\eta\le\epsilon_0s^5\) this yields the required inner
half ellipsoid with one absolute choice of \(\epsilon_0\).

On \(\Omega\cap E\), the difference polynomial
\(p=q+\tau_G-x^TP_Gx/2\) equals \(W(\chi_E-\chi)\).
The planar inverse distance integrated over a unit disk
is at most \(2\pi\) after any translation by symmetric
rearrangement. Thus \(\sup_y\int_E k(x-y)\,dx\le s\), giving
\(\int_{\Omega\cap E}|p|\le s\eta |E|\). The stated scaled
coefficient bound follows on the inner half ellipsoid by
finite-dimensional norm equivalence. Alternatively the same
bound needs no previous filling. On all of \(E\),
\(\|p\|_\infty\le C\fint_E |p|\) by the same fixed-ball
argument. The unobserved part costs \(\eta\|p\|_\infty\)
in that average, absorbed for a sufficiently small absolute
upper bound on \(\eta\). In particular
\[
                          \sup_E |p|\lesssim s\eta .              \tag{2}
\]

With \(d_0=bs\), \(D=C(I+Y)C\), the relative second variation
at \(Y=0\) is \(3/2\) times the form in lines 248–252.
The sphere Jacobian is \((bs)^{-1}r^{-3}\) for
\(\omega=C^{-1}\xi/r,\ r=|C^{-1}\xi|\), giving \(m/r^2\)
after the remaining powers. The same form is comparable
on \(|Y|_F\le1/2\). The bound
\(m/r^2\ge s^4(v\cdot\xi)^2\) with
\(v=C^{-1}e/|C^{-1}e|\) is valid since
\(1\le|C^{-1}e|,\ r\le s^{-1}\). The fourth sphere moment
gives \(CP_GC\succeq(s^4/15)I\), hence \(\tau_G\ge s^4/10\).
The Hessian lower bound follows also from (3) below.
The resulting relative perturbation parameter is
\(s\eta/s^4=\eta/s^3\). The size adjustment in lines
293–300 is valid by kernel positivity and Loewner inclusion,
or by (1). The focal depth then exceeds \(s^2/4\) for small
enough \(\epsilon_0\), with no eigenvalue separation needed.
Since \(A^{-3}=\pi bs/6\), this proves the stated uniform
\(A^{-15}\) consequence. The loss \(s^4\) in the relative
Hessian alone can occur. At \(t=0\), take \(e\) along the
long axis and \(Z\) the shortest-axis projector. The form
at zero is bounded above by
\(\int \xi_1^2 \xi_3^4/r^4\,d\sigma\le s^4\).

## 4. Physical coefficients and explicit constants

Here is a direct bound in physical coordinates useful for
sharpening the middle-axis dependence. First, by rotational
averaging of the sixth moment, for \(Z=Z^T\) and unit \(e\),
\[
 \begin{split}
 105\int (e\cdot\omega)^2(\omega^TZ\omega)^2\,d\sigma
 &= (\operatorname{tr}Z)^2+2|Z|_F^2
     +4\operatorname{tr}Z(e^TZe)+8|Ze|^2\\
 &\ge 2|Z|_F^2 .                                                \tag{3}
 \end{split}
\]
For a derivation polarize
\(\int(x\cdot\omega)^6d\sigma=|x|^6/7\), giving each of
the 15 pairings coefficient \(1/105\). Complete the square
using \((\operatorname{tr}Z+2e^TZe)^2\). Equality is attained
for traceless \(Z\) with \(Ze=0\).

For every ellipsoid the full-space bound
\[
                      \|D^2W\chi_E\|_{\mathrm{op},\infty}\le1   \tag{4}
\]
holds independently of its axes. Indeed with the previous
angular change, \(z=C^{-1}x\) and \(F(u)=(1-u^2)_+/2\)
in this calculation, the section formula becomes
\[
       W\chi_E(x)=\int \frac{m(\omega)}{r^2}
                           F(\xi\cdot z)\,d\sigma(\xi).
\]
Each physical derivative introduces \(r\omega\).
In distributions \(F''=-{\bf1}_{|u|<1}+\delta_1+\delta_{-1}\).
The resulting weights \(m(\omega)\omega\omega^T\) are positive
semidefinite and bounded above by \(I\). For fixed \(|z|>1\)
the total delta weight before these factors is \(1/|z|\)
because the sphere projection onto \(z\) is uniform on
\([-|z|,|z|]\). For \(|z|<1\) it is zero. To verify the
distributional substitution, integrate a compact test first
on the planes \(\xi\cdot z=\pm1\), then in \(\xi\).
Rotational invariance or polar integration gives the same
density, with zero mass on \(|z|=1\) since each plane there
meets that sphere in a singleton. Thus each of the positive
and negative parts in this representation is bounded above
by \(I\) as a matrix, proving (4).

Take \(f=\chi-\chi_E\), \(\mathcal T_v=-\partial_{vv}W\)
for a unit vector \(v\). This is a self-adjoint multiplier
between zero and one. Expanding the energy gives
\[
 \left|\,|\Omega|v^T Qv-|E|v^TP_Gv\,\right|
 \le 2\left|\int f\,\mathcal T_v\chi_E\right|
         +\|f\|_2^2\le3|E\triangle\Omega|.
\]
Since \(Q\preceq I\), dividing by \(|E|\) gives
\(\|Q-P_G\|_{\rm op}\le4\eta\).

We also have \(k(x)\le(4\pi |x|)^{-1}\) and
\(|\nabla k(x)|\le (4\pi |x|^2)^{-1}\). For the latter
use the convex combination of the Newtonian kernel and
the \(t=0\) kernel. For \(u=e\cdot\hat x\) the squared
normalized gradient at zero load is
\((1-u^2)^2/4+u^2(1-u^2)\le1\).
Integration over \(E\subset B_1\) costs at most \(1/2\)
and \(1\) respectively, uniformly in translations, by
filling the unit ball around the pole. When \(\eta\le1/2\)
the averages of \(|p|,|\nabla p|\) over \(E\cap\Omega\)
therefore cost at most \(\eta,2\eta\). The Hessian bound
then gives the physical coefficient estimates
\[
  |p(0)|\le9\eta,\qquad|\nabla p(0)|\le6\eta,\qquad
                   \|Q-P_G\|_{\rm op}\le4\eta.                  \tag{5}
\]
These require neither an inner inclusion nor pointwise
control on the small symmetric difference.

## 5. Isolation with arbitrary reference

Set \(u=\eta/(bs)\) and assume \(u\le s^2/5000\). Use
\(d_0=bs\) and work directly with \(D\). The original sphere
integrals give \(P_G\succeq(bs/15)I\) by the fourth moment,
and \(\tau_G\ge bs/6\) since \(\omega^TG\omega\le1\).
On \(|D-G|_F\le s^2/2\) one has \(D\succ0\), \(\omega^TD\omega
\le3/2\), and by (3)
\[
 D^2J(D)[Z,Z]
 =\frac{3bs}2\int\frac{m(\omega)(\omega^TZ\omega)^2}
                           {(\omega^TD\omega)^{5/2}}d\sigma
 \ \ge\ \frac{bs}{100}|Z|_F^2 .
\]
At \(G\), \(|\nabla J(G)|_F\le4\sqrt3\eta<7\eta\)
for positive error. The quadratic lower bound on the sphere
of radius \(s^2/2\) strictly exceeds \(J(G)\) since
\(u<s^2/2800\). Convexity confines the optimizer, and
strong monotonicity of the gradient along the segment gives
\(|D-G|_F\le700u\). The zero error case follows immediately.
By (5), \(Q\succeq(bs/30)I\), hence
\[
       |x_*|\le180u,\qquad |M-\tau_G|\le12\eta
\]
from \(x_*=-Q^{-1}\nabla p(0)\) and
\(-M=q(0)+\nabla p(0)\cdot x_*/2\).

Now \(J(G)=6\tau_G+(Q-P_G):G\) and
\(0\le J(G)-J(D)\le7\eta|D-G|_F\le7\eta/2\).
Thus (1) implies \(|\theta\tau_D-\tau_G|\le3\eta\).
In particular \(\theta\tau_D\ge bs/7\), so
\[
 \left|\frac{M}{\theta\tau_D}-1\right|\le105u,\qquad
                   \|G_*-G\|_{\rm op}\le900u .                  \tag{6}
\]
The last step uses \(\|D\|_{\rm op}\le3/2\).
For any unit direction the centered squared support of the
focal set is at most \(h_E^2-s^2+1800u\) by the eigenvalue
bound. The sum of the two centered supports is at most two.
The depth after shifting is at least
\(s^2/2-1080u\ge s^2/4\).

Take \(\epsilon=\min(1/5000,\kappa^3/1024)\), where
\(\kappa\) is as in Section 3 above. If
\(\eta\le\epsilon s^5/b\), then
\(u\le\epsilon s^4/b^2\le s^2/5000\). One missing focal
point would supply a ball of radius \(\kappa s^2/8\)
in \(E\setminus\Omega\), contradicting
\(|E\triangle\Omega|\le(4\pi/3)\epsilon s^6\).
Hence the focal criterion applies. Restoring arbitrary
semiaxes \(a\ge b\ge s>0\), the sufficient condition is
\[
 \boxed{\quad |E\triangle\Omega|
               \le \frac{4\pi\epsilon}{3}\frac{s^6}{a^3}
         \quad\Longrightarrow\quad \Omega=E_* .\quad}            \tag{7}
\]
In relative volume this is \(\epsilon s^5/(a^4 b)\),
stronger than \(\epsilon(s/a)^5\) when \(b<a\).
The explicit constant is conditional on the exterior ball
constant. The conclusion does not identify the chosen reference
as the actual solution.

## 6. Nested references

Return to \(a=1\). If \(E\subset\Omega\), the shape
estimate alone suffices. If \(\Omega\subset E\), then
for each \(x\in E\cap\partial\Omega\) at depth \(d\),
\[
                 p(x)=W\chi_{E\setminus\Omega}(x)
                            \ \gtrsim\ \kappa^5 d^2 .           \tag{8}
\]
Indeed the exterior ball of radius \(\kappa d/2\) in
\(B_d(x)\subset E\) contains a ball of radius
\(\kappa d/8\) at distance at least \(\kappa d/8\)
from the line \(x+\mathbb R e\), by moving transversely
away from the line. On it
\(k(x-y)\gtrsim\kappa^2/d\), including at \(t=0\).
Continuity of the potentials gives (8) on the boundary.
By (2) every such depth is \(O_\kappa(\sqrt{s\eta})\).
Thus \(\eta\le c_0 s^3\) with an absolute sufficiently small
\(c_0\) forces depths strictly below \(s^2/4\).
The closed core of depth at least \(s^2/4\) is convex
and contains \(\frac12 E\), so intersects \(\Omega\)
when \(\eta<1/8\). It cannot meet the complement without
containing a boundary point. This proves filling of that core.

For all \(c\le0\), (6) therefore gives the nested criterion
\[
                  \eta\le c_1 b s^3\quad\Longrightarrow\quad
                                \Omega=E_* .                    \tag{9}
\]
The constants \(c_0,c_1\) here refer to volume thresholds.
If \(t=-c\ge1/2\), the relative Hessian argument of Section 3
gives the stronger sufficient condition
\[
                   \eta\le c_2 s^3\quad\Longrightarrow\quad
                                \Omega=E_* .                   \tag{10}
\]
Indeed \(m\ge1/3\), so the weight \(m/r^2\ge s^2/3\).
Therefore \(CP_G C\succeq s^2 I/9\), \(\tau_G\gtrsim s^2\),
and the relative Hessian is bounded below by \(c s^2 I\)
for \(|Y|_F\le1/2\), by the ordinary fourth moment.
Use (2) to bound the relative gradient at zero, the linear
coefficient \(C\nabla p(0)\) and the constant by \(C' s\eta\).
The same convexity argument gives
\[
 |Y|_F+|C^{-1}x_*|\lesssim\eta/s,\qquad
 |M-\tau_G|+|\theta\tau_D-\tau_G|\lesssim s\eta .
\]
For the last bound again use (1), with
\((Q-P_G):G=\operatorname{tr}(C(Q-P_G)C)\).
Consequently \(\|G_*-G\|_{\rm op}+|x_*|\lesssim\eta/s\),
sufficient for focal depth \(s^2/4\) under (10).
For general \(a\) use \(b/a,s/a\) in (9)–(10).
Both one-sided implications use nesting explicitly.
The sign in (8) is unavailable for a general symmetric
difference, which is why (7) remains a separate assertion.
