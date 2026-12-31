> **Release v0.3.0 note.** Candidate proof note: probability gap for the matching ellipsoid.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# A uniform energy gap for the probability measures

27 December 2026. The question and the positive-part iteration
were suggested in an internal review.
Here is an independent proof with a stronger negative Sobolev
estimate. It also yields a gap in the weak topology of probabilities.
The argument uses the full pair of potentials. There is no positive
lower bound assumed for the volume of the body.

## Theorem

Assume the hypotheses of the original question
in the repeated branch, $-1\le c\le0$, with arbitrary unit loading
axis $e$. Center the volume centroid at zero. Put
$$
 V=|\Omega|,\quad \mu=\chi_\Omega/V,\quad
 \Sigma=\int xx^\top\,d\mu,\quad T=5\Sigma,\quad
 E=T^{1/2}B_1,\quad V_E=|E|,\quad \nu=\chi_E/V_E .
$$
Use a common dilation to set $\operatorname{tr}T=3$. Suppose
$\lambda_{\max}(T)/\lambda_{\min}(T)\le\kappa<\infty$. For
$\theta=\xi/|\xi|$, write $w=(e\cdot\theta)^2-c$ and define
$$
 D=\int w(\theta)\frac{|\widehat\mu-\widehat\nu|^2}{|\xi|^2}\,
                           \frac{d\xi}{(2\pi)^3}.
$$
The forward Fourier transform has phase $-ix\cdot\xi$ with no
prefactor. There is $\delta_\kappa>0$ such that
$$
                 \boxed{\ \Omega=E\quad\text{or}\quad
                                  D\ge\delta_\kappa .\ }          \tag{1}
$$
In particular closeness as probability measures after this
normalization suffices even at $c=0$. A change to another fixed
normalization of the Fourier transform only changes the constant.
The physical dilation is essential since $D$ has units of inverse
length.

## Identities and bounds uniform in the actual volume

For $\rho=\mu,\nu$ use the whole-space potentials
$N_\rho=\Delta^{-1}\rho$, $H_\rho=\Delta^{-2}\rho$ and
$$
 F_\rho=\partial_eN_\rho,\qquad
 W_\rho=-\partial_{ee}H_\rho+cN_\rho .
$$
By the two conditions and the explicit ellipsoid profiles,
$$
 F_\rho=A_\rho\cdot x,\qquad
 W_\rho=Q_\rho=q_\rho-x^\top C_\rho x/2
                    \quad\text{on the respective body}.
$$
The missing constant and linear coefficients follow by integrating
the odd first derivative kernels. In particular $A_\mu$ and
$C_\mu$ are the physical coefficients **divided by $V$**. Write
$a_\rho=e\cdot A_\rho$. Then
$$
 \operatorname{tr} C_\rho=a_\rho-c/V_\rho,\qquad
 \mathcal W_\rho=\int W_\rho\,d\rho=2C_\rho:\Sigma,\qquad
 q_\rho=\tfrac52 C_\rho:\Sigma .                                 \tag{2}
$$
Here $V_\mu=V$, $V_\nu=V_E$. The second identity is Euler's
identity for the degree minus-one interaction, symmetrized in its
two arguments. The multiplier of $W$ is $k=w/|\xi|^2$. Thus
$$
 C_\rho=\int w\,\theta\theta^\top |\widehat\rho|^2
              \frac{d\xi}{(2\pi)^3},\quad
 \mathcal W_\rho=\int k|\widehat\rho|^2\frac{d\xi}{(2\pi)^3}.
                                                                    \tag{3}
$$
Testing the weak Hessian on the density is legitimate by the bounded
multiplier and the interior identity almost everywhere. The kernel
in space is $(1-2c-(e\cdot\hat x)^2)/(8\pi|x|)$, nonnegative.

