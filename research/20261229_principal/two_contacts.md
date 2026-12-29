# Two contacts for the clamped field

> Selected AI-assisted working note. Not an independently verified proof. Unreleased dependencies are explicitly marked; the selection is not a complete proof archive. Original source SHA-256: `284349BA44DA3701D66FA517A770A9289D6F4CD3D271B36D17BD04485C584951` (before public link formatting).

**Prior-work check.** Sections 1–4 independently recover MATCHING *(unreleased working reference: `research/20261228_audit/MATCHING.md`)*. That note already has the same two-contact sign obstruction and covers matching even for semidefinite quadratics. The strictly positive matching argument given here uses different coordinates and also works without prescribed multiplicities. The additions in §§5–6 are an equal-capacity comparison identity and direct algebraic sufficient conditions on the far data.

29 December 2026. Smooth aligned case of the two original laws, $0<c<1/2$. No moment matching, tangent compatibility, convex projection, or smallness of the nonspherical part is assumed. We use the horizontal moving-plane result *(unreleased working reference: `research/20261228_audit/MOVING_PLANES.md`)*, §§1–4, and the radial lift *(unreleased working reference: `research/20261226_principal/lifting.md`)*. This is a partial rigidity argument.

Let $K$ denote the closed lift in dimension five, in centroid coordinates for the original solid. Use $X=(p,y)$, $t=|y|^2/2$, $\alpha=2c,\ d=1-\alpha,\ \beta=d/\alpha,\ \lambda=\beta a>0$. Write $N_3$ for the physical negative potential evaluated at height $|y|$, $N_5$ for that of the five-dimensional solid, $a=(N_3)_t,\ b=(N_5)_t$ in the interior. The polynomial
$$
 C+\tfrac12 X^\top Q X=(N_5-dN_3)/\alpha\quad\text{in }K
$$
defines the scalar $C$ and matrix $Q$ used here. It has no linear terms. This $Q$ is a rescaled lifted Hessian, distinct from the physical polynomial. In particular its vertical entries are $(b-da)/\alpha$.

**Result.** If $Q\succeq0$ and $C\le0$, then $K$ is an ellipsoid. The condition on the constant in this case says
$$
                (1-2c)|N_3(0)|\le |N_5(0)|.
$$
There is a second test based solely on $Q,\lambda$ in §4.

## 1. The exterior system

Let $P_K=1-(N_3)_t/a$ be the exterior harmonic function with zero boundary value and limit one at infinity. Put
$$
 \psi_K=C+\tfrac12 X^\top QX-N_5+\beta(N_3-N_5).
$$
In the exterior,
$$
 \Delta\psi_K=1-2\lambda P_K,\qquad
 \psi_K=\nabla\psi_K=0\ \text{on the boundary},\qquad
 \psi_K=C+\tfrac12 X^\top QX+o(1)\ \text{at infinity}.
                                                               \tag{1}
$$
In fact $\Delta_5(N_3-N_5)=2(N_3)_t$, so $\operatorname{tr}Q=1-2\lambda$. The clamping follows from the interior equality and continuity of the first derivatives.

For $Q\succeq0$, the cited moving planes give horizontal reflection symmetry, interval sections, strict increase of $P_K$ and of $\psi_K$ on each open positive half of the exterior in principal coordinates. The body contains zero in its interior by the symmetries and interval sections. In a vertical coordinate the sign of $\partial_i P_K$ follows by harmonicity, the radial boundary orientation and Hopf for $P_K$. In the open exterior half-space it is strictly positive. Then $-\Delta\partial_i\psi_K=2\lambda\partial_i P_K>0$, with zero data on the solid and the coordinate plane and nonnegative lower limit at infinity. Thus $\partial_i\psi_K>0$ there too.

Consequently $\psi_K>0$ outside, by integrating on rays from zero. If a diagonal entry $Q_i$ in these coordinates is zero, the strictly increasing positive exterior values along that positive axis tend to $C$. Therefore the first test needs only the case $Q\succ0$.

