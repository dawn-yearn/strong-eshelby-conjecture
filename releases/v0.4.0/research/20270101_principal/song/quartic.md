# From ellipsoid shell tests to macroscopic quartics

1 January 2027. Candidate extension of Theorem 1.3 in [Siyuan Song, Special Eshelby Inclusions, v1.0.0](https://github.com/ssong26/Special_Eshelby_Inclusions/blob/v1.0.0/paper/special_inclusions.tex), prompted by that paper. This proof imports the project's single-degree rank theorems, including the finite exact sign certificate for fully oblique triaxial frames. No shape derivative or smallness hypothesis on the actual inclusion is used.

## Statement and comparison

Use $\Delta N=\chi_\Omega$, $\Delta H=N$ with the standard whole-space Newtonian and biharmonic kernels. Fix a unit vector $e$ in physical coordinates. Suppose
$$
 \partial_e N,\qquad \partial_e^3 H
 \quad\text{are affine near }0.
 \tag{1}
$$
In particular (1) holds under Song's (F) and (K) for **any real** $c$, since $\partial_e^2 H-cN$ is quadratic. Let
$$
 \Omega=\{0\}\cup\{x\ne0: Q_4(x)+Q_3(x)<Q_2(x)\},
$$
where $Q_i$ are real homogeneous polynomials of degree $i$ and $Q_2,Q_4$ are strictly positive off the origin. Then $\Omega$ is an ellipsoid. Arbitrary translation of the whole statement is allowed.

Song proves the conclusion for $c\le0$ using (K) alone, more generally for positive angular multipliers. Here the two differentiated tests also treat the indefinite range. The result does not extend the one-law claim into that range.

## 1. Exact conversion to shell tests

Write $x=CX$ with $C$ positive definite symmetric and $Q_2(CX)=|X|^2$. Rotate coordinates as needed. In the chart put
$$
 D(u)=|C^{-T}u|^2,\quad \ell=C^{-1}e,\quad Y(u)=\ell\cdot u,\quad
 P(X)=Q_3(CX),\quad Q(X)=Q_4(CX).
$$
Let $R(v)$ be the radial function in this chart, $\lambda=1/R$. The two roots of $z^2-P(v)z-Q(v)=0$ are $\lambda(v)$ and $-\lambda(-v)$. For $j\ge3$ put
$$
 F_j(v)=\lambda(v)^{j-2}+(-1)^j\lambda(-v)^{j-2},\qquad
 B_j=\sum_{k\ge j,\ k\equiv j\ (2)} [t^j]L_k(t)\,\Pi_k F_j,
 \tag{2}
$$
where $L_k$ is the Legendre polynomial normalized at one and $\Pi_k$ the degree $k$ spherical harmonic projection. The sums are finite by the power-sum recurrence. We claim
$$
 \int_{S^2} B_j Yp/D=0,\qquad
 \int_{S^2} B_j Y^3p/D^2=0\qquad(p\text{ homogeneous of degree }j-1).
 \tag{3}
$$

Indeed, the chart convolution kernels for $-N$ and $-\partial_e^2H$, including the volume Jacobian, have symbols $|\xi|^{-2}a(\xi/|\xi|)$ with $a=1/D$ and $Y^2/D^2$, respectively. Both give quadratics on the reference ball by its parabolic plane sections. Subtract that ball. For a degree $j$ Taylor coefficient at the origin the radial integral of either kernel is
$$
 \int_1^{R(v)} r^{1-j}\,dr=(1-\lambda(v)^{j-2})/(j-2),
$$
multiplying the Taylor coefficient for a unit point on the sphere. The constant shell has only a constant potential inside the ball. Parity therefore replaces the radial factor by $-F_j/(2(j-2))$. All differentiations of the original difference are away from its support.

For clarity, a surface density $F$ on the unit sphere has chart potential, for $|X|<1$,
$$
 \frac{1}{4\pi}\int_{S^2} a(u)\sum_{k\ge0} L_k(u\cdot X)(\Pi_k F)(u)\,du
$$
for finite harmonic sums. This follows from the plane formula in Song §2 or directly by inverting the even symbol as $(8\pi^2)^{-1}\int a(u)\delta(u\cdot X)\,du$ and taking circular averages. The sphere-plane intersection is transverse in the open ball. The degree $j$ coefficient of the difference is thus $-1/(8\pi(j-2))$ times the integral of $a(u)B_j(u)(u\cdot X)^j$. Differentiate in $\ell$ and polarize using (1). This proves (3). The argument works whenever the relevant parity sums are polynomials, independently of the quartic equation.

## 2. Non-axisymmetric charts

The precise earlier input is that for a *single* harmonic of degree $j=3,4$ in (3) the kernel is zero unless the ellipsoid $CB_1$ is rotationally symmetric around $e$. See these dependencies.

* Aligned loading, unequal transverse axes (working reference not included: research/20261226_bifurcation/aligned_lame.md), including a loading perpendicular to a spheroid's axis.
* Oblique loading of a spheroid (working reference not included: research/20261226_bifurcation/tilted_spheroid.md).
* Triaxial, principal-plane directions (working reference not included: research/20261228_independent/FOUR_POINT.md) and its linked short, intermediate and long axis cases.
* Triaxial, all components nonzero (working reference not included: research/20261228_independent/HIGHER_OBLIQUE.md), equation (1) and §8, with the audit (working reference not included: research/20261228_principal/oblique_review.md).

For versions using $\Phi(\omega)=f(C\omega)/|C\omega|^{2j+1}$ substitute $u=C\omega/|C\omega|$. Then $Y(u)=(e\cdot\omega)/|C\omega|$, $D(u)=|C\omega|^{-2}$ and the Jacobian is $\det C/|C\omega|^3$. Thus these are the same two tests up to a common constant and an invertible substitution on $p$.

Now $F_3=P$ so $B_3$ is a nonzero scalar times $\Pi_3P$, which must vanish. Thus on the sphere $P$ is linear. Then $F_4=P^2+2Q$ on the sphere has degree at most four and (3) forces $\Pi_4 Q=0$. Hence $Q$ is a quadratic form on the sphere.

## 3. Aligned spheroids including the ball

Write $t=u_3,\ s=t^2,\ w=u_1+i u_2$ in the chart with axis $e$. Then $D=a+bs$ with $a>0,\ a+b>0$ and $Y$ proportional to $t$.

Here is a useful two-degree fact. If $B_j$ has degrees $j,j+2$ only, (3) kills every order $|m|\le j-1$ of it. With degree $j$ only the first test suffices. Indeed fix $0\le m\le j-1$ and write $j-m=2L+\epsilon$ with $\epsilon=0,1$. The order $m$ component is $w^m t^\epsilon h(s)$ with $\deg h\le L+1$. Use the positive measure $s^{\epsilon-1/2}(1-s)^m ds$ on $(0,1)$. By harmonic orthogonality $h$ is orthogonal to all polynomials of degree at most $L-1$. Testing with $\bar w^m t^{1-\epsilon}q(s)$ homogenized to degree $j-1$ adds orthogonality to
$$
 (s^{1-\epsilon}/D)q,\qquad (s^{2-\epsilon}/D^2)q,\qquad
 \deg q\le L-1+\epsilon .
$$
If $b\ne0$, after multiplication by $D^2$ the first polynomial space gives all multiples of $D^2$ up to degree $L+1$. Taking $q=1$ in the last two expressions fills both missing classes modulo $D^2$ since $s$ and $D$ are coprime. This includes $L=0,\epsilon=1$. If $b=0$ take $q=s^{L-1+\epsilon}$ to supply degrees $L,L+1$. Positivity gives $h=0$. For a single grade use $D$ in place of $D^2$ and just the first added family. Negative orders follow by conjugation. All coefficients $[t^j]L_j,[t^j]L_{j+2}$ are nonzero, so the same vanishing holds for the indicated grades of $F_j$.

Apply the single-grade fact at $j=3$. On the sphere $P=l+\operatorname{Re}(A w^3)$ for a real linear form $l$. At $j=4$, $F_4=P^2+2Q$ has degree at most six. Its order-zero degree-six part must vanish. The only contribution is the degree-six projection of $|A|^2(1-t^2)^3/2$, so $A=0$. Applying the single-grade fact at $j=4$ now gives $Q=q+\operatorname{Re}(B w^4)$ with $q$ quadratic. Finally
$$
 F_6=P^4+4P^2Q+2Q^2
$$
has degree at most eight. The order-zero degree-eight projection of $|B|^2(1-t^2)^4$ is forced to vanish by the two-degree fact at $j=6$, so $B=0$.

## 4. End of the proof

In both cases homogeneity gives $P=|X|^2 l$ and $Q=|X|^2 q$ as polynomial identities. The defining inequality reduces to $q(X)+l(X)<1$ with $q$ positive definite. The origin is interior, and completing the square proves exact equality with an ellipsoid. There is no inference here that an arbitrary solution admits this representation.
