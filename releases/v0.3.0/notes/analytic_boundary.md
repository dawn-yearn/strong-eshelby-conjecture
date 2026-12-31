> **Release v0.3.0 note.** Internal note: analytic boundary regularity inputs.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# Analytic boundary and nondegenerate vertical folds

26 December 2026. This note continues the [global flatness proof](boundary_flatness.md). Under the original assumptions and $c\ne0$, the boundary is real analytic. The squared half-length and the midpoint of a vertical section are analytic up to the boundary of the planar projection. In particular the smooth graph assumptions in the aligned lifting calculations follow for this range of parameters. This does not establish the ellipsoid conclusion.

## 1. A local analytic equation

Use $0<\alpha<\beta<1$ and the $C^{1,\beta}$ regularity from the flatness proof. Write $e$ for the fixed loading axis, $W=\nabla N$, $B=\nabla H_{ee}$, and $\chi=\chi_\Omega$. On the original body
$$
 W\cdot e=A\cdot x+\beta_0,\qquad B-cW=\nabla Q .
$$
Choose one small boundary chart with coordinates $(p,s)$, $\Omega$ locally below the graph $s=g(p)$. The last chart direction need not be $e$. Let $D$ be a disk compactly inside the chart base, and $X$ the Banach space of $C^{1,\alpha}(\mathbb R^2)$ functions supported in $\overline D$. Choose a smooth horizontal cutoff $\xi$ compactly supported in $D$ and equal to one near its center. Shrinking the disk if necessary, take a smooth vertical cutoff $\eta$ equal to one near all the corresponding graph heights, with the varying part of the map below confined to the chart. For small $v\in\mathbb R^2$, $h\in X$ set
$$
 \phi(p,s)=(p,s)+\eta(s)(\xi(p)v,h(p)).
$$
This is a global $C^{1,\alpha}$ diffeomorphism by the small Lipschitz norm of its perturbation. Use a superscript $\phi$ on fields to denote solving on $\phi(\Omega)$ and composing with $\phi$. The map
$$
 \mathcal G(v,h)=
 (e\cdot W^\phi-A\cdot\phi-\beta_0,\ B^\phi-cW^\phi-\nabla Q(\phi))
                \big|_{\overline\Omega} \tag{1}
$$
is real analytic from a neighborhood of zero into $C^{1,\alpha}(\overline\Omega)^4$. Here and below the norm includes the ordinary supremum norm and the supremum and Hölder norms of the first derivatives. This analyticity concerns the variables of deformation. The original chart is only assumed $C^{1,\beta}$ at this point.

We give the operator argument for the assertion. Denote by $Z$ the space of fields on $\mathbb R^3$ in $L^2$ and separately bounded $C^\alpha$ up to the two sides of the boundary. The whole-space operator $\Gamma=\nabla\Delta^{-1}\operatorname{div}$ acts boundedly on $Z$. The proof uses only the even homogeneous kernel of degree $-3$ with zero spherical mean, plus a constant multiple of the identity. We include details for the boundary.

* For the indicator, all radially truncated singular integrals are uniformly bounded. Near a point $x$ at distance $\delta$ from the boundary, compare to a tangent half-space at a nearest point. Below $\delta$ the full annuli contribute zero on either region. In an annulus of radii $r,2r$ for $\delta\le r$ small, the discrepancy has volume $O(r^{3+\beta})$ by the fixed graph estimates. The tangent half-space itself differs in angular area fraction by $O(\delta/r)$ from a centered hemisphere, whose mean is zero by evenness. The dyadic sums are bounded, also with a partial outer or inner annulus. Large distances are harmless by boundedness of the body. On each open side the gradient of the indicator output is bounded by $C(1+\delta^{\beta-1})$. For this estimate the derivative of the half-space output vanishes, and the same comparison uses the kernel of degree $-4$. The vanishing follows by integration in tangential coordinates, as in Section 5 of the flatness proof. This gradient estimate implies a $C^\beta$ bound on each side. In a graph chart connect two nearby points by first moving in the chart direction into their side by a sufficiently large constant times their separation, then crossing along a segment and returning. The distance to the graph on each inward leg is bounded below by a constant times the distance traveled, and on the crossing by a constant times the separation. Integration gives the claim.
* For $\chi f$ with a global bounded $C^\alpha$ extension $f$, write the output as $f(x)\Gamma\chi(x)$ and the integral with factor $f(y)-f(x)$. The latter is absolutely convergent locally. To compare two points a distance $r$ apart, the parts within $3r$ cost $O(r^\alpha)$ by the Hölder bound. On the rest the kernel difference costs at most a constant times $r\int_{2r}^\infty s^{\alpha-2}ds$. The remaining constant difference of $f$ multiplies a uniformly bounded truncated indicator integral (moving the center of the truncation by at most $r$ costs a bounded annular term). This proves the estimate. For a general element of $Z$, extend the exterior restriction across the bounded body as a bounded $C^\alpha$ function and subtract it, leaving the preceding indicator case after a second extension. Such extensions follow from the infimum extension formula with distance $|x-y|^\alpha$, componentwise and truncated to the original range. The global $C^\alpha\cap L^2$ case follows by the same difference estimate with annular cancellation and the $L^2$ far bound. The $L^2$ operator bound itself is immediate by Fourier transformation.

