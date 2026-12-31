> **Release v0.3.0 note.** Candidate analytical reduction and an open comparison in the five-dimensional aligned smooth sector.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# Quadrupole comparison with a focal distribution in dimension five

30 December 2026. This is a proposed global route in the aligned
smooth sector of the two physical laws. Sections 1–3 are analytical
results. The comparison in §4 is a question, subject to the tests
below. A failure of that comparison on an arbitrary conductor is
a failure of the test alone.

## 1. Why a different comparison

Use the [lifted clamped problem](two_contacts.md)
and [the finite second variation](confocal_audit.md).
In dimension five let a bounded smooth solid K have connected exterior,
capacity m, potential u equal to one in K, charge \(\mu=-\Delta u\),
capacitary centroid zero and second moment \(P=\int XX^\top d\mu\).
Write \(V=|K|,\ I=\int u^2\) on all of space and \(p=\lambda_{\min}(P)\).
Use \(G(X)=1/(3|\mathbb S^4||X|^3)\). In the application we have
\[
 \psi=C+\tfrac12 X^\top QX-N_K+\lambda J_K,\qquad
 N_K=-G*\chi_K,\qquad J_K=-2G*u,
\]
zero with zero gradient on K, with
\[
 \Delta\psi=1-2\lambda+2\lambda u-\chi_K,\qquad
 \operatorname{tr}Q=1-2\lambda,\qquad Q:P=3V-\lambda I .
\]
The last equality follows by pairing the gradient with \(X\,d\mu\),
as in (9) of the contact note. Our primary sector has \(Q\succeq0\),
\(0<\lambda\le1/2\), with \(\psi\ge0\) by the coordinate comparison.
The algebra also applies whenever the required sign is supplied
separately.

The first idea was to force the reverse sign for
\[
 \tfrac12 Q:(P-P_E)+\int_K(1-u_E)
                 -2\lambda\int u(u-u_E)=-\int\psi\,d\mu_E
\]
for any K by taking E with the identical Q and capacity. This
idea already fails on a thin comparison rod when Q has a zero
in its long direction. Keep E fixed. For prolate comparison
ellipsoids K of equal capacity with long radius L going to
infinity and squared minor radii comparable with \(1/L\),
the volume and \(Q:P\) go to zero, \(I=O(\log(L)/L)\)
by averaging the inverse distance over the pushed-forward
sphere charge, and the mixed term goes to zero by Cauchy.
The left side tends to \(-Q:P_E/2<0\) if Q is nonzero.
See the [separate analysis](finite_parameter_pencil.md)
for details and further tests. The equality with the right
side is asserted only for the stationary K.

## 2. Trace-free moment matching

Put \(D=5(P-p\,{\rm Id})/m\). Let \(\nu\) be m times the
pushforward of probability area on the unit four-sphere under
\(D^{1/2}\), and set \(h=G*\nu\). It is locally integrable even
if the measure is concentrated at the origin. We have
\[
 \int XX^\top (d\mu-d\nu)=p\,{\rm Id},\quad
 h-u=O(|X|^{-6}),\qquad \int(h-u)=p/2.
\]
The mass, first moment and harmonic quadratic moments cancel.
For the integral, test \(-\Delta(h-u)=\nu-\mu\) with a cutoff
of \(-|X|^2/10\). The far error is \(O(R^{-1})\).
At every regular \(0<t<1\), set \(K_t=\{u\ge t\}\),
\(\mu_t=-\Delta\min(t,u)\), \(P_t=\int XX^\top\,d\mu_t\),
\(p_t=\lambda_{\min}(P_t)\). The same tests on the compact
difference give
\(P_t=P+2{\rm Id}\int_t^1 |K_s|\,ds\).
The choice of D is invariant under passing to any level.
Define the integrated exterior discrepancy
\[
                 H(t)=\int_{\{u<t\}}(h-u),\qquad
                 H(1)=\int_{K^c}(h-u).
\]

