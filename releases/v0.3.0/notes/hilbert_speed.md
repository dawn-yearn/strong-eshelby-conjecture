> **Release v0.3.0 note.** Technical companion: Hilbert-space velocity formulation and rational cuts.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# The speed error as an exact Dirichlet-space residual

26 December 2026. This note continues the interpolated
trial and [stopping](weak_tilt.md)
calculations. The results here give several equivalent forms of a
remaining sign problem. The unrestricted sign is not asserted.

## Orthogonal increments

Use the notation of those notes. The Hilbert space is the homogeneous
Dirichlet space in dimension three, with vector versions of its inner
product summed over the three output coordinates. A pairing of
two vectors with a transpose attached to the second denotes the matrix
of all scalar pairings. Write $V_t=z-m$ on the level gaps and zero
elsewhere, $P_t=-\partial_t u_t$ there, and
$$
 \mathcal W_t=\frac{\nabla N[V_t]}{I(t)},\quad
 K_t=J_t^{-1}+2d vv^\top,\quad v=J_t^{-1}e,\quad
 \mathcal R_t=\mathcal W_t-\int_0^t K_s\,dG_s .
$$
Here $G$ is the vector of the three static affine tests. Its integral
starting at zero exists by the event energy formula. At $a$ use the
original vertical intervals in $\Omega$ to define $V_a,I_a$.
The convergence as $t\uparrow a$ follows by the argument for $I_a$ in
the stopping note. At $0$ both $\mathcal W$ and $\mathcal R$ have limit
zero. In formulas requiring a convention at jumps one can use right
limits on the open time interval.

For $s\le t$ nesting gives $\int V_s V_t=\int V_t^2=I(t)$. Indeed
$V_s-V_t$ is constant on every gap of $D_t$. By the Fourier isometry
$\|\nabla N[f]\|_{\dot H^1}^2=\|f\|_2^2$,
$$
 \langle\mathcal W_s,\mathcal W_t\rangle=1/I(s).
$$
Thus the vector increments are orthogonal. This statement by itself
does not give orthogonal increments in the individual coordinates.
For a scalar energy function $g$ one has
$$
 \langle\mathcal W_t,g\rangle=I(t)^{-1}\int V_t\nabla g.
$$
If $\partial_z g=B\cdot x+\text{constant}$ on $D_t$, this is $B$.
For this computation $\partial_z\nabla g=B$ there distributionally, so
$\nabla g$ is affine with vertical slope $B$ on almost every interval.
The same argument works for a slope depending on $p$ and the interval
by averaging with weight $P_t$. It applies at $t=a$ with $D_a$ here
understood to be $\Omega$.

In particular
$$
 \langle \mathcal W_t,dG_s^\top\rangle
       ={\bf1}_{s<t} I_3\,ds . \tag{1}
$$
For the later increments with $s>t$, the vanishing follows from their
support and mean-zero property on every earlier gap. Explicitly the
vertical component integrates to minus the integral of the increment.
For a horizontal component the $z$ term of $V_t=z-m$ integrates to zero
over all space. The integral of the horizontal derivative of the
increment over each earlier interval also vanishes since the increment
has zero average there. This last fact can be justified locally by
choosing simple vertical slabs separating successive groups of later
intervals. For each fixed higher starting time, all the later intervals
inside a given earlier gap have closure there at almost every horizontal
point, by strict nesting and the finite-interval property of the event
proof. Choose rational cuts just inside the earlier gap, in the
complement of the closure of the later gap set at that point.
The cuts remain in that complement on a horizontal neighborhood.
Between the cuts the later increments always have integral zero, hence
so do their horizontal derivatives a.e. by Fubini and weak
differentiation. The countable choice of cuts handles null sets.
The vertical parts outside the cuts contribute zero derivatives almost
everywhere since the increment itself vanishes there.
The same argument applies to the later moving increments. One can then
let the separation of times decrease to zero by continuity of the
accumulated energy functions.

