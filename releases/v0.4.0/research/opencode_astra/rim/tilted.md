# Exterior tests for an arbitrary tilted comparison ellipsoid

1 January 2027. These are finite-amplitude necessary conditions for the [two original potential laws](../../../knowledge/EQUIVALENCE.md), based on the same exterior subtraction as in the spheroidal test (working reference not included: research/opencode_astra/rim/confocal.md). The reference axes and the direction of the first response can both be oblique. In this generality the radial factorization and sign in the spheroidal test are absent from the argument.

## 1. Statement and construction

Use $e=e_3$, $Z=e\cdot x$ and an arbitrary common origin. Fix $C$ symmetric positive definite and let $E=CB_1$. Write
$$
  C_t=(C^2+tI)^{1/2},\qquad E_t=C_t B_1,\qquad t>-\lambda_{\min}(C^2).
$$
Assume $\overline E_{t_0}\subset\Omega$ for some admissible $t_0<0$. Put $f=1_\Omega-1_E$. In particular $f$ vanishes on a whole neighborhood of $\overline E_{t_0}$. No restriction on the rest of the body is used besides the original hypotheses.

Let $\mathcal H_j$ be the real degree-$j$ spherical harmonics, $\Pi_j$ the corresponding orthogonal projection for area $d\omega$. For $Y\in\mathcal H_j$ consider the **negative** layer
$$
 h_Y(x)=-\frac1{4\pi}\int_{S^2}\frac{Y(\omega)}{|x-C\omega|}\,d\omega,
      \qquad x\text{ outside }E .
$$
Denote by $S_jY$ its trace at $C\omega$. This is an invertible map on $\mathcal H_j$. In what follows use the harmonic continuation of the **exterior** field through all $t> -\lambda_{\min}(C^2)$, including the portion of $E$ where $f\ne0$. The actual interior layer is used only in a jump calculation. The necessary facts about these operations are verified below.

Put $a(\omega)=e\cdot C\omega$, $u=e_1+i e_2$, $w=Cu$, $d=1-2c$. Evaluation of a spherical harmonic at the complex vector $w$ always means evaluation of its homogeneous harmonic polynomial. For $j\ge4$ and $Y\in\mathcal H_j$ form, for $l=j-1,j+1$,
$$
       K_l=S_l^{-1}\Pi_l(a S_jY),\qquad
       D_l=d\Pi_l(aY)-K_l .                                      \tag{1}
$$
Impose only the following homogeneous real-linear conditions, written as three complex equations:
$$
             Y(w)=0,\qquad D_{j-1}(w)=D_{j+1}(w)=0 .              \tag{2}
$$
**Result.** Every such $Y$ gives a biharmonic test
$$
           T_Y(x)=Z h_Y(x)-h_{K_{j-1}}(x)-h_{K_{j+1}}(x)
$$
with
$$
       T_Y|_{\partial E}=0,\qquad
       \boxed{\int f(x)T_Y(x)\,dx=0}.                            \tag{3}
$$
The integral runs over the symmetric difference with its indicated sign. There are at least $2j-5$ independent test functions for each $j\ge4$, with independent normal derivatives on $\partial E$. This includes at least five at $j=5$. Independence is as functions, with no assertion of independence of the information already encoded in the original potential laws.

## 2. Layer and continuation facts

For clarity, use the confocal separation calculation (working reference not included: research/20261226_bifurcation/aligned_lame.md), whose separation step is independent of the loading. After a simultaneous orthogonal change to principal coordinates let the eigenvalues of $C^2$ be $a_i$, let $p(t)=\det C_t$, $q_t=|C_t^{-1}\omega|^2$, and let $L_i$ generate rotations about axis $i$ on the sphere. At $x=C_t\omega$ harmonicity is equivalent to
$$
       4p(t)\partial_t(p(t)\partial_t h)
            =-\sum_i(a_i+t)L_i^2 h .                             \tag{4}
$$
Indeed the $t$ direction is normal with length $\sqrt{q_t}/2$, the volume factor is $p(t)q_t/2$, and the inverse angular metric is $C_t^{-2}-(C_t^{-2}\omega)^{\otimes2}/q_t$. Multiplying this last tensor by $p(t)^2 q_t$ gives the sum of the three rotation vector squares with weights $a_i+t$. Each rotation is divergence free. This also gives $\partial_n h\,dS=2p(t)\partial_t h\,d\omega$ on a level, with $n$ pointing out of $E_t$.

