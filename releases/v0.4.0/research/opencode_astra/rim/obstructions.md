# Which parts of the source condition matter?

1 January 2027. Use the conventions in verification (working reference not included: research/opencode_astra/rim/verification.md). Two ways of weakening the problem give rigorous failures of the proposed deduction. The first keeps exact laws in a core and changes the source outside. The second keeps the single body as the entire source and linearizes both equations. Neither construction is a counterexample to [the physical question](../../../GOAL.md).

## 1. Local transmission for an arbitrary analytic interface

Write $N[f]=-1/(4\pi|\cdot|)*f$, $H[f]=-|\cdot|/(8\pi)*f$. Let $N_0,H_0$ be the interior polynomials of the unit ball, extended to space:
$$
 N_0=|x|^2/6-1/2,\qquad H_0=|x|^4/120-|x|^2/12-1/8 .
$$
These follow by radial integration with the values at zero. Thus $\Delta H_0=N_0$, $\Delta N_0=1$, and both interior laws hold for every $c$.

On any regular analytic surface patch prescribe $N^+,\partial_n N^+$ from $N_0,\partial_n N_0$ and solve $\Delta N^+=0$ by Cauchy–Kowalevski. Next prescribe $H^+,\partial_n H^+$ from $H_0,\partial_n H_0$ and solve $\Delta H^+=N^+$. Glue the interior polynomials to these exterior fields. Matching the two first jets gives $\Delta H=N$, $\Delta N=\chi$ locally in distributions, with no surface charges. In particular both measured laws and all their transmission consequences hold. The fields come from a single local biharmonic primitive. This construction allows every graph cubic.

For example use the component about zero bounded by the near-unit-sphere sheet
$$
      (|x|^2-1)/2+\epsilon(3x_3 x_2^2+x_2^3)=0.                   \tag{1}
$$
For small nonzero $\epsilon$ this sheet is compact, analytic and strictly convex by the radial implicit function theorem and $C^2$ convergence. At $(1,0,0)$ it has $S=I$, $t=0$ and the restricted cubic has only the 122 and 222 coefficients, both nonzero, in the tangent basis $(-e_3,e_2)$. The graph cubic has the same quotient by $S$ times linear. At $-1<c<1/2$, $c\ne0$, both scalar derivatives are nonzero there by the rim matrix. For $c=0$ the divided rows have nonzero values there, so both original derivatives are nonzero at nearby transverse points. On this connected analytic surface no common open zero patch is possible. The strict local exterior inequality $V_e>|\nabla V|^2$ also holds in a collar: its difference vanishes on the surface and has normal derivative $\mathrm{II}[e-tn,e-tn]+t^2\operatorname{tr}\mathrm{II}>0$ by the Taylor table.

## 2. Realization by the actual volume kernels with extra material

One can impose the whole-space convolution convention for **both** kernels simultaneously, and even use a bounded open set of density one. The price is additional material separated from the tested core, on which the laws are not imposed.

Let $\Omega_\epsilon$ be the core in (1). The Cauchy solutions of §1 are available in a common collar for all sufficiently small $|\epsilon|$. Indeed flatten the analytic family in each chart, treating $\epsilon$ as an additional tangential variable in the analytic Cauchy problem. The coefficient of the second transverse derivative stays nonzero. Uniqueness gives agreement of germs on overlaps, and compactness gives a uniform tubular neighborhood after shrinking. At zero parameter the exterior fields there agree with the exterior ball potentials. On a closed spherical annulus $1<r_1\le|x|\le r_2$ within the collar the difference of exterior $H$ fields is $O(|\epsilon|)$ in $C^4$. The annulus stays strictly outside every core. Choose the radii sufficiently close to 1 that the entire intervening exterior up to $r_2$ is covered as well.

Keep the glued $H$ up to $r_1$. Across $A=\{r_1<|x|<r_2\}$ cut it off to the exterior ball potential by a fixed smooth radial cutoff constant near the two endpoints, keeping that ball potential outside. The result $\widetilde H$ satisfies
$$
     \Delta^2\widetilde H=1_{\Omega_\epsilon}+\sigma,\quad
     \sigma\in C_c^\infty(A),\qquad \|\sigma\|_\infty\le C|\epsilon| .
$$
This is exactly the convolution $H[1_{\Omega_\epsilon}+\sigma]$: its difference from the ball potential is compactly supported, so convolving the bilaplacian of the difference with the fundamental solution returns the difference, by distributional differentiation. Applying $\Delta$ gives the correct $N$ as well.