All constants below depend only on $\kappa$. For clarity the required
Nash estimate also follows
directly here. Equation (2) gives
$2\lambda_{\min}(\Sigma)\operatorname{tr} C_\rho\le\mathcal W_\rho$.
Split the Fourier integral at $R$ and use $|\widehat\rho|\le1$:
$$
 \mathcal W_\rho\le C R+R^{-2}\operatorname{tr}C_\rho .
$$
Fix $R$ large to absorb the second term. Also $C_\rho\succeq c_* I$
for some $c_*>0$ since the real part of $\widehat\rho$ is at least
$1-\xi^\top\Sigma\xi/2$ at low frequencies and the sphere average
of $(e\cdot\theta)^2(v\cdot\theta)^2$ is at least $1/15$ for
any unit $v$. Thus the bodies lie in a fixed ball by $Q_\rho\ge0$.
This proof gives bounds on $\mathcal W_\rho$, $C_\rho$ and
$a_\rho$, since $0\le a_\rho\le\operatorname{tr} C_\rho$.
In particular $\|F_\rho\|_2^2\le\mathcal W_\rho$.

## Two virials and the missing frequencies

The main estimate at the equatorial degeneracy is
$$
 \boxed{\quad \|\mu-\nu\|_{\dot H^{-1}}^2+
          |c|(V^{-1}-V_E^{-1})\ \le\ C\sqrt D .\quad}             \tag{4}
$$
Here $\|\rho\|_{\dot H^{-1}}=\|\nabla N_\rho\|_2$. First put
$U_\rho=\|\nabla N_\rho\|_2^2$. Integration by parts gives the exact
vector relation
$$
       \Sigma A_\rho=\int x F_\rho\,d\rho
              =\tfrac12 e U_\rho-\int \nabla N_\rho F_\rho\,dx.    \tag{5}
$$
Indeed integrate $\Delta N_\rho$ against $x_i\partial_e N_\rho$,
using decay to remove the boundary at infinity. Local $H^2$
regularity suffices. Contract with $l=\Sigma^{-1}e$ to obtain
$$
       \tfrac12 (e\cdot l) U_\rho
                 =a_\rho+\int (l\cdot\nabla N_\rho) F_\rho .
$$
The last term has size at most $C\sqrt{U_\rho}$, so $U_\rho$ is
uniformly bounded. The choice of $l$ avoids assuming alignment
of the inertia tensor with $e$.

Second, for any real matrix $L$, affine variation of the interaction
kernel gives
$$
 C_\rho:L\Sigma
   =\frac12\int\left[(\operatorname{tr}L)k+
                   (L^\top\xi)\cdot\nabla_\xi k\right]
                |\widehat\rho|^2\frac{d\xi}{(2\pi)^3} .           \tag{6}
$$
For example the left side equals minus the integral of
$(Lx)\cdot\nabla W_\rho$ against $\rho$. Symmetrize at the
difference variable and Fourier transform. Differentiating the
kernel after multiplication by the difference gives locally
integrable kernels of degree minus one in space, and locally
integrable terms of degree minus two in frequency. One can
mollify first and use $L^1\cap L^2$ convergence for fixed bodies.
This also proves (2) at $L=I$.

Crucially the multiplier in brackets has modulus at most
$C|L|\sqrt w/|\xi|^2$, because the angular derivative of $w$
has norm at most $2|e\cdot\theta|$. Subtract (6) for the two
measures, use
$\big||\widehat\mu|^2-|\widehat\nu|^2\big|
  \le|\widehat\mu-\widehat\nu|(|\widehat\mu|+|\widehat\nu|)$
and apply Cauchy–Schwarz with the now bounded $U_\rho$. Invertibility
of $\Sigma$ gives
$$
              |C_\mu-C_\nu|+|q_\mu-q_\nu|\le C\sqrt D .           \tag{7}
$$
The very same estimate applies to the difference of the last
integrals in (5) contracted with $l$, since their multiplier is
$(l\cdot\theta)(e\cdot\theta)/|\xi|^2$. In particular use the
weighted difference of the Fourier **squares** here, with no need
to bound a derivative of $\mu-\nu$.

