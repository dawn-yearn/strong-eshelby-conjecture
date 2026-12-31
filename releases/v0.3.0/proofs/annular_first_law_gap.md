> **Release v0.3.0 note.** Established negative result for the first law alone on exact tori; first published in v0.2.0 (http://github.com/dawn-yearn/strong-eshelby-conjecture/tree/v0.2.0) and reproduced here for completeness.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# A strict negative gap on exact first-law tori

30 December 2026. Principal research. The kernel calculation was
prompted by the ring experiments and asymptotics.
Here the axial coefficient is fixed and the meridional profile
is allowed to vary. This removes the branch assumption in the
asymptotic sign test. No numerical input is needed in the proof.

## Statement

Use \(N=\Delta^{-1}\chi\), \(H=\Delta^{-2}\chi\),
\(T=\partial_{zz}\Delta^{-1}\), with \(\chi=1_\Omega\).
Fix **any** \(s>0\) and set \(a=1/(1+s)\).
For all sufficiently large \(R\) there is a connected bounded
solid torus with real analytic boundary in dimension three,
symmetric in \(z\) and about the vertical axis, such that
\[
 N_z=az \quad\text{throughout the body},\qquad
 \boxed{\quad
 a+a^2-2P=-\frac{s^2}{8(1+s)}\frac{\log R}{R^2}+O_s(R^{-2}),
 \qquad P=\frac{\langle\chi,T^2\chi\rangle}{|\Omega|}.
 \quad}                                                       \tag{1}
\]
In the notation \(b=a-2P/3\), this is \(3b-a(2-a)<0\).
Thus the reverse inequality cannot hold under the first law
alone, even for fixed \(a\). The parameter \(b\) here is an
average. The theorem does **not** impose affine \(H_{zzz}\)
or the full second law. It gives no counterexample to the
Strong Eshelby conjecture.

## 1. Meridian equation with fixed oblique field

Write \(r=R+u\) for the cylindrical radius,
\(\epsilon=1/R,\ \ell=\log R\). The cross section \(E_\rho\)
in \((u,z)\) has boundary
\[
   X(\phi)=(u,z)=\rho(\phi)(\cos\phi,s\sin\phi).
\]
Take \(\rho\) even, near 1, with mean 1 and first cosine
coefficient zero. For an unknown constant \(d\) prescribe
the following gradient, with \(A=|E_\rho|\),
\[
    \Phi_z=az,\qquad
    \Phi_u=\frac{(1-a)(u+\epsilon u^2/2)+
             d+\epsilon\ell A/(4\pi)}{1+\epsilon u}.          \tag{2}
\]
The axisymmetric Laplacian of \(\Phi\) is 1. The term involving
the area removes a constant-order-in-space logarithmic drift.

On the boundary require only
\[
 {\cal P}_0\{e(\phi)\cdot(\nabla N-\nabla\Phi)(X(\phi))\}=0,
 \qquad e(\phi)=(s\cos\phi,\sin\phi),                         \tag{3}
\]
where \({\cal P}_0\) subtracts the ordinary angular mean and
the gradients are meridional. The fixed oblique vector is
strictly outward for \(\rho\) close in \(C^1\) to 1. If the
interior harmonic function \(N-\Phi\) were nonconstant, Hopf's
lemma at its maximum and minimum would force the continuous
oblique derivative to have both signs. Thus (3) suffices for
the exact first law.

With primes indicating source points and \(\nu'\,d\sigma'\)
the exterior planar normal times arclength, put
\[
 Q^2=|X-X'|^2,\quad t=Q^2/(4rr'),\quad
 U_j=\frac{r'}{4\pi}\int_0^{2\pi}
 \frac{(\cos\theta)^j\,d\theta}
 {(Q^2+4rr'\sin^2(\theta/2))^{1/2}}\qquad(j=0,1).
\]
By integration by parts in the physical body, including the
projection of the horizontal unit radial vector,
\[
     N_u=\int U_1\,\nu'_u\,d\sigma',\qquad
     N_z=\int U_0\,\nu'_z\,d\sigma'.                          \tag{4}
\]
These weakly singular layers are continuous across the face.
Writing \(k=(1+t)^{-1/2}\) and using **modulus** notation for
the complete elliptic integrals,
\[
  U_0=\frac{\sqrt{r'/r}}{2\pi} kK(k),\qquad
  U_0-U_1=\frac{\sqrt{r'/r}}{2\pi}
                 [2E(k)/k-2t kK(k)] .
\]
These follow by substituting the half-angle and writing
\(4rr'\sin^2(\theta/2)\) as the squared denominator minus \(Q^2\).

Put \(L=\log(8\sqrt{rr'}/Q)\). The convergent logarithmic
series [DLMF 19.12.1–2](https://dlmf.nist.gov/19.12) give
\[
 \begin{split}
  2\pi\sqrt{r/r'}\,U_0&= L+t(1-L)/4+O(t^2(1+|L|)),\\
  2\pi\sqrt{r/r'}\,U_1&= L-2+t(3L-1)/4+O(t^2(1+|L|)).
 \end{split}                                                  \tag{5}
\]
Each expansion is the sum of two analytic series in \(t\),
one multiplied by \(L\). The singularity on the diagonal is
integrable.

## 2. Analyticity of the boundary equation

Here are details to avoid loss of one derivative at the rim or
at the nearly straight cylinder. Fix a sufficiently small strip
weight \(\delta>0\) and integer \(m\ge3\). Use the real Fourier
space of norm
\[
       \|f\|_m=\sum_j e^{\delta |j|}(1+|j|)^m|f_j|.
\]
For two-angle coefficients \(D_{ij}\) use the sum of the norms
\[
 \sum_{i,j} e^{\delta(|i|+|j|)} |D_{ij}|,\qquad
 \sup_j \sum_i e^{\delta(|i|+|j|)} (1+|i|)^m |D_{ij}|.
\]
This is a Banach algebra up to a constant by convolution, putting
the full receiver power on either factor and the unweighted
summable norm on the other. A divided difference
\((f(\phi)-f(\phi'))/(e^{i\phi}-e^{i\phi'})\) belongs to it
continuously. Each Fourier monomial of degree \(n\) produces
\(|n|\) terms, and at most one of each source frequency, with
sum of absolute frequencies at most \(|n|+1\). Multiplying by
a source derivative and integrating in the source angle maps the
algebra boundedly to the one-angle space. Indeed one can sum
the source derivative absolutely and use the supremum bound at
each selected source frequency.

The ratio \(Q^2/|e^{i\phi}-e^{i\phi'}|^2\) is a sum of
products of such divided differences with harmless monomials.
At the ellipse it is
\(\sin^2((\phi+\phi')/2)+s^2\cos^2((\phi+\phi')/2)>0\).
Its inverse and logarithm at the ellipse belong to the algebra
by analytic extension to a small strip. Their dependence on the
profile is analytic by convergent power series. It follows that
all regular terms in (5), including these log ratios, give
analytic boundary operators into the original one-angle space
after (4). The remaining singular term is a fixed
\(\log|e^{i\phi}-e^{i\phi'}|\) times a smooth coefficient
analytic in the full two-angle norm with weight
\(e^{\delta(|i|+|j|)}(1+|i|+|j|)^m\). Indeed the coefficient
uses \(t\) and the radii, without any divided difference.
For frequencies \(i,j\) of this coefficient and \(l\) of
the source normal times arclength, integration gives output
frequency \(i+j+l\) with multiplier bounded by \(C/(1+|j+l|)\)
from the Fourier series of the fixed logarithm. The output
polynomial weight is at most a constant times
\((1+|i|)^m+(1+|j+l|)^m\). Division by \(1+|j+l|\)
in the second term leaves at most \(m-1\) powers on the
source derivative. This proves the claimed bounded operation
also for this term. The normal times arclength is simply
\((z'_{\phi'},-u'_{\phi'})\,d\phi'\).

Separate \(L=\ell+\log(8\sqrt{(1+\epsilon u)
(1+\epsilon u')}/Q)\). The coefficient of \(\ell\) after
integration in (4) vanishes at \(\epsilon=0\), and its first
order term is \(\epsilon(A/(4\pi),0)\) by the divergence theorem.
Thus (2) removes that entire order on every profile. Equation
(3) extends analytically in two **independent** variables
\(\epsilon,\tau\) near zero by replacing \(\epsilon^2\ell\)
in its remaining log part by \(\tau\).

## 3. Cylinder linearization and logarithmic deformation

At \(\epsilon=\tau=0\), (4) is the gradient of the planar
volume potential with kernel \(\log|X-X'|/(2\pi)\). On the
reference ellipse it is \(((1-a)u,az)\). To see this directly
put \(w=e^{i\phi}\), \(A_0=(1+s)/2\), \(\kappa=(1-s)/(1+s)\).
The complex position is \(A_0(w+\kappa/w)\).
The difference factors as \(A_0(w-w')(1-\kappa/(ww'))\).
The first cosine and sine coefficients of its log modulus in
the source angle yield the stated gradients using
\(\nu'\,d\sigma'=(s\cos\phi',\sin\phi')d\phi'\).
Both gradient components are harmonic in the ellipse. Thus
\((\rho,d)=(1,0)\) solves (3).

For a variation \(\dot\rho=\cos n\phi=:f_n,\ n\ge2\),
the fixed-interior derivative of the volume potential is the
layer of planar log kernel against \(s f_n\,d\phi\). Its
boundary value is
\(-s(1+\kappa^n)f_n/(2n)\) by the same factorization.
The harmonic polynomial
\({\rm Re}(w^n+\kappa^n w^{-n})\), a polynomial in the
position in the sense of real parts of holomorphic polynomials
by the two-term power recurrence, has trace
\((1+\kappa^n)f_n\). Its derivative in direction
\(e(\phi)\) on the ellipse is \(n(1-\kappa^n)f_n\):
differentiate radially at \(|w|=1\) in the displayed
parametrization. The linearization of (3) on this mode is hence
\[
                     -s(1-\kappa^n) f_n/2.                    \tag{6}
\]
Here one may legitimately take the interior derivative first.
Indeed the gradient of the planar potential minus the target
is harmonic on each perturbed section, zero at the reference
shape, and its boundary difference quotients converge uniformly
by Section 2.

Approximate the limiting boundary data by harmonic
polynomials on the ellipse, using the displayed recurrence and
the imaginary parts for sines. The same polynomials approximate
the difference quotients on nearby boundaries with arbitrarily
small uniform error. Apply the maximum principle and take the
limit at fixed interior points. This identifies the limiting
data with the trace of the fixed-interior derivative calculated
above.

Variation in \(d\) gives \(-s\cos\phi\). Since \(|\kappa|<1\),
these multipliers and (6) give a bounded isomorphism onto
the even mean-zero space. The analytic implicit function
theorem gives a unique nearby solution of the extended equation
for small \(\epsilon,\tau\). On the physical curve it satisfies
the exact law by Section 1. The coefficient of \(\epsilon\)
in \(\rho\) is odd under \(u\mapsto-u\). Indeed the extended
equation respects
\((\phi,\epsilon,\tau,d)\mapsto(\pi-\phi,-\epsilon,\tau,-d)\)
with the corresponding reflected profile, as is seen separately
on the regular and log coefficients in (2)–(5).

For the coefficient of \(\tau\), expand
\(\sqrt{r'/r}=1+\epsilon(u'-u)/2+
\epsilon^2(3u^2-2uu'-u'^2)/8+O(\epsilon^3)\).
The two integrated order-\(\epsilon^2\ell\) terms from (5)
on the reference ellipse are
\[
   \frac1{2\pi}\left(-Au/4-3Au/8,\quad Az/8\right),
\]
since \(\int Q^2\nu'\,d\sigma'=-2AX\).
Subtracting (2) adds \(Au/(4\pi)\) to the first component,
leaving \(s(-u,z)/16\). Dotting with \(e\) gives
\(-s^2\cos(2\phi)/16\), so (6) yields
\[
       \rho_\tau=-\frac{(1+s)^2}{32}\cos(2\phi).                \tag{7}
\]
This is precisely the first variation of an ellipse with axes
\(1+\tau d_2,\ s(1-\tau d_2)\), \(d_2=-(1+s)^2/32\).
Its planar vertical Hessian has derivative
\(2s d_2/(1+s)^2=-s/16\).

## 4. Signed energy

For any of the profiles put \(a_\Omega=\langle\chi,T\chi\rangle/
|\Omega|\), so on the actual branch \(a_\Omega=a\).
The quantity \(D=2P-a_\Omega\) is a surface pairing of
\(\partial_z\chi\) with itself using kernel
\[
      -2\partial_{zz}\frac{-|x|}{8\pi}-\frac1{4\pi|x|}
                       =-\frac{z^2}{4\pi|x|^3}.
\]
This follows by Fourier transform, or by integration by parts.
The surface singularity is absolutely integrable. Mollification
at scale \(\eta\) gives a bound by a constant times \(1/|x|\)
also inside \(2\eta\), justifying agreement with the multiplier.
By angular integration,
\[
 D=-\frac{\displaystyle\iint_{\partial E_\rho\times\partial E_\rho}
    (1+\epsilon u)\nu_z\nu_z'\,
    \frac{\sqrt{r'/r}}{2\pi}
    \frac{(z-z')^2}{Q^2}\, kE(k)\ d\sigma\,d\sigma'}
        {\displaystyle\int_{E_\rho}(1+\epsilon u)\,du\,dz}.
                                                               \tag{8}
\]
Indeed differentiating the angle integral for \(U_0\) gives
the angle integral of the inverse third power. At small \(t\),
\(kE(k)=1+\tfrac t2(L-3/2)+O(t^2(1+|L|))\).
The ratio of squared differences in (8) is analytic in the
same divided-difference algebra. This yields analytic dependence
on the profile and the extended variables as before. The explicit
\(\tau\)-derivative at the reference ellipse is
\[
       -\frac1{16\pi A}
       \iint (z-z')^2\nu_z\nu_z'\,d\sigma\,d\sigma'
       =\frac A{8\pi}=\frac s8 .
\]
The linear coefficient of \(\epsilon\) including the profile
variation vanishes by the reflection in Section 3.

At \(\epsilon=\tau=0\), (8) is the planar signed
energy with identical Fourier multiplier on the two-dimensional
frequency plane. Indeed the planar fundamental solutions
\(\log|X|/(2\pi)\) and \(|X|^2\log|X|/(8\pi)\) give kernel
\(-1/(4\pi)-z^2/(2\pi|X|^2)\), whose constant contributes zero.
Equivalently take the two distributional vertical derivatives
first. The resulting multiplier away from zero is
\(2\omega_z^4-\omega_z^2\), \(\omega=\xi/|\xi|\), with no
point-supported ambiguity by degree-zero homogeneity in
frequency. The identity for indicators follows by mollifying
as above using the bounded planar surface kernel.

For an ellipse of aspect ratio \(s\), Fourier scaling of a
disk makes the angular variable uniform **before** scaling.
With \(T_s=\sin^2\theta/(s^2\cos^2\theta+\sin^2\theta)\),
\(\langle T_s\rangle=1/(1+s)=a\) by the tangent substitution,
and \(s\partial_s T_s=-2T_s(1-T_s)\). Thus the planar value of
\(D\) is \(a+s\,da/ds=a^2\). The shape contribution from
(7) is therefore \(2a(-s/16)\). Altogether
\[
   D=a^2+\left[\frac s8-\frac{as}{8}\right]\tau
              +O_s(\epsilon^2+|\epsilon\tau|+\tau^2).
\]
Substitute \(\tau=\epsilon^2\log R\) to get (1).
The nearby cross sections are strictly convex by \(C^2\)
closeness. Their rotation about the disjoint axis gives
the stated analytic domains. This proves the claimed
first-law obstruction.