For small $\epsilon\ne0$ add a constant density $\delta=2(C+1)|\epsilon|$ on $A$. Now $\rho=\delta+\sigma$ satisfies $\eta\le\rho\le 1-\eta$ there for some $\eta>0$. On the inner ball this radial addition changes $N$ by a constant and $H$ by a constant plus a multiple of $|x|^2$, by regularity and the radial Poisson equations. It preserves the two laws, and changes neither tensor nor either derivative. Even the mass of extra material is $O(|\epsilon|)$.

**Replacing the density by an indicator.** Let $\mathcal B$ be the space of real $L^1(A)$ functions biharmonic in distributions there. Take $\psi(x)=|x|^4$. Minimize
$$
      \int_A \big((\psi-g)_+-\rho(\psi-g)\big)\,dx,
                       \qquad g\in\mathcal B .                   \tag{2}
$$
The integrand dominates $\eta|\psi-g|$, giving an $L^1$ bound. Interior estimates for biharmonic functions give compactness in $C^k$ on compact subsets for every finite $k$ (equivalently localize with a smooth cutoff and transfer all derivatives of the commutator with $\Delta^2$ to the fundamental solution away from the receiver). A diagonal subsequence and Fatou give an integrable minimizer. The function $\psi-g$ is real analytic and cannot vanish identically since $\Delta^2\psi=120$. Its zero set is null. Differentiating (2) in every direction $h\in\mathcal B$ is justified by domination by $|h|$, and gives
$$
       B=\{x\in A:\psi(x)>g(x)\},\qquad
       \int_B h=\int_A \rho h\qquad (h\in\mathcal B).
$$
Thus $B$ is open and has strictly positive volume by $h=1$. For each receiver outside $\overline A$ the two volume kernels as functions of the source are integrable and biharmonic in $A$. The potentials of $1_{\Omega_\epsilon\cup B}$ therefore agree exactly with the preceding potentials throughout the inner ball and outside the outer sphere. All core face measurements are preserved. The same argument works for small jointly analytic perturbations of the sphere, with (1) used only to exhibit nonzero traces.

There is no assertion of Lipschitz regularity for $B$ or of the two laws on $B$. In fact the core collar cannot be joined to infinity through the open vacuum. Far away $N$ is the radial potential of the ball and the added constant annulus. Harmonic continuation through such a path would give equality with that radial field on the connected exterior collar. The continued radial field has gradient $(1+3\delta|A|/(4\pi))x/(3|x|^3)$, whereas the interior gradient on the entire core surface is $x/3$. Equality forces a constant boundary radius. Thus the extra material destroys the source-free continuation one needs to control. This is a limitation of local transmission and core-only tests.

## 3. With the correct single source, a first-order obstruction at every positive parameter in the rim range

This part uses the sectoral resonance also studied in the axial response calculation, §4 (working reference not included: research/20261228_disproof/elastic/contact3d/resonant/AXIAL_DUAL.md). We track the two individual quartic derivatives through that resonance.

For $b>0$ put $C_b=\operatorname{diag}(1,1,b)$ and $E=C_b B_1$. For integer $j\ge3$ let $f(p)=\operatorname{Re}(p_1+i p_2)^j$. Take the bounded near-ellipsoid component
$$
   (|p|^2+Z^2/b^2-1)/2-\epsilon f(p)<0 .                          \tag{3}
$$
It is strictly convex and analytic for small $\epsilon$. In normalized spherical coordinates its radius is $1+\epsilon f(\omega_h)+O(\epsilon^2)$. The source variation is the pushforward of $b f(\omega_h)dS(\omega)$ to $C_b\omega$. Both potentials below are those of the **same** varying body.

Use $s=\theta_3$, $d=1+(b^{-2}-1)s^2$, $p_* = b^{-2}s^2/d$. At $C_b y$ inside $E$ the variations of $(N,H_{ee})$ are
$$
      -\int_{S^2} (1,p_*)\, f(\theta_h) P_j(\theta\cdot y)\,
                              \frac{dS(\theta)}{4\pi d} .          \tag{4}
$$
Here $P_j$ is the Legendre polynomial. To check (4), the two kernels equal $-1/(8\pi^2)$ times the integrals of $(1,\eta_3^2)\delta(\eta\cdot x)$ over the unit sphere, by evaluating on the perpendicular circle. Change $\eta=C_b^{-1}\theta/\sqrt d$, with Jacobian $1/(bd^{3/2})$ and delta factor $\sqrt d$. The remaining circle integral on the source sphere is $2\pi f(\theta_h)P_j(\theta\cdot y)$ by the spherical harmonic mean formula. The same calculation with the filled ball replaces the circle average by the quadratic slab area $\pi(1-(\theta\cdot y)^2)$, proving both unperturbed laws.

