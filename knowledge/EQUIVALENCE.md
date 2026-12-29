# Equivalent potential formulation

> Selected AI-assisted working note. Not an independently verified proof. Unreleased dependencies are explicitly marked; the selection is not a complete proof archive. Original source SHA-256: `A552C14F0FBC4C5C07F32FDC7C5B484E556BEE8467614DB7209FCBFC72E62D4D` (before public link formatting).

Use Song v1.0.2, §§2–3 *(unreleased working reference: `knowledge/SONG.md`)* for the [original problem](../RESEARCH_PROGRESS.md). Let $\mathcal P_j$ denote restrictions to the entire connected domain $\Omega$ of single real polynomials of total degree at most $j$. See the conversion table *(unreleased working reference: `knowledge/README.md`)* for historical formulas.

## Physical solution

For a bounded compactly supported density $\rho$ define
$$
(N\rho)(x)=-\frac{1}{4\pi}\int_{\mathbb R^3}\frac{\rho(y)}{|x-y|}\,dy,\qquad
(H\rho)(x)=-\frac{1}{8\pi}\int_{\mathbb R^3}|x-y|\rho(y)\,dy .
$$
Then $\Delta N\rho=\rho$ and $\Delta H\rho=N\rho$. For the inclusion put $\rho=\chi_\Omega$ and $\kappa=(\lambda+\mu)/(\lambda+2\mu)=1/[2(1-\nu)]$. The displacement satisfies
$$
\mu u=\sigma^*\nabla N\rho-\kappa\nabla(\sigma^*:\nabla^2H\rho).
$$
Indeed $\mu\operatorname{div}u=(1-\kappa)\sigma^*:\nabla^2N\rho$ and
$\mu\Delta u+(\lambda+\mu)\nabla\operatorname{div}u=\sigma^*\nabla\rho$ distributionally.
The kernels defining $u$ are locally integrable and decay quadratically at infinity. The gradient is a bounded order-zero Fourier multiplier on $\rho\in L^2$. This gives the unique finite-energy solution.

On connected $\Omega$, constant strain is equivalent to affine displacement, allowing a constant skew part in the gradient. Indeed $\partial_{ij}u_k=\partial_i\varepsilon_{jk}+\partial_j\varepsilon_{ik}-\partial_k\varepsilon_{ij}$ with $\varepsilon=\nabla^s u$. In an eigenbasis $\sigma^*=\operatorname{diag}(k_1,k_2,k_3)$,
$$
\mu(\partial_j u_i-\partial_i u_j)=(k_i-k_j)\partial_{ij}N\rho .
$$
For $\sigma^*=sI\ne0$, $\mu u=(1-\kappa)s\nabla N\rho$. For pairwise distinct eigenvalues every mixed second derivative of $N\rho$ is constant. Third derivatives with mixed indices vanish, and differentiating $\Delta N\rho=1$ inside $\Omega$ eliminates the pure third derivatives. Thus $N\rho\in\mathcal P_2$ in either branch.

## Exactly two equal principal values

Take $\sigma^*=\operatorname{diag}(k_1,k_1,k_3)$, $k_1\ne k_3$. Define
$$
c=\frac{k_1(1-2\nu)}{k_3-k_1},\quad F\rho=\partial_3N\rho,\quad
K\rho=\partial_{33}H\rho-cN\rho,\quad B\rho=\nabla K\rho-F\rho\,e_3.
$$
Then
$$
u=C_*v,\qquad C_*=-\frac{k_3-k_1}{2\mu(1-\nu)},\qquad
v=\nabla K\rho-2(1-\nu)F\rho\,e_3 .
$$
Here $\operatorname{div}B\rho=-c\rho$. In general $B\rho$ differs from $v$.
For affine $u$, the skew derivatives give constant $\partial_1F\rho,\partial_2F\rho$. The divergence gives constant $\partial_3F\rho$ since $\sigma^*:\nabla^2 N\rho=k_1+(k_3-k_1)\partial_3F\rho$ inside $\Omega$. Thus $F\rho$ is affine. Substitution makes $\nabla K\rho$ affine. Conversely these two polynomial conditions give affine $u$. Choosing $k_3-k_1=1$ and $k_1=c/(1-2\nu)$ realizes every real $c$ at fixed material, including zero.

For each single fixed $c$, the question is
$$
\boxed{\left.
\begin{array}{l}
F\rho\in\mathcal P_1,\\
K\rho\in\mathcal P_2,\\
\rho=\chi_\Omega\ \text{in both operators}
\end{array}\right\}\ \overset{?}{\Longrightarrow}\ N\rho\in\mathcal P_2}
\quad\Longrightarrow\quad \Omega\text{ is an ellipsoid}.
$$
The last step is the inverse Newtonian potential characterization of Dive and Nikliborc and its extensions, with the converse supplied by the classical ellipsoid potential. Check domain assumptions in the cited version. If a connected exterior is needed, a bounded complementary cavity would have $\Delta(N\rho-Q_2)=-1$ inside and continuous zero gradient of $N\rho-Q_2$ on the boundary, where $Q_2$ extends the interior polynomial. The divergence theorem contradicts positive cavity volume. Equivalently, test with interior cutoffs equal to one away from a shrinking boundary layer. The layer volume is $O(\epsilon)$ for Lipschitz boundary and the gradient there is $o(1)$.

## Scope checks

1. For $h_n=\Re(x_1+i x_2)^n$, $n\ge3$, the local increments
$$
\delta(N\rho)=h_n,\qquad \delta(H\rho)=\tfrac{c}{2}x_3^2h_n+
\tfrac{1-c}{4(n+1)}(x_1^2+x_2^2)h_n
$$
preserve the interior Laplacian identities and polynomial conditions. Such local functions alone do not exhibit a common global source. Vertical sections of nonconvex domains can be disconnected.
2. Two distinct values of $c$ for the same shape permit subtraction. The hypothesis supplies only one. When $k_1=0$, changing the material leaves $c=0$. See the Yuan coefficient audit *(unreleased working reference: `knowledge/EL01_R1_check.md`)* and Song normalization *(unreleased working reference: `knowledge/SONG.md`)*.
3. In a two-phase remote-loading formulation with exterior and interior stiffnesses $\mathbb C_0,\mathbb C_1$, let $w=Ax+u$ have constant interior total strain $E_1$. Then $\mathbb C=\mathbb C_0$ and $\sigma^*=(\mathbb C_0-\mathbb C_1):E_1$. With invertible contrast and constant $\varepsilon_{\rm in}=\nabla^s u|_\Omega$, take $E_1=(\mathbb C_0-\mathbb C_1)^{-1}:\sigma^*$ and $A=E_1-\varepsilon_{\rm in}$ for the reverse construction. If $A=0$, coercivity and uniqueness would give $w=0$, contradicting $\sigma^*\ne0$. For isotropic invertible contrast the spectral multiplicities of $\sigma^*$ agree with those of $E_1$. They need not agree with the remote strain $A$. Retain the material and domain assumptions of each cited theorem.
