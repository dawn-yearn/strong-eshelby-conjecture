# Audit of the confocal calibration and a stationary second variation

> Selected AI-assisted working note. Not an independently verified proof. Unreleased dependencies are explicitly marked; the selection is not a complete proof archive. Original source SHA-256: `B62C53789A668CC946BA02CBD6A3ECFF06964F49597CC7316C8729134C00E006` (before public link formatting).

29 December 2026. Reviewed [the fixed confocal comparison](../20261229_principal/confocal_comparison.md), in particular Sections 5–6. I see no algebraic or equality gap in those sections. The following gives independent checks and an exact positivity formula for the stationary second variation in odd sectors. It leaves the fully even sector open.

## 1. Direct differentiation

Use the comparison note's notation. At a regular level $M'_j=-2V,\ A'/A=\operatorname{tr}B,\ f''_j=2A b_j^2$, where $M_j$ is the second moment of level flux and $b=\min b_j$. Then
$$
 \frac{H''-2b H'}{A}
       =\sum_j (b_j^2-bb_j)\,\delta M_j
                  -2(\operatorname{tr}B-b)\delta V-\delta V'.
$$
In the comparison term $M_j^E=V_*/b_j,\ -(V^E)'=V_*\operatorname{tr}B$. Its subtracted coefficient is
$-(\operatorname{tr}B-5b)+2(\operatorname{tr}B-b)-\operatorname{tr}B=3b$.
The Cauchy auxiliary vector has squared norm
$\nu^\top(I-bB^{-1})\nu+b\nu^\top B^{-1}\nu=1$.
Put $S_B=\int_\Sigma\sqrt{\nu^\top B^{-1}\nu}$. Optimizing the scalar $2\sqrt{lb}\,S_B-lm$ gives $b S_B^2/m$. On the comparison ellipsoid $S_B=5V_*\sqrt{A/k}$, so $S_B^2/m=5V_*$. The area change under $B^{1/2}$ is the usual determinant times inverse-transpose factor. This gives exactly
$$
               b V_*[5(V/V_*)^{8/5}-8V/V_*+3].
$$
The bracket is nonnegative with its only zero at one, independently of the location or number of components of the regular level set.

If $H/f_i$ is constant, this forces equal volumes and isoperimetric equality at almost every regular level. The translated ellipsoid there has its flux centroid at its ordinary center: on the exterior the field equals the level value times its equilibrium potential by uniqueness. Constancy of first flux moments therefore fixes the translation across levels. Equal volume gives $l=b k/A$ at the optimum. Cauchy equality forces the translation into $\ker(B^2-bB)$, precisely the longest-axis space. The equality argument for (11) also works at $Q_i=0$, since $\lambda>0$ and equality of the integral bound on $H/f_i$ implies equality at every level by continuity. A longest-axis translation contributes $H(t)=m |\delta X|^2 f_i(t)/2$ and realizes equality.

## 2. Finite gap at a stationary conductor

In the notation of [the two-contact note](../20261229_principal/two_contacts.md), let $K$ satisfy the clamped system, $P=1-u$, $g=\partial_\nu P>0$, $m=\operatorname{cap}K$, and denote its constant by $C$. Write $u_L,\mu_L$ for the equilibrium potential and charge of any comparison conductor. Then
$$
 \begin{split}
   \mathcal F(L)-\mathcal F(K)+C(\operatorname{cap}L-m)
      ={}&\int\psi_K\,d\mu_L+\int_K(1-u_L)
                                      -\lambda\int(u_K-u_L)^2 .   \tag{1}
 \end{split}
$$
Indeed $\psi_K=C+X^\top QX/2-N_K+\lambda J_K$, where
$\int N_K\,d\mu_L=-\int_K u_L,\ \int J_K\,d\mu_L=-2\int u_K u_L$. Expand and subtract the case $L=K$. This does not require $L$ to solve the clamped system. A lower bound of the two nonnegative terms by the last squared norm at $L=E$ would suffice to apply global minimization.

For a smooth deformation $K_s$ with normal velocity $d$ the second variation of $\mathcal F+C\operatorname{cap}$ is
$$
                 \int_{\partial K} f^2/g-2\lambda\int_E Y^2,
               \qquad f=g d .                                    \tag{2}
$$
Here and below $E$ in integrals denotes the open exterior of $K$, and $Y$ is harmonic there with trace $f$ and zero far limit. For the expansion of (1), the exterior Taylor formula gives $\psi_K=\delta^2/2+O(\delta^3)$ in exterior normal distance. Thus the two face terms contribute $s^2\int g d_+^2/2$ and $s^2\int g d_-^2/2$ respectively to leading order for $s>0$. The derivative of the equilibrium field at fixed exterior points has trace $f$, by differentiating its value one on the moving face. One can justify this last limit directly: on the common exterior compare the difference quotient to $Y$ using uniform convergence of the first exterior jets in normal charts for smooth perturbations. This convergence follows by flattening the moving faces and uniform boundary Schauder estimates, with the limit fixed by the Dirichlet problem. At infinity the quotients are $O(|X|^{-3})$ uniformly by comparison on a fixed sphere. The thin symmetric difference contributes $o(1)$ to the squared quotient norm, since the quotient is bounded there. Hence (2) follows in dimension five.

## 3. Odd directions

Assume the reflection and strict coordinate signs of the positive semidefinite sector in moving planes *(unreleased working reference: `research/20261228_audit/MOVING_PLANES.md`)*. Fix one principal coordinate $i$ and write
$$
             H=\partial_i P,\qquad W=\partial_i\psi_K.
$$
Both are positive in the open positive half of $E$, odd under that reflection, and
$$
       \Delta H=0,\quad -\Delta W=2\lambda H,\quad
        H=g\nu_i,\quad W=0,\quad \partial_\nu W=\nu_i
                           \quad\text{on }\partial K .
$$
For any smooth odd $f$, write $Y=d_i X_i/|X|^5+O(|X|^{-5})$ at infinity. Then
$$
    \boxed{\quad
       \int_{\partial K} f^2/g-2\lambda\int_E Y^2
        =2\int_E WH\,|\nabla(Y/H)|^2
                    +\frac{|\mathbb S^4|^2}{m}Q_i\, d_i^2 .
          \quad}                                                \tag{3}
$$
Indeed $Y^2/H$ is odd and satisfies
$\Delta(Y^2/H)=2H|\nabla(Y/H)|^2$. Apply Green's identity with $W$. At infinity $H=(m/|\mathbb S^4|)X_i/|X|^5+O(|X|^{-5})$, $W=Q_i X_i+O(|X|^{-2})$, giving the displayed far contribution by the spherical second moment. Oddness permits division of the asymptotic remainders by the angular coordinate using the differentiated estimates.

The quotients are regular also at finite reflection-plane points. In the interior this follows by Hopf for $H$. At a face point on the plane, lift $W/X_i$ to three radial coordinates replacing $X_i$. Its Laplacian is $-2\lambda H/X_i\le0$, it is positive off the plane and zero on the lifted face. Smooth even extensions justify the local lift, as the physical face is transverse to the plane by symmetry. Hopf gives strictly positive limiting $\nu_i/X_i=\partial_\nu(W/X_i)$ there. Hence $H/X_i>0$ up to the face. This justifies Green across the plane.

Thus the constrained stationary Hessian is positive in every sector odd in at least one coordinate, modulo the corresponding translation if $Q_i=0$. Indeed vanishing of the integral forces $Y$ to be proportional to $H$ by oddness and connectedness of the positive half exterior (the coordinate interval property suffices). The dipole term then gives the asserted alternative. This is a local result. The conductors of chief interest in this sector are already reflection symmetric, so it does not exclude a fully even stationary saddle or prove the finite comparison from (1).

For arbitrary $f$ with $\int_{\partial K}g f=0$ one can instead take
$$
      H_0=X\cdot\nabla P,\qquad W_0=X\cdot\nabla\psi_K-2\psi_K.
$$
Then $H_0>0$ up to the face by the coordinate signs and strict positivity of $\nu_i$ where $X_i>0$. The same equations hold with $\nu_i$ replaced by $X\cdot\nu$. The monopole of $Y$ vanishes by Green with $P$, so the far contribution is zero. Thus (2) equals
$2\int_E W_0 H_0|\nabla(Y/H_0)|^2$.
Here the obstacle is explicit: $W_0$ is positive in a thin exterior collar, but tends to $-2C$, negative in the unproved sector.
