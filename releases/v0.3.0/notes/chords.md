> **Release v0.3.0 note.** Established internal derivation (26 December 2026); foundational for the chord deficit and the loading identity.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# Directional inertia, a chord deficit and a necessary angular identity

26 December 2026. This approach uses neither an aligned response nor a lift. It gives a useful global representation of an obstruction. A sign argument here recovers only the earlier outer loading range, unless a further inequality is proved.

Let the volume centroid be zero and $J=\int_\Omega x x^\top dx$. Use probability measure $d\omega$ on $\mathbb S^2$ and write $e=e_3$, $s=(n\cdot e)^2$, $q=n^\top J^{-1}n$. Define
$$
 H(n)=\int_\Omega\int_0^\infty r\chi_\Omega(x+r n)\,dr\,dx,\qquad
 \delta(n)=1-\tfrac12 q H(n).
$$
Here $H(n)$ is a scalar directional integral only in this note. The bound on the diameter and continuity of translation in $L^1$ give continuity by dominated convergence. It is even by translation.

**Chord bound.** For every direction $0\le\delta(n)<1$. Equality $\delta(n)=0$ holds exactly when almost every nonempty line section parallel to $n$ is an interval up to null sets and its midpoint lies on $n^\top J^{-1}x=0$. Here nonempty may be replaced by positive length.

Indeed write $x=y+tn$ with $y\perp n$, and $E_y=\{t:y+tn\in\Omega\}$, $L=|E_y|$. On each line consider the rank
$$
 R(t)=\tfrac12\int_{E_y}\operatorname{sgn}(t-u)\,du .
$$
On $E_y$ this pushes Lebesgue measure onto Lebesgue measure on $[-L/2,L/2]$ by the cumulative distribution function. Also
$$
 \int_{E_y}\int_{E_y\cap(t,\infty)}(u-t)\,du\,dt=2\int_{E_y} (t-m) R(t)\,dt
$$
for any $m$. The moment $\int_{E_y}(t-m)^2\,dt\ge L^3/12=\int_{E_y}R^2$ by filling the centered interval first. Thus
$$
 2\int_{E_y}(t-m)^2-2\int_{E_y}(t-m)R
 =\int_{E_y}(t-m-R)^2+\int_{E_y}((t-m)^2-R^2)\ge0 .
$$
Take $m=-n^\top J^{-1}y/q$ and integrate over $y$ to obtain $H(n)\le 2/q$ with the stated equality. Positivity of $H$ follows from any ball in $\Omega$.

**Tensor expression.** Write $B=\left(\int_\Omega \nabla N(x)x^\top dx\right)J^{-1}$ for the linear least-squares coefficient of the Newtonian field. Symmetrizing the kernel and using polar coordinates gives
$$
 B=\int_{\mathbb S^2} \frac{n n^\top J^{-1}}{q}(1-\delta(n))\,d\omega(n),\qquad
 1-\operatorname{tr}B=\int\delta\,d\omega.
$$
In detail, before multiplication by $J^{-1}$ the symmetrized integrand is $(x-y)(x-y)^\top/(8\pi|x-y|^3)$, whose angular contribution is $n n^\top H(n)/2$. If $F$ is affine with gradient $A$, then $A=B^\top e$. The ellipsoid with covariance axes proportional to $J^{1/2}$ has $\delta=0$ with its own inertia, and the prefactor $n n^\top J^{-1}/q$ is invariant under scalar multiplication of $J$. Calling its corresponding gradient $A_E$,
$$
 e^\top J(A_E-A)=\int_{\mathbb S^2} s\,\delta(n)/q\,d\omega(n)\ge0 .
$$
Equality forces $\delta=0$ everywhere by continuity. The chord characterization then shows that almost every line through the body parallel to any given $n$ is symmetric under reflection in the hyperplane $n^\top J^{-1}x=0$ along $n$. Applying $J^{-1/2}$ gives invariance a.e. under every Euclidean reflection. For a Lipschitz domain invariance a.e. implies equality of open sets by regular openness. A bounded nonempty rotation-invariant domain whose sections in every direction are intervals up to null sets is a ball (any missing positive-radius inner ball contradicts the interval condition, and a puncture is excluded by regular openness). Thus strict inequality holds unless the original domain is an ellipsoid.

**Loading identity.** Under the full polynomial conditions, $\nabla K-e F$ is affine with trace $-c$ in $\Omega$. Its kernel is the kernel of $\nabla N$ multiplied by $(1-2c-3s)/2$. The same angular computation taking the trace gives
$$
 \boxed{\int_{\mathbb S^2} (1-2c-3s)\,\delta(n)\,d\omega(n)=0.}
$$
Here $\int s\,d\omega=1/3$. In particular a nonellipsoidal solution would have $c=\frac12(1-3\int s\delta/\int\delta)$. This recovers the fixed-sign branch in [Song](song_v1.0.2.md) by a different averaging argument, with no enclosure needed. At the exceptional endpoints a set of directions of surface measure zero cannot carry a continuous nonzero deficit. For a hydrostatic or distinct spectrum one already has affine $\nabla N$ and trace one, so the same proof directly proves exact ellipsoidality without using an inverse-potential theorem.

**Open point.** The positive chord defect alone does not prescribe its weighted angular mean. For example, the first field can enforce interval sections in the axial direction while leaving the midpoints unconstrained. Even vanishing of $\delta$ in one direction would not by itself give the needed angular inequality.