**Proposition.** At every positive level up to one,
\[
 H(t)=\tfrac12\big(p_t-m\ell_t/5\big)
       +\int_{K_t}(t-h)_+ +\int_{K_t^c}(h-t)_+\ \ge0.           \tag{1}
\]
Here \(\ell_t\ge0\) is chosen so that the ellipsoid with matrix
\(D+\ell_t{\rm Id}\) has potential t on it from its homeoidal
charge of mass m, or is zero when even the limiting focal
potential is too small. At the top \(H(1)=0\) holds only for
ellipsoids. The subscript on a level always refers to u.

Indeed the exterior potential on the confocal family is
\[
 h(X)=\frac m{2|\mathbb S^4|}
        \int_{\ell(X)}^\infty
             \det(D+s{\rm Id})^{-1/2}\,ds,\quad
              X^\top(D+\ell(X){\rm Id})^{-1}X=1 .              \tag{2}
\]
This follows from the ordinary ellipsoid formula by sending
the shortest squared axis to zero with charge fixed. At every
point off the closed focal set the source kernels are uniformly
bounded in this limit. Hence \(\min(t,h)\) has charge with
second moment \(P-p{\rm Id}+m\ell_t{\rm Id}/5\), also in the
limiting case by direct use of \(\nu\). Integrate
\(\min(t,h)-\min(t,u)\) by the trace formula above, and separate
the regions \(K_t,K_t^c\). This gives (1) before its inequality.

