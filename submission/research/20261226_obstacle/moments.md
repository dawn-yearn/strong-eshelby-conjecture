# Additional compatibility equations for a common capacitary flux

These calculations are for the [aligned lift](../20261226_principal/lifting.md).
They are partial results only. In particular the smoothness and nondegeneracy
below are extra assumptions. No passage to the full Lipschitz problem is claimed.

## Setting

Assume a smooth bounded projected domain $D\subset\mathbb R^2$ and a smooth
function $s$ on its closure, positive in $D$, zero with nonzero gradient on
the rim. Write $R=\sqrt{2s}$, $p=(p_1,p_2)$, $v=\nabla s$,
$h=(R^2+|v|^2)^{-1/2}$. In total dimensions 5 and 7 the body is
$\{(p,y):r=|y|<R(p)\}$. Its outward unit normal is $n=h(-v,y)$.
The Laplacians on radial functions are
$L_j=\Delta_p+\partial_{rr}+(j-3)\partial_r/r$. Let
$$
 u=a-\partial_rN_3/r,\qquad w=b-\partial_rN_5/r .
$$
The double lift gives exterior harmonic functions in dimensions 5 and 7
respectively, with zero trace and common outward derivative $h$. Their
limits at infinity are $a,b$ respectively. Write $k=u_r/r$ and $V=u-w$
in the exterior. Then
$$
 L_7 k=0,\qquad L_7 V=2k,\qquad
 k|_{\partial}=h^2,\qquad V|_{\partial}=\nabla V|_{\partial}=0 .
$$
The quotients at zero are taken by smooth extension in the open exterior.
The first identity follows from commuting $\partial_r/r$ with the corresponding
Laplacians. On the boundary, $\nabla^2 V=2k n\otimes n$ since all tangential
derivatives of its gradient are zero. Positivity of $k$ follows from its
trace, decay and the maximum principle.

Let $H_B$ be the decaying exterior harmonic extension in dimension 7 of
$kB(p)$, and define
$$
 \mathcal L B=h\,[\partial_n(H_B/k)+\nabla_p B\cdot n_p] .
$$
All normals here point **out of the body**, hence **into the exterior**.
The extension divided by $k$ is harmonic for the drift operator
$\Delta+2\nabla\log k\cdot\nabla$. This is a bounded extension at infinity
since $k$ has a strictly positive monopole coefficient and $H_B=O(|x|^{-5})$.

## Some exact boundary equations

The kernel of $\mathcal L$ contains
$$
 1,\quad p_i,\quad v_i,\quad G=2s-p\cdot v,\quad Z=p_1v_2-p_2v_1 .
$$
The extensions of $1,p_i$ are $k,kp_i-\partial_i V$ respectively.
For $p_i$ use the boundary Hessian formula for $V$ and the harmonicity
of $kp_i-\partial_i V$. To obtain $v_i,G,Z$ one can differentiate $w$
with respect to translations, dilation and horizontal rotation. Namely
$H_{v_i}=-w_i$, $H_G=x\cdot\nabla w$, and
$H_Z=p_2w_1-p_1w_2$. For example, the following boundary differentiation
establishes all three cases. With $t=r^2/2$, the boundary is $t=s(p)$.
In these coordinates, $w_t=u_t=k$ there, and
$u_{tt}-w_{tt}=2k^2$ by the boundary Hessian of $V$. If $U$ denotes
any of those three candidate extensions, then on the boundary
$U=kB$ and $U_t=k_t B+2 k^2 v\cdot\nabla B$.
For $U=-w_i$ use $-w_{it}=-\partial_i(h^2)+w_{tt}v_i$
and $\partial_i h^2=-2h^4[(I+D^2s)v]_i$ on the graph.
For $x\cdot\nabla w$ use $x\cdot\nabla w=p\cdot\nabla_p w+2t w_t$.
For rotation the extra terms in the derivative of $Z$ cancel by
antisymmetry. Since $n_r=r h$, the displayed $t$ derivative gives
$\partial_n(U/k)=-\nabla B\cdot n_p$ by tangential differentiation.
All candidate extensions decay since $w-b=O(|x|^{-5})$.

Two nonzero right hand sides are also explicit. Put
$P=2s+|p|^2$, $Q=2s+|v|^2=h^{-2}$. Then
$$
 \mathcal L P=3a/b-5,\qquad
 \mathcal L Q=3-1/b-\Delta s .
$$
Indeed
$$
 H_P=k|x|^2-2x\cdot\nabla V-3V+3(a-b)w/b,\qquad
 H_Q=1-w/b.
$$
For $H_P$, apply $L_7$ to the terms, use $L_7 V=2k$, and use
$\nabla^2 V=2k\,n\otimes n$ at the boundary. For $H_Q$, one needs
$$
 k_n=(\Delta s-3)h^3-2h^5 v\cdot(I+D^2s)v.
