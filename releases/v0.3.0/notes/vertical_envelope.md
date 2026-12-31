> **Release v0.3.0 note.** Internal note: vertical concave envelope, source of the envelope notation.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# An energy foliation without assuming response alignment

26 December 2026. Exploratory derivation for smooth nested sheets. A rigorous treatment of the vertical envelope and the sign of a specific error are open requirements in this version. This file uses the original three-dimensional variables.

## Main design

Let $N=N\chi_\Omega$, $\chi=\chi_\Omega$, $F=N_z=A\cdot x$ inside, $a=A_3$, $J=\int_\Omega xx^\top$ (center at the volume centroid). By the vertical lemma, $N_{zz}\le a$ globally. Define for $0<t<a$
$$
 u_t(p,z)=\operatorname{conc}_z(N(p,z)-tz^2/2)+tz^2/2
$$
using the least concave majorant along each vertical line. At $a$ this is $N$ and at $0$ the limiting function is zero. Let $D_t=\{u_t>N\}$, including $\Omega$ for $t<a$. The $D_t$ are nested decreasing, since decreasing $t$ increases the improvement from any nontrivial linear interpolation.

On each gap interval with endpoints $z_\pm=m\pm h$ one has
$$
 u_t=t z^2/2+\beta_t(p) z+\kappa_t(p),\quad
 \dot u_t=-P_t=((z-m)^2-h^2)/2,\quad
 \dot\beta_t=-m .
$$
Here a dot differentiates with respect to the level parameter. The envelope theorem gives the derivative as the interpolation error for $z^2/2$. The function $P_t$ is zero off the intervals. Write $\rho_t=\Delta u_t$ and $F_t=\partial_z u_t$. At a smooth sheet, the equality of the first jets of $u_t$ and $N$ gives
$$
 \rho_\pm=(t-N_{zz}|_\pm)(1+|\nabla z_\pm|^2),\qquad
 \dot z_\pm=\mp h(1+|\nabla z_\pm|^2)/\rho_\pm .
$$
Thus $\rho_t$ on the gap is an affine function $\rho_0(p)+\rho_1(p)(z-m)$, nonnegative because the endpoint contacts are upper contacts with $N-tz^2/2$. We first assume the smooth setting with no extra singular mass, and no mergers contributing to the derivative computations. Off $D_t$ the density is zero since $N$ is harmonic there. As $u_t-N$ has compact support,
$$
 \int\rho_t=|\Omega|,\quad \int x\rho_t=0,\quad
 J_t:=\int xx^\top\rho_t=J+S(t)I_3,\quad
 S(t)=2\int_t^a I(q)dq,\quad I(t)=\int P_t=\int\frac{2h^3}{3}dp .
$$
Planar integrals here and below sum over all gap intervals if there are several. The exact energy nesting
$\langle F_s,F_t\rangle_{\dot H^1}=s|\Omega|$ for $s<t$
follows by testing $\Delta F_t=\partial_z\rho_t$ with $F_s$: $\partial_zF_s=s$ on $D_t$.

## Affine trial family

Use the homogeneous Dirichlet inner product. For $i=1,2,3$ define $G_i(t)$ by integrating from zero the following level increments supported on $D_t$:
$$
 \dot G_i(t)=p_i(z-m)\quad(i=1,2),\qquad
 \dot G_3(t)=\tfrac12(z^2-m^2-h^2/3).
$$
These increments have zero integral on every interval. In the interior $D_t$, $\partial_z G_i(t)=t x_i$ and $\Delta G_i(t)$ is independent of $z$ on each interval. Disjoint increments are consequently orthogonal, by pairing that Laplacian with the zero-mean property of a later increment. Endpoint regularity and the differentiation of the Hilbert-space curve require care: the displayed derivatives of the functions are discontinuous across a sheet and are not themselves Dirichlet functions.

The quadratic variation is given by the jump of the increment divided by the normal speed. With $n$ the exterior normal, $n_z=\pm(1+|\nabla z_\pm|^2)^{-1/2}$, the speed is $-h/(\rho_\pm |n_z|)$, and the traces of the increments are $\pm h B_\pm$, where
$$
 B_\pm=(p,m\pm h/3),\quad d\tau_\pm=h\rho_\pm dp.
$$
The predicted matrix density is
$$
 L(t)=\sum_\pm\int B_\pm B_\pm^\top d\tau_\pm=J_t-\tfrac23 D(t)ee^\top,
 \quad e=e_3,\quad D(t)=\int \tfrac23 h^3\rho_0\,dp .
$$
The formula also follows by differentiating the energy after cutting off at two regular levels and integrating by parts. In particular the horizontal block equals $(J_t)_{hh}$; the factor $1/3$ in the last trace is essential.

The three test fields to approximate are $Y_i=\partial_z N[x_i\chi]$. Their pairing with $G_j(t)$ is $tJ_{ij}$ because $\partial_z G_j=t x_j$ on $\Omega$. If the preceding trial is justified, its projection bound is
$$
 \mathcal E:=(\langle Y_i,Y_j\rangle)_{ij}\ \ge\
 J\left(\int_0^a L(t)^{-1}\,dt\right)J.
$$
On the other hand by the [commutator](radial_lift.md) and [chord formula](chords.md), the actual uniformity equations give
$$
 \operatorname{tr}(J^{-1}\mathcal E)=3a+2c(1-\operatorname{tr}B_N),
 \qquad B_N=\left(\int_\Omega\nabla N\,x^\top\right)J^{-1}.
$$
Thus a strict lower bound $>3a$ for nonellipsoids satisfying the first field condition would rule out all remaining nonpositive parameters, including tilt.

## Speed square and the obstruction

Let $d(t)=(e^\top J_t^{-1}e)^{-1}$, $d_0=d-2D/3$. The vector
$$
 Z_\pm=\frac{\pm h}{\rho_\pm}(-\nabla z_\pm,1)
$$
satisfies $\int Z B^\top d\tau=I(t) I_3$ by horizontal integration by parts, and $\int |Z|^2d\tau=-I'(t)$ in the smooth case. Hence
$$
 \mathcal D=(1/I)'-\operatorname{tr}L^{-1}
 =I^{-2}\int |Z-I L^{-1}B|^2d\tau\ge0 .
$$
The projection trace has the exact algebraic form
$$
 \operatorname{tr}(J L^{-1})=3+\frac{2D}{3d_0}-S\operatorname{tr}L^{-1}.
$$
As $S'=-2I$, integrating gives a lower bound for $\operatorname{tr}(J^{-1}\mathcal E)-3a$ of
$$
 \int_0^a S\mathcal D\,dt -2\int_0^a\frac{d-D}{d_0}\,dt
$$
plus the nonnegative projection remainder and any nonnegative lower-end limit of $S/I$. For aligned reflections with centered single intervals one has $m=0$, $\rho_1=0$ and $d=D$; the formula has the right sign. For ellipsoids the natural confocal family has $\rho_1=0$, $m$ linear, $d=D$, and zero speed square.

In general set $\ell=(J_t)_{hh}^{-1}(J_t)_{hz}$ and $k=m-\ell\cdot p$. Then
$$
 d-D=\int (2h\rho_0 k^2+\tfrac43 h^3\rho_1 k)\,dp .
$$
There is no pointwise sign with the needed direction from positivity alone. The obstruction involves deviation of the moving midpoints from a *level-dependent* linear function. It would be incorrect to replace a genuinely tilted ellipsoid by a fixed oblique reflection or to rely on $m$ being zero. The next issue is whether the two nonnegative energies above control this error by an integrated inequality.