## 2. Strict order at a nested contact

Suppose $K_1\subsetneq K_2$ are smooth solids touching at a boundary point with connected exteriors, both solving (1) with the same $\lambda,Q$ and possibly different constants $C_i$, each $\psi_i$ nonnegative. Then
$$
                              C_1<C_2 .                            \tag{2}
$$
Indeed $P_1>P_2$ on the exterior of $K_2$ by comparison and strict inclusion. On that exterior $w=\psi_2-\psi_1$ satisfies
$\Delta w=2\lambda(P_1-P_2)>0$, with boundary values $-\psi_1\le0$ and limit $C_2-C_1$. If $C_2\le C_1$, then $w<0$ there. At the contact it vanishes with its gradient, contrary to the Hopf boundary point lemma. Nonnegativity of $\psi_2$ was not needed in this direction.

## 3. Matching the far quadratic by an ellipsoid

We prove that **every** $Q\succ0$ of trace $1-2\lambda$, $\lambda>0$, admits such an ellipsoid. All matrices below are in an orthonormal eigenbasis of $Q$. For squared semiaxes $s_i>0$, $i=1,\ldots,5$, write
$$
 E=\{\textstyle\sum X_i^2/s_i\le1\},\quad
 F(u)=\prod_i(s_i+u)^{-1/2},\quad G=\sqrt{\prod_i s_i},\quad
 k=\tfrac G2\int_0^\infty F(u)\,du,\qquad
 B_i=\tfrac G2\int_0^\infty F(u)\frac{du}{s_i+u}.
$$

The usual volume-potential formula here is
$$
 N_E(X)=-\tfrac G4\int_{\ell(X)}^\infty
              (1-\textstyle\sum_i X_i^2/(s_i+u))F(u)\,du ,
$$
where $\ell=0$ inside and $\sum_i X_i^2/(s_i+\ell)=1$ outside. Direct differentiation gives continuous first derivatives, Laplacian one inside and zero outside by $2F'=-\sum_i F/(s_i+u)$ and the equation for $\ell$. Decay proves the formula. Hence the interior constant is $-k/2$, and the diagonal Hessian entries are $B_i$ with sum one.

Put $h_*=X\cdot\nu=(\sum X_i^2/s_i^2)^{-1/2}$ on the boundary. Dilation of $N_E$ shows that the Newtonian single layer of positive density $h_*$ equals $k$ in the solid. Use $d\mu=h_* dS/k$, so its layer is $1-P_E$ outside and one inside. For
$$
 J_E(X)=-\frac1{3|\mathbb S^4|}\int_{\partial E}|X-Y|^{-1}\,d\mu(Y)
$$
we have $\Delta J_E=2(1-P_E)$, setting $P_E=0$ inside. In the interior
$$
  (J_E)_i=X_i-\mathcal T_\mu Y_i=(1-t_i)X_i,\qquad t_i=s_i B_i/k .
$$
Indeed the positive single layer $\mathcal T_\mu Y_i$ equals $s_i/k$ times that with density $\nu_i$, which is $\partial_i N_E$. Thus $0<t_i<1$ by the integrals, and $\sum t_i=3$.

The clamped field with interior polynomial $N_E-\lambda J_E$, namely this polynomial plus $-N_E+\lambda J_E$ on all of space, solves (1) if
$$
                          B_i=Q_i+\lambda(1-t_i).                \tag{3}
$$
It is strictly positive in the exterior by the half-space argument of §1 in every coordinate. The constant for this ellipsoid is explicitly
$$
 C_E=-k/2+\lambda\,
     \frac{\int_{\mathbb S^4}(\sum s_i n_i^2)^{-1/2}\,d\omega}
          {\int_{\mathbb S^4}(\sum s_i n_i^2)^{-3/2}\,d\omega}.   \tag{4}
