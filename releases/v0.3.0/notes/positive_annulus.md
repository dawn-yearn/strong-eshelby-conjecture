> **Release v0.3.0 note.** Supporting note: through-zero probability gap input.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# A weak probability gap through zero, from both sides

27 December 2026. Principal. Candidate theorem under the original
Lipschitz hypotheses. The key local ingredients come from the
graded model. This
argument does not assume a graph, a Lipschitz constant common to
different solutions, or a bound on their topological complexity.

## Result

For every finite inertia condition bound $\kappa$ there are constants
$\epsilon_\kappa,\delta_\kappa>0$ such that any solution of the
repeated-load problem with $-1\le c\le\epsilon_\kappa$, centroid
zero, $T=5\Sigma$ of trace three and condition number at most
$\kappa$, satisfies
$$
     \Omega=E=T^{1/2}B\quad\text{or}\quad
     W_1(\chi_\Omega/|\Omega|,\chi_E/|E|)\ge\delta_\kappa .       \tag{1}
$$
In particular the weak separation at $c=0$ extends to a positive
interval of parameters. The statement does not concern proximity
to a degenerate ellipsoid. It gives no general upper bound on the
distance in (1).

By [the nonpositive theorem](probability_gap.md) and contradiction,
the outstanding case is a sequence of nonellipsoidal exact solutions
with $c>0$ tending to zero, $T\to T_*>0$ and normalized probabilities
converging weakly to the uniform probability on $E_*=T_*^{1/2}B$.
Rotate to fix $e$. By [the core theorem](positive_core.md), after
passing to a subsequence,
$$
             (1-\eta)E\subset\Omega\subset(1+\eta)E,\qquad
                            \eta\longrightarrow0 .               \tag{2}
$$
The following proof works directly under (2) for **either sign**
of $c\to0$, including zero itself.

## 1. Signed layers at the correct scale

For this argument return to **unnormalized** indicator sources.
Write $C=T^{1/2}$, $x=Cr\omega$, and
$$
   f=1_\Omega-1_E,\quad f_r(\omega)=f(Cr\omega),\qquad
   s^2=\iint (r-1) f_r(\omega)\,dr\,d\sigma(\omega)>0 .
$$
The integrand is nonnegative, with $d\sigma$ probability area.
The strict inequality holds by regular openness of the domains.
The radial integrals are over positive radii. The following are
valid for arbitrary measurable layers in (2):
$$
  \left\|\int|f_r|\,dr\right\|_2\le 2s,\qquad
    \int (r-1)^2 |f_r|\,dr\,d\sigma\le\eta s^2 .
$$
Indeed on each half-ray from $r=1$ a mass of length $l$ costs at
least $l^2/2$ in the first moment of the distance. Put
$g=s^{-1}\int f_r\,dr$ and take a weak $L^2$ limit $g_*$.

The low degrees of $g_*$ vanish by the centering and covariance
conditions. In detail $\int(|C^{-1}x|^2-3/5)f(x)\,dx=0$ implies
$\int f=O(s^2)$ by subtraction of the boundary value $2/5$.
Linear and quadratic moments of $f$ are now $O(s^2)$ as well.
Replacing any fixed radial power in these integrals by one costs
$O(s^2)$. On each compact subball of the reference ball the
output of any measured multiplier on $f(C\,\cdot)/s$ is constant.
Its limit is the response to $g_*\,dS$ with the limiting symbol:
the off-origin kernel is smooth and the signed layers converge
weakly as measures with uniformly bounded variation. This holds
for spatial derivatives too.

By (2) of the shell calculation
the limiting density obeys all the linear tests at $c=0$.
For $L^2$ density this last inference follows also directly from
the plane formula (1) of [the inner-ball tests](interior_tests.md)
on each radius $R<1$: for a test $F=a p_{j-2}$ the paired formula
is $R^{-2}\sum_{l\ge j} b_{jl}(R)\langle E_l F,g_*\rangle=0$.
Let $R\uparrow1$ using rapid decrease of the smooth test, obtaining
$\langle E_j F,g_*\rangle=0$. Here and below sums only use the
correct parity. In particular with
$Z=|C^{-T}\omega|^2$, $P=e\cdot C^{-T}\omega$ at the limit,
$(P^2/Z^2)p_j$ is an available test for any homogeneous degree
$j$ polynomial $p_j$, $j\ge3$. Test with $E_j g_*$, obtaining
zero by strict positivity almost everywhere. Thus
$$
       g_*=0,\qquad f(x)\,dx/s\rightharpoonup 0 .               \tag{3}
$$
All subsequences give the same conclusion.

## 2. A compact commutator and the loss on transverse patches

