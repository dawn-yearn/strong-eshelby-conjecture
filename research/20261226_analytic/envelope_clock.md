# Comparing the time measure of the vertical envelope with the inertia ellipsoid

> Selected AI-assisted working note. Not an independently verified proof. Unreleased dependencies are explicitly marked; the selection is not a complete proof archive. Original source SHA-256: `408D89C7846AC92A4F2C131DC4C7B4A3D1F143EC0A63AD8F133C1FD52C741390` (before public link formatting).

26 December 2026. This is an additional identity and a sufficient
sign test. It assumes the earlier weak event calculations, in particular
the interpolated trial *(unreleased working reference: `research/20261226_geometry/INTERPOLATED_TRIAL.md`)*,
the Hilbert speed identities *(unreleased working reference: `research/20261226_geometry/HILBERT_SPEED.md`)*,
and the skew metric calculation *(unreleased working reference: `research/20261226_uniaxial/COMMUTATOR_METRIC.md`)*.
No claim that the sign test is always feasible is made here.

## Data

Use the volume centroid, $e=e_3$,
$$
 J=\int_\Omega xx^\top=\begin{pmatrix}H_0&q\\q^\top&j\end{pmatrix},
 \quad s=S(t)=2\int_t^a I(u)\,du,\quad
 H=H_0+sI_2,\quad \ell=H^{-1}q,\quad x_*=q^\top\ell,
 \quad d=j+s-x_*,\quad v=J_s^{-1}e=\frac{(-\ell,1)}{d}.
$$
Here $J_s=J+sI_3$, $a=A_3$ and $F=N_z=A\cdot x$
in the domain. The letter $v$ denotes a vector in this note.
A prime on a function of $s$ denotes its derivative in $s$,
so $d'=1+|\ell|^2$ and $|v|^2=d'/d^2$. Put
$$
 K_*=J_s^{-1}+2d vv^\top,\qquad
 \mathrm d\mathcal D_*=\mathrm d(1/I)-\operatorname{tr}K_*\,dt
                              +6|v|^2\,\mathrm dQ.
$$
Here $\mathcal D_*$ is the nonnegative speed measure,
$Q(t)=\int_0^t(d-D)du\ge0$ is the stopped energy, and
$$
 \gamma=A_h+\int_0^a\ell\,dt,\qquad Q(a)=-q\cdot\gamma.
$$
In sphere integrals set $n\in S^2$, $z=n\cdot e$,
$y=J^{-1}n$, $q_n=n\cdot y$, and use the
chord deficit *(unreleased working reference: `research/20261226_principal/chords.md`)* $\delta(n)$
and probability area $d\omega$.

## The time measure