We have $V\le V_E$. In $T^{-1/2}$ coordinates the unknown uniform
body has second moment per unit volume $3/5$. At given volume the
centered ball minimizes the second moment by filling the closest
points, which gives the assertion. Consequently (2), (5) and (7)
give
$$
 \tfrac12(e\cdot l)(U_\mu-U_\nu)+|c|(V^{-1}-V_E^{-1})
                                      \le C\sqrt D .             \tag{8}
$$
The possibly unbounded reciprocal volume has a favorable sign.

For the ordinary Newtonian interaction, the positive potential
$-N_\nu$ exceeds or equals its interior quadratic extrapolation on
all of space. This follows by the same parabola formula used below
with angular weight one. Therefore
$\int(-N_\nu)\,d(\mu-\nu)\ge0$ by matched moments, and
$$
 U_\mu-U_\nu=\|\mu-\nu\|_{\dot H^{-1}}^2+
                   2\int(-N_\nu)\,d(\mu-\nu)
            \ge\|\mu-\nu\|_{\dot H^{-1}}^2 .
$$
This proves (4), including the endpoint $c=0$.


## From weak energy to a gap

Set $\phi_\rho=W_\rho-Q_\rho$. It vanishes on the corresponding
closed body. Two signs, with different justifications, are needed.

1. $\phi_\nu\ge0$ on all of space. Indeed the projection density
   of $\nu$ along $\theta$ is
   $g_\theta(s)=3(1-s^2/b_\theta^2)_+/(4 b_\theta)$ with
   $b_\theta^2=\theta^\top T\theta$. Fourier slicing gives
   $W_\nu(x)=(8\pi^2)^{-1}\int_{S^2}w(\theta)
   g_\theta(x\cdot\theta)\,dS_\theta$ by integrating both signs
   of radial frequency. Replacing the positive part by its argument
   gives $Q_\nu$, proving the sign. For $w=1$ this also proves
   that $F_\nu$ is affine on $E$.
2. $\Delta\phi_\mu\ge0$ distributionally on all of space. Indeed
   $$
        \Delta\phi_\mu=a_\mu-\partial_e F_\mu
                              -c(1-\chi_\Omega)/V .
   $$
   The [vertical maximum principle](vertical_first_law.md)
   gives $\partial_e F_\mu\le a_\mu$ after division by $V$.
   This is the only use of that comparison. No sign of $\phi_\mu$
   itself is assumed.

Expanding the energy with the matched polynomial moments yields
$$
         D=-\int\phi_\mu\,d\nu-\int\phi_\nu\,d\mu
                         \le-\int\phi_\mu\,d\nu .                \tag{9}
$$
Let $\lambda=\lambda_{\min}(T)$. Let $\nu_t$ be the probability
pushforward of the unit ball by $(T+tI)^{1/2}$. The
[confocal derivative](focal_covariance.md) is
$$
    \frac{d}{dt}\int\phi\,d\nu_t
      =\tfrac14\int (1-x^\top(T+tI)^{-1}x)\Delta\phi\,d\nu_t .
$$
It follows for smooth functions by integration by parts and gives
monotonicity for continuous subharmonic functions by mollification.
Use it just to $t=-\lambda/2$. Thus
$$
           D\le-\int\phi_\mu\,d\nu_{-\lambda/2}.                 \tag{10}
$$
The support of this latter measure is separated from $\partial E$
by a fixed positive distance, and its Lebesgue density is uniformly
bounded. No estimate on a singular focal measure is required.

