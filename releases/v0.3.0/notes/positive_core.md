> **Release v0.3.0 note.** Candidate proof note: positive core of the probability gap.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# Solid cores from weak proximity on the positive side of zero

27 December 2026. Principal. This addresses the signs left open in
[the nonpositive probability argument](probability_gap.md). Consider
a sequence of exact repeated-load solutions, normalized as there,
with positive $c\to0$, $T=5\Sigma$ of trace three and condition
number bounded. Retain $e$ fixed after rotation and pass to a
subsequence $T\to T_*>0$. Suppose that
$$
       \mu=\chi_\Omega/v\ \rightharpoonup\ \nu_*,
       \qquad v=|\Omega|,\quad E=T^{1/2}B,\quad \nu=\chi_E/v_E,
       \quad \nu_*=\chi_{E_*}/|E_*| .
$$
Thus the reference ellipsoids vary, and $\nu$ has the same mean
and covariance as $\mu$. There is **no lower bound assumed on $v$**.
I prove that eventually
$$
                 (1-o(1))E\subset\Omega\subset (1+o(1))E.      \tag{1}
$$
Here both errors can be taken positive and tending to zero. A
second argument in [the annulus note](positive_annulus.md) uses
(1). All potentials here have probability sources. Use
$$
 N_\rho=\Delta^{-1}\rho,\quad F_\rho=\partial_e N_\rho,\quad
 G_\rho=\partial_{ee}\Delta^{-2}\rho,\quad K_\rho=G_\rho-cN_\rho .
$$
On the respective bodies, $F_\rho=A_\rho\cdot x$ and
$K_\rho=Q_\rho=q_\rho+x^\top C_\rho x/2$ by centering and oddness.
Write $a_\rho=e\cdot A_\rho$, $U_\rho=\|\nabla N_\rho\|_2^2$,
$$
 t=c/v,\qquad f=F_\mu-F_\nu,\qquad
 B_0=\|\nabla(N_\mu-N_\nu)\|_2^2,\qquad D=\|f\|_2^2 .
$$
In particular $D$ does not have the negative equatorial part
of the energy at parameter $c$. We can exclude identical pairs
throughout. The volume comparison $v\le v_E$ follows by filling
the centered ball in $T^{-1/2}$ coordinates.

## 1. The quadratic field is uniformly controlled

Use the identities (2), (5), (6) of the probability argument.
The virials are algebraic and require no sign of the symbol. They
imply
$$
 |A_\mu|+|C_\mu|+|q_\mu|\le C U_\mu,\qquad
 t=a_\mu-\operatorname{tr} C_\mu\le C U_\mu,\qquad
 U_\mu\le C v^{-1/3}.
$$
The last bound follows by splitting the Newtonian convolution
at distance $v^{1/3}$ using the density bound and total mass.
Consequently $cU_\mu\le C v^{1/3}$, and also $cU_\mu\to0$:
on a subsequence of volumes bounded below use $c\to0$,
and on a sequence tending to zero use the displayed bound.
In particular $c a_\mu\to0$. The energy and axial identities give
$$
 \|F_\mu\|_2^2=2 C_\mu:\Sigma+c U_\mu,\qquad
 \|\partial_e F_\mu\|_2^2=e^\top C_\mu e+c a_\mu .
$$
The second follows by pairing the axial Hessian of $K_\mu$ with
$\mu$, using Plancherel. Hence
$$
       \|\nabla K_\mu\|_2^2+\|D^2 K_\mu\|_2^2\le C(1+|C_\mu|),
$$
since the subtracted term costs at most $c^2 U_\mu$ and $c^2/v$,
respectively. In particular $\|K_\mu\|_\infty\le C\sqrt{1+|C_\mu|}$
by Fourier Cauchy–Schwarz with weight $|\xi|^2+|\xi|^4$, whose
reciprocal is integrable in dimension three. The Fourier formula
has no constant ambiguity by decay. On a fixed ball strictly inside
$E_*$, use a nonnegative smooth cutoff positive on a smaller ball.
The Gram matrix of quadratic polynomials against the cutoff times
$\mu$ converges to an invertible one. Since $K_\mu=Q_\mu$ on the
support, this bounds $|q_\mu|+|C_\mu|$ by $C\|K_\mu\|_\infty$.
Thus all these quantities are bounded uniformly.

The Hessian bound also gives a uniform $1/2$ Hölder modulus by
Cauchy–Schwarz with
$\int |e^{i\xi\cdot h}-1|^2|\xi|^{-4}d\xi=C|h|$.
The fields converge in distributions by weak convergence, as
testing their kernels against smooth compactly supported functions
gives bounded continuous functions, uniformly for $c\to0$. Thus
$K_\mu\to G_{\nu_*}$ locally uniformly. The polynomial identity
on the support now gives $C_\mu-C_\nu,q_\mu-q_\nu\to0$ by the
same Gram matrices. In particular $F_\mu\rightharpoonup F_{\nu_*}$
in $L^2$, and convergence of its norm above gives
$$
                         D\longrightarrow0 .                    \tag{2}
