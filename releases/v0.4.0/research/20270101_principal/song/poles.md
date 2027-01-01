# A local pole argument from just the first field

1 January 2027. Motivated by Theorem 1.2 of [Song v1.0.0](https://github.com/ssong26/Special_Eshelby_Inclusions/blob/v1.0.0/paper/special_inclusions.tex). The hypothesis here is (F), whereas there it is (K). This argument works without (K), other elastic information, Lipschitz regularity, or the Fourier induction of the paper.

## Two local facts

Suppose $\Omega$ is a bounded open set, $0\in\partial\Omega$, and near $0$ on $\Omega$ the field $\partial_e N$, $\Delta N=\chi_\Omega$, is a fixed affine function $L$. Put
$$
 W=L-\partial_e N,\qquad \Delta W=-\partial_e\chi_\Omega .
$$
Only the local vanishing and distributional equation will matter. Use coordinates $x=y+ze$, $y\perp e$.

1. If locally $\Omega$ is a subgraph $z<h(y)+o(|y|)$ with continuous, positively one-homogeneous and odd $h$, then $h$ is linear.
2. If locally $\Omega$ is a subgraph
$$
 z<b\cdot y+g(y)+o(|y|^d),\quad d>1,
$$
where $g$ is continuous and positively homogeneous of degree $d$, then $g$ is a polynomial, in particular zero for nonintegral $d$. No parity assumption is needed.

The notation means there is an actual graph, with the stated error uniform as $y\to0$. Reflection treats epigraphs. The argument is local to a single graph and one affine datum.

## Blow-up with a distributional normalization

For the first assertion set $\chi_r(x)=\chi_\Omega(rx)$, $W_r(x)=W(rx)/r$. Then $\chi_r$ tends locally in $L^1$ to $\chi_0=1_{z<h(y)}$. The functions $W_r$ converge in distributions to a unique $W_*$ vanishing on that subgraph, with $\Delta W_*=-\partial_e\chi_0$. Here are details also covering the second assertion.

For the second assertion use the half-space $\chi_0=1_{z<b\cdot y}$, its outward normal $n$, $s=n\cdot x$, $a=e\cdot n>0$, and the exact profile $W_0=a s_+$. Define instead
$$
 V_r=(W_r-W_0)/r^{d-1},\qquad
 \mu_r=(\chi_r-\chi_0)/r^{d-1}.
$$
Then $\Delta V_r=-\partial_e\mu_r$. The measures $\mu_r$ converge locally weakly to $g(y)\,dy$ on $z=b\cdot y$ and have total variation on every ball of radius $R\ge1$ centered at the origin bounded by $C R^{d+2}$. Indeed for $rR$ small integrate the graph error, otherwise use $R^3/r^{d-1}\le C R^{d+2}$. For the first assertion take $V_r=W_r,\ \mu_r=\chi_r,\ d=1$ with the same bound.

Choose an integer $M>d$ and a compactly supported smooth test $\phi$ with all moments through $M$ zero. Its Newtonian potential $\psi$ and first derivatives decay respectively as $O(|x|^{-M-2})$ and $O(|x|^{-M-3})$. Thus
$$
 \langle V_r,\phi\rangle=\langle\mu_r,\partial_e\psi\rangle
$$
by cutting off at infinity, since each $V_r$ has at most linear growth for fixed $r$. The right side converges by the uniform tail estimate and local convergence. For arbitrary tests correct the finitely many moments by smooth functions supported on one fixed ball strictly below the limiting graph, on which $V_r$ is eventually zero. Such correctors exist since no nonzero polynomial vanishes on the whole ball. This gives distributional convergence, with the estimates on the potentials continuous in test functions of fixed compact support. The limit vanishes strictly below the graph. It is homogeneous of degree $d$ by rescaling the family, and unique also by harmonic continuation of differences.

## First assertion

The right side of $\Delta W_*=-\partial_e\chi_0$ is the positive measure $dy$ on the graph. It is even by oddness of $h$. Its mass in any ball of radius $R$ is at most $\pi R^2$. Thus $W_*$ is continuous by the local Newtonian potential formula, bounding the near integral by a convergent dyadic sum. The difference $W_*(x)-W_*(-x)$ is harmonic in the whole space, homogeneous of degree one, hence a linear form. It vanishes on the graph and cannot be zero identically, as otherwise $W_*$ would vanish on both sides while its Laplacian is nonzero. The graph is therefore a plane.

## Second assertion

Write $p=x-sn$, $e=an+\tau$ and $T=\tau\cdot\nabla_p$. The limiting measure is $G(p)\delta(s)$ with $G=a g(y)$ under the linear parametrization $p=y+(b\cdot y)e$. For $V=\lim V_r$ put
$$
 U=(a\partial_s-T)V+a^2G\delta(s).
$$
Since $\Delta V=-(a\partial_s+T)(G\delta(s))$, we have
$$
 \Delta U=(a^2\Delta_p+T^2)G\,\delta(s).
$$
In particular $U$ vanishes in $s<0$, and the reflection difference $P=U(p,s)-U(p,-s)$ is harmonic everywhere and homogeneous of degree $d-1$. It is a polynomial (or zero), odd in $s$. Thus $U=1_{s>0}P$ off the plane. There is no additional plane-supported term, since its Laplacian would have a nonzero highest normal derivative of order at least two, whereas both given Laplacians have order zero in the normal variable. Equivalently use the local finite expansion of a distribution supported on a hyperplane in normal derivatives of the delta. Consequently
$$
 (a^2\Delta_p+T^2)G=\partial_s P(p,0).
$$
This constant coefficient operator is elliptic. Hence $G$ is smooth across the origin by the planar Laplace equation after a linear change of variables. Homogeneity now proves the assertion.

## Application to a broader tilted family

Assume, after translation, that
$$
 \Omega=\{az^2+z B(y)+D(y)+L_1(y)<1\}
$$
with $a>0$, $B$ continuous, odd and positively one-homogeneous, $D$ continuous and positively two-homogeneous, $L_1$ linear, and $D-B^2/(4a)>0$ off zero. The set is bounded. Suppose (F) even just on the interior side near the upper pole. The upper graph is
$$
 z=-B(y)/(2a)+a^{-1/2}\sqrt{1-L_1(y)-D(y)+B(y)^2/(4a)}.
$$
Subtract the constant $a^{-1/2}$. Its first homogeneous term is $-B/(2a)-L_1/(2\sqrt a)$, so $B$ is linear. Its next term is
$$
 a^{-1/2}\left[-D/2+B^2/(8a)-L_1^2/8\right].
$$
Thus $D$ is quadratic. Completing the square proves the ellipsoid conclusion. If $B$ was already linear then an extra term linear in $z$ can be removed by axial translation and positive rescaling as in Song. For a nonlinear $B$ and an additional linear term in $z$ one can also expand at the positive root $z_0$ of the axial quadratic. Its derivative $2az_0+\ell_z$ is strictly positive and the first correction $-(z_0B+L_1)/(2az_0+\ell_z)$ again forces linearity of $B$.

The conclusion is local in its analytic input but uses a global prescribed form of the body to conclude it is an ellipsoid. It does not exclude general smoothly varying heights.

## The same conclusions from (K) alone, and a shorter transverse argument

In fact each of the two assertions and the tilted application above holds with just (K) for any real $c$. This version strictly enlarges the hypotheses on the shape in Song's Theorem 1.2. Put
$$
 Z=\partial_e^2 H-cN-Q,\qquad
 \Delta^2 Z=\mathcal L\chi_\Omega,\qquad
 \mathcal L=(e\cdot\nabla)^2-c\Delta ,
$$
where $Q$ is the local quadratic datum. Thus $Z$ vanishes on the interior side. Use $Z(rx)/r^2$ in place of $W_r$ and, for the second assertion, $Z_0=-(a^2-c)s_+^2/2$, since $\Delta^2 Z_0=-(a^2-c)\delta'(s)=\mathcal L\chi_0$. Use the same quotient by $r^{d-1}$.

The convergence proof is unchanged with $M>d+1$, $\psi=\Delta^{-2}\phi$ and the pairing against $\mathcal L\psi=O(|x|^{-M-2})$ on large annuli. In detail, $\nabla^i\psi=O(|x|^{-M-i})$ there by Taylor subtraction on the kernel proportional to $|x|$. This allows the cutoff in the pairing even for the at most quadratic growth of each fixed rescaling. The same shell bounds for $\mu_r$ give convergence. The limiting distribution is homogeneous of degree $d+1$ and zero strictly below the graph.

For the first assertion, the cone limit $Z_*$ has continuous first derivatives. Localize the bounded right-hand density and use the locally integrable first derivative of the degree $-1$ kernel, plus the smooth biharmonic remainder. As $\chi_0(x)+\chi_0(-x)=1$ a.e., $Z_*(x)+Z_*(-x)$ is an entire biharmonic homogeneous quadratic, hence a quadratic polynomial. Its gradient vanishes on the graph. Unless the polynomial is identically zero this forces the graph to be a plane. In the exceptional case the vanishing on the lower side forces $Z_*=0$, hence $\mathcal L\chi_0=0$. This is impossible for $c=0$ because $\partial_z^2 1_{z<h(y)}=-\delta'(z-h(y))$. For $c\ne0$ integrate against $\phi(y)\eta(z)$ with $\eta$ equal to one around all graph heights over the support of $\phi$. The integral with $\eta''$ vanishes and the vertical integral with $\eta$ gives $h(y)$ plus a constant on that support. Thus $\Delta_y h=0$, forcing linearity again.

For the second assertion use the following elementary half-space test. It works for both laws separately. The limit $V$ is a tempered distribution by homogeneity, supported on $s\ge0$, and
$$
 \Delta^k V=\mathcal A(G\delta(s)),\qquad
 (k,\mathcal A)=(1,-\partial_e)\quad\text{or}\quad(2,\mathcal L).
$$
Localize the tangential Fourier variable $\xi$ to any compact subset of $\xi\ne0$ and put $\rho=|\xi|$, $b_\xi=\tau\cdot\xi$. After Fourier transformation in $p$, the inverse kernels of $(\partial_s^2-\rho^2)^k$ on tempered distributions are
$$
 -e^{-\rho|s|}/(2\rho),\qquad
 (1+\rho|s|)e^{-\rho|s|}/(4\rho^3).
$$
They follow by an elementary jump calculation or differentiating the first with respect to $\rho^2$. Uniqueness on this frequency patch follows by Fourier transformation also in $s$. On $s<0$ the solution must therefore be $\widehat G$ times $e^{\rho s}$ times a polynomial in $s$ of degree at most $k-1$. Its top coefficient, apart from a smooth nonzero factor, is
$$
 -(a\rho+i b_\xi)\qquad\text{or}\qquad (a\rho+i b_\xi)^2 .
$$
The $-c\Delta$ term lowers the degree. Vanishing on $s<0$ annihilates each coefficient distribution. Since $a>0$, the displayed factor never vanishes. Consequently $\widehat G$ is supported at the origin and $G$ is polynomial. The argument remains valid for any nonzero $a$.

More generally, for (K) at a tangent parallel to $e$ ($a=0$) and $c\ne0$ the lower coefficient also gives the conclusion. The upper coefficient first kills $b_\xi^2\widehat G$, so the only term left on $s<0$ is $-c$ times the first inverse kernel multiplied by $\widehat G$. This last statement is about normal graph displacements over a tangent plane, with $G$ their density. When $a=c=0$, tangential frequencies orthogonal to $e$ are genuinely invisible to this half-space test.
