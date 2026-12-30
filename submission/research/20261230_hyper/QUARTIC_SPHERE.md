# A degree-six sign for an even quartic roof

30 December 2026. A single marked row suffices here.
Unlike the polynomial lifting argument,
this calculation allows a nonharmonic quartic part.

## Statement

Suppose a bounded connected component of
$$
        \{(p,z)\in\mathbb R^2\times\mathbb R:
                  z^2< 2S(p)\},\qquad
        2S(p)=A-Q_2(p)+P_4(p)
$$
contains the origin. Here $Q_2,P_4$ are homogeneous
of degrees two and four, respectively, with no sign
restriction. Suppose the interior Newtonian potential
of that component satisfies $N_z=az$. Then $P_4=0$
and the body is an ellipsoid. No convexity, constant
Laplacian, small amplitude or aspect bound is required.

In particular this covers every centrally symmetric
quartic roof with a positive center in the component.
Symmetry here refers to the physical roof, and expansion
at that center eliminates the odd terms. The qualification
on the center is automatic for a symmetric convex body.

## Proof

Dilate to $A=1$. Write a unit direction as
$$
      \omega=(\sqrt{1-r}\,\theta,\ \pm\sqrt r),\qquad
      r\in[0,1],\quad \theta\in S^1,\quad
      s=r/(1-r),\quad Q=s+Q_2(\theta),\quad C=P_4(\theta).
$$
Along a ray with $r<1$ the defining polynomial in the
distance $d$ is $1-Q(1-r)d^2+C(1-r)^2d^4$.
The component containing the origin ends at its first
positive root. Any further positive interval would extend
to infinity so cannot belong to that component. A double root in
the positive variable $(1-r)d^2$ would require
$C>0,\ Q=2\sqrt C$ and $r=0$, since otherwise
slightly decreasing $r$ gives an unbounded ray in the
component. At such a horizontal ray the roof would have
zero radial derivative. The integral argument below
uses no regularity at this possible tangency. One can
allow equality in the discriminant at $r=0$.

The squared inverse radius of this star body is therefore
$$
        X=(1-r)x(Q,C),\qquad
        x=\tfrac12\left(Q+\sqrt{Q^2-4C}\right).
$$
In particular the discriminant is strictly positive
at every $0<r<1$.

The homogeneous degree-six zonal moment is
$$
       0=\int_{S^1}\int_0^1 r^{-1/2}\,
                  {\mathsf P}_6(\sqrt r)\,X^2\,dr\,d\theta ,
                                                               \tag{1}
$$
with ${\mathsf P}_6$ the Legendre polynomial normalized
at one. To see this, subtract a concentric ball contained
in the body and expand the Newton kernel of the remaining
shell on the vertical axis near zero. Its order-six
coefficient is proportional to the integral of
$\mathsf P_6(\omega_z)$ times the radial primitive
$\int_\rho^{X^{-1/2}}d^{-5}\,dd=(\rho^{-4}-X^2)/4$
for the subtracted radius $\rho$. The constant term
in the primitive integrates to zero. The potential of
the ball is quadratic there, and the material law also
requires the full potential to be quadratic on this axis.

Use the two elementary identities
$$
 \begin{split}
   \partial_r^3[r^{5/2}(1-r)^3]
     &=-6r^{-1/2}\mathsf P_6(\sqrt r),\\
   \partial_r^3[(1-r)^2 x(Q,C)^2]
     &=(1-r)^{-4}\partial_Q^3(x^2).
 \end{split}
$$
Since $x^2=Qx-C$ and
$x_{QQ}=-2C(Q^2-4C)^{-3/2}$, the crucial term has
one sign,
$$
             \partial_Q^3(x^2)=
                24 C^2(Q^2-4C)^{-5/2}.
$$
Integrating (1) by parts three times at each fixed
$\theta$ thus gives
$$
      0=4\int_{S^1}\int_0^1
          \frac{r^{5/2}\, C^2}
               {(1-r)(Q^2-4C)^{5/2}}\,dr\,d\theta .
$$
The integrations have no endpoint terms. At $r=1$
use the smooth extension of $X$ from its formula.
At $r=0$ even a double root gives a bounded $X^2$
with first and second derivatives at worst
$O(r^{-1/2})$ and $O(r^{-3/2})$. Performing the
integration at each angle before integrating in
$\theta$ avoids any need for uniform lower bounds
on the discriminant. It follows that $C$ vanishes
everywhere. Boundedness now makes $Q_2$ positive
definite, as claimed.