Azimuthal integration kills all terms except the purely horizontal degree $j$ term of $P_j$. Thus $\dot N$ is a nonzero multiple of $f$ and $\dot H_{ee}=c_j(b)\dot N$, where
$$
   c_j(b)=\frac{\int_0^1 p_* (1-s^2)^j\,ds/d}
                   {\int_0^1 (1-s^2)^j\,ds/d} .                    \tag{5}
$$
It equals $1/(2j+3)$ at $b=1$. Integration of the derivative of $s(1-s^2)^{j+1}/d$ gives $2c_j=1-(2j+1)\mathbb E_b s^2$ in the denominator measure. Increasing $b^{-2}$ lowers this expectation strictly, by the strict negative covariance of $s^2$ and $-s^2/d$. As $b^{-2}\downarrow0$ use domination by $(1-s^2)^{j-1}$ in (5), giving $c_j\to0$. As $b^{-2}\uparrow\infty$ the denominator measure after normalization concentrates at zero (total integral at least of order $b$, tails $O(b^2)$). Hence for **each** $0<c<1/2$ and each $j$ there is a unique $b$ with $c_j(b)=c$. At that value $\dot F=\dot K=0$ throughout the reference interior.

**Why the moving exterior traces can be differentiated by the local formula.** Prescribe the interior polynomials $N_E^{\rm in}+\epsilon\dot N$, $H_E^{\rm in}+\epsilon\dot H$ in the Cauchy construction of §1; here polynomiality of the last two $H$ terms is dispensable. Indeed their second vertical derivatives are the polynomials from (4) and the filled ball. Since $\Delta H=N$ with polynomial $N$, the two integration functions of $p$ solve planar Poisson equations with polynomial right sides. They are analytic up to and across the equator in this example: by rotation invariance the ball term has order zero and the variation order $j$, and the homogeneous regular planar harmonic of each fixed order is a polynomial. The integration data can be taken at $Z=0$ on the whole horizontal disk. Thus the prescribed pair solves the correct interior Poisson system exactly, and obeys the two laws exactly at resonance. The local transmission fields have the same distributional sources as the true pair in a fixed collar, so the difference of the two $H$ fields is biharmonic there. At $\epsilon=0$ the difference is zero. Its difference quotient converges in distributions: for the true potentials by the ordinary signed shell derivative, for the local construction by analytic dependence on each side of the moving surface. Biharmonic interior regularity upgrades convergence to every fixed derivative on smaller compact sets, by the cutoff argument of §2. Its limit vanishes on the interior part by construction, hence everywhere in the collar. Applying $\Delta$ also handles $N$. This justifies using the graph formula for the **first variations** of the actual exterior derivatives, even though there is no exact path of two-law solutions asserted.

At a point of the reference spheroid put $u=(\cos\phi,\sin\phi)$, $j_0=(-\sin\phi,\cos\phi)$, $n=(z u,t)$ and use $g=(t u,-z)$ and $(j_0,0)$ in the tangent plane. Use real coefficients in formula (1) of the finite test (working reference not included: research/opencode_astra/rim/finite.md). For the defining function in (3) the reference quadratic restricted to the tangent plane has entries $A=t^2+z^2/b^2, B=0,D_*=1$, and the third differential is initially zero. Hence the quotient variation in this frame is
$$
       \dot H_*=(t+t^3/(3A))D^3f[u,u,u],\qquad
       \dot T_*=(1+3t^2/A)D^3f[u,u,j_0] .                        \tag{6}
$$
This uses $\Delta_p f=0$. Conversion to graph tensors divides by the nonzero length of the reference defining gradient, modulo products with the quadratic. Reflection $j_0\mapsto-j_0$ makes the first row odd, the second even, so at the diagonal reference quadratic they act separately on $T_*$ and $H_*$. Their coefficients are nonzero near the rim for $c\ne0$. The two derivatives on the right of (6) are proportional to $\cos(j\phi)$ and $-\sin(j\phi)$ respectively at positive horizontal radius. Both scalar measurements thus have **nonzero first variations on the same open set** near but off the rim. On the rim itself only the odd scalar has this property for this reflected deformation.

Consequently a regular first-order deduction of even one of these scalar identities from the linearized whole-body laws at all spheroids is impossible for each $0<c<1/2$. The confocal test (working reference not included: research/opencode_astra/rim/confocal.md) obstructs this very motion at second order. Stronger local isolation results already exist in the project; see common fields (working reference not included: research/20261226_resonance/COMMON_FIELDS.md) and the local synthesis (working reference not included: research/20261228_principal/local_all.md). Neither the resonance nor that local isolation decides the general patch question.