$$
This uses $h_* dS=G\,d\omega$ under the parametrization by the unit sphere.

To solve (3), the map from ratios $s_i$ to $B_i$ is a homeomorphism to the open simplex. In fact
$$
 B_i=\mathbb E\frac{e^{w_i} n_i^2}{\sum_j e^{w_j} n_j^2},
 \qquad s_i=e^{-w_i}
$$
for uniform $n$ on the unit sphere. This follows by replacing $n$ by a vector of independent standard Gaussians and integrating the denominator by a Laplace integral. For any target $b_i'>0,\ \sum b_i'=1$ minimize
$\mathbb E\log\sum e^{w_i}n_i^2-\sum b_i'w_i$ on $\sum w_i=0$. The function is strictly convex there and coercive by the lower bound $\max w_i+\mathbb E\log n_1^2-\sum b_i'w_i$. The bound is locally uniform over target values, proving continuity of the inverse as well as existence and uniqueness.

Now $B\mapsto Q+\lambda(1-t(B))$ is a continuous self-map of the compact simplex $\sum B_i=1,\ B_i\ge Q_i>0$. Brouwer gives a fixed point. One can restrict to the subset where equal entries of $Q$ have equal entries of $B$, by permutation symmetry and uniqueness of the inverse. Neither the uniqueness of (3) nor any agreement of the physical first-law parameter $a$ with the one for an ellipsoid is needed.

## 4. Conclusion

Choose inner and outer centered dilates $rE,R E$ touching $K$ and containing it between them, using $0\in\operatorname{int}K$. Dilating the ellipsoid multiplies its constant by the squared scale, leaving $Q,\lambda$ unchanged. Unless $K$ is an ellipsoid, $0<r<R$ and (2) twice gives
$$
                   r^2 C_E < C < R^2 C_E .                       \tag{5}
$$
Thus both $C$ and $C_E$ are strictly positive. This proves the first assertion and gives a second test. If $Q\succ0$ and any solution of (3) has $C_E\le0$, the original body is an ellipsoid. For a sphere of unit radius $k=1/3,\ B_i=1/5,\ t_i=3/5,\ C_E=\lambda-1/6$. Positive $C_E$ really can occur with $Q\succ0$.

The meridional section of a centered ellipsoid is an ellipsoid, giving the claimed physical conclusion. No argument above handles the general mixed-sign quadratic or all positive constants.

## 5. Identity with matched capacities

Let $K_1,K_2$ be any two comparison bodies solving (1) with the same $Q,\lambda$, normalized by dilation to equal Newtonian capacity. Assume the fundamental-solution decay $P_i=1+O(|X|^{-3})$, $\psi_i-\tfrac12 X^\top QX-C_i=O(|X|^{-1})$ with once differentiated bounds, as in the constructions above. Extend both functions by zero on their solids and put $D=P_1-P_2,\ d\mu_i=\partial_\nu P_i\,dS$. Then
$$
  2\lambda\int_{\mathbb R^5} D^2
   =\int_{K_2} P_1+\int_{K_1}P_2
                  +\int\psi_1\,d\mu_2+\int\psi_2\,d\mu_1.        \tag{6}
$$
Indeed $\Delta D=\mu_1-\mu_2$ and
$\Delta(\psi_1-\psi_2)=\chi_2-\chi_1-2\lambda D$.
Integrate by parts subtracting $C_1-C_2$ from the second field. This kills the boundary term at infinity without changing the pairing with $\mu_1-\mu_2$. The discarded term for unequal capacities would add $(C_1-C_2)(\mu_1(\Sigma_1)-\mu_2(\Sigma_2))$ to the right side of (6).

A lower bound for the right side by $\int D^2$ would suffice in the positive definite range, since $2\lambda<1$. The mere nonnegativity of the summands does not give it, and we have no such estimate at present.

## 6. A direct sufficient matrix condition

