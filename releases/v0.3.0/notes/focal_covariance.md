> **Release v0.3.0 note.** Internal note: confocal averaging for a covariance ellipsoid.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# Comparison with the moment ellipsoid by confocal averaging

26 December 2026. This gives an additional sufficient geometric condition for $c\le0$, with arbitrary response tilt. Its proof is independent of the long vertical-envelope estimates. It is not an assertion that the condition always holds.

## Statement

Let $V_0=|\Omega|$, put the volume centroid at the origin and write $I=J/V_0$ for the volume covariance. Let $T=5I$, $\lambda=\lambda_{\min}(T)$, and denote the identity matrix by $\mathrm{Id}$. Define the closed, possibly degenerate disk
$$
 \mathcal F_T=(T-\lambda\,\mathrm{Id})^{1/2}\overline{B_1}.
$$
For the polynomial conditions of [the project](equivalent_formulation.md) with $c\le0$, the following implication holds:
$$
 \mathcal F_T\subseteq\overline\Omega
 \quad\Longrightarrow\quad
 \Omega=T^{1/2}B_1.
$$
Here the disk can be a segment or a point. In particular it lies strictly inside every reference ellipsoid with its own $T$. The result covers small boundary perturbations of each fixed ellipsoid for this sign of $c$, as long as the resulting sets still contain that moving disk.

## Positive kernel and obstacle

Write $\mu=\chi_\Omega/V_0$ and use the convolution $W=-K$. In Fourier variables its symbol is
$$
 \frac{\theta_3^2-c}{|\xi|^2},\qquad \theta=\xi/|\xi|.
$$
The corresponding energy $\langle\eta,W\eta\rangle$ is strictly positive for nonzero bounded compactly supported real densities when $c\le0$. Indeed the Fourier integral is finite by boundedness at low frequency and Plancherel at high frequency, and the symbol is strictly positive almost everywhere, including when $c=0$.

Write $K\chi_\Omega=Q$ in $\Omega$, with $Q$ one quadratic on all of space. Put $\Phi_\Omega=W\mu+Q/V_0$. This function is continuous and vanishes on $\overline\Omega$. Distributionally
$$
 V_0\Delta\Phi_\Omega=a-F_z-c(1-\chi_\Omega)\ge0 .\tag{1}
$$
The inequality uses the [vertical lemma](vertical_first_law.md). Only the trace equation and the first field condition have entered (1). A positive distributional Laplacian does not by itself imply pointwise nonnegativity outside.

For the ellipsoid $E=T^{1/2}B_1$ with probability density $\nu$, one has a stronger result $\Phi_E=W\nu+Q_E\ge0$ everywhere for a quadratic $Q_E$ with $\Phi_E=0$ on $\overline E$. To verify it directly, the probability density of the projection of $\nu$ onto $\theta$ is
$$
 A_\theta(p)=\frac{3}{4b_\theta}
               (1-p^2/b_\theta^2)_+,\qquad b_\theta=\sqrt{\theta^\top T\theta}.
$$
The Fourier slice formula gives
$$
 W\nu(x)=\frac1{8\pi^2}\int_{S^2}
  (\theta_3^2-c)\,A_\theta(\theta\cdot x)\,dS(\theta).
$$
For the constant, use the Fourier transform without a forward factor, integrate in polar coordinates, and merge opposite directions so the radial integral becomes half the one-dimensional inverse transform before the $(2\pi)^{-3}$ normalization. This inversion is absolutely convergent because the transforms of the displayed one-dimensional parabolic densities decay uniformly as $O((1+|\xi|)^{-2})$. Replacing the positive part by its argument gives a quadratic $-Q_E$ agreeing with $W\nu$ in $E$. Positivity of the angular weight yields the assertion. This elementary representation is related to the minimization theory for [anisotropic Coulomb energies](https://www.sciencedirect.com/science/article/pii/S0001870823004760). No minimizer classification or positivity outside the unknown domain is used here.

## Confocal averaging

For $-\lambda\le s\le0$ let $\nu_s$ be the pushforward of probability volume on $B_1$ by $(T+s\,\mathrm{Id})^{1/2}$. For smooth $\phi$ and $s>-\lambda$, write $T_s=T+s\,\mathrm{Id}$. Direct differentiation and integration by parts give
$$
 \frac d{ds}\int \phi\,d\nu_s
 =\tfrac12\int (T_s^{-1}x)\cdot\nabla\phi\,d\nu_s
 =\tfrac14\int(1-x^\top T_s^{-1}x)\Delta\phi\,d\nu_s .\tag{2}
$$
The boundary term vanishes. Thus for continuous subharmonic $\phi$ the average is nondecreasing, by local mollification on the compact region and continuity down to the singular probability measure at $s=-\lambda$. Under the containment hypothesis, (1)–(2) give
$$
 \int\Phi_\Omega\,d\nu\ge
 \int\Phi_\Omega\,d\nu_{-\lambda}=0 .
$$

## Equality

The probabilities $\mu,\nu$ have the same moments of all degrees up to two. By symmetry of the kernel,
$$
 \langle\mu-\nu,W(\mu-\nu)\rangle
 =-\int\Phi_\Omega\,d\nu-\int\Phi_E\,d\mu\le0 .
$$
Strict positivity forces $\mu=\nu$ and hence equality of the regular open sets. This also shows that for any nonellipsoid satisfying both field conditions with $c\le0$ the average of $\Phi_\Omega$ on the indicated focal disk must be strictly negative. One cannot assume a general domain contains its moment ellipsoid's focal disk. At $c>0$ both the subharmonicity argument and the angular sign used for $\Phi_E$ lose their direct justification.