$$
This uses strong convergence for the smooth ellipsoid family too,
which follows from the same argument or the explicit formulas.

## 2. An interior energy test forces the full Coulomb norm to converge

Write $b=A_\mu-A_\nu$. By the first virial
$$
 \tfrac12(e^\top\Sigma^{-1}e)U_\mu
       = a_\mu+\int(\Sigma^{-1}e\cdot\nabla N_\mu)F_\mu .
$$
The right side is bounded by $C(1+|b|+\sqrt{U_\mu})$, so
$U_\mu+B_0\le C(1+|b|)$. At this point $b$ could be large.

For any test $\psi$ compactly supported in $E_*$, eventually in
$E$, the equation $\Delta f=\partial_e(\mu-\nu)$ implies exactly
$$
 \int\psi|\nabla f|^2=\tfrac12\int f^2\Delta\psi+
                 \int\partial_e(\psi\, b\cdot x)\,d\mu .        \tag{3}
$$
Indeed the derivative of $\psi f$ integrates to zero against
$\nu$, and the values and first derivatives of $f$ on $\Omega$
on this patch equal those of $b\cdot x$. Testing is valid by
$H^1$ approximation since the densities are individually in $L^2$.
The last integral is $o(1)|b|$ by weak convergence, since the limit
density on the patch is constant. On any fixed compact subpatch,
$\int|\nabla f|^2\le C D+o(1)|b|$ follows with a larger cutoff.

For the same compactly supported tests integrate once to obtain
$$
 \int\psi\,b\cdot x\,d\mu
    =\int\psi f\,d\nu-\int \nabla(N_\mu-N_\nu)\cdot\nabla(\psi f).
$$
The right side is bounded by
$C\sqrt D+C\sqrt{1+|b|}\sqrt{D+o(1)|b|}$ with nonnegative
errors understood. Test with the three coordinate functions
times a fixed positive interior bump and invert their Gram matrix.
If $|b|$ were bounded below along a subsequence, division by $|b|$
and (2) would be a contradiction, including for $|b|\to\infty$.
Hence $b\to0$ and $t\to0$ by the trace relation. Now $U_\mu$
is bounded and the first virial gives $U_\mu-U_\nu\to0$ since
$\nabla N_\mu$ converges weakly and $F_\mu$ strongly in $L^2$.
Thus $B_0\to0$.

One quantitative comparison will be useful. In the second virial,
the symbol $((e\cdot\theta)^2-c)/|\xi|^2$ and its derivative under
linear frequency changes are bounded by $C(|e\cdot\theta|+c)/|\xi|^2$.
Cauchy–Schwarz on the difference of Fourier squares gives
$|C_\mu-C_\nu|\le C(\sqrt D+c\sqrt{B_0})$. The mixed term in the
first virial has difference at most $C\sqrt D$ by the same argument.
Since $a_\mu-a_\nu=\operatorname{tr}(C_\mu-C_\nu)+t-c/v_E$ and
$B_0\le U_\mu-U_\nu$ by the matched Newtonian obstacle of $E$,
$$
                   B_0\le C(\sqrt D+t).                        \tag{4}
$$

## 3. Both clamped discrepancies are smaller than every power in the core

Put
$$
    V=A_\mu\cdot x-F_\mu,\qquad \Phi=Q_\mu-K_\mu .
$$
They vanish on $\overline\Omega$ and
$\Delta\Phi=\partial_e V-t(1-\chi_\Omega)$ distributionally.
The function $|V|$ is subharmonic: off the body this follows
from harmonicity, and at each point of its zero set by continuity
and nonnegativity. Its local $L^2$ norm is bounded by Section 2.
On each compact subset of $E_*$, for every integer $N>0$,
$$
                 \sup |V|+\sup|\Phi|\le C_N B_0^N .             \tag{5}
$$
To prove this first recall the local iteration. A nonnegative
continuous subharmonic $H^1_{\rm loc}$ function $u$ vanishing on
the body has, on nested compact interior patches,
$$
             \sup_{\text{inner}}u
                  \le C\sqrt{B_0}\,\|u\|_{L^2(\text{outer})}.
$$
Indeed use the submean bound on balls of fixed radius and replace
the cutoff integral against $\nu$ by that against $\nu-\mu$.
Apply homogeneous Sobolev duality and Caccioppoli as in (11) of
[the probability argument](probability_gap.md). Iteration on
successively smaller fixed patches proves (5) for $|V|$.

For $\Phi$ the sign has changed. On a slightly larger fixed patch
let $R=\partial_e\Delta^{-1}(\zeta V)$ with a smooth cutoff $\zeta$
supported still inside $E_*$ and one on that patch. The integrable
local kernel gives $\eta=\sup|R|\le C_N B_0^N$ for every $N$.
Now $\Phi-R$ is **superharmonic** there because
$\Delta(\Phi-R)=-t(1-\chi_\Omega)\le0$. Therefore
$(-\Phi+R-\eta)_+$ satisfies the iteration, with uniformly bounded
initial norm from Section 1. This proves the estimate for $\Phi_-$.
Every ball of fixed interior radius has a contact point for large
indices by weak convergence, uniformly on compact subpatches by a
finite cover. Averaging $\Phi-R$ on a somewhat larger ball centered
at this point bounds the integral of $\Phi_+$ by the integral of
$\Phi_-$ plus twice the volume times $\eta$. Such balls cover any
smaller compact subpatch, with bounded number. This proves the
estimate for $\|\Phi\|_1$ to every power. The uniform Hölder
modulus in Section 1 upgrades it to (5), by taking the mean on a
ball of radius $B_0^{2N}$ and using a sufficiently high power
in the integral estimate.