Here are details controlling the right side. Let
$u=(\phi_\mu)_+$ and $A=\|\mu-\nu\|_{\dot H^{-1}}$. The continuous
function $u$ is subharmonic and locally $H^1$. Its $L^2(E)$ norm
is bounded by (2), (3) and the energy Sobolev inequality applied
to $W_\mu$, since $\|\nabla W_\mu\|_2^2\le2\mathcal W_\mu$.
For a fixed interior margin $d>0$ write
$E_d=\{x\in E:\operatorname{dist}(x,\partial E)>d\}$. For any
fixed $r>0$ and $B_{3r}(x)\subset E$, take a smooth cutoff
$\zeta$ equal to one on $B_r$, supported in $B_{2r}$ with
gradient $O(1/r)$. The submean inequality, $u=0$ on the
support of $\mu$ and duality give
$$
 \begin{split}
 u(x)&\le C r^{-3}\int\zeta u\,d\nu
       = C r^{-3}\int\zeta u\,d(\nu-\mu)\\
     &\le C r^{-3} A\|\nabla(\zeta u)\|_2
       \le C r^{-4} A\|u\|_{L^2(B_{3r}(x))}.
 \end{split}                                                     \tag{11}
$$
The last bound follows by testing $\Delta u\ge0$ with $\zeta^2u$,
or first doing this for nonnegative mollifications. The duality
can be obtained by approximation since the densities are bounded
for each individual problem. In particular there is no factor
$V^{-1}$ in the estimate. By five uses on successively smaller
sets with fixed margins,
$$
                   \sup_{E_d} u\le C_d A^5\le C_d D^{5/4}.        \tag{12}
$$

Choose $d$ small enough depending only on $\kappa$ that the
support in (10) is in $E_{6d}$. Cover that support by a uniformly
bounded number of balls of radius $d$ with centers there.
Each contains a point of $\Omega$ if $A$ is sufficiently small.
Indeed a positive smooth bump on a ball of this fixed radius
has integral against $\nu$ bounded uniformly below and bounded
Dirichlet norm, so its integral against $\mu$ is positive as
well. From that contact point a ball of radius $2d$ covers
the original ball and lies in $E_d$. The signed submean
inequality there gives $\int(\phi_\mu)_-\le\int(\phi_\mu)_+$
on the larger ball because the value at its center is zero.
Summing and using (10)–(12) gives
$$
                     D\le C_\kappa D^{5/4}
                  \qquad\text{for small }D .
$$
This proves the gap. When $D=0$ the multiplier is strictly
positive almost everywhere even at $c=0$, hence $\mu=\nu$.
The constant densities agree and equality as open sets follows
from the Lipschitz domain condition.

## Consequences and remaining issue

* The second half of the proof uses only $A\to0$ together with
  a positive-power bound of $A$ in $D$. The estimate
  $A\le C D^{1/4}$ above is stronger in the small regime than
  the proposed exponent $1/12$. An independent check by
  common_global obtained a different positive-power bound and
  the same propagation mechanism.
* The gap implies **weak separation of the normalized
  probabilities**. In fact (3) bounds the tail outside a
  frequency ball of radius $R$ in $D$ by $C/R^2$. By integrating
  $|e^{-ix\cdot\xi}-e^{-iy\cdot\xi}|\le|\xi|\,|x-y|$ against
  any transport plan, the inside part is at most
  $C R^3 W_1(\mu,\nu)^2$, where $W_1$ is the least mean
  transport distance. Optimization gives
  $D\le C W_1(\mu,\nu)^{4/5}$. Alternatively the low frequency
  integral tends to zero by dominated convergence under weak
  convergence to a common limit.
* There is also a weak separation by finitely many ordinary
  polynomial moments, with orders and threshold depending only
  on $\kappa$. Otherwise an increasing collection of moments
  could converge pairwise, and uniform compact support and
  polynomial approximation would give the same weak limit
  along a subsequence. This is an existence statement, without
  a specified truncation degree.
* None of the estimates implies that every solution has small
  $D$, nor that all inertia condition numbers are bounded after
  the stated scalar normalization. The two sign arguments also
  fail for a general positive $c$. These are substantive gaps to
  the full conjecture.