Write $J=D\phi$ and $G=(\det J)J^{-1}J^{-T}$. The pulled-back scalar equation for $\Delta u=\operatorname{div} f$ has the gradient form
$$
 \nabla(u\circ\phi)=
 \Gamma\big((\det J)J^{-1}(f\circ\phi)+(I-G)\nabla(u\circ\phi)\big) .
$$
This is a small bounded perturbation on $Z$, with inverse given by a norm-convergent Neumann series analytic in $(v,h)$. The coefficients depend analytically by the elementary Banach algebra operations in bounded $C^\alpha$. For $W_i$ the pulled-back source is $e_i\chi$. For $B_i$ use $\Delta B_i=\operatorname{div}(e\,\partial_e W_i)$, whose pulled-back source uses $J^{-T}\nabla W_i^\phi$. These are the finite-energy solutions by uniqueness and the $L^2$ gradient bound. Recovery of the functions from their gradients in the energy space is bounded into $C^{1,\alpha}(\overline\Omega)$ for these gradients, by the whole-space Sobolev inequality and local bounds on the gradient (or the global Lipschitz bound for a function with bounded weak gradient). This proves (1).

## 2. The displacement derivative has a lower bound

Let $T=\mathcal G_h(0,0)$. We claim that
$$
 \|h\|_{C^{1,\alpha}}\le C\|Th\|_{C^{1,\alpha}(\overline\Omega)}
                    \qquad(h\in X). \tag{2}
$$
On the open interior, ordinary variation of a signed shell at fixed observation points gives
$$
 Th=\left(\partial_e \Delta^{-1}\mu_h,\
       \nabla(\partial_{ee}\Delta^{-2}-c\Delta^{-1})\mu_h\right),
 \qquad
 \mu_h=h(p)\,dp\ \text{on }(p,g(p)). \tag{3}
$$
Indeed the material derivative terms cancel with the polynomial terms in (1). There is no slope factor in $\mu_h$, because the displacement is measured vertically in chart coordinates. The same bounded derivative estimate from (1) holds for perturbations supported in a slightly larger disk compactly inside the chart.

The derivative is injective. If its first component is zero, that component is harmonic and hence zero on the entire complement of the compact supporting graph patch, which is connected. For instance any point off the patch can be joined to infinity by a vertical ray on the appropriate side, with a detour outside the disk to join the sides. The potential is locally integrable as a convolution with a locally integrable kernel, so is zero distributionally. Applying $\Delta$ gives $\partial_e\mu_h=0$, which forces a compactly supported measure to vanish.

Suppose (2) fails. Take $h_k$ with unit norm in $X$ and $Th_k\to0$ in the stated norm. By compact embedding and (3) any $C^1$ limit is zero, so pass to a subsequence converging to zero in $C^1$. There are points $p_k,q_k$ at distances $r_k\downarrow0$, tending to a common point of $\overline D$, with
$$
 |\nabla h_k(p_k)-\nabla h_k(q_k)|\ge c_0 r_k^\alpha,\qquad c_0>0.
$$
Here the functions are extended by zero, so allowing points outside the disk causes no problem. Subtract the first-order Taylor polynomial at $p_k$ times a fixed smooth cutoff equal to one in a neighborhood of $\overline D$ and supported in the larger chart disk. The modified functions $\tilde h_k$ still give $T\tilde h_k\to0$, by the bounded derivative on the larger patch and the vanishing affine coefficients. The rescalings
$$
 f_k(y)=r_k^{-1-\alpha}\tilde h_k(p_k+r_k y)
$$
have uniformly bounded gradient Hölder seminorm, zero first jet at zero and growth bounded by $C|y|^{1+\alpha}$. A subsequence converges in $C^1_{\rm loc}$ to a nonaffine function $f$, since the two gradient values at distance one remain separated.

About $x_k=(p_k,g(p_k))$, rescale $\mu_{\tilde h_k}$ by the radii $r_k$ and divide the masses by $r_k^{3+\alpha}$. The resulting signed measures converge locally to the density $f$ in chart base coordinates on the limiting tangent plane and have variation on $B_R$ at most $C R^{3+\alpha}$ for $R\ge1$. The graph area factor is handled by (3). After a fixed rotation the limit density acquires a nonsingular linear substitution and a nonzero constant factor. By the same differentiated kernels of degree $-4$ as in the flatness proof, the second derivatives of the fields (3) on the scaled domains, multiplied by $r_k^{1-\alpha}$, converge on compact subsets of the lower half-space to those of the plane layer. The tail bound is $O(R^{\alpha-1})$. These limits are zero in distributions. Indeed the first derivatives on a fixed compact subset, after subtracting their value at one point of that subset and dividing by $r_k^\alpha$, converge uniformly to zero by $T\tilde h_k\to0$ in $C^{1,\alpha}$. Differentiation in scaled coordinates gives the claim.