## 4. The positive parameter cannot hide a core boundary

Use the matched energy identity
$$
 D-cB_0=-\int\Phi\,d\nu-\int(Q_\nu-K_\nu)\,d\mu .
$$
The second integral with its minus sign is at most $C c$, since
$Q_\nu-K_\nu$ equals a nonnegative ellipsoid gap for the axial
weight minus $c$ times the ordinary Newtonian gap, and the latter
is bounded by $C(1+|x|^2)$. For the first integral,
$\Delta\Phi\ge-t$ by the [vertical inequality](vertical_first_law.md).
Consequently $\Phi+t|x|^2/6$ is subharmonic. The confocal averaging
formula (10) of the probability proof bounds $-\int\Phi\,d\nu$
by $C t+C_N B_0^N$ upon moving to an ellipsoid at a fixed interior
margin. We obtain
$$
             D\le C t+C_N B_0^N,\qquad
             t\ge c_* B_0^2                                    \tag{6}
$$
eventually, using (4) and $N=3$.

At any boundary point $x_0$ the nondegeneracy estimate (3) of
the nonzero compactness proof
divided by $v$ gives
$$
       \sup_{B_r(x_0)}|\Phi|+\tfrac r2\sup_{B_r(x_0)}|V|
                                                    \ge t r^2/6 .
$$
Its proof only uses the individual smoothness for $c\ne0$,
with no uniform Taylor radius. A fixed interior ball with a boundary
point contradicts (5) and (6) for large indices. Thus every compact
subset of $E_*$ is eventually in $\Omega$, using the weak mass
on interior balls. In particular $v\to |E_*|$ by $v\le v_E$.

For the outer inclusion, $G_{\nu_*}$ is strictly below its quadratic
extrapolation outside the closed ellipsoid. This follows by the
parabola formula with the nonnegative axial weight, which is positive
almost everywhere on every open cap of omitted directions.
Moreover $C_{\nu_*}$ at $c=0$ is positive definite by its Fourier
integral. The uniform bound on $K_\mu$ and the coefficient convergence
thus confine all the bodies to a fixed ball. On each compact set
away from $\overline E_*$, strict separation and uniform convergence
exclude contact. This proves (1).

## Appendix. The boundary lower bound directly at Lipschitz regularity

The use of individual smoothness in Section 4 can be dispensed with.
Here is a direct proof, incorporating the shorter compactness argument
from the independent Origin audit. Work at one boundary point of
differentiability of a Lipschitz graph. In this paragraph use the
unnormalized fields $\widetilde V=v V$, $U=-v\Phi$, and let $n$
point out of the body, $\tau=n\cdot e$. Translate the point to zero
and scale these fields as $\widetilde V(rx)/r$, $U(rx)/r^2$.
The bodies converge locally to the lower half-space $n\cdot x<0$,
including on compact subsets of the two open sides. The first
fields are equi-Lipschitz by the vertical bound. On any fixed ball
the second fields are convolutions of a homogeneous kernel of degree
$-1$ against the scaled indicators minus quadratic polynomials.
The convolution restricted to sources within twice the ball has a
uniform Lipschitz bound by integrability of $|x|^{-2}$. For farther
sources subtract the quadratic Taylor polynomial about the center.
Third derivatives of the convolution on the ball are bounded by
the integral of $C|y|^{-4}$ outside twice its radius. The remaining
polynomial has bounded coefficients, since the scaled field vanishes
on a fixed open ball of the lower half-space and all other terms are
bounded there. This argument uses balls centered at zero. It gives
local uniform subsequential convergence.

The limiting distributional equations are
$\Delta \widetilde V_\infty=-\partial_e 1_{\{n\cdot x<0\}}$,
$\Delta U_\infty=c1_{\{n\cdot x>0\}}-\partial_e\widetilde V_\infty$.
The unique limits vanishing on the lower half-space are
$$
 \widetilde V_\infty=\tau(n\cdot x)_+,\qquad
 U_\infty=(c-\tau^2)(n\cdot x)_+^2/2,
$$
by uniqueness of harmonic continuation after subtraction. Hence
$U+(e\cdot x)\widetilde V/2-c|x|^2/6$ is positive at arbitrarily
small points on the exterior normal ray, by its limit $c/3$ at
the unit normal. This function is harmonic in the exterior and
nonpositive on the body. The maximum principle on its intersection
with a radius $r$ ball gives the desired lower bound. Graph
differentiability points are dense by Rademacher's theorem.
Approximation of the center, continuity and division by $v$
prove the estimate everywhere. Thus only the vertical bound and
the original Lipschitz regularity are needed.
