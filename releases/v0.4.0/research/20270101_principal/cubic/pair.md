# A six-parameter exterior model for the coupled cubic jets

1 January 2027. This note sets up exact computation on both physical
laws without alignment. It uses the same convention (working reference not included: research/20270101_principal/cubic.md)
for the Newtonian potential. Write \(H=\Delta^{-2}\mathbf1_\Omega\),
\(K=H_{ee}-cN\) and \(E=ee^\top\). For a symmetric trilinear
form A write
\(\mathscr E A(u,v,w)=A(Eu,v,w)+A(u,Ev,w)+A(u,v,Ew)\).
The two tensors to measure are
\[
         A=D^3N,\qquad B=2D^3K-\mathscr E A,\qquad X=A(e,\cdot,\cdot).
                                                                  \tag{1}
\]
Each cubic is trace-free on both open phases. For B this follows
from \(\Delta K=N_{ee}-c\mathbf1_\Omega\) and constancy of
\(\Delta N\) on either side. The determining pair \((X,B)\) has
five plus seven independent entries. Both vanish throughout the
body under the original two laws. The converse holds on a connected
body by integration, since \(X=0\) makes \(\mathscr E A=0\).
No mixed-boundary regularity enters this observation.

## 1. Metric variation

Stretch the body by \(L=I+\epsilon E\) and evaluate its physical
Newtonian cubic at \(Lx\). Its derivative at zero is
\[
                       \dot A=B+2cA .                         \tag{2}
\]
Indeed the stretched potential pulled back to x solves
\((\Delta-2\epsilon\partial_{ee}+O(\epsilon^2))N_\epsilon=\chi\).
Its first derivative is \(2H_{ee}\). The decaying solution and
differentiation can equivalently be checked by differentiating
the stretched volume kernel. Pulling the three derivative slots
back to physical coordinates subtracts \(\mathscr E A\).
These identities hold on either open phase, without assuming
that the field laws persist under a finite deformation.

For the ellipsoid with squared-axis matrix T use the confocal
parameter s, \(R=(T+sI)^{-1},\ h=\sqrt{\det T/\det(T+sI)}\).
Put
\[
 \rho=|R x|,\quad n=R x/\rho,\quad P=I-nn^\top,\quad
 S=h P R P/\rho,\quad \tau=e\cdot n,\quad v=Pe,\quad
                     \ell=s\rho/h .
\]
All quantities here are evaluated at the receiver x, and S acts
on \(n^\perp\). From the Hessian on a confocal level,
\[
                 A(y)=\operatorname{tr}(S)(n\cdot y)^3
                          -3(n\cdot y) S[y,y].                 \tag{3}
\]
Indeed a tangential derivative of n is \(P R P/\rho\) on the
tangent plane. The normal cube is determined by the trace.

In (3) differentiate n and S by the following rules. In the second
line use the orthogonally transported two-dimensional tangent frame.
\[
\begin{split}
 \dot n&=-\tau v+2\ell\tau S v,\\
 P\dot S P&=\tau^2 S-vv^\top S-Svv^\top\\
 &\quad+\ell\{(v^\top S v-\tau^2\operatorname{tr}S)S
                          +2(S v v^\top S-\tau^2 S^2)\}.
\end{split}                                                    \tag{4}
\]
Complete the matrix derivative by
\(\dot S=P\dot S P-n(S\dot n)^\top-(S\dot n)n^\top\).
To see the cancellation, the transformed confocal equation in
fixed x is \(x^\top(T+s_\epsilon L^{-2})^{-1}x=1\).
It gives
\[
 \dot s=2s\tau^2,\quad
 \dot R=-ER-RE+2sR(E-\tau^2 I)R,\quad
 \dot{(R x)}=-E R x+2sR(E-\tau^2 I)R x
\]
where the last two derivatives use the physical matrix and
receiver \(Lx\). Also
\[
 (\log(h/\rho))^{\displaystyle\cdot}
   =\tau^2+s(v^\top Rv-\tau^2\operatorname{tr}(P R P)).
\]
The terms involving \(P R n\) in \(P\dot R P\) cancel the moving
tangent frame terms. This gives (4). In particular **one extra
scalar** \(\ell\) suffices beyond the two components of n and
three of S to generate \(A,B\) at arbitrary exterior positions,
with no nonalgebraic ellipsoid integrals left. For fixed c, X does
not depend on \(\ell\), and B is affine in it.

At a smooth face this gives a second exact check. With the normal
pointing out of the body, take \(S\) to be the local shape operator
\(d n\), and set \(\ell=0\). The jump of \(D^2 N\) from inside to
outside is \(-nn^\top\). Its tangential derivative and the trace
give exactly (3) for the **jump** of A, without the ellipsoid
assumption. Differentiating this jump under the stretch gives the
jump of \(\dot A\) by (4) with \(\ell=0\). This can be read as a
local shape formula or derived by differentiating the jump of
\(D^2 K=-(\tau^2-c)nn^\top+D^2 K|_{\rm in}\) at the face and
using the trace. Since X and B vanish inside, all smooth candidates
have their exterior traces in the \(\ell=0\) model. The free
horizontal cubic in \(A|_{\rm in}\) may be nonzero.

## 2. A small elimination problem

For \(\tau\ne0\) the normal is algebraic over X. Indeed (3) gives
\[
 P X P=-\tau S,\qquad
               X(e-2\tau n)=-(v^\top S v+\tau^2\operatorname{tr}S)n.
\]
Writing \(\gamma=(v^\top S v+\tau^2\operatorname{tr}S)/(2\tau)\),
we have \((X-\gamma I)2\tau n=X e\).
For nonsingular \(X-\gamma I\) the unit-length condition becomes
\[
             \gamma^2 e^\top(X-\gamma I)^{-2}e=1 .
\]
Singular cases are better treated using (3)–(4). Homogenization
or clearing denominators in the scalar equation can introduce
extraneous roots. Neither a sign nor uniqueness of a real root
holds by counting alone.

## 3. Computational question

Find low-degree polynomial relations in the **determining pair**
X,B that hold at every point of every ellipsoid field. Separate
those holding for all c from relations using a specific load or
range. Decide which detect the first nonellipsoid far-field
multipoles. Formula (4) gives an exact parametrization for the
search and (1) an independent physical implementation. An identity
on ellipsoids is a necessary condition for ellipsoidal geometry.
For an arbitrary candidate it holds at a smooth face if it uses
only X,B and is polynomial on the model above. Propagation into
the exterior or a suitable integrated sign would still be needed.
The [six-degree test](six.md) uses the unobserved horizontal
entries of A. The new search asks whether coupling can replace
those entries.
