> **Release v0.3.0 note.** Audit note: the proposed universal five-dimensional comparison fails on smooth conductors; this concerns the test, not the conjecture.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# Audit and range of the focal comparison

30 December 2026. This checks [BRIDGE](five_dimensional_bridge.md)
(BR, SHA-256 prefix DFBB2BF1 at the start of review). Equation numbers
prefixed BR refer to that version. Throughout, \(n=5\), \(G\) is the
positive Newtonian kernel and \(\sigma=|\mathbb S^4|\).

BR §§1–4 through the reduction to the proposed inequality check out.
The proposed universal BR (5) and the differential sufficient test BR (8)
**both fail** even on connected smooth strictly star-shaped solids with
three-dimensional rotational symmetry in the vertical variables, all
coordinate symmetries and monotone sections. The counterexample below does
not impose the physical normal or clamped laws.

## 1. Signs and constants

For a clamped solid the gradient equation gives \(Q:P=3V-\lambda I\).
Indeed in \(\int X\cdot\nabla N_K\,d\mu\) the contribution from the source
point \(Y\) instead of \(X\) vanishes by \(\nabla u(Y)=0\) inside \(K\).
Homogeneity of \(-G\) gives \(3V\). The kernel of \(J_K\) acting on
\(\mu\) is \(-|X|^2G(X)\). Symmetrization gives
\(\int X\cdot\nabla J_K\,d\mu=I\) since \(G*G=|X|^2G/2\). Integrating
the clamped value against \(\mu-\mu_E\) at equal masses gives the stated
sign of the failed first comparison. The rod scaling follows by splitting
the inverse-distance average at axial separation of order \(L^{-3/2}\)
on the sphere. In more detail, the direction of the difference of two
independent uniform points is uniform and independent of its length, whose
inverse has finite mean. The axial coordinate of the direction has bounded
density. A prolate ellipsoid \( (L^2,b^2,b^2,b^2,b^2) \) has capacitary
mass comparable to \(Lb^2\) when \(L\gg b\), by the confocal integral.
At fixed positive mass one can thus take \(b\asymp L^{-1/2}\).

The focal charge has second moment \(mD/5=P-p\,\mathrm{Id}\). Applying
the cutoff \(-|X|^2/10\) to \(\nu-\mu\) gives \(p/2\) and two harmonic
cancellations after the monopole remove the dipole and traceless quadratic.
The exterior difference is \(O(|X|^{-6})\), with differentiated bound.
For \(u_t=\min(t,u)\), \(u-u_t\) is compactly supported and gives
\(P_t-P=2\,\mathrm{Id}\int(u-t)_+\) with the indicated positive sign.
The determinant bound in BR §2 follows from
\[
 \int_{\Sigma_t}|n/g-V_t P_t^{-1}X|^2\,d\mu_t
       =-V_t'-V_t^2\operatorname{tr} P_t^{-1}.
\]
For small \(t\), with \(R=(m/(3\sigma t))^{1/3}\), one has
\(V_t\sim\sigma R^5/5,\ P_t\sim mR^2\mathrm{Id}/5\) by the uniform
differentiated monopole expansion. Hence \(V_t/\sqrt{\det P_t}\)
starts at the ellipsoid value and is nonincreasing. Inverting
\(z(t)=5p_t/m\) gives
\[
 t=\int_{z(t)}^\infty\frac{m}{10V_{t(s)}}\,ds
   \ge\frac{m}{2\sigma}\int_{z(t)}^\infty\det(D+s\,\mathrm{Id})^{-1/2}\,ds.
\]
Consequently \(z(t)\ge\ell_t\), including the possible saturation
\(\ell_t=0\).

For positive confocal parameter the ellipsoid layer density
\( (X\cdot n)\,dS \) pushes back to a constant multiple of area on
the sphere. Its limit at zero parameter gives BR (2) off the compact
focal set by uniform convergence of the source maps away from that
set. The set has zero volume. If the maximum limiting potential is
finite and the level is above it, \(\min(t,h)=h\) a.e. and the charge
is still \(\nu\). The trace formula applied to the two truncations gives
\((p_t-m\ell_t/5)/2\). To recover \(H(t)\) add the two positive parts in
BR (1). All limiting operations at critical levels use local integrability
of \(h\), zero exterior level volume and coarea. Smoothness and positive
volume give \(p>0\). Equality at the top therefore forces a strictly
positive confocal parameter and equality of the two regular solids by
the positive parts. No assumption on location of the focal set is needed.

