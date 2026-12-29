# A bulk bound for the speed of the vertical concave envelope

> Selected AI-assisted working note. Not an independently verified proof. Unreleased dependencies are explicitly marked; the selection is not a complete proof archive. Original source SHA-256: `87C68132035590EC36DB2A66855B0D6F691948EAD78824AE8F4D4F1386D0A24C` (before public link formatting).

29 December 2026. Only the first affine field is assumed. This uses the notation and elementary nesting and moment facts of [vertical envelopes](../20261226_geometry/ENVELOPE_EVENTS.md). The velocity inequality below is obtained directly from a positive matrix of spacetime measures. It does not require the classification of splits.

Let $e=e_3$, $x=(p,z)$, and write
$$
 U(x,t)=\operatorname{conc}_z(N-tz^2/2)+tz^2/2,\qquad 0<t<a.
$$
Put $P=-U_t$, $I(t)=\int P\,dx$, $S(t)=2\int_t^a I$,
with subscripts denoting differentiation here. On a strict gap with center $m$ and half-length $h$, $P=(h^2-(z-m)^2)/2$, and $P=0$ elsewhere up to volume null sets in spacetime. For a bounded measurable horizontal vector $L=L(t)$, write
$$
 G(L)=\begin{pmatrix}1_{2}&-2L\\-2L^\top&3-2|L|^2\end{pmatrix}
$$
where $1_2$ is the identity. Put $\rho=\Delta_x U=dt\,\rho_t$.
There is a vector $w\in L^2_{\rm loc}(\rho)$ with
$$
 -\nabla_x P=w\rho,\qquad -dI(t)\ \ge\
       \left[\int w^\top G(L)w\,d\rho_t\right]dt.                 \tag{1}
$$
This statement itself holds for arbitrary $L$, including indefinite $G$.

## Positive measures

The matrix
$$
 \begin{pmatrix}\Delta_x U&\nabla_x U_t^\top\\
 \nabla_x U_t&U_{tt}1_3\end{pmatrix}\succeq 0
$$
is positive in distributions. Indeed $U$ is the supremum of the translates and affine penalties from (4) of the linked note. Its restriction to $t=t_0+b\cdot x$ is subharmonic in $x$, since every competitor is and $U$ is continuous. Integrate in $t_0$ and use constant rational $b$, together with convexity in $t$. Positivity of all quadratic forms supplies measure entries by polarization. Taking densities against the trace gives the first claim on $w$ and $U_{tt}\ge |w|^2\rho$.
The measure $w_z\rho=-\partial_z P$ is absolutely continuous with density $z-m$ on gaps and zero elsewhere by vertical integration. On the singular part of $\rho$, and on the whole complement of the gaps, $w^\top G w=|w|^2$. Thus it suffices to improve the inequality on the absolutely continuous part in strict gaps.

There $U-tz^2/2$ is locally affine in $z$. On countably many product boxes covering the open gap set, $\partial_{zz}\rho=\partial_{zz}U_{tt}=\partial_{zz}\nabla_x U_t=0$ distributionally. Hence the volume densities of these measures are affine in $z$ on almost every entire gap. Indeed each measure is determined by two moments against smooth vertical tests, giving coefficient measures in $(p,t)$, whose Lebesgue decompositions give the assertion. Agreement on overlapping boxes extends the affine formulas. This use of a second vertical derivative of $\rho$ is local to gaps.

## The chord calculation

Fix such a gap. With $s=(z-m)/h$, let the volume densities of $\rho,\ w\rho,\ U_{tt}$ be
$$
 R(1+\xi s),\qquad h\,W(s)=h(A+s b,s),\qquad T(s).
$$
The matrix inequality holds up to both endpoints by continuity, so $R>0,\ |\xi|<1$ by the nonzero vertical component there. Use the endpoint bounds and linearity of $T$. After removing the common factor $2h^3/R$, the difference in (1) on this gap is at least
$$
 \frac12\sum_{\pm}\frac{|W(\pm 1)|^2}{1\pm\xi}
 -\frac12\int_{-1}^1\frac{W(s)^\top G W(s)}{1+\xi s}\,ds .            \tag{2}
$$
Put $B=b-\xi A,\ C=\frac12\int_{-1}^1s^2/(1+\xi s)\,ds$,
$D=(1-\xi^2)^{-1}-C,\ r=C/D$. Then $0<r\le1/2$, with equality on the right only for $\xi=0$, by the power series $C=\sum_{k\ge0}\xi^{2k}/(2k+3)$.
Write $W=(1+\xi s)(A,0)+s(B,1)$. The $A$-terms cancel and (2) equals
$$
 D\left\{|B+2rL|^2+(1-2r)(1+2r|L|^2)\right\}\ \ge 0 .
$$
Integrating the measures gives (1) since $\int U_{tt}=-dI$. Uniform boundedness of the gaps in space on compact level windows justifies the spatial integrations.

## A directional speed comparison

Set $J_t=\int xx^\top d\rho_t=J+S1_3$, with blocks $H,q,q^\top,j_t$. Let
$$
 \ell=H^{-1}q,\qquad d=j_t-q^\top\ell,\qquad
 T_*=\operatorname{tr}H^{-1}+3(1+|\ell|^2)/d.
$$
By integration by parts $\int wx^\top d\rho_t=I1_3$. Thus with $E=w/I-J_t^{-1}x$ we obtain
$$
 d(1/I)\ \ge\
 \left[T_*-\frac{2|L-\ell|^2}{d}+\int E^\top G(L)E\,d\rho_t\right]dt . \tag{3}
$$
Here one uses the absolutely continuous derivative and monotonicity for the singular part of the reciprocal. In particular, with $B_{1/\sqrt2}$ the closed horizontal disk of radius $1/\sqrt2$,
$$
 d(1/I)\ge\left(T_*-\frac{2}{d}\operatorname{dist}(\ell,B_{1/\sqrt2})^2\right)dt.
$$
This is the ideal speed bound when $|\ell|^2\le1/2$, independently of $q^\top H^{-1}q/d$. On such a range $I/(d\sqrt{\det J_t})$ is nondecreasing with $S$, by the Stieltjes rule or by differentiating at regular points and observing the sign of the singular part. This is an estimate for the time measure only. The remaining response and stopped energy terms in the [clock comparison](../20261226_analytic/envelope_clock.md) are not removed by it.
