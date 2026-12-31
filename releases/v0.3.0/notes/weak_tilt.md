> **Release v0.3.0 note.** Candidate criterion note (weak tilt criterion for c<=0); earlier step superseded in part by the static route.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# A weak-tilt rigidity region from stopped energies

26 December 2026. This note supplements the interpolated
trial, [the moving-event
calculation](moving_events.md), and [the event
representation](envelope_events.md). The argument assumes only the first
field condition $F=N_z$ affine in the bounded connected Lipschitz domain
until the last application to the loading parameter. All geometric
restrictions in the criterion are on the inertia matrix. The unrestricted
tilted case remains open in this argument.

## Statement

Work at the volume centroid with $e=e_3$ and write
$$
 J=\int_\Omega xx^\top dx=\begin{pmatrix}H_a&q\\q^\top&j\end{pmatrix},
 \qquad \ell_a=H_a^{-1}q,\quad
 \kappa=q^\top\ell_a,\quad d_a=j-\kappa .
$$
Under the sufficient condition
$$
 \boxed{\quad
 \frac{\kappa}{d_a}\ \le\
 \frac{1-2|\ell_a|^2}{(1+|\ell_a|^2)^2}
 \quad} \tag{1}
$$
the Gram matrix $\mathcal E$ of $Y_i=\partial_z N[x_i\chi_\Omega]$
satisfies
$$
 \operatorname{tr}(J^{-1}\mathcal E)\ge 3a+\int_{(0,a)} S\,d\mathcal D_*,
 \qquad a=F_z|_\Omega .
$$
Vanishing of the last integral implies that $\Omega$ is an ellipsoid,
even without assumption (1). Consequently, by the commutator and
[chord identity](chords.md), the full polynomial
conditions imply ellipsoidality when $c\le0$ and (1) holds.

## Stopping at an interior time

In the notation of the previous notes let $s=S(t)$,
$H=H_a+s I_2$, $\ell=H^{-1}q$, $d=j+s-q^\top\ell$, and
$D=\tfrac32\int\sigma^2\,d\mathfrak M_t$.
For every $t\in(0,a)$,
$$
 Q_t:=\int_0^t(d-D)\,du
 =\left\|\int_0^t(\ell\cdot p-m)V_I\,du\right\|_{\dot H^1}^2\ge0,
 \qquad V_I=z-m\ \text{on gaps, zero elsewhere}. \tag{2}
$$
Here the integral inside the norm is interpreted by the energy limit
from a cutoff at zero. In fact the integrand in (2) is zero on the
complement of the gaps.

To see this, use (2) of the interpolated trial note with
$\zeta=0$, $B_*=0$, and $\xi$ equal to one above a lower cutoff.
The increment is
$$
 \big[\xi(\ell\cdot p-m)+\xi'(\beta-b\cdot p)\big]V_I .
$$
The energy formula applies up to the stopping time even when $\xi(t)=1$.
For this assertion extend the coefficients smoothly a little beyond $t$
before taking the time difference quotients. On any compact interior
window the energy of the accumulated integral is continuous, by pointwise
continuity in time of its spatial gradient at each fixed deterministic
level almost everywhere in space and the integrable variation bound.
One can instead use weak continuity and the following direct observation
to handle a possible jump at a fixed level. A nonzero jump of the
gradient at that time would require an event with nonzero event weight.
The event measure projects to $V\,dt$, which has no atoms.
At splitting points the spatially integrated jump squares are bounded on
the window by a fixed multiple of the event weight, by the formulas for
the static and moving brackets. The same holds at erosion.
Thus there is no such jump in $L^2$. Integration of the difference
quotient over the truncated interval gives the energy at the stopping
time. The off-diagonal correction uses the identity
$\partial_z g_u=\xi(u)\beta_u+\text{affine}$ on $D_u$ for $u<t$ and
does not require a terminal condition on $\xi(t)$.

The result is
$$
 \|g_t\|_{\dot H^1}^2=\int_0^t
 \big[(d-D)\xi^2-2r\xi\xi'+R(\xi')^2\big]du . \tag{3}