Pairing \(h-u\) with \(\Delta\psi\) gives \(-\int\psi\,d\nu\). Cutoffs
on a shell of radii \(R,2R\) contribute \(O(R^{-1})\), since the remaining
differentiated factors are bounded there. Local smoothing of the clamped
field is justified by continuity of \(\psi\) and boundedness of its
distributional Laplacian. The inequality in BR (3) requires the sign of
\(\psi\) on the focal support. The previous [Schur audit](schur_estimate.md)
gives \(I>6V\) for a nonellipsoid. If \(p\ge3V\), the affine function
\(3V-p-\lambda(I-2p)\) is nonpositive at zero and strictly negative at
\(1/2\). Hence it is strictly negative on \(0<\lambda\le1/2\).
This verifies BR (4) with the strict upper bound.

At each fixed positive level, write \({\cal G}(t)=\int_0^t H(s)\,ds\).
Fubini gives the endpoint formulas at arbitrary levels
\[
 H(t)=p_t/2+tV_t-\int_{K_t}h,\qquad
 {\cal G}(t)=t p_t/2+I_t-\int u_t h.
\]
Indeed \({\cal G}(t)=\int(t-u_t)(h-u_t)\), with absolute convergence.
In particular the scaling of the quotient in BR (7) agrees with the
top test and \(H'=\int_{\Sigma_t}(h-t)/g\) a.e. Neither the top test
nor its differential strengthening follows from these identities alone.

## 2. A smooth connected counterexample to the universal tests

Take the ellipsoid \(E\) of semiaxes \(1,\epsilon,1,1,1\) and denote
its five-dimensional equilibrium data by \(V,p,I\) temporarily. Its
shortest moment is \(p=m_E\epsilon^2/5\) and
\[
    \frac{V}{p}
      =\frac{1}{2\epsilon}
        \int_0^\infty\frac{ds}{(1+s)^2\sqrt{\epsilon^2+s}}.
\]
Fix \(\epsilon>0\) sufficiently small so \(p<2V\) and
\(4\epsilon^2<1\). Keep this \(\epsilon\) fixed in the following limit.

Attach an axial extension in the first coordinate, preserving all
reflections and the vertical rotation group. For \(L>2\) define
\[
 K_L=\left\{X:\epsilon^{-2}X_2^2+\sum_{j=3}^5 X_j^2
                                  \le f_L(X_1)\right\},
 \quad
 f_L(x)=\operatorname{max}_{\tau}
     \left(1-x^2,L^{-2}(1-x^2/L^2)\right),\quad \tau=L^{-2}/10.
\]
Use \(\operatorname{max}_\tau(a,b)=(a+b+\rho_\tau(a-b))/2\)
where \(\rho_\tau\) is \(|\cdot|\) convolved with a smooth even
probability density supported on \([-\tau,\tau]\).
This dominates the maximum and is exact off the transition. The
derivative of \(f_L\) is strictly negative for positive \(x\), since
it is a convex combination of the derivatives of the two arguments.
The level is smooth including at \(x=\pm L\), and \(X\cdot n>0\)
throughout its boundary. These solids are connected and have connected
exteriors, with centered decreasing sections in every coordinate.
The new material is confined to a cylinder of length \(2L\) and
radius \(C/L\) about the first axis.

Use subscripts \(L\) for the equilibrium data of \(K_L\). Cover the
cylinder by \(O(L^2)\) balls of radius \(O(1/L)\). Each has capacity
\(O(L^{-3})\). Comparing \(u_L\) with \(u_E\) and with \(u_E\) plus
the sum of the ball potentials, then taking far limits, gives
\(m_L\to m_E\). The same comparison gives \(u_L\to u_E\) in
\(L^2\), since the \(L^2\) norm of each ball potential is
\(O(L^{-5/2})\). Thus \(I_L\to I\) and \(\mu_L\to\mu_E\)
as distributions. The convergence of total masses gives tightness.
All transverse coordinates of the supports are uniformly bounded, so
the transverse second moments converge. By symmetry all off-diagonal
entries are zero.

In contrast \(P_{L,11}\gtrsim L\). To see this, in
\(L/3\le x\le2L/3\) the solid contains a circular cylinder of radius
\(c_\epsilon/L\). Put disjoint balls of radius \(r=c'_\epsilon/L\)
at axial separation \(4r\) inside it. Their number is comparable
to \(L/r\). The sum of their equilibrium charges has mass comparable
to \(Lr^2\) and bounded potential, by summing \(C(1+|j|)^{-3}\)
over axial offsets from a nearest center. Rescale it by a fixed
constant to a measure \(\eta\) of potential at most one.
Using \(u_L=1\) on these balls gives
\[
 |\eta|=\int(G*\eta)\,d\mu_L
   \le \mu_L\{X_1>L/4\}+C L^{-3}m_L|\eta| .
\]
This proves the claimed moment lower bound, while \(p_L\to p\).
Also \(V_L\to V\) by the cylinder volume bound.

The first coordinate of the BR focal charge \(\nu_L\) has density
bounded by \(C/\sqrt{D_{L,11}}\to0\), using the bounded density of
a sphere coordinate. The mixed integral vanishes. Indeed, writing
\(d\pi_L=d\mu_L(X)d\nu_L(Y)\), we have
\(\int |X-Y|^{-3}d\pi_L\le3\sigma m_L\) by \(u_L\le1\).
Hölder on the pairs with \(|X-Y|<R\), and the mass bound on the
rest, give
\[
 \int u_Lh_L
 =\frac{1}{6\sigma}\int |X-Y|^{-1}d\pi_L
 \le C\left((R/\sqrt{D_{L,11}})^{2/3}+R^{-1}\right)\longrightarrow0
\]
with \(R=D_{L,11}^{1/4}\). This also bounds \(\int_{K_L}h_L\).

Consequently the BR (5) difference after clearing its positive
denominator tends to
\[
 \begin{aligned}
 &(I-2p)(V+p/2)-2(3V-p)(I+p/2)\\
 &\hspace{25mm}=5[(p/2-V)I-pV]<0.
 \end{aligned}
\]
In particular mere symmetry, strict star-shapedness and monotone
sections cannot suffice for the sought estimate.

## 3. Failure of the differential test without differentiating the limit

For every fixed \(0<t<1\), the level volumes of \(K_L\) converge to
those of \(E\) by \(L^2\) convergence and zero exterior level volume.
They also converge at one, and uniformly on any \([t_0,1]\) by
monotonicity in the level and continuity of the limit. Hence the
same holds for \(p_{L,t}\) by integration. The terms involving \(h_L\)
in §1 are bounded uniformly there by \(t_0^{-1}\int u_Lh_L\).
For \(E\) the quantity \(3tV_t-p_t\) is positive near one. Thus on
some interval ending at one the BR (8) ratio \(H_L/Z_L'\)
converges uniformly to
\[
              \frac{tV_t+p_t/2}{6tV_t-2p_t},
\]
where these \(V_t,p_t\) are the actual ellipsoid level data.
Its derivative has the sign of
\[
        tV_t\operatorname{tr}P_t^{-1}-2tV_t/p_t-1 ,
\]
since \(V_t'=-V_t^2\operatorname{tr}P_t^{-1}\) on the ellipsoid.
At one this equals \((V/p)(4\epsilon^2-1)-1<0\). Hence even
on an interval where \(Z_L'>0\) throughout, the ratio decreases
between two fixed levels for all sufficiently large \(L\).
If BR (8) held a.e., local absolute continuity would give the
opposite order. This avoids any unsupported passage to a limit
of level velocities.

These constructions leave open additional restrictions supplied by
the overdetermined laws. They give no counterexample to rigidity.

## 4. The same example with the adjacent-pair pressure bound

The scalar loss persists with the bound \(L_T\) in
[tensor_bound](tensor_bound.md)
(TB, SHA-256 prefix E35F1B91). This checks the universal comparison
with that coefficient. It does not dispute the tensor identities
on clamped bodies.

Write \(a=m_E/5,\ p=\epsilon^2a\) for the limiting data in §2,
so that the five ellipsoid moments are \(p,a,a,a,a\). The identity
\(I=\int_0^\infty s/[2W(s)]\,ds\) in §5 below, with \(T(0)=1\)
for this ellipsoid, gives
\[
 \frac I a
  =\frac{\int_0^\infty x(\epsilon^2+x)^{-1/2}(1+x)^{-2}\,dx}
          {\int_0^\infty (\epsilon^2+x)^{-1/2}(1+x)^{-2}\,dx}
     \longrightarrow 1 .
\]
This follows by dominated convergence and \(x\mapsto1/x\) in
the limiting integrals. Also \(V/a\to0,\ p/V\to0\).
For this paragraph take
\(\lambda_0=2V/I\), with these constants of the limiting ellipsoid.
The scalar BR bound on \(K_L\) tends, as \(L\to\infty\), to
\((3V-p)/(I-2p)>\lambda_0\) for all sufficiently small fixed
\(\epsilon\).

Put \(b_L=V_L/\lambda_0\). The left side minus the right side of
TB (1) at this trial pressure equals
\[
 2(l+r)+5b_L-I_L+lr/V_L
             -(b_L+l)(b_L+r)\sum_i(P_{L,i}+b_L)^{-1}.
\]
This is the result of dividing the quadratic by \(P_{L,i}+b_L\).
Every bounded adjacent pair has limit one of \((p,a),(a,a)\).
In the sum of reciprocals the first axis is lost. The limiting
gap divided by \(a\), for the pair \((p,a)\), tends as
\(\epsilon\to0\) to
\[
 2+\tfrac52-1-\tfrac12\tfrac32(2+3\cdot\tfrac23)=\tfrac12>0 .
\]
For \((a,a)\) the term \(lr/(aV)\) tends to positive infinity and
the remaining terms stay bounded. For the last adjacent pair,
\(l\to a,\ r=P_{L,1}\to\infty\), the limiting gap divided by \(r\) is
\[
 2+a/V-(I/2+a)\big((p+I/2)^{-1}+3(a+I/2)^{-1}\big)>0
\]
for all sufficiently small fixed \(\epsilon\). Hence every
adjacent-pair upper bound exceeds \(\lambda_0\) on all late
members. But the limiting BR difference at \(\lambda_0\) is
\[
     V+p/2-\lambda_0(p+2I)=p/2-3V-2Vp/I<0.
\]
This proves failure with the larger coefficient \(L_T\) as well.
The comparisons use the limits in the order specified. No
simultaneous rate in \(L,\epsilon\) is required.

## 5. A positive test by matching the entire capacitary inertia

Fix a level \(t\in(0,1]\). In this section abbreviate
\(P=P_t,\ p_i=\lambda_i(P),\ L=\max_i p_i,\ V=V_t,\ v=u_t\).
Let \(E\) be the centered ellipsoid with squared axis matrix
\(S=5P/m\) and \(v_*\) the potential of its equilibrium charge
\(\mu_*\) of mass \(m\). This charge has **exactly** the second
moment \(P\). Introduce
\[
 W(s)=\frac{\sigma}{5}(5/m)^{5/2}\sqrt{\det(P+s\,\mathrm{Id})},
 \qquad T(s)=\int_s^\infty\frac{dq}{2W(q)},\qquad T=T(0).
\]
Then \(|E|=W(0)\), \(v_*=\min(T,h)\), and \(T\le t\).
For \(0<r\le t\), invert
\(s=2\int_r^t V_x\,dx\), writing \(U(s)=V_{r(s)}\).
The determinant estimate gives \(U(s)\le W(s)\).
By layer cake and nonnegative Fubini,
\[
  t=\int_0^\infty\frac{ds}{2U(s)},\qquad
  I_t=\int_0^\infty\frac{s\,ds}{2U(s)}.
\]
For example the second integral equals
\(\int_0^t 2\int_r^t V_x\,dx\,dr\).
Identical formulas hold for \(T,I_*=\int v_*^2\) with \(W\).
Define
\[
 \delta=t-T,\quad {\cal E}=I_t-I_*,\quad
 M(P)=
 \frac{\displaystyle\int_0^\infty s[(L+s)W(s)]^{-1}ds}
      {\displaystyle\int_0^\infty   [(L+s)W(s)]^{-1}ds}.
\]

For a nonellipsoidal level I obtain
\[
             \boxed{\quad 0<{\cal E}< M(P)\,\delta .\quad}       \tag{A}
\]
In fact \(z=W/U\ge1\) is absolutely continuous on bounded
intervals. The key estimate of
INERTIA_LEVELS §2
gives \(-z'\ge 5z(z^{2/5}-1)/(2(L+s))\).
To see the constants, at the regular level put \(G_s=P+s\,\mathrm{Id}\),
\(D=n/g\), \(R=D-UG_s^{-1}X\). Cauchy and isoperimetry on
\(G_s^{-1/2} K_r\) give
\[
 \int R^\top G_s R\,d\mu_r+5U^2
    =\int_{\Sigma_r}\frac{n^\top G_s n}{g}\,dS
    \ge m^{-1}\left(\int_{\Sigma_r}\sqrt{n^\top G_s n}\,dS\right)^2
    \ge5U^2 z^{2/5}.
\]
The constants in the last inequality follow by evaluating at
the transformed ball of volume \(W/\sqrt{\det G_s}\), then using
the exponent \(8/5\) on relative volume. Since
\(-z'/z=\int |R|^2 d\mu_r/(2U^2)\), this proves the estimate.
The scalar inequality \(5z(z^{2/5}-1)>2(z-1)\) for \(z>1\)
shows that \(b(s)=(L+s)(z-1)\) is nonincreasing, strictly
where positive. If \(z\equiv1\), \(R=0\) on almost all lower
regular levels, hence they are the centered ellipsoids determined
by their moments. Passing to \(t\) gives the same conclusion.
Otherwise \({\cal E}/\delta\) is the mean of \(s\) for the density
\[
                   \frac{b(s)}{(L+s)W(s)} .
\]
Strict negative covariance of \(s\) and \(b(s)\) under the
normalized density without \(b\) proves (A).

## 6. Application to the BR monotonicity and to the clamped field

With the same notation, put
\[
 D_+=\int_{K_t\setminus E}(T-h),\quad
 D_-=\int_{E\setminus K_t}(h-T),\qquad
 C=\int(v-v_*)v_* .
\]
Both \(D_\pm\) are nonnegative. Also \(C\ge0\). Indeed let
\(F_*=G*v_*\), so that \(C=\int F_*\,d(\mu_t-\mu_*)\).
There is a global quadratic minorant touching \(F_*\) on \(E\).
To verify it explicitly, with \(S_y=S+y\,\mathrm{Id}\),
\[
 F_*(X)=\frac{m}{8\sigma}
 \int_0^\infty y\,\det(S_y)^{-1/2}
                    (1-X^\top S_y^{-1}X)_+\,dy .
\]
Here \(v_*=(m/(2\sigma))\int_0^\infty\det(S_y)^{-1/2}
{\bf1}_{X^\top S_y^{-1}X<1}dy\). The Laplacian of the integrand
without \(y\) equals four times the \(y\)-derivative of this latter
density, including the distribution on the moving ellipsoid.
Integration by parts proves the formula by decay. Dropping the
positive part produces the required quadratic. Since the two
charges have the same mass, centroid and full second moment,
integration proves \(C\ge0\).

Now \(\int_E(h-T)=p_t/2\) by the second-moment trace formula.
Section 1 gives the exact identities
\[
 H(t)=V\delta+D_++D_-,\qquad
 {\cal G}(t)={\cal E}-C+\int_{E\setminus K_t}(t-v)(h-T).
\]
Consequently for any \(0\le b\le1/t\),
\[
 \boxed{\quad H(t)-b{\cal G}(t)
 \ \ge\ V\delta-b{\cal E}+D_++(1-tb)D_-+b C.\quad}            \tag{B}
\]
This uses the full second-moment ellipsoid for the estimate
even though the functional on the left uses the focal distribution.

For \(Z(t)>0,\ Z'(t)>0\), Schur gives
\(Z-tZ'=I_t-6t^2V\ge0\). Taking \(b=Z'/Z\) in (B) and
using (A) proves the following sufficient condition at a
nonellipsoidal level:
\[
        \boxed{\quad V Z\ge M(P) Z'
               \quad\Longrightarrow\quad
                  ({\cal G}/Z)'(t)>0 .\quad}                    \tag{C}
\]
If \(Z'=0\) or \(Z'<0\) and \(Z>0\), the derivative is already
positive there by \(H>0,\ {\cal G}\ge0\).
This argument compares directly with the integrated numerator,
so no hypothesis on earlier signs of \(Z'\) is needed.

For a stationary clamped solid, take \(t=1\). Pairing the
clamped value against \(\mu-\mu_*\) cancels its entire far
polynomial. It gives directly
\[
           -\int\psi\,d\mu_*=V\delta+D_+-2\lambda({\cal E}-C).
\]
In particular, provided \(\psi\ge0\) on the matched surface,
a nonellipsoid would require
\[
                 V < 2\lambda M(P).                             \tag{D}
\]
This direct version needs only \(\lambda>0\) and the stated
surface sign. Thus the range \(0<\lambda\le V/(2M(P))\)
is excluded even without interpreting BR (7) as a global
monotonicity formula. No universal ordering between \(M(P)\)
and the clipped pressure bound is asserted.

## 7. Strict angular order still allows the counterexample

In §2 replace \(\sum_{j=3}^5 X_j^2\) by
\(\beta^{-2}\sum_{j=3}^5 X_j^2\) with
\(\epsilon<\beta<1\) sufficiently close to one. Fix first the
small \(\epsilon\) used in §4. The compact ellipsoid now has
semiaxes \(1,\epsilon,\beta,\beta,\beta\). All the capacity,
energy, moment and limiting inequalities in §§2–4 persist by
continuity in \(\beta\). More explicitly, the limits after
\(L\to\infty\) depend on this fixed compact ellipsoid via the
positive confocal integrals, and the adjacent pairs remaining
bounded involve only the \(\epsilon,\beta\) axes. The estimates
on the added axial portion are unchanged up to fixed constants.
The trial \(\lambda_0=2V/I\) can use the perturbed ellipsoid
data. Strict gaps for the bounded adjacent pairs and for the
last adjacent pair divided by its diverging member persist.

To see the order, write the defining function of \(K_L\) as
\(F= X_2^2/\epsilon^2+\sum_{j=3}^5 X_j^2/\beta^2-f_L(X_1)\).
Its derivatives with respect to squared coordinates satisfy
\[
  0<L^{-4}\le \partial_{X_1^2} F\le 1
      < \partial_{X_v^2}F=1/\beta^2
      < \partial_{X_2^2}F=1/\epsilon^2,\qquad v=3,4,5.
\]
This proves strict normal order in every open quadrant, with
the corresponding rotational invariance in the vertical block.
At fixed total squared radius in a pair, transfer toward the
longer coordinate strictly decreases \(F\). This is precisely
the geometric angular order of
[ordered_gap §2](ordered_gap.md).
It holds on the meridian as well. Both the physical volume
covariances and the five-dimensional charge moments respect
this ordering. For the latter this follows immediately for all
large \(L\) by the transverse limits and the diverging first
entry. For the physical ordering one can use the strict swap
integral on each unequal pair.

The harmonic potential \(u_L\) also has the associated strict
angular order in the open exterior. For a longer coordinate
\(i\) and shorter \(j\), the harmonic function
\(X_i\partial_j u_L-X_j\partial_i u_L\) on \(X_i,X_j>0\)
has strictly negative boundary data on the material face by
the normal order and Hopf. It vanishes on the two planes and
at infinity. The exterior quadrant is connected by outward
rays and large spheres, hence the strict sign by the maximum
principle. This argument gives angular order on all its regular
levels. No clamped polynomial or proportional normal condition
has been imposed.