The operator $-\sum a_i L_i^2$ is symmetric and preserves each $\mathcal H_l$. Diagonalize it there. For each eigenvalue $\lambda$, the radial equation in degree $l$ has coefficient $\lambda+l(l+1)t\ge l(l+1)(\min a_i+t)$ on the right. Exterior harmonic extension of a degree-$j$ trace tending to zero at infinity stays in this degree: every other coefficient solves a scalar homogeneous equation with zero data at $0$ and infinity and is zero by the maximum principle (or integrate directly in degree zero). Its finitely many degree-$j$ coefficients continue by ODE to every admissible negative $t$.

The harmonic interior solution with the same trace also stays in degree $j$ on the confocal levels. First, the trace has a polynomial extension in $x$ of degree at most $j$. Correct its Laplacian by adding $(|C^{-1}x|^2-1)Q(x)$: the map from $Q$ to the Laplacian of this product is an endomorphism on degree $\le j-2$ with zero kernel by Dirichlet uniqueness. Choose the angular eigenbasis with definite coordinate parities, possible since the operator commutes with the three reflections. Each radial coefficient of the harmonic polynomial is polynomial in $t$ times $\prod_i(a_i+t)^{\epsilon_i/2}$ in its parity $\epsilon$. Therefore $p R R'\to0$ at the lower endpoint, including at a multiple minimum eigenvalue. Integrating (4) for a scalar coefficient $R$ against $R/p$ shows that zero data at $0$ imply zero everywhere in the interior interval.

Glue the two harmonic extensions of an arbitrary trace in $\mathcal H_j$. By (4) their exterior-minus-interior derivative jump times area is a density in $\mathcal H_j$ times $d\omega$. The glued function is its negative Newtonian layer by the distributional Laplacian and decay. The map from trace to density is injective by uniqueness of a decaying entire harmonic function, hence bijective in the same finite dimension. This proves the statements about $S_j$ and the continuation. It also allows (1) to be implemented using finite matrices. Both $a S_jY$ and $aY$ have just the two indicated degrees, by multiplication of a harmonic polynomial by a linear form and one Laplacian. Thus $T_Y$ has zero trace. Its Laplacian is $2\partial_e h_Y$ off the focal set.

## 3. Why six real constraints suffice

For a harmonic function $U$ on a neighborhood of $\overline E_{t_0}$ introduce
$$
       B(Y,U)=\int_{\partial E_{t_0}}(U\partial_n h_Y-h_Y\partial_n U)\,dS
$$
using the continued field. If $U=N[g]$ with bounded compactly supported $g$ zero near this closed core, Green's identity on its exterior gives $B(Y,U)=\int g h_Y$. If $U$ is an entire harmonic polynomial one may move the surface to $t=0$ and subtract the zero interior Green integral there. The derivative jump gives exactly
$$
                   B(Y,U)=\int_{S^2}Y(\omega)U(C\omega)\,d\omega . \tag{5}
$$
This second evaluation uses the polynomial continuation of $U$, even when the actual $N[g]$ is not harmonic up to the reference level. In particular $B(Y,U)$ kills harmonic polynomials of degree below $j$.

Now $N_f=N[f]$ and $M_f=N[Z f]=Z N_f-2(H[f])_e$ are harmonic near the core. Both laws hold there for each of $\Omega$ and $E$ with their own polynomials and the same $c$. For $E$ this follows by the slab integration in [obstructions, §3](obstructions.md) with $C$ in place of $C_b$; the angular weight changes but the slab is still quadratic. Thus on the core
$$
   N_f=P_2+U(p),\qquad M_f=P_3+d Z U(p)+V(p),                     \tag{6}
$$
where $p$ denotes horizontal position, $U,V$ are planar harmonic and the $P_i$ are harmonic polynomials of degrees at most $i$. Indeed $(N_f)_e$ is affine. Take a harmonic polynomial primitive by integrating it vertically and correcting the constant Laplacian by a horizontal quadratic. Next $(M_f)_e=dN_f+Z(N_f)_e-2K[f]$, so the same procedure applies after subtracting $d Z U$, now correcting a horizontal affine Laplacian. The planar functions are single valued on a neighborhood of the closed projected ellipse, since the common core can be enlarged slightly and has interval sections.

It follows that the integral in (3) equals
$$
           B(Y,V)+d B(Y,Z U)-\sum_{l=j\pm1}B(K_l,U).              \tag{7}