For completeness, write \(z(t)=5p_t/m\), \(V_t=|K_t|\),
\(g=|\nabla u|\) on a regular level. Coarea and projection of
\(\nu_{\rm out}/g\) onto the coordinates in \(L^2(g\,dS)\) give
\[
 -V_t'=\int g^{-1}dS\ \ge V_t^2\operatorname{tr}P_t^{-1}.
\]
The identity behind the projection is
\(\int \nu_{\rm out} X^\top dS=V_t{\rm Id}\).
The exterior critical set has measure zero by analyticity, so
the volumes are locally absolutely continuous. Since
\(P_t'=-2 V_t{\rm Id}\), the ratio \(V_t/\sqrt{\det P_t}\)
is nonincreasing in t. The monopole at infinity gives the bound
\[
 V_t\le\frac{|\mathbb S^4|}{5}
                   \sqrt{\det(D+z(t){\rm Id})}.
\]
Indeed the low levels have limiting spherical radius ratio one
after division by \((m/(3|\mathbb S^4|t))^{1/3}\), including
the differentiated expansion for the charge. Integrating
\(-dt/dz=m/(10V_t)\) from z to infinity gives
\(t\ge m(2|\mathbb S^4|)^{-1}\int_z^\infty
\det(D+s{\rm Id})^{-1/2}ds\), whence \(z\ge\ell_t\).
All equalities in (1) extend from regular to other levels by
continuity using the zero measure of the exterior level surfaces,
and to one by the inner limit. If \(H(1)=0\) then
\(\ell_1=z(1)>0\) and the last two terms give equality of the
regular solids with the matched ellipsoid. The converse follows
from confocality. In particular this comparison uses no slope
hypothesis on the trial conductor.

## 3. The new necessary inequality

For a stationary K as in §1 we have
\[
 \boxed{\quad H(1)-2\lambda\int_0^1 H(t)\,dt
                   =-\int\psi\,d\nu\ \le0.\quad}              \tag{3}
\]
Pair h minus u with \(\Delta\psi\). Interchanging Laplacians
is permitted by the decay and the degree-two growth of \(\psi\),
by the same cutoff estimate. At a singular support of \(\nu\)
one may use a smooth convolution of the test first. The uniformly
bounded Laplacian and local integrability of h justify the limit.
Only the exterior contributes and \(1-u=\int_0^1
\mathbf1_{\{u<t\}}dt\) there. This proves the identity. The sign
uses the physical nonnegative sector. If the focal set is contained
in the closed solid the identity has zero right side even without
the sign of \(\psi\).

The Schur inequality yields \(I>6V\)
on any nonspherical K. Since \(3V-\lambda I\ge p(1-2\lambda)\),
a nonellipsoid in this sector requires
\[
 p<3V,\qquad 0<\lambda\le
            L(K)=\frac{3V-p}{I-2p}<\tfrac12.                  \tag{4}
\]
In fact \(3V-p\ge\lambda(I-2p)\) is impossible for \(p\ge3V\)
by checking both endpoints \(\lambda=0,1/2\) and strictness
at \(1/2\).

## 4. A falsifiable estimate

For which centered smooth conductors with \(p<3V\) is it true
that, unless K is an ellipsoid,
\[
                 H(1)>2L(K)\int_0^1 H(t)\,dt ?                 \tag{5}
\]
Only the class with the actual additional physical hypotheses
is needed. By (1),(3),(4), proving (5) on that class would
give global rigidity there. It would still leave other sectors
of the full question. The positivity of (1)
alone does not compare different levels. The lambda bound
in (4) cannot be used for arbitrary signs of Q.

A useful formula, with no exterior volume quadrature, is
\[
 A=H(1)=p/2+V-\int_K h,\qquad
 B=2\int_0^1 H(t)\,dt=p+2I-2\int uh.
\]
If \(J^\circ=-2G*h\), then
\(\int_K h=\int_{\partial K}\partial_n J^\circ/2\)
and \(\int hu=-\int J^\circ d\mu/2\).
For a singular support meeting the surface interpret the first
as an integral by approximation. In the main tests the emitter
supports are strictly interior. The primary scalar is
\((A-L(K)B)/V\). The algebra uses the trace-free moment
comparison, irrespective of the pressure-matched ellipsoid.

## 5. A differential form with a moving sharp coefficient

Introduce \(I_t=\int\min(u,t)^2,\ Z(t)=I_t-2t p_t\).
For a regular level the coarea formulas give
\[
 Z'=6tV_t-2p_t,\quad Z''=10V_t-6t\int_{\partial K_t}\frac{dS}{g},
 \quad H'(t)=\int_{\partial K_t}(h-t)\frac{dS}{g}.              \tag{6}
\]
The last formula holds a.e. by coarea, also if the focal set
meets some of the levels. On rescaling from u to u/t, the
candidate bound L becomes \(tZ'(t)/(2Z(t))\).
Consequently (5) asks for a positive derivative of
\[
                     \frac{\int_0^t H(s)\,ds}{Z(t)}             \tag{7}
\]
at one, where \(Z(1)>0\). One more localization would be
\[
             H' Z'-H Z''\ \ge0\qquad\text{where }Z'>0.         \tag{8}
\]
If \(Z'>0\) on the whole interval and (8) holds a.e.,
the monotonicity of \(H/Z'\) gives the desired non-strict
estimate, since \(Z(0+)=0\) by the monopole asymptotic and
dominated convergence for \(I_t\). Strictness requires
nonconstancy. Negative \(Z'\) is not an obstruction to (7)
when \(Z>0\), but if \(Z'\) changes from negative to positive
the past history must be checked. In particular testing (8)
alone cannot justify strictness. Neither (7) nor (8) has
been proved. The direct test and the differential one have
different conditioning near sharp equality.

## 6. Disposition after independent tests

The unrestricted (5) and (8) are false. The
[axial extension construction](five_dimensional_obstruction.md)
in §§2–4 and 7 defeats even the [adjacent-pair pressure bound](tensor_bound.md)
on smooth conductors with strict angular ordering. The large
moment of a very light axial extension moves the comparison far
away, with vanishing change in \(I,V\). The
[long-solid construction](finite_parameter_pencil.md) §12 also
defeats the scalar (5) with the focal source strictly inside.
These facts leave (1)–(4) intact and invalidate the use of global
monotonicity without further constraints. Neither construction
has the required physical normal and pressure equations.
Use the [full-moment criterion](five_dimensional_obstruction.md)
§§5–6 and the actual velocity law in subsequent work.