Let $F_\Omega=\partial_e\Delta^{-1}1_\Omega$ and $F_E$ analogously,
with respective affine continuations $A_\Omega\cdot x,A_E\cdot x$.
The constants vanish at the common centroid. Write
$V_D=A_D\cdot x-F_D$ for $D=\Omega,E$. Testing the first derivative
of $F_\Omega-F_E$ at the origin, (3) gives $A_\Omega-A_E=o(s)$.

For each smooth compactly supported real $\psi$, oddness of the
kernel $K(x)=e\cdot x/(4\pi|x|^3)$ yields
$$
 \begin{split}
 \int\psi f(F_\Omega-F_E)
   &=\tfrac12\iint (\psi(x)-\psi(y))K(x-y) f(x)f(y)\,dx\,dy\\
   &=o(s^2).
 \end{split}                                                     \tag{4}
$$
Indeed the kernel after cancellation is bounded by $C|x-y|^{-1}$.
Off the diagonal (3) suffices by approximation by products of
continuous functions. For $|x-y|<\tau$ one has
$|\omega-\omega'|\le C\tau$ and $|x-y|\ge c_0|\omega-\omega'|$
in (2). The projected variations of $f(x)\,dx/s$ have bounded
$L^2(d\sigma)$ densities by Section 1. The integral of the
restricted angular kernel in either variable is at most $C\tau$,
so its bilinear form is $O(\tau)$ by Cauchy–Schwarz. Subtracting
the affine difference gives
$$
                 \int\psi f(V_E-V_\Omega)=o(s^2).              \tag{5}
$$

Fix a boundary point of $E_*$ where the outward normal has positive
component along $e$. On a small patch, in coordinates $x=(y,z)$
with $z=e\cdot x$, both domains have vertical intervals containing
a common plane $z=z_0$ in their interiors over a slightly larger
horizontal disk, by (2) and the [interval property](vertical_first_law.md).
The endpoints converge uniformly to the corresponding upper graph
of $E_*$ by (2). On the added region in this patch $V_E\ge0$, and
on the lost region $V_\Omega\ge0$ by vertical monotonicity.
Thus both contributions in (5) are nonnegative for $\psi\ge0$
supported there. We need their sizes, including for the lost region
where no uniform normal estimates have yet been proved.

## 3. The transverse lower bound uses a local scalar obstacle

For either domain $D$ extend its Newtonian potential $N_D$ off
the common plane by
$$
 P_D(y,z)=N_D(y,z_0)+\int_{z_0}^z A_D\cdot(y,t)\,dt,\qquad
 U_D=P_D-N_D .
$$
Here $P_D$ is unrelated to the frequency linear form $P$.
The function $P_D$ equals $N_D$ throughout the interior intervals
and $\Delta P_D=1$ in the cylinder, since its Laplacian is
independent of $z$ and it agrees on a neighborhood of the plane.
In this cylinder $U_D\ge0$, $U_D=\nabla U_D=0$ on the body,
$\partial_z U_D=V_D$ and $\Delta U_D=1$ in the exterior.
On the fixed patch $U_D$ converges in $C^1$ to $U_{E_*}$:
the kernels of $N_D,\nabla N_D$ are locally integrable with
integrals on small-volume sets uniformly small, and $A_D$ converges
by evaluation inside the common core. The limiting upper sheet is
smooth and $U_{E_*}$ has exterior Hessian $nn^\top$ on it by the
clamped data and Laplacian. The required exterior smoothness here
is only for the ellipsoid. It also follows from the usual formula
for its Newtonian potential by integrating the quadratic profile
over the confocal parameter.

On a sufficiently small fixed neighborhood and for unit $v$ in
a fixed cone about $e$, we therefore have
$\partial_v U_{E_*}-U_{E_*}\ge0$. Indeed outside, the first term
is bounded below by a fixed positive multiple of distance to the
sheet and the second is quadratic. The corresponding inequalities
hold up to $o(1)$ for the sequence. On a smaller neighborhood
$\partial_v U_D\ge U_D$ exactly for all large indices. To see this,
at any exterior point $x$ there use a fixed small radius $\rho$
and the harmonic function in the exterior
$$
        \partial_v U_D(y)-U_D(y)+|y-x|^2/6 .
$$
It is nonnegative on the body boundary and on the outer sphere
for large indices. The minimum principle gives the assertion at
$x$. It holds on the body as well.

Let $b_D(y)$ be the upper endpoint and let $X=(y,b_D(y)+h)$
lie on the patch, $h>0$ small. Then
$$
                         U_D(X)\ge c_1 h^2 .                    \tag{6}