Introduce the positive density and weight
$$
 f_E(s)=\frac{\sqrt{\det J}}{2d(s)\sqrt{\det J_s}},
 \qquad T(s)=\operatorname{tr}K_*=
           \operatorname{tr}H^{-1}+3\frac{d'}d .
$$
Then $f_E'/f_E=-T/2$. For the ellipsoid of inertia $J$, the
usual ellipsoid integral in
projection uniqueness *(unreleased working reference: `research/20261226_principal/projection_uniqueness.md`)*
gives its first response
$$
 A_E=\int_0^\infty(-\ell,1) f_E(s)\,ds.
$$
Indeed its squared-axis matrix is proportional to $J$ and the
integral is invariant under common rescaling. Also
$$
 \int_0^\infty s f_E(s)\,ds
       =\int_{S^2}\frac{1-z^2}{q_n}\,d\omega .
$$
For a direct verification, integrate the symbol
$\xi_z^2/|\xi|^4$ against the squared Fourier transform of the
ellipsoid indicator. The physical kernel is
$(1-z^2)/(8\pi|x|)$, giving the displayed sphere integral by
chord saturation. Equivalently differentiate the standard identity
$\int 1/q_n\,d\omega=
\sqrt{\det J}\int_0^\infty ds/(2\sqrt{\det J_s})$
under a vertical stretch of $J$.
Here are details avoiding a differentiated formula. For any direction
$e$, the chord formula for $A_E$ gives
$e^\top J A_E=\int z^2/q_n\,d\omega$.
By the preceding integral for $A_E$ this equals
$\int (j-x_*)f_E\,ds=\int (d-s)f_E\,ds$.
Sum the chord formula over an orthonormal basis, replacing $f_E$
by the corresponding directional density. The sum on the integral
side equals
$$
 \frac{\sqrt{\det J}}2\int_0^\infty
             \frac{3-s\operatorname{tr}J_s^{-1}}{\sqrt{\det J_s}}\,ds
 =\frac{\sqrt{\det J}}2\int_0^\infty\frac{ds}{\sqrt{\det J_s}},
$$
by integrating the derivative of $s/\sqrt{\det J_s}$. This is
$\int d f_E\,ds$ in the original direction, proving the claim.

Now for the actual body the velocity representation
$F=\int_0^a V_tdt$ and $\int V_t V_u=I(\max(t,u))$
in the Hilbert speed note show
$$
 \int_0^a s\,dt=\int F^2
        =\int_{S^2}(1-z^2)(1-\delta)/q_n\,d\omega .
$$
The chord formula also gives $A_E-A=\int z y\delta/q_n\,d\omega$.

## A family of exact identities

Take real $\mu_0,\mu_1$ and a horizontal vector $p$ such that
$$
 g(s)=\mu_0+\mu_1s+p\cdot\ell(s),\qquad
                   \int_0^\infty g(s) f_E(s)\,ds=0.
$$
Define
$$
 \phi(s)=\frac{1}{2 f_E(s)}\int_s^\infty g(u)f_E(u)\,du,
 \qquad
 \mathcal A_g=\int_{S^2}
 \big[\mu_1(1-z^2)+\mu_0 z y_z-z p\cdot y_h\big]
                          \frac{\delta}{q_n}\,d\omega .
$$
Thus $\phi(0)=0$,
$\phi(s)=\mu_1s^2+O(s)$ at infinity, and
$\phi T-2\phi'=g$. The preceding comparison gives
$\int_0^a g(s)\,dt=p\cdot\gamma-\mathcal A_g$. Consequently
$$
 \boxed{\quad
 \int_{(0,a)}\phi\,\mathrm d\mathcal D_*
 -6\int_0^a\phi|v|^2\,\mathrm dQ+p\cdot\gamma=\mathcal A_g .
 \quad}\tag{1}
$$
In fact integration by parts gives
$\int\phi\,\mathrm d(1/I)=2\int_0^a\phi'(s)\,dt$.
The endpoint at zero time vanishes because $s=O(t^{-2/3})$
and $I\asymp t^{-5/3}$. At the upper endpoint $\phi(0)=0$.
The remaining terms are integrable by the level estimates in the
linked notes. This is why the comparison uses a zero $f_E$-mean.

### Rational example

One may take $\phi=s d$ whenever the corresponding $g$ belongs
to the indicated span. Indeed
$$
 g=s\frac{(\det J_s)'}{\det H}-2d .
$$
For $H_0=\operatorname{diag}(h_1,h_2)$ with $h_1\ne h_2$
and $q_1 q_2\ne0$ this gives
$$
 b_i=\frac{j-h_i-|q|^2/(h_{3-i}-h_i)}{q_i},\qquad
 p=2q-H_0 b,\quad \mu_0=-\operatorname{tr}H_0,\quad\mu_1=1 .
$$
To see this, expand $(\det J_s)'/\det H=3+b\cdot\ell$.
Then $q\cdot b=2j-\operatorname{tr}H_0$. Integration of
$-2(f_E\phi)'$ verifies the zero mean. Degenerate eigenvalues
or zero entries of $q$ do not require taking singular limits in
the more general formula (1).

## A sign test with the new weights

Suppose the second field condition also holds. Use a skew matrix
$R$, and define
$$
 B=J+RJ-JR,\quad r=Re,\quad D_0=J^{-1}BJ^{-1},\quad
 D'=D_0-\mu_1 I_3,\quad
 \Delta_B=\int_{S^2} y^\top B y\,\frac{\delta}{q_n}\,d\omega .
$$
In this section $D'$ denotes a fixed matrix, not a derivative.
Assume $D'\succeq0$. Choose $w=D' u$ for a constant vector
$u$, $c_*=u^\top D'u$, and a real $\alpha$ with
$$
               2H_0 w_h-4r_h-p=-\alpha q .
$$
Then
$$
 \boxed{\quad
 2c\Delta_B-\mathcal A_g\ \ge\
 \int_{(0,a)} W(s)\,\mathrm d\mathcal D_*+
 \int_0^a L(s)\,\mathrm dQ ,
 \quad}\tag{2}
$$
where
$$
 W(s)=s+\mu_1s^2-\phi(s),\quad
 L(s)=4\mu_1-2w_z+\alpha-c_*+
 6v\cdot(Jw-e-2r)+6\phi|v|^2-12\mu_1s/d .
$$
Thus $W>0$ for $s>0$, $L\ge0$ nondecreasing in $s$,
and $2c\Delta_B-\mathcal A_g\le0$ suffice for an ellipsoid.
Indeed $Q(t)\ge0$, $Q(0)=0$, $s(t)$ decreases, and $L$
is bounded. Integration by parts makes the second integral
nonnegative. The zero speed-defect equality argument in
weak tilt *(unreleased working reference: `research/20261226_geometry/WEAK_TILT.md`)* then applies.
One may test the angular inequality pointwise after adding multiples
of the loading equality or the skew part of the chord expression for
the symmetric quadratic coefficient. This is only a sufficient test.

To derive (2) put $\Xi=2e\psi-X$ using the Hilbert speed notation.
Restoring the squared residual in the skew metric estimate gives
$$
 2c\Delta_B=\int s\,\mathrm d\mathcal D_*+
 \|\Xi\|^2_{D_0}-6\int v\cdot(e+2r)\,\mathrm dQ-4r_h\cdot\gamma.
$$
This equality is algebraic even without positivity of $D_0$.
In detail expand $Y=J\int K_*\,\mathrm dG+\Xi$ with matrix
weight $D_0$. The static square gives
$\int\operatorname{tr}(B K_*)dt+6\int v^\top Bv\,\mathrm dQ$.
The cross bracket
$\langle\mathrm dG,\Xi^\top\rangle=-2e v^\top J\,\mathrm dQ$
contributes $-12\int v^\top Bv\,\mathrm dQ$, since $K_* e=3v$.
Use the trace and skew identities of the linked skew metric note.

Now $\|\Xi\|^2=\int s^2\,\mathrm d\mathcal D_*+4Q(a)
-12\int(s/d)\,\mathrm dQ$ by the third component of (5) of the
Hilbert speed note. The identity
$$
 \langle\Xi,\psi\rangle=(H_0\gamma,0)-e Q(a)+3J\int v\,\mathrm dQ
$$
is proved in the stopped trace calculation *(unreleased working reference: `research/20261226_uniaxial/STOPPED_TRACE.md`)*.
Split $\|\Xi\|^2_{D_0}=\mu_1\|\Xi\|^2+\|\Xi\|^2_{D'}$,
use (1), and retain the lower bound
$\|\Xi\|^2_{D'}\ge 2w\cdot\langle\Xi,\psi\rangle-c_*Q(a)$.
The remaining coefficient of $\gamma$ gives
$-\alpha q\cdot\gamma=\alpha Q(a)$, proving (2).

For zero new weights (2) is a reparameterization of the earlier
trial estimate. In particular no new exclusion follows merely from
introducing the time measure. The feasibility of the sign test with
nontrivial $g$, especially at severe tilt, is an open issue here.