Using the covariance of $dG$ and (1) gives orthogonal vector increments
of $\mathcal R$ and
$$
 \|d\mathcal R_t\|^2=d\mathcal D_*,\qquad
 \langle d\mathcal R_t,dG_t^\top\rangle=-2(d-D)v e^\top dt. \tag{2}
$$
In this notation the second formula means that the bilinear measure of
cross increments is concentrated on the time diagonal with the
displayed density. The first formula includes all singular parts of the
Stieltjes measure $d(1/I)$.

## Reconstruction of the true fields

Put
$$
 \psi_t=\int_0^t(\ell\cdot p-m)V_s\,ds,\quad
 \psi=\psi_a,\quad X=\int_0^a S(t)\,d\mathcal R_t=\int_0^a2I(t)\mathcal R_t\,dt .
$$
The zero-endpoint cutoff term in the stopping definition of $\psi_t$
also tends to zero distributionally. Indeed its size in $L^\infty$ on
fixed balls is $O(\epsilon^{1/3})$ after time integration, by
$|\beta_s|+|b\cdot p|=O(s^{2/3})$ and $|V_s|=O(s^{-1/3})$.
The upper cutoff at $a$ gives zero in distributions as well.
In particular $\partial_z\psi=(\gamma(a),0)\cdot x$ inside, where
$$
 \gamma(t)=-2\int_0^t H^{-1}u\,ds .
$$
The letter $u$ without a subscript denotes the regression vector.
One has $\|\psi_t\|^2=Q_t=\int_0^t(d-D)$.

Both integrals for $X$ converge in energy. At zero, $S=O(t^{-2/3})$,
$I\asymp t^{-5/3}$ and $\|\mathcal R_t\|^2=O(t^{5/3})$ by (2),
since $d=O(t^{-2/3})$, $v=O(t^{2/3})$ and $K_t=O(t^{2/3})$.
This also justifies their equality by truncated integration by parts.

For $Y_i=\partial_z N[x_i\chi_\Omega]$,
$$
 \boxed{\quad Y=J\int_0^a K_t\,dG_t+2e\psi-X .\quad} \tag{3}
$$
In fact $Y=xF+eN-2\nabla N[F]$ by the Newtonian commutator. The
increment of $xF+eN$ is $xV_t-eP_t$. Its horizontal entries give $dG_h$,
and its vertical entry is $3dG_z-2mV_t\,dt$. Since
$J_tK_t=I_3+2e(-\ell,1)^\top$, this gives
$xF+eN=\int_0^a J_tK_t\,dG_t+2e\psi$. The remaining term is
$2\nabla N[F]=\int_0^a 2I(t)\mathcal W_t\,dt$ since
$F=\int_0^a V_tdt$ in $L^2$ by $\int_0^a\sqrt{I(t)}dt<\infty$.
The formula follows. All the preceding terms converge in energy by the
same small-time estimates and the first moment bounds of the event note.

Let $\Pi$ denote the scalar energy projection onto functions with
affine vertical derivative in $\Omega$. The target subspace is closed
by continuity of the derivative map into $L^2(\Omega)$. For every test
in that space with coefficient vector $B$,
$\langle Y,g\rangle=JB=J\langle\mathcal W_a,g\rangle$.
Consequently
$$
 \Pi(J\mathcal R_a+X)=2e\psi . \tag{4}
$$
The same formula holds for projection onto any closed subspace of this
test space containing $\psi$. In particular
$\langle J\mathcal R_a+X,\psi\rangle=2eQ_a$.

## Trace and a nested Bessel inequality

Write $M_t=\int_0^t v(d-D)$ in this section only. The mixed bracket
of the interpolated trial note gives
$$
 \langle dG_s,\psi_t\rangle=-(d-D)e\,ds,\qquad s<t.
