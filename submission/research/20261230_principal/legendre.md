# Legendre modes on vertical intervals and a single hyperbolic metric

30 December 2026. This identifies a whole sequence of positive
compressions of the three-dimensional vertical multiplier. The two
lowest modes see the first law and the affine axial derivative in
the aligned setting. The higher powers are linked by the same
distance. No assertion of propagation up the sequence is made.

## 1. Diagonal modes

Let $O=\{(p,z):p\in D,\ |z|<h(p)\}$ be bounded with $h$
continuous and positive on $D$. For the compactness assertion
below assume in addition the simple fold.
Use $d\lambda(p)=2h(p)\,dp$,
$T=\partial_{zz}\Delta^{-1}$ in all of space (extend the input
by zero), and the isometries
$$
 E_j f(p,z)=\sqrt{2j+1}\,P_j(z/h(p)) f(p)\chi_O
$$
from $L^2(d\lambda)$ to volume $L^2$, with $P_j$ the Legendre
polynomial equal to one at one. Write
$$
 \rho=|p-q|,\quad h=h(p),\quad t=h(q),\quad S_\pm^2=\rho^2+(h\pm t)^2,
 \quad B=\frac1{2\pi S_+S_-(S_++S_-)},\quad
 \eta=\frac{4ht}{(S_++S_-)^2}.
$$
For $p\ne q$, $0<\eta<1$. The exact diagonal compression is
$$
 \boxed{\qquad
    K_j=E_j^* T E_j,\qquad
    K_j(p,q)=(2j+1) B(p,q)\eta^j
       \quad\text{in measure }d\lambda(q).
 \qquad}                                                     \tag{1}
$$
Every kernel in (1) is strictly positive off the diagonal. Each
quadratic form is strictly positive and strictly below the identity
on nonzero inputs, by the whole-space symbol. These are diagonal
blocks. The uncompressed operator will generally mix different
indices of the same parity.

To prove (1), use the ordinary kernel
$$
 \kappa_\rho(y)=-\frac1{4\pi}\frac{d^2}{dy^2}(\rho^2+y^2)^{-1/2}
$$
for $\rho>0$. If $U,V\in S^2$ are a uniformly rotated pair
with dot product $x$, then $hU_z-tV_z$ is uniform on the
interval of radius $\sqrt{h^2+t^2-2htx}$, giving
$$
 \mathbb E\kappa_\rho(hU_z-tV_z)
 =\frac{1}{4\pi(\rho^2+h^2+t^2-2htx)^{3/2}}.
$$
Multiply by $P_j(x)$ and integrate $dx/2$ on $[-1,1]$.
Now $U,V$ are independent and the conditional mean of
$P_j(U\cdot V)$ given the two axial coordinates $u,v$
is $P_j(u)P_j(v)$ by the addition theorem, or by rotation
averaging the zonal spherical harmonic. Thus the result is the
mean of $\kappa_\rho(hu-tv)P_j(u)P_j(v)$ on the square. Use
$$
 \rho^2+h^2+t^2=ht(\eta+\eta^{-1}),\qquad
 \frac{1-\eta^2}{(1-2\eta x+\eta^2)^{3/2}}
       =\sum_{j\ge0}(2j+1)\eta^j P_j(x).
$$
The Legendre projection just computed is $B\eta^j$.
The two normalization factors of $E_j$ give (1).

There is no missing planar contact term. On compact sets of positive
heights, integration by parts once in each height variable replaces
the two inputs by the vertical derivatives of their zero extensions
and the kernel by $1/(4\pi|X-Y|)$. These are signed column
measures of uniformly bounded total variation for bounded planar
inputs of compact support. The dominating horizontal singularity
$1/|p-q|$ is integrable. This integration by parts is valid in
the energy pairing, for example by positive definite regularization
of the Newtonian kernel with the heat semigroup and passage to
the limit by domination. This proves the formula on a dense set.
For nonnegative functions monotone exhaustion and boundedness of
the operator give the kernel formula in general, then use differences.