$$
To check this last expression, differentiate $u(p,s(p))=0$ and
$u_t(p,s(p))=h^2$, substitute in
$\Delta_p u+2t u_{tt}+3u_t=0$, and then use
$k_n=h[-v\cdot\nabla(h^2)+h^{-2}u_{tt}]$.

## Positive quadratic forms

Write $T_j B=S_j[hB\,dS_j]$ for the positive single layer in dimension
$j$, with normalization as in the linked lift. Use the two planar measures
$d\mu=R\,dp$ and $d\nu=R^3 h^2\,dp$. If $\mathcal L A=0$ and $T_7 B$
is independent of $r$ inside the body, written $U(p)$ there, then
$$
 \int_D AB\,d\nu=3\int_D A U\,d\mu. \tag{1}
$$
In fact Green's formula in the exterior of the seven-dimensional body,
applied to $H_A$ and $T_7 B$, with their decaying far fields gives
$$
 0=\int_{\partial}
    [k\,n_p\cdot\nabla_p(AU)-hk AB-k_n AU]\,dS_7.
$$
Here the exterior normal derivative of $T_7 B$ is
$n_p\cdot\nabla_p U-h B$. Divide out the angular area of the unit
four-sphere, so that $dS_7$ becomes $R^3 dp/h$. Integrating the first
term by parts and using the expression for $k_n$ gives (1).
Indeed $\operatorname{div}(R^3h^2 v)-R^3 k_n/h=3R$.

Likewise if $T_5 B$ is independent of $r$ in the body, write its interior
value as $U(p)$. Then $H_B=-\partial_r(T_5 B)/r$ in the exterior and
$$
 \int_D AB\,d\nu+
 2\int_{\rm exterior} H_AH_B\,r^4 dr\,dp
 =3\int_D A U\,d\mu. \tag{2}
$$
This time $L_7(T_5 B)=-2H_B$ in the exterior. The two terms at infinity
from Green's formula decay at least as $O(|x|^{-3})$.

## Matrix residual

Let $\alpha=2c,\ d=1-\alpha$, $l=p+v,\ f=p-\alpha l$.
Choose the volume centroid as origin. With the original potential
$K=H_{zz}-c N_3$ put $M=d a I-2D^2_pK|_\Omega$. The first two fields
give the identities
$$
 T_5 f=Mp,\qquad T_5 l=A=a p-\nabla_p N_3,\qquad
 T_7 l=B=b p-\nabla_p N_5=d A+(bI-M)p .
$$
For the second and third identities use the infinitesimal rotation
$p_i\partial_z-z\partial_i$ of the respective solid potentials, followed by
division by the radial coordinate and lifting. Its source is $-z h l_i$
as a boundary density. Equivalently the interior identities follow by the
radial intertwining relation. For the first use the signed layer relation
in the linked note, or subtract $\alpha T_5 l$ from
$T_5 p= a p-\nabla_pN_3+\nabla_p N_5$.

Define $\Pi=\int_D pp^\top d\mu$, $m=\int_D R^3dp/3$,
$C=d\Pi+\alpha m I$, $L=\Pi-m I$. Integration by parts gives
$\int_D p v^\top d\mu=-m I$. The single layer is self-adjoint with
respect to $d\mu$ on these planar functions evaluated on the surface,
because $h\,dS_5$ reduces to $R\,dp$ after angular integration.
Consequently $CM=MC$. Assume $C$ invertible and $d\ne0$ in the following.
Set
$$
 R_0=LC^{-1},\quad l'=l-R_0 f,\quad A'=A-R_0Mp,\quad
 D_0=\int_D l'(A')^\top d\mu .
$$
Here $R_0$ commutes with $M$. Then $D_0$ is positive semidefinite by
strict positivity of the single-layer energy. Vanishing trace forces
$l'=0$ identically, equivalently $\nabla s=-m\Pi^{-1}p$, hence an ellipsoid.
Using $\int_D f(A')^\top d\mu=0$ and integrating by parts gives
$$
 D_0=-\frac1{3d}\int_D R^3 D A'\,dp,\qquad
 d^2\operatorname{tr}(D_0)/m=1-3b-m\operatorname{tr}(MC^{-1}). \tag{3}
$$
In the trace computation,
$\operatorname{div}A=3a-1$, $\operatorname{div}B=5b-1$,
and $\operatorname{tr}M=3da+\alpha-3b$.
In particular
$$
 \int_D f l^\top d\nu=3(bC-mM),\qquad
 \int_D l l^\top d\nu
 =3\big[(bC-mM)R_0+dD_0\big].
$$
These follow from (1) applied to $l$, with tests $f,l$, and
the single-layer symmetry. The additional exterior Gram matrix in (2)
is also positive semidefinite.

The aim would be to force the opposite sign in (3) or use the extra
pointwise boundary equations. None of these identities alone supplies
that sign. In particular the tangential variables $p,\nabla s$ cannot
be assumed linearly dependent, even for triaxial ellipsoids.