$$
Indeed use an arbitrary static increment and the stopped zero-slope
trial. Also $\langle\mathcal W_s,\psi_t\rangle=(\gamma(s)+u(s)/I(s),0)$
for $s\le t$. For the first time piece up to $s$ this follows by
$\partial_z\psi_s=\beta_s-b_0\cdot p$ in $D_s$ with
$b_0=-\int_0^s\ell$, and $b-b_0=\gamma$. The later piece vanishes
by the mean-zero argument of (1). Thus
$$
 Z(s):=\langle\mathcal R_s,\psi_t\rangle
   =(\gamma(s)+u(s)/I(s),0)+3M_s\qquad (s\le t). \tag{5}
$$
As elsewhere, identities at ambiguous levels can first be read a.e.
and then with compatible one-sided representatives. For every constant
three-vector $b$, Bessel's inequality applied to $b\psi_t$ and the
orthogonal increments of $\mathcal R_s$ on $[0,t]$ gives
$$
 dZ=h\,d\mathcal D_*,\qquad
 \int_{(0,t]} h h^\top\,d\mathcal D_*\le Q_t I_3 . \tag{6}
$$
In detail, test against simple deterministic functions of time in the
orthogonal integral of $d\mathcal R$ and apply the Riesz representation
theorem in $L^2(d\mathcal D_*)$. In particular $h_z d\mathcal D_*=
3(d-D)dt/d$.

For $T=\operatorname{tr}(J^{-1}\mathcal E)$ the exact trace identity is
$$
 \begin{aligned}
 T-3a
 &=\int S\,d\mathcal D_*-6e\cdot M_a+\|2e\psi-X\|_{J^{-1}}^2\\
 &=\int S\,d\mathcal D_*+\|X\|_{J^{-1}}^2
                 -2\langle e^\top J^{-1}X,\psi\rangle\\
 &=\langle (I-\Pi)X,(I-\Pi)\mathcal R_a\rangle
                      +\|(I-\Pi)X\|_{J^{-1}}^2. \tag{7}
 \end{aligned}
$$
The first line restores the squared trial residual from the interpolated
bound with $\xi=0$ and $\zeta=3v$. The second follows from (4)–(5).
The third uses (4) and orthogonality of the increments in (2).
When $c=0$ and the full polynomial conditions hold, $Y$ already has
affine vertical derivative and (3) gives $(I-\Pi)X=0$ for the full
projection. In that case the last line alone does not show strictness.

## Orthogonal increments in the projected space

For $t<a$ let $\Pi_t$ project onto scalar tests with affine vertical
derivative on $D_t$. The test spaces increase with $t$. Set
$\Pi_a=\Pi$ for the full endpoint projection. Earlier static increments
belong to each later space, and later static increments annihilate
earlier spaces by the argument of (1), or the static orthogonality
proof of the event note.
One has $\Pi_t\mathcal W_t=\Pi_t\mathcal W_a$ by their common pairing
against affine derivative tests. Therefore
$$
 \widetilde{\mathcal R}_t=\Pi_t\mathcal R_t
   =\Pi_t\mathcal R_a=\Pi_t\mathcal W_a-\int_0^t K_s\,dG_s .
$$
This curve has orthogonal increments in each coordinate, including cross
coordinates on different time intervals. Its norm satisfies
$$
 \int S\,d\mathcal D_* =
 \int S\,d\|\widetilde{\mathcal R}_t\|^2
       +\int_0^a2I(t)\|(I-\Pi_t)\mathcal W_t\|^2dt .
$$
This is integration by parts of the pointwise squared-norm decomposition.
Using $\Pi(2e\psi-X)=J\widetilde{\mathcal R}_a$ in (7) now gives
$$
 T-3a=
 \int\|d\widetilde{\mathcal R}_t\|_{J_t}^2
 +\int_0^a 2I(t)\|(I-\Pi_t)\mathcal W_t\|^2dt
 -6\int_0^a (d-D)/d\,dt+\|(I-\Pi)X\|_{J^{-1}}^2 .
$$
Endpoint jumps of the increasing projections, if any, are included.
These identities exhibit the remaining difficulty. The signed term is
not controlled by the elementary nonnegativity of the other terms.