In the folded case $K_j$ is compact. Indeed
$K_j(p,q)2t\le C_j/(\rho\,t)$. Near the boundary $1/t$
is bounded by a constant times the inverse square root of the distance.
Its integral on any ball of radius $R$ is $O(R^{3/2})$ for
small $R$. Summing dyadic annuli gives a uniform Schur bound
$O_j(\sqrt\epsilon)$ on $\rho<\epsilon$ by symmetry, and the
other part is Hilbert–Schmidt.

## 2. Hyperbolic single layers

Identify a column with $X=(p,h)$ in the half-space model of
hyperbolic three-space, with metric $(dp^2+dh^2)/h^2$.
For $Y=(q,t)$ its distance $r$ satisfies
$\cosh r=(\rho^2+h^2+t^2)/(2ht)$, so $\eta=e^{-r}$.
Use $d\mu=dp/h^2$ on this graph. Where smooth, this is
$\nu(\log h)dA_{\mathbb H}$ with the up-pointing hyperbolic
unit normal $\nu$. The unitary $f\mapsto\sqrt{2}h^{3/2}f$
from the planar space to $L^2(\mu)$ conjugates $K_j/(2j+1)$
to the kernel
$$
        \mathcal G_{j+1/2}(r)=
                 \frac{\exp(-(j+1/2)r)}{4\pi\sinh r}.           \tag{2}
$$
Indeed $S_+S_-=ht(\eta^{-1}-\eta)$. The kernel
$\mathcal G_\alpha$ is the decaying resolvent kernel for
$-\Delta_{\mathbb H}-1+\alpha^2$, $\alpha>0$.
Apply the radial Laplacian $\partial_{rr}+2\coth r\,\partial_r$
and check the $1/(4\pi r)$ singularity and square integrability
at infinity. The power $h^{1+\alpha}$ solves the homogeneous
equation.

For the folded geometry let $r_j=\|K_j\|/(2j+1)$.
Each top eigenvalue for the normalized operator is simple, has
a strictly positive eigenfunction and is strictly less than
$1/(2j+1)$. Maximizing the quadratic form and taking absolute
values gives strict positivity and rules out sign changes, hence
multiplicity. The sequence $r_j$ is strictly decreasing and
strictly log convex. For the latter statement take the nonnegative
normalized maximizer at $j>0$, then apply Cauchy–Schwarz to the
two forms at $j-1$ and $j+1$ with that same input. Equality
would force the nonconstant $\eta$ to be constant almost everywhere.

## 3. Relation to the two fields

For the body with $m=2j+3$ radial variables and the same profile
consider its positive Newtonian layer with density
$(n_{\rm rad}/h)dS$, with radial component of the outward
Euclidean normal. In graph coordinates its measure is
$t^{m-2}dq\,d\omega_{m-1}$ with ordinary sphere area.
Its value at a boundary point of height $h$ is
$$
              \frac{K_j(h^j)(p)}{(2j+1)h^j}
           =\int_D B(p,q)\left(\eta\,\frac{t}{h}\right)^j d\lambda(q).
                                                                  \tag{3}
$$
Indeed the angular mean of the power
$(\rho^2+h^2+t^2-2htx)^{-m/2}$ is
$(\eta/(ht))^{m/2}/(1-\eta^2)$ by the Poisson kernel on the
unit $m$-ball, and
$|S^{m-1}|/(m|S^{m+1}|)=1/(2\pi)$.
This argument works with any positive observation height, even
below or above the graph. For a simple fold the layer density is
smooth through the rim, so (3) is constant precisely when the
layer is constant throughout the lifted interior, by continuity
and the Dirichlet principle. The value then has to be $r_j$.

At $j=0$ this is the aligned first law $N_z=az$.
At $j=1$, given the first law, this is $H_{zzz}=bz$.
In detail the layers are $D_z N_3$ and $D_z N_5$, with
$D_z=z^{-1}\partial_z,\ N_5=N_3-2H_z/z$, by
[radial lifting](../20261226_principal/lifting.md). Thus
$$
 \begin{array}{lll}
 K_0 1=a\,1, &r_0=a, &T\chi_O=a\quad\text{inside},\\
 K_1 h=(3a-2b)h, &r_1=a-2b/3,&
                T[z\chi_O]=(3a-2b)z\quad\text{inside}.
 \end{array}                                                     \tag{4}