$$
All horizontal coefficients can be approximated on compact interior
windows as in the interpolated trial note. The lower cutoff can now be
removed since $R=O(u^{4/3})$, $d,D=O(u^{-2/3})$ and $|r|^2\le Rd$.
The same estimates applied to differences of two cutoffs prove convergence
in energy. This proves (2), including the sign for a partial integral.
For later use, (3) also gives
$$
 \int_0^t [R(\xi')^2+2\ell\cdot u_{\rm reg}\,\xi^2]\,du
 \ \ge\ r(t)\xi(t)^2, \tag{4}
$$
where $u_{\rm reg}$ is the two-vector called $u$ in the regression
formulas. This follows by $d-D=-r'+2\ell\cdot u_{\rm reg}$.

## Optimization of a constant coefficient

Take the vector $W=(-\alpha q,\theta-\alpha\kappa)$ in (4) of the
interpolated trial note. Put
$$
 k(s)=\kappa-q^\top(H_a+sI_2)^{-1}q,\quad
 d(s)=d_a+s+k(s),\qquad
 \tau(s)=\frac{|\ell|^2}{1+|\ell|^2}.
$$
Since $Q_a=2q\cdot U_0$, its lower bound becomes
$$
 \operatorname{tr}(J^{-1}\mathcal E)-3a
 \ \ge\ \int S\,d\mathcal D_*+\int_0^a\lambda(S(t))(d-D)\,dt,
$$
where
$$
 \lambda(s)=2\alpha-\alpha^2\kappa-\frac{\theta^2}{d_a}
          +6\,\frac{\theta-1-\alpha k(s)}{d(s)} .
$$
In fact $W^\top J^{-1}W=\alpha^2\kappa+\theta^2/d_a$ and
$v\cdot(W-e)=(\theta-1-\alpha k)/d$.
Choose $\alpha\ge0$ and $\theta=1-\alpha d_a\tau(0)$.
Then $\lambda'(s)\ge0$. To verify the sign, $k'=|\ell|^2$,
$d'=1+|\ell|^2$, $\tau=k'/d'$ and
$(k-d\tau)'=-d\tau'\ge0$. Substitution into the derivative of
the displayed quotient proves the assertion. Also
$$
 \lambda(0)=2\alpha(1-2\tau(0))
       -\alpha^2(\kappa+d_a\tau(0)^2)-1/d_a .
$$
For $q\ne0$, take
$\alpha=(1-2\tau(0))/(\kappa+d_a\tau(0)^2)$.
Condition (1) is precisely
$\kappa/d_a\le(1-\tau(0))(1-3\tau(0))$,
which ensures $\alpha\ge0$ and $\lambda(0)\ge0$.
For $q=0$ take $\alpha=1/d_a$.
Hence $\lambda(S(t))$ is a bounded nonnegative decreasing function of
time. Formula (2) and Stieltjes integration by parts prove that the
last integral in the bound is nonnegative.

## Vanishing reference-speed error

For this section no tilt restriction is needed. Suppose
$\int S\,d\mathcal D_*=0$. Since $S>0$ at all interior levels,
$d\mathcal D_*=0$ there. In the notation of the interpolated trial note
this gives $Z/I=K_*B_{\rm event}$ almost surely. The cross moment
with $B_{\rm event}$ yields
$$
 I_3=K_*\big(K_*^{-1}+\tfrac23(d-D)ee^\top\big).
$$
Thus $D=d$ almost everywhere and $Q_a=0$. The trial with
$\zeta=0$, $\xi=1$, $B_*=0$, now cut off at both endpoints as in that
note, has limiting energy zero. Its limiting vertical derivative in
$\Omega$ is $-2U_0\cdot p$, so $U_0=0$ by openness.
With $A=\nabla F|_\Omega$, integration of
$b'=-\ell-2H^{-1}u_{\rm reg}$ from $b(0)=0$ to $b(a)=A_h$ gives
$$
 A=\int_0^a(-\ell,1)\,dt . \tag{5}
$$

Moreover $d(1/I)=\operatorname{tr}K_*\,dt$. In particular $I$ has
a locally absolutely continuous representative and there is no singular
term in this equation. Since $ds/dt=-2I$ and
$K_*=(J+sI_3)^{-1}+2d vv^\top$ with $v=(-\ell,1)/d$, it follows that
$$
 \frac{d\log I}{ds}=\frac12\operatorname{tr}(J+sI_3)^{-1}
                   +\frac{d'(s)}{d(s)},\qquad
 I(s)=\frac{I_a}{\sqrt{\det J}\,d_a}
                \sqrt{\det(J+sI_3)}\,d(s) . \tag{6}
$$
Here $I_a=\lim_{t\uparrow a}I(t)$ and $s$ ranges from zero to infinity
by the small-level estimates in the moving-event note.

We have $0<I_a\le d_a$. Indeed near $a$ all gaps are uniformly bounded,
they contain the original open sections, and every positive-length limit
of a nested chain of gap intervals lies in the corresponding section of
$\overline\Omega$. To check the last assertion the average of
$a-F_z\ge0$ on each gap is $a-t$ by endpoint tangency. Any subinterval
in the open exterior has a strictly positive integral by the vertical
lemma. For almost every horizontal line the boundary has zero length.
The closed section is an interval and agrees almost everywhere with the
open section. Thus for almost every point the gap polynomial $P_t$
converges to that on the original interval or to zero, including points
on shrinking intervals of zero limiting length. Dominated convergence
and the identity $\int_I P_I=\int_I(z-m_I)^2$ give the bound
$$
 I_a=\int_\Omega(z-m_\Omega(p))^2dx
 \le\int_\Omega(z-\ell_a\cdot p)^2dx=d_a .
$$

By (5)–(6),
$$
 A=\frac{d_a}{I_a}A_E,\qquad
 A_E=\frac{\sqrt{\det J}}2\int_0^\infty
  \frac{(J+sI_3)^{-1}e}{\sqrt{\det(J+sI_3)}}\,ds .
$$
The formula for $A_E$ agrees with the zero-deficit angular expression of
the chord note. Indeed if $G$ is a standard three-dimensional Gaussian,
that expression is $J^{-1}\mathbb E[GG^\top/(G^\top J^{-1}G)]e$.
Use $1/y=\tfrac12\int_0^\infty e^{-sy/2}ds$ and integrate the Gaussian
to obtain the formula above, with Tonelli first on quadratic forms.
Since $e^\top JA_E>0$, the chord inequality
$e^\top J(A_E-A)\ge0$ forces equality there. Its equality
characterization gives an ellipsoid.

Finally, under the second field condition as well,
$\operatorname{tr}(J^{-1}\mathcal E)-3a=2c\int\delta(n)d\omega(n)$
by the principal commutator and chord calculations. Thus for $c\le0$
and (1), the speed error vanishes and the preceding argument applies.