In particular this limit satisfies equation (7) of the [flatness proof](boundary_flatness.md). The two symbols have no common nonzero frequency because $c\ne0$. The limit density must be affine, a contradiction. This proves (2). The argument uses the equations on the whole interior, so no boundary jump convention enters.

## 3. Local translation as an analytic parameter

An analytic equation $G(v,h)=0$ with the lower bound (2) makes any continuous nearby solution $h=h(v)$ through zero analytic. Surjectivity of $G_h$ is unnecessary here. We give the elementary argument. By continuity, on a sufficiently small convex neighborhood the difference from the fixed derivative $T$ has norm less than half the lower bound. This gives a uniform lower bound for differences in $h$ at fixed $v$ by integration along the segment. It implies local Lipschitz dependence of a solution on $v$ by the bounded $v$ derivative. At each point the difference quotients then satisfy the differentiated equation up to an error tending to zero. Since $G_h$ is bounded below, its range is closed and the quotients converge to the unique preimages of $-G_v$ in the coordinate directions. The derivatives depend continuously on $v$ by the same estimate at nearby points. Repeating the difference quotient argument on $G_h\,\partial_i h=-G_i$ gives smoothness by induction.

For convergence of the Taylor series, expand $G$ at zero, writing
$$
 G(v,h)=T h+L v+\sum_{j\ge2} B_j[(v,h)^j],\qquad
 \|B_j\|\le C R^{-j}.
$$
Such bounds follow from a convergent analytic power series, using polarization and decreasing $R$ if necessary. If $\|T h\|\ge b\|h\|$, the formal Taylor coefficients of the actual smooth solution along each unit parameter direction are majorized in norm by the nonnegative scalar coefficients of
$$
 w=b^{-1}\left(\|L\|t+C\sum_{j\ge2}((t+w)/R)^j\right).
$$
This scalar solution is analytic at zero by the one-dimensional implicit function theorem, and the coefficient inequalities follow inductively because the sums start at order two. The radius is uniform over directions. Hence the homogeneous Taylor series converges near zero and solves $G=0$ there by substitution. Uniqueness from the lower bound on differences identifies it with the actual solution.

Apply this to (1) with
$$
 h_v(p)=g(p+\xi(p)v)-g(p).
$$
For small $v$ this belongs to $X$ and is continuous in $C^{1,\alpha}$ since $g$ is $C^{1,\beta}$ with $\beta>\alpha$ (use the uniform stronger Hölder bound and interpolation). The map $\phi$ now sends the boundary onto itself and preserves the open body. In the chart it simply reparametrizes the graph, and it is the identity off the chart. Therefore $\mathcal G(v,h_v)=0$. Evaluation at a point where $\xi=1$ is bounded linear on $X$, so $g(p+v)$ is analytic in $v$. Varying the chart proves real analyticity of the whole boundary.

## 4. The projection and vertical tangencies

Set $V=A\cdot x+\beta_0-F$ and let $n$ point from the body into the exterior. With the now smooth boundary the harmonic exterior field $V$ has smooth one-sided derivatives up to the boundary by local Dirichlet regularity. Its trace is zero and its exterior normal derivative is $n\cdot e=n_e$ by $\Delta V=-\partial_e\chi$. Hence $\nabla V=n_e n$ and $V_e=n_e^2$ on the exterior side. In the open exterior $V_e$ is positive and harmonic by the vertical lemma. At any tangency $n_e=0$, the Hopf lemma gives
$$
 0<\partial_n V_e=n\cdot\partial_e(\nabla V)
                   =\partial_e n_e
$$
where the last derivative is taken on the boundary since $e$ is tangent. The normal curvature in the vertical tangent direction is therefore strictly positive with this convention.

In coordinates at such a point write the boundary as $x_n=G(y,z)$, with $z$ the vertical variable, $x_n$ along the outward normal at the point, and the body locally given by $x_n<G$. Then $G_{zz}<0$ there. The vertical line through the tangency meets the closed body only at that point locally, and thus globally by the interval property for closed sections in the vertical lemma. Compactness excludes other sheets near that projected point. Conversely each boundary point of the planar projection must lift to a tangency, since otherwise an open horizontal neighborhood projects from the body. Thus the rim is a regular analytic curve locally defined by $x_n=G(y,z_*(y))$ where $G_z(y,z_*)=0$. There is no vertical wall or extra tangency over the open projection.

Inside the projection the two endpoints are analytic by transversality. Near the rim, factor
$$
 G(y,z_*(y))-G(y,z)=(z-z_*(y))^2 a(y,z),\qquad a>0
$$
with analytic $a$. The change of variable $(z-z_*)\sqrt a$ has an analytic inverse. Evaluating the inverse at the two signed square roots of $G(y,z_*)-x_n$ proves that the midpoint and the squared half-length extend analytically across the rim, with the latter vanishing to first order. Under alignment the midpoint vanishes after centering. These facts justify smooth lifted graphs in that setting, including the behavior at radius zero.

The two nondegeneracy arguments for $c\ne0$ have not been replaced at $c=0$. No inference of planar convexity or a quadratic graph follows from analyticity alone.