$$
The last entry follows by differentiating $N[z\chi_O]=zN-2H_z$
twice in $z$. The variable
$\eta\,t/h=4t^2/(S_++S_-)^2$ belongs to $(0,1)$ off
the diagonal. It is exactly the parameter in the
free propagation representation.
The marked eigenfunctions in (2) are $h^{3/2}$ and $h^{5/2}$.
Neither simplicity nor log convexity proves that $h^{7/2}$
is an eigenfunction at the next parameter. The horizontal part
of the second field has not been used here.

## 4. A sparse asymptotic characterization

Here the smooth fold suffices, with $U=h^2$.
Suppose along any unbounded sequence of integer indices
$$
    \operatorname{osc}_{p\in D}\frac{K_j(h^j)}{(2j+1)h^j}
                              =o(j^{-3}).                      \tag{5}
$$
Then $U$ is quadratic and the body is an ellipsoid.
In particular exact eigenfunction identities along that sequence
suffice. Conversely ellipsoids aligned with this reflection have
constant layers in every dimension by the usual ellipsoid formula,
or by completing squares in the free propagation representation.

By (3) and the maximum principle the oscillation of the values
on the axis of the lifts is no larger. At that axis the layer is
$$
 A_j(p)=\frac1{2\pi}\int_D
   \frac{1}{U(q)}
     \left(1+\frac{|p-q|^2}{U(q)}\right)^{-\nu-1}dq,\qquad
        \nu=j+\tfrac12 .
$$
Locally uniformly in $D$,
$$
 \boxed{\quad
 A_j(p)=\frac1{2\nu}+
 \frac{\Delta_p U}{8\nu(\nu-1)}+
 \frac{\Delta_p^2(U^2)}{64\nu(\nu-1)(\nu-2)}
                     +O(\nu^{-4}).\quad}                       \tag{6}
$$
Indeed use $v=(q-p)/h(q)$ in a small ball of $v$ where this
change is invertible. The factor $dq/U(q)$ becomes
$dv/(1-v\cdot\nabla h(q))$. On a fixed interior compactum
there are no other inverse branches near zero, by boundedness of
$h$ and the inverse function theorem. Outside a fixed ball in
$v$ the original integrand is exponentially small on integration,
since reserving one power of $(1+|v|^2)^{-1}$ suffices for
integrability uniformly on the compactum.

The angular average of the Jacobian factor at $|v|=r$ has Taylor
coefficients
$$
        \frac{r^{2k}}{4^k(k!)^2}\Delta_p^k U^k\quad(k=0,1,2).
$$
To check them integrate the factor against a compactly supported
test of $p$, and change variables back to $p=q-h(q)v$ for
each small fixed $v$. The determinant cancels. Taylor expansion
of the translated test, angular averaging and integration by parts
give these coefficients. The Jacobian is smooth on the interior
compactum, so the remainder is $O(r^6)$ after averaging.
Integration of $r^{2k+1}(1+r^2)^{-\nu-1}$ from zero to infinity
gives $k!/[2\nu(\nu-1)\cdots(\nu-k)]$, proving (6).

Compare any two fixed interior points under (5). First
$\Delta_p U$ is constant. Then $\Delta_p^2(U^2)$ is constant,
so $4|D_p^2U|^2+2(\Delta_p U)^2$ is constant. The Hessian
has harmonic entries, hence $D_p^3U=0$ by the squared norm
identity. Connectedness gives one quadratic. Its positive component
is bounded since $U$ vanishes on the rim, which proves the claim.

The same argument only needs pairwise differences of the interior
axis values to be $o(j^{-3})$ on a common unbounded sequence.
No estimate of that strength for actual candidates follows from
(4) here.