$$
All polynomial terms in (6) were killed, including when $j=4$. First take $U,V$ real planar harmonic polynomials. By (5) the expression is
$$
      \int_{S^2} \left[Y(\omega)V((C\omega)_h)
        +\big(D_{j-1}(\omega)+D_{j+1}(\omega)\big) U((C\omega)_h)\right]
                                    \,d\omega .                 \tag{8}
$$
The planar harmonic polynomials are spanned over the reals by the real and imaginary parts of $(u\cdot x)^n$. For $P\in\mathcal H_l$,
$$
       \int_{S^2} P(\omega)(w\cdot\omega)^n\,d\omega
           =\text{constant}_{n,l}\,P(w)(w\cdot w)^{(n-l)/2}
$$
when $n\ge l$ and $n-l$ is even, and the result is zero otherwise. Indeed even sphere moments are multiples of sums over pairings by polarization of $\int(v\cdot\omega)^{2m}$, and a contraction of two slots of the harmonic tensor is zero. The formula is bilinear over the complex numbers and also holds when $w\cdot w=0$ (a zeroth power is one). Hence (2) kills (8).

To pass to general $U,V$, replace them in (7) by $U(\tau p),V(\tau p)$, keeping $Z$ unchanged. For small $|\tau|$ their planar harmonic power series converge with first derivatives on the closed projected core, giving zero by the polynomial calculation. Expression (7) is real analytic in $\tau$ on a neighborhood of $[0,1]$ by compactness, convexity of the projected core about zero, and analyticity of $U,V$. Continuation gives zero at $1$. No value of these unknown functions outside the core is assumed.

## 4. Independence and second variation

The domain of (2) has real dimension $2j+1$, so the common kernel has dimension at least $2j-5$. The map $Y\mapsto\partial_n T_Y|_{\partial E}$ is injective even before these constraints. If that derivative vanishes, integration of $T_Y\Delta^2 T_Y$ by parts twice outside $E$ gives $\int |\Delta T_Y|^2=0$ by the two homogeneous boundary data. The far terms disappear: the layer of degree $l$ is $O(|x|^{-l-1})$ with corresponding derivative bounds by expansion at infinity and the vanishing of all lower polynomial moments. Hence $\partial_e h_Y=0$ there. Decay on each vertical exterior half-line gives $h_Y=0$, forcing $Y=0$ by invertibility of $S_j$.

In normalized radial coordinates define $W_Y(\omega)=\partial_\rho T_Y(\rho C\omega)|_{\rho=1}$. It is the normal derivative times the positive factor $1/|C^{-1}\omega|$. More explicitly, with $q_0=|C^{-1}\omega|^2$,
$$
         W_Y=\frac{2}{q_0}\,\partial_t T_Y(C_t\omega)|_{t=0},
               \qquad q_0 W_Y\in\mathcal H_{j-1}+\mathcal H_{j+1} .
$$
The first equality follows from the zero trace, the second by (4) and the product with $Z$. For a continuous radial velocity $h$ and radius $1+\epsilon h+o(\epsilon)$ uniformly, the signed integral in (3) equals
$$
       \frac{\epsilon^2\det C}{2}\int_{S^2} W_Y h^2\,d\omega+o(\epsilon^2).
$$
As a check, for **any** $Y$ of degree $j\ge4$, this coefficient vanishes on all velocities through degree two. Indeed if the varying body is an ellipsoid, the two differences $N_f,M_f$ are harmonic polynomials of degrees at most two and three on the core: $N$ and $H_{ee}$ are quadratic for each ellipsoid, and $H_e$ is cubic there by the same slab formula for a first derivative of the distance kernel (or the polynomial ellipsoid potential). For the latter point, $H_e$ has kernel $-Z/(8\pi|x|)$, so the factor $Z$ gives a linear receiver factor times slab area minus the first moment of the source slab; that first moment is its center times its area. Therefore (7) is zero with no constraints at all. Infinitesimal translations and variations of the quadratic defining matrix realize all velocities through degree two; polarization gives $W_Y\perp\mathcal P_4|_{S^2}$.

The test (3) is valid also for bodies that are not radial graphs. For an axial spheroid and zonal harmonics it recovers the fields of the factored test (working reference not included: research/opencode_astra/rim/confocal.md) up to normalization. For general $C$ the dimension count supplies no common sign for the angular integrals and does not imply the desired boundary identities. The interior confocal core is a genuine restriction on the reference ellipsoid; small interior balls always qualify.
