> **Release v0.3.0 note.** Internal note: boundary flatness inputs.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# Flat boundary limits and regularity at nonzero loading parameter

26 December 2026. Candidate global regularity theorem within the project model, using the two potentials in the [normalization note](equivalent_formulation.md). This proof does not assume a smooth reference shape, symmetry, convexity, special topology or a small perturbation. It needs $c\ne0$. The conclusion is regularity, not the classification of bounded solutions.

## Statement

Let $\Omega$ be a bounded connected Lipschitz open set in dimension three. Suppose $F=N_z=A\cdot x+\beta$ and $K=H_{zz}-cN=Q$ in $\Omega$, where $Q$ is a quadratic polynomial and $c\ne0$. Then every limit obtained by rescaling the boundary at points of $\partial\Omega$ by radii tending to zero is a plane, after passing to a subsequence of the local Lipschitz graphs. Moreover
$$
 \boxed{\qquad\partial\Omega\text{ is }C^{1,\alpha}
                  \text{ for every }0<\alpha<1.\qquad} \tag{1}
$$
The argument for the first assertion classifies *unbounded global graph limits*. The argument for the second uses a linearization on a plane with a subquadratic growth bound. The two arguments use $c\ne0$ separately.

## 1. A sign lemma on global Lipschitz graphs

Suppose $B$ is one side of an entire Lipschitz graph, with $0\in\partial B$, and $w$ is a globally Lipschitz scalar function, zero on $\overline B$ and harmonic in the open complement. Then $w$ has one sign.

Here are details of the two-phase argument. At each radius the spherical set occupied by $B$ contains a cap of fixed positive area fraction $\eta$, by the interior cone. For the two nonzero traces $u=w_+$ and $v=w_-$ on a sphere use their spherical Rayleigh quotients $\lambda_\pm$ on the unit sphere. Let $\gamma_\pm$ be the positive roots of $\gamma(\gamma+1)=\lambda_\pm$. Then uniformly
$$
 \gamma_++\gamma_-\ge2+\varepsilon_\eta,\qquad \varepsilon_\eta>0. \tag{2}
$$
Indeed the Rayleigh quotient for a trace with positivity fraction $b$ is at least the first Dirichlet eigenvalue on a spherical cap of fraction $b$. One proof is by polarization. Maximize the integral of the function times the last coordinate among equimeasurable nonnegative $H^1$ functions with no greater Dirichlet energy. Compactness in $L^2$ gives a maximizer. Sorting each pair of points reflected across a plane through zero with the larger value on the side containing the north pole preserves equimeasurability and Dirichlet energy by the weak max/min rule. It increases the objective strictly if a reversed set of positive area is present. Hence the maximizer is the decreasing radial rearrangement about the pole. To see the last implication take two Lebesgue points at distinct heights and reflect one to the other. A strict reverse order would persist on positive measure in small reflected disks. The rearranged function extended by zero belongs to $H^1_0$ of its cap by the trace theorem. The cap comparison follows.

