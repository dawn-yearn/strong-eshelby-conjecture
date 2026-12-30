# Affine envelope for a pair of lifted capacitary potentials

This argument uses only the two capacity conditions. It was derived without looking up earlier project proofs. It does not presently settle the two-horizontal-variable case. The explicit meridian regularity imposed here ensures pointwise boundary jets and smooth lifted boundaries.

Let $D$ be a bounded connected smooth open set in $\mathbb R^m$, let $l>0$ be smooth on $D$ and smoothly extend to $\bar D$ with $l=0$ and $\nabla l\ne0$ on its boundary. The common exterior of the lifts has $q=|Y|^2/2>l(x)$ over $D$ and all radii elsewhere. The meridian differential operator in radial dimension $k$ is
$$
L_k=\Delta_x+2q\partial_{qq}+k\partial_q.
$$
Take $k\ge2$, $m+k>2$, with $L_k W=L_{k+2} V=0$ outside, both functions tending to positive constants at infinity and both zero on the generating surface with exterior normal derivative $\psi=n_r/r$. Smoothness at $r=0$ means that each field gives a smooth radial field in its own dimension. Put
$$
F=-\nabla l,\qquad S=2l+|F|^2,\qquad p=1/S .
$$
On the graph $q=l(x)$ the outward normal of the body is $n=\psi (F,Y)$, $\psi=S^{-1/2}$, and $W_q=V_q=p$. In the original problem $m=2$, $k=3$, $l=h^2/2$. The letter $F$ here denotes a vector field, unrelated to the scalar function used in the shared-level lemma.

## Theorem

For any constant vectors $a,b\in\mathbb R^m$ and real $d$, the function
$$
f(x)=a\cdot F(x)+b\cdot x+d
$$
either is constant or takes both its maximum and minimum over $\bar D$ only on $\partial D$. At any maximizing rim point $F\cdot\nabla f>0$ and at any minimizing rim point $F\cdot\nabla f<0$, in the nonconstant case. In particular $(x,F(x))$ for each interior point lies in the relative interior of the convex hull of $(y,F(y))$ over the rim.

If $m=1$, this proves that $l$ is quadratic and the body is an ellipsoid. In all dimensions it proves the same if the given rim values of $F$ are affine in the rim coordinates. It also excludes every nonconstant component of $F$ that has a global affine support at an interior point, except when that component is affine.

## Proof

In the higher-dimensional exterior, all the following functions are harmonic:
$$
P=W_q,\qquad A_i=V_i,\qquad B_i=V_i+x_iP-W_i .
$$
Here subscripts $i$ are horizontal derivatives at fixed $q$. Indeed $(L_k W)_q=L_{k+2}W_q$, $L_{k+2}W_i=2P_i$, and $L_{k+2}(x_iP)=2P_i$. Their traces are $p,pF_i,p x_i$ respectively.

All decay at least as $R^{2-N}$, $N=m+k+2$ and $R=|(x,Y)|$. For clarity, in the lower dimension $W=W_\infty-C R^{4-N}+O(R^{3-N})$ with $C>0$ by positive capacity. Hence
$$
P=(N-4)C R^{2-N}+O(R^{1-N}),\qquad
W_i=(N-4)C x_i R^{2-N}+O(R^{2-N}).
$$
The angularly radial derivative divided by $r$ has this remainder uniformly up to $r=0$ by evenness in the radial variables and the derivative bounds on the ordinary exterior harmonic expansion. The leading terms cancel in $x_iP-W_i$. Positivity of $P$ follows by the maximum principle.

Write $G$ for one of $P,A_i,B_i$ and $f$ for its trace divided by $p$. Then
$$
-\partial_n G=\psi\big[\operatorname{div}_x(F p f)+k p f\big] . \tag{1}
$$
Here is a direct verification. For a meridian function $T$, with $T_0(x)=T(x,l(x))$, the normal derivative is $\partial_n T=\psi(F\cdot\nabla T_0+S T_q)$. If $L_j T=0$, $T_0=0$ and $T_q=p$ at the surface, then
$$
S T_{qq}=-2F\cdot\nabla p-(\operatorname{div}F+j)p .
$$
These formulas give (1) for $P$. For $T_i$ use $(T_i)_0=pF_i$, $(T_i)_q=p_i+F_iT_{qq}$, and $S\nabla p=-2p(DF-I)F$ from $F=-\nabla l$. This yields
$$
-\partial_n T_i=\psi[\operatorname{div}(FpF_i)+(j-2)pF_i].
$$
Apply it to $V_i$ with $j=k+2$ and to $W_i$ with $j=k$. The identity for $x_iP-W_i$ then follows from the product rule and $\partial_n x_i=\psi F_i$. This proves (1) also for $B_i$.

For $G=a\cdot A+b\cdot B+dP$, use the ratio $Z=G/P$, which has boundary trace $f$. Subtracting (1) for the denominator gives
$$
\partial_n Z=-\psi F\cdot\nabla f,\qquad
\nabla Z=(I-2n\otimes n)(\nabla f,0)\quad\text{on the surface}. \tag{2}
$$
The second formula follows because the tangential derivatives of $Z$ agree with those of $f(x)$. The ratio satisfies $\operatorname{div}(P^2\nabla Z)=0$ in the exterior. It cannot attain a strict extremum at infinity: after inversion about an interior point of the body, the two Kelvin transforms extend harmonically over the transformed infinity, with the transformed denominator strictly positive. Thus the ordinary maximum principles and the Hopf lemma apply, including at smooth rim points. At a boundary maximum of the trace a nonconstant $Z$ has $\partial_n Z<0$ in the direction pointing into the exterior, so $F\cdot\nabla f>0$. This precludes a maximum at an interior point of $D$. The minimum case follows by negation. The convex hull assertion follows from separation in the affine span.

For $m=1$, interpolate $F$ by the affine function matching it at the two endpoints. Both extrema of the difference on the rim are zero, which forces the difference to vanish throughout. The same componentwise argument proves the stated general affine-rim criterion. The boundedness and positivity argument at the end of note 02 then gives an ellipsoid.

## Limitation

For $m=2$ the convex hull of the rim graph can have higher dimension than that graph. As an abstract maximum principle, the conclusion alone cannot force every gradient field on a planar domain to be affine. For example a positive quadratic vanishing on a smooth oval can be perturbed by a small real harmonic cubic, taking the nearby positive component as the new domain. Every component of the new gradient is harmonic on this component, so the asserted extremum principle and the rim sign follow by the ordinary planar Hopf lemma. Such a perturbation is not asserted to have the pair of capacitary potentials. The full reflected derivative identity (2), the field equations or the extra horizontal condition must still be exploited.