The following requires no numerical construction of a comparison ellipsoid:
$$
                  \boxed{\quad Q\succeq\tfrac45\lambda I
                       \quad\Longrightarrow\quad
                          K\text{ is an ellipsoid}.\quad}         \tag{7}
$$
In fact the ratio in (4) is $\tfrac12\sum s_i(1-t_i)$. To see this, write $I_j=\int_0^\infty u^j F(u)\,du$ for $j=0,1$. The angular integrals of powers $-1/2,-3/2$, normalized by the sphere area, are $3I_1/4,3I_0/2$. This follows by evaluating Gaussian inverse moments with a Laplace integral, or by the beta integral and
$\mathbb E(\sum(s_i+u)n_i^2)^{-5/2}=F(u)$ from Gaussian polar coordinates. Then
$\sum s_i(1-t_i)=\int(5u F+2u^2 F')/I_0=I_1/I_0$.
Using (3),
$$
        \frac{2 C_E}{k}
            =2-\sum_i\frac{Q_i t_i}{Q_i+\lambda(1-t_i)} .
$$
With $m=\min Q_i>0$, Jensen's inequality in $t_i$ gives the lower bound $3m/(m+2\lambda/5)$ on this sum, using $\sum t_i=3$. Under (7) it is at least two, as needed.

Independent checks *(unreleased working reference: `research/20261229_principal/check_contacts.py`)* compare (3),(4) with the original dimension-three and dimension-five integrals on six ellipsoid shapes with four choices of the parameter each. The largest normalization discrepancy in this run was $1.43\cdot10^{-14}$ or less. These are numerical checks of the constants only.

A sharper algebraic test follows by the same argument. For $Q\succ0$,
$$
 \boxed{\quad \sum_i\sqrt{Q_i(Q_i+\lambda)}\ge1
       \quad\Longrightarrow\quad K\text{ is an ellipsoid}.\quad}  \tag{8}
$$
Indeed substitute $\lambda t_i=Q_i+\lambda-B_i$ to obtain
$$
   \frac{2\lambda C_E}{k}=1-\sum_i\frac{Q_i(Q_i+\lambda)}{B_i}
        \le 1-\left(\sum_i\sqrt{Q_i(Q_i+\lambda)}\right)^2.
$$
For an elementary comparison of (7) and (8), if $Q_i\ge4\lambda/5$ then $\sqrt{Q_i(Q_i+\lambda)}-Q_i\ge2\lambda/5$. The sum in (8) is itself at most $\sqrt{(1-2\lambda)(1+3\lambda)}$, so this test alone cannot reach $\lambda>1/6$.

## 7. Constant and a variational interpretation

Write $u=1-P_K$ globally, $\mu=\Delta P_K$, and $J=-2(-\Delta)^{-1}u$ with the decaying potential in dimension five. Then $u=(-\Delta)^{-1}\mu$ and $J$ has the same kernel as in §3. In the lifted construction $J=(N_3-N_5)/a$. The boundary value and gradient of the interior polynomial give directly
$$
 \begin{split}
 C\operatorname{cap}K+\tfrac12\int X^\top QX\,d\mu&=-|K|+2\lambda\int u^2,\\
 \int X^\top QX\,d\mu&=3|K|-\lambda\int u^2,\\
 C\operatorname{cap}K&=\tfrac52(\lambda\int u^2-|K|).
 \end{split}                                                     \tag{9}
$$
Indeed $\int N_K\,d\mu=-|K|$, $\int J\,d\mu=-2\int u^2$ by symmetry. In $\int X\cdot\nabla N_K(X)\,d\mu(X)$, subtract the interior source point $Y$ from $X$ using $\nabla u(Y)=0$ in the interior. Homogeneity of the kernel gives $3|K|$. In the same pairing with $J$, symmetrization gives $-\tfrac12\int J\,d\mu=\int u^2$. All the potentials are continuous on the boundary. The mixed volume-surface integral of the first derivative is absolutely convergent because the kernel is locally integrable in the volume variable uniformly over the surface.