For two complementary caps the sum of the corresponding exponents is at least two by the [Friedland–Hayman inequality, as stated in Beck and Jerison, Theorem 1.1](https://arxiv.org/pdf/2102.00571#page=2), applied to the zero extensions of the positive first eigenfunctions with their homogeneous radial factors. The exponents decrease strictly as the cap area increases by the variational principle and interior positivity. They are continuous at every interior fraction, by change of variables between nearby smooth caps, and tend to infinity at fraction zero by compactness of the $H^1$ embedding into $L^2$. Since $b_++b_-\le1-\eta$, enlarging one cap and then using compactness proves (2).

For either trace let
$$
 I_u(r)=\int_{B_r}\frac{|\nabla u|^2}{|x|}\,dx.
$$
The distributional identity $\Delta(u^2)=2|\nabla u|^2$ holds by testing the harmonic equation where $u>0$ against a cutoff times $(u-\epsilon)_+$ and passing to the limit. Hence for almost every $r$
$$
 I_u(r)=r^{-1}\int_{\partial B_r}u\,u_r+
                    (2r^2)^{-1}\int_{\partial B_r}u^2 .
$$
The inner boundary terms vanish by Lipschitz continuity and $u(0)=0$. By $2\gamma u u_r/r\le u_r^2+\gamma^2 u^2/r^2$ and the angular Rayleigh quotient, $2\gamma I_u\le r I_u'$. If both signs occur, both energies are positive for all sufficiently large $r$ and both spherical traces are nonzero there by the maximum principle. Equation (2) gives $I_u(r)I_v(r)\gtrsim r^{4+2\varepsilon_\eta}$, whereas global Lipschitz continuity bounds it by $O(r^4)$. This proves the sign lemma.

A consequence used twice below is the following statement. Suppose $G$ is $C^1_{\rm loc}$ with globally bounded mean oscillation of its distributional Hessian, vanishes on $B$, and $\Delta G=\lambda\chi_{\rm ext}$ on the whole space with $\lambda\ne0$. Then $B$ is a half-space. Indeed $D^2G$ is zero inside and harmonic in the exterior. For an exterior point at distance $d$ to the graph, the ball of radius $2d$ about it contains a fixed fraction in $B$. The bounded mean oscillation estimate and the interior zero bound its mean absolute value there by a uniform constant. Apply the mean-value estimate on the ball of radius $d/2$ to bound $D^2G$ pointwise in the exterior. The distributional Hessian is locally integrable, so $\nabla G$ is globally Lipschitz. The sign lemma applies to every directional derivative. Two nonzero gradient values must lie on the same positive ray, since otherwise a linear functional would separate their signs. Thus $G$ depends on only one linear coordinate, and $\chi_{\rm ext}$ does also. Since both open sides are regular open sets, invariance of the indicators under perpendicular translations gives invariance of the open sides. A connected proper such set with connected complement side is a half-space.

## 2. Compactness and the limit fields

Use coordinates with $e=e_3$ vertical. Put $a=A\cdot e$, $V=A\cdot x+\beta-F$, $U=K-Q$. The [vertical lemma](vertical_first_law.md) and the trace of the interior equation give
$$
 V=U=\nabla U=0\ \text{on }\overline\Omega,\qquad
 V_z\ge|\nabla V|^2,\qquad
 \Delta V=-\partial_z\chi_\Omega,\qquad
 \Delta U=c(1-\chi_\Omega)-V_z . \tag{3}
$$
Here $V$ is globally Lipschitz. Both $D^2N$ and $D^2U$ have bounded mean oscillation on all of space. For a direct verification, each convolution entry before subtracting a constant is a bounded homogeneous degree-zero Fourier multiplier smooth on the unit sphere, with off-origin kernel of order $-3$ and gradient of order $-4$. For a ball split the indicator into its restriction to twice the ball and the remaining part. The $L^2$ multiplier bound controls the mean absolute value of the first output. The second output has oscillation bounded by the radius times the integral of $C|x|^{-4}$ outside that radius. This proves the asserted bound. We use the usual local $L^p$ consequence of the John–Nirenberg inequality for any finite $p$, with the mean on the ball fixed. Alternatively the same split uses the $L^p$ singular integral bound for these multipliers.

Fix arbitrary boundary points $x_k$ and radii $r_k\downarrow0$. In coordinates $x\mapsto x_k+r_k x$ the sets have a subsequential limit $B$ that is one side of an entire Lipschitz graph. This follows on fixed balls from a finite graph atlas and locally uniform convergence, with indicators converging almost everywhere. No alignment between the graph direction and $e$ is needed. Rescale $V$ by $1/r_k$ and $U$ by $1/r_k^2$. For $N$ use
$$
 N_k(x)=\frac{N(x_k+r_k x)-N(x_k)-r_k\nabla N(x_k)\cdot x}{r_k^2}
                       -\tfrac12 x^\top B_k x .
$$
Here $B_k$ is horizontal, symmetric and trace free. Choose it to be the traceless part of the horizontal Hessian block averaged on the rescaled body's portion of $B_1$. The uncorrected trace and the vertical column on that portion are $1$ and $A$, so the full corrected mean is bounded on this portion of uniformly positive measure. The Hessian of the rescaled $U$ is zero on the same portion. The oscillation estimates thus bound both Hessian means on $B_1$ and then every fixed larger ball, by comparison of averages. The local $L^p$ estimates, subtraction of the first jets at zero, and Sobolev compactness give convergence along a subsequence in $C^{1,\alpha}_{\rm loc}$ for the quadratic rescalings for each $\alpha<1$. The rescaled $V$ converges locally uniformly. Both limiting Hessians retain bounded mean oscillation, by weak local convergence and lower semicontinuity on every ball.

Keep the notation $V,U,N$ for the limits. They obey (3) with $\Omega$ replaced by $B$, and
$$
 \Delta N=\chi_B,\qquad N_z=A\cdot x-V. \tag{4}
$$
In (3) the gradient inequality passes to the limit by weak lower semicontinuity against nonnegative tests. All affine and quadratic jets just used are ordinary first jets of $C^1$ potentials and weak second derivatives, so no boundary second-derivative trace is being assumed.

## 3. Translation to a cylinder

The sign lemma applies to $V$. If $V=0$ everywhere then $\partial_z\chi_B=0$ and $U$ satisfies the half-space criterion at the end of Section 1. Otherwise reverse the vertical orientation and $V$ together if necessary to have $V\ge0$. As $V$ is harmonic off the graph and zero on the lower side $B$, it is subharmonic on all of space. For example use the submean inequality at its zero points and harmonicity locally at its positive points. Therefore $\partial_z\chi_B\le0$. This makes $B$ downward closed under vertical translations, first for indicators almost everywhere and then for the open set by regular openness.

Consider the increasing family $B+t e$, $t>0$. Its union $\mathcal C$ is a vertical cylinder over the open projection of $B$, possibly all of space. In the original global graph direction the translated functions have the same Lipschitz constant and are monotone. Either they diverge locally uniformly or they converge locally uniformly to a Lipschitz graph. In the latter case the union is exactly its open side.

The functions $V(x-te)$ tend locally uniformly to zero. Indeed integrating $V_z\ge|\nabla V|^2$ along a segment gives
$$
 V(p+h,z-\tau)\le V(p,z)+|h|^2/(4\tau)\qquad(\tau>0).
$$
One can first mollify, preserving the gradient inequality. Start at one fixed point in $B$ and use nonnegativity. Translate $U$ in the same way. A fixed ball in $B$ belongs to every translated body, and the translated field and its first derivatives vanish there. The preceding mean-oscillation argument gives a $C^1_{\rm loc}$ subsequential limit $U_*$ with Hessian of bounded mean oscillation and
$$
 U_*=0 \text{ in }\mathcal C,\qquad
 \Delta U_*=c(1-\chi_{\mathcal C}).
$$
If the cylinder is proper, Section 1 shows that it is a half-space. This step uses $c\ne0$.

Now translate $N$ by the same shifts, subtracting just an affine function to fix the first jet at a point of the fixed interior ball. There is no loss of control of the Hessian means there. Indeed in $B$ the Hessian is independent of height by (4), and every downward vertical segment from the ball stays inside. Thus the Hessian on the ball is unchanged by these translations. Compactness gives a global limit $N_*$ with Hessian of bounded mean oscillation and $\Delta N_*=\chi_{\mathcal C}$. If the cylinder is all of space subtract $|x|^2/6$. If it is a half-space $\{\ell(x)>0\}$ with unit linear gradient, subtract $(\ell_+)^2/2$. In either case the remainder is entire harmonic with Hessian of bounded mean oscillation. Each such harmonic Hessian entry is constant by the interior gradient estimate on arbitrarily large balls applied after subtraction of the ball average. Consequently $D^2 N_*$ is constant on $\mathcal C$.

The equality of the translated and original Hessians on every compact subset of $B$ now shows that $D^2 N$ is constant throughout $B$. Subtract the interior quadratic polynomial of $N$ on this connected set. The difference vanishes in $B$, has Laplacian $-\chi_{\rm ext}$ and Hessian of bounded mean oscillation. A last application of Section 1 proves that $B$ is a half-space.

## 4. A quantitative rescaling of the boundary graphs

Define
$$
 \beta(x,r)=r^{-1}\inf_{\text{planes }L\ni x}
                   \sup_{y\in\partial\Omega\cap B_r(x)}
                          \operatorname{dist}(y,L),\qquad
 \omega(r)=\sup_{x\in\partial\Omega,\ 0<s\le r}\beta(x,s).
$$
The preceding compactness and classification give $\omega(r)\to0$. In any of the fixed local graph charts the corresponding error of approximating the graph function by an affine function through its central value on a horizontal disk of radius $r$ is bounded by $C r\,\beta(x,Cr)$ at small scales. Indeed the disk lifts into the larger ball by the Lipschitz bound. The approximating plane there has a graph slope uniformly bounded in the chart, since otherwise the variation along its horizontal normal over the disk could not be canceled by the bounded vertical range. Taking the larger radius to be a fixed multiple of $r$ makes this argument uniform. The converse estimate with no enlargement follows simply by lifting the disk approximation.

Fix $0<\alpha<1$. Suppose $\omega(r)/r^\alpha$ is unbounded at zero. Choose $r_k\downarrow0$ with this ratio tending to infinity and at least half its supremum over $[r_k,r_0]$ for a fixed small $r_0$. Choose $s_k\le r_k$ and graph centers $x_k$ with $\epsilon_k=\beta(x_k,s_k)\ge\omega(r_k)/2$. Then $\epsilon_k\to0$ and for each fixed $C_0\ge1$
$$
 \omega(C_0 R s_k)\le C\epsilon_k\max(1,R^\alpha)
                 \quad(0<C_0 R s_k\le r_0). \tag{5}
$$
The constants may depend on $C_0$. This follows from the definition if $C_0 R s_k\le r_k$ and from the choice of $r_k$ otherwise.

Use a common chart direction after a subsequence. Translate and scale by $s_k$ about $x_k$, writing the boundary as $x_3=g_k(x')$ in the chart coordinates. The subscript 3 in this paragraph denotes the chart direction, independent of $e$. The domains are on the lower side of the graph. Choose an affine approximation $l_k$ through zero on the unit disk with uniform error at most $C\epsilon_k$. Its slopes stay bounded. Then
$$
 f_k=(g_k-l_k)/\epsilon_k
$$
is bounded on every fixed disk with bound $C R^{1+\alpha}$ on disks $R\ge1$ up to a sufficiently small fixed multiple of $1/s_k$. Indeed use (5) and the chart approximation on successively doubled disks. The slopes of two successive affine approximants differ by at most $C\epsilon_k R^\alpha$ at radius $R\ge1$ by comparison on the smaller disk. Summation gives the bound.

The functions $f_k$ are equicontinuous on fixed compact disks. At every point the affine approximation error on radii $\rho\le1$ is at most $C\rho$ after the normalization by $\epsilon_k$, by (5). Slopes at radius one are bounded on each compact disk by the preceding sup bound. Comparing slopes down a dyadic sequence gives the modulus $C_R\rho(1+|\log\rho|)$. Consequently $f_k$ tend locally uniformly along a subsequence to a continuous $f$ of growth $O((1+|p|)^{1+\alpha})$. This limit cannot be affine, since $f(0)=0$ and approximation by its linear part on the unit disk would contradict $\beta(x_k,s_k)=\epsilon_k$.

Let $H_k$ be the lower half-space for $l_k$, let $\Omega_k$ denote the rescaled domains and set $\mu_k=(\chi_{\Omega_k}-\chi_{H_k})/\epsilon_k$. With $l_k\to l$, the signed measures converge locally weakly to $f(x')\,dx'$ on the plane $x_3=l(x')$, by vertical integration. Also
$$
 |\mu_k|(B_R)\le C R^{3+\alpha}\qquad (R\ge1). \tag{6}
$$
Indeed the graph bound gives this estimate up to the chart cutoff. Beyond the cutoff use $C R^3/\epsilon_k$ and $\epsilon_k\gtrsim s_k^\alpha$. A fixed orthogonal change to coordinates $(p,z)$ on and normal to the limiting plane changes the limit density by a constant Jacobian and an invertible linear substitution. Denote it again by $f$. It remains nonaffine and has the same growth exponent.

## 5. The planar test

For the rest of the proof $z$ denotes the normal coordinate to the limiting plane and $e=(b,\tau)$ the actual loading axis in these coordinates. On every compact subset of $z<0$ the limit measure $\mu=f(p)\delta_0(z)$ satisfies
$$
 \partial_z^2\partial_e\Delta^{-1}\mu=0,\qquad
 \partial_z^3(\partial_{ee}\Delta^{-2}-c\Delta^{-1})\mu=0 . \tag{7}
$$
Use the indicated derivatives of the fundamental kernels directly. They are smooth off zero, homogeneous of degree $-4$. On the rescaled bodies both expressions vanish inside by the two original conditions. The same is true for a uniform half-space. For the latter assertion each is a derivative of a degree-zero multiplier applied to the half-space. Moving one derivative to the source gives a uniform plane density times a constant, and the remaining degree-zero kernel integrates to zero on a parallel plane at nonzero distance. For example for the second Newtonian derivatives and fourth biharmonic derivatives, terms with a tangential derivative integrate to zero by decay after integration by parts. For pure normal derivatives use $\Delta N=\delta_0$ and $\Delta H=N$ for the fundamental kernels to reduce to these tangential terms off the source. Moving the derivative can also be done in distributions with a large cutoff, with error $O(R^{-1})$ from the outer shell. Thus on a fixed interior compact set, for large $k$ the local singular terms cancel because both indicators equal one nearby. The integral of the remaining kernel against $\mu_k$ converges locally by weak convergence and uniformly small tails $O(R^{\alpha-1})$ by (6) and dyadic summation. This proves (7).

Take the tangential Fourier transform on any fixed negative slice. At a nonzero frequency $\xi$, write $\lambda=|\xi|$. The transforms of the two fundamental kernels are
$$
 -e^{\lambda z}/(2\lambda),\qquad
 (1-\lambda z)e^{\lambda z}/(4\lambda^3),
$$
respectively, by the one-dimensional equations for $\partial_{zz}-\lambda^2$ and its square. Only multipliers off $\xi=0$ are used. This calculation is valid for the growing density by pairing with Schwartz tests whose transforms have compact support away from zero. The differentiated kernels have a finite absolute moment of order $1+\alpha$ on each such slice, justifying the convolution pairing, and their products with the frequency cutoffs are smooth compactly supported functions.

The first symbol in (7) is $-\lambda(i b\cdot\xi+\tau\lambda)e^{\lambda z}/2$. It has no zeros away from the origin unless $\tau=0$ and $b\cdot\xi=0$. At any such point the second symbol is $c\lambda^2 e^{\lambda z}/2$, nonzero by hypothesis. Hence the tempered distribution $\widehat f$ is supported at zero. It follows that $f$ is a polynomial, necessarily affine by the growth bound. This is the desired contradiction.

Therefore $\omega(r)\le C_\alpha r^\alpha$. In the local charts the slopes of the successive affine approximants now form uniformly converging geometric sums. Their limits are the derivatives of the graph functions by the $O(r^{1+\alpha})$ errors. Comparing the approximants at two points on overlapping disks of radii twice their separation gives the $\alpha$-Hölder bound on the derivatives. This proves (1).

## Limits of the proof

When $c=0$ the cylinder equation in Section 3 can vanish identically. Also the two symbols in Section 5 have a common characteristic set when the loading axis is tangent to the plane. Thus both obstructions remain in that case. Even for $c\ne0$, the regularity conclusion does not make bounded solutions invariant under any rotation or force their planar projections to be ellipses.