$$
To check that $X_0=X-he/2$ is genuinely exterior, suppose
$U_D(X_0)=0$. Nonnegativity and cone monotonicity force the
whole small backward cone to have value zero. On its interior
$\Delta U_D=1-1_D$ then gives membership in $D$ almost
everywhere, hence everywhere by exterior density at every
Lipschitz boundary point. This puts points of the same vertical
line strictly above its upper endpoint in $D$, a contradiction.
Consequently $X_0$ is exterior and has a ball of radius
$\alpha h$, $\alpha>0$ fixed small, all of whose points can be
joined to $X$ in the increasing cone. In its exterior component
$U_D-|\,\cdot-X_0|^2/6$ is harmonic, with nonpositive values on
the body and nonnegative value at the center. Therefore some
point on the sphere has $U_D\ge\alpha^2 h^2/6$. If the center
value is zero, the same conclusion follows by the strong maximum
principle, including the constant case. Cone monotonicity gives
(6). This argument needs neither a common curvature bound nor
a priori control of the sheet slopes.

Apply (6) on each vertical line, for the body with the lower upper
endpoint. The integral of its $V_D$ between the two endpoints is
the value of $U_D$ at the higher one, hence is bounded below by
$c_1|b_\Omega(y)-b_E(y)|^2$. With a cutoff equal to one on a smaller
patch (5) shows the integrated squared difference is $o(s^2)$
there. On these layers $|r-1|\le C |z-b_E(y)|$. This proves
that their contribution to $s^2$ is $o(s^2)$. On lower sheets
reverse the direction of $e$ and repeat. Covering by finitely
many such patches away from any fixed neighborhood of the rim
proves that all weak limits of the probability measures
$$
     d\lambda(\omega)=s^{-2}\int(r-1) f_r(\omega)\,dr\,d\sigma
$$
are supported on the limiting great circle $P=0$.

## 4. No radial graph is needed for the last test

Use $j=4$ and the actual reference data $C,c$. Choose a homogeneous
quartic $p_4$ with
$$
       m=(P^2-cZ)/Z^2,\qquad F=m p_4,\qquad \Pi_4 F=1 .
$$
This is possible with uniformly bounded coefficients by positivity
of the limiting compression as in Section 3 of the
[inner-ball tests](interior_tests.md).
Here $\Pi_4$ includes degrees zero and two, so $E_4 F=0$.
For $R<1-\eta$ the observed response to the signed layer is
constant in the reference ball of radius $R$. Thus by (1)–(2)
of those tests
$$
    0=\int\!\!\int f_r(\omega)
          \sum_{l\ge4}\frac{r}{R^2} b_{4l}(R/r)
                         (E_l F)(\omega)\,dr\,d\sigma .          \tag{7}
$$
We need the **analytic continuation of the test** to $R=1$.
No uniformity of the physical response on that larger ball is
assumed. Here are details ensuring a fixed continuation radius.

The angular coefficients of $F$ decrease exponentially, uniformly
on the compact reference family. Indeed expand $Z^{-2}$ in powers
of $1-Z/M$, where $M$ is a common upper bound for $Z$, and use
the positive lower bound. Truncation gives polynomial approximants
of degree $2k+6$ with uniform error $O(\rho^k)$ for some $\rho<1$.
The norm from $L^2$ to uniform norm of $E_l$ is $\sqrt{2l+1}$.
For any fixed $b>1$, $P_l(w)$ is bounded by $C_b b^l$ uniformly
in a sufficiently small complex neighborhood of $[-1,1]$. This
follows by extracting coefficients on $|z|=1/b$ in the generating
function $(1-2wz+z^2)^{-1/2}$, whose denominator has no zeros
on the closed disk for real $w\in[-1,1]$. Take $b$ sufficiently
close to one. The sum in (7) is holomorphic in a fixed disk about
$R=1$ and uniformly bounded for $r$ sufficiently close to one.
It can also be differentiated twice in $r$ with uniform bounds
by the same argument on smaller disks. Each sufficiently thin
layer thus gives zero at $R=1$ by the identity theorem.

At $R=1,r=1$ the summed integrand is $E_4 F=0$. Its $r$ derivative
is $-9(F-1)$ by the identities for $b_{jl}$ in the inner-ball note.
The integrated remainder is bounded by $C\eta s^2$. Dividing by
$s^2$ now gives
$$
                           \int(F-1)\,d\lambda=O(\eta).
$$
The tests converge uniformly to a function $F_*$ which vanishes
on $P=0$. Section 3 therefore forces the left side to tend to
$-1$. This contradiction proves (1).

The mechanism is specific. The skew kernel of the first measurement
detects displacement of the transverse sheets even when the weak
first variation is zero. The second measurement excludes concentration
of the unsigned radial deviation at the rim. The weak gap still
requires the original probability to approach the matched ellipsoid
and does not by itself classify distant solutions.
