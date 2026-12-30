# Odd homogeneous perturbations and a sixth-order obstruction

30 December 2026. The argument also treats compatible
mixtures and all polynomial roofs of degree at most
three. It uses only the first row and the zonal
moment from [the even quartic proof](QUARTIC_SPHERE.md).

## Statement

Let a bounded component of $z^2<2S(p)$ contain the
origin, where, after a dilation,
$$
      2S(p)=1-Q_2(p)+\sum_{j=3}^n C_j(p)
$$
with homogeneous real polynomials of the indicated
degrees. Assume the following directional condition.
On each line through the origin one of the two
orientations $\theta\in S^1$ satisfies
$$
                        C_j(\theta)\ge0 \qquad(j\ge3).
$$
If $N_z=az$ inside the component, then all
$C_j$ vanish and the body is an ellipsoid.
In particular this excludes every single homogeneous
odd perturbation of arbitrary degree at a stationary
center, including any cubic roof by translating to a
positive interior maximum. It also covers arbitrary
cubic terms mixed with a nonnegative quartic form.
Even quartics with either sign and no cubic at the
stationary center are already treated separately.

## The enclosing surface

As in the even quartic proof write
$r=\omega_z^2,\ s=r/(1-r),\ Q=Q_2(\theta)+s$
and $w=\sqrt{1-r}\,d$ for distance $d$ on a ray.
Choose the orientation with nonnegative coefficients
and abbreviate $c_j=C_j(\theta)$. The polynomial on
the chosen half-line is
$$
                  1-Qw^2+\sum_{j\ge3}c_jw^j .
$$
Boundedness gives a first positive zero, in particular
$Q_2(\theta)>0$ by using $s=0$. Equivalently
$$
    Q\ge \inf_{\rho>0}
              \left(\rho^2+\sum_{j\ge3}c_j\rho^{2-j}\right).
$$
This inequality is strict for $s>0$. The function
in parentheses is strictly convex, with its largest
positive root at level $Q$ giving the reciprocal of
the first zero in $w$. That root varies continuously,
including at a double root. At a direction with all
$c_j=0$ this follows by the simple root near
$\sqrt Q$, which is on the increasing branch.

Use those first distances on **both** orientations of
each line, with the corresponding signs of the vertical
coordinate. The resulting closed radial surface is
continuous because $c_j=|C_j(\theta)|$, and the
distance tends to one at the vertical poles.
The original defining polynomial is nonpositive on
this surface, by the choice of signs. It bounds the
component containing zero.

## Counting two outer roots

For $s>0$ choose $\rho>0$ with
$\rho^2+\sum c_j\rho^{2-j}<Q$. Put
$$
        W(u)=u^2+\sum_{j\ge3}c_j u^{2-j},\qquad
        P(u)=u^{n-2}(W(u)-Q).
$$
On $|u|=\rho$ one has $|W(u)|<Q$, so exactly
$n-2$ zeros of $P$ are inside the circle.
Outside the circle there is one real root on each
half-line by the sign at $u=\pm\rho$ and the
behavior at infinity of $W$. These two roots
$u_\pm$ are therefore simple and are the signed
reciprocals of the first positive distances in $w$
on the two physical rays. Both radial intervals up to
those distances are in the component. There are no
other intervals in that component. Indeed the
enclosing surface lies at $w<1/\rho$ and the
count excludes any further zero before it.

The fourth powers of all roots of $P$ sum to
$2Q^2-4c_4$, where $c_4=0$ if $n<4$.
This is Newton's identity with zero sum of roots.
For the inner roots, the argument principle gives
$$
 \begin{split}
     \sum_{|u|<\rho,\ P(u)=0}u^4
       &=\frac1{2\pi i}\oint_{|u|=\rho}
                       u^4\frac{P'(u)}{P(u)}\,du\\
       &=4\sum_{k\ge1}\frac{[u^{-4}]W(u)^k}{k Q^k}.
 \end{split}
$$
The last equality follows by integrating the derivative
of $\log(1-W/Q)$ by parts and using its convergent
series. Zeros are counted with multiplicity.
Every coefficient $A_k=[u^{-4}]W^k$ is nonnegative.
If $c_j>0$ for any $j$, some $A_k>0$. For
example two factors $c_j u^{2-j}$ together with
$j-4$ factors $u^2$ work for $j\ge4$, and
four cubic factors work for $j=3$.

## Applying the sixth-order moment

For the physical squared inverse radii on the two rays,
$$
          X_+^2+X_-^2=(1-r)^2
            \left(2Q^2-4c_4-4\sum_{k\ge1}
                              \frac{A_k}{kQ^k}\right).
$$
In the integral against
$r^{-1/2}\mathsf P_6(\sqrt r)$ the first two
terms contribute zero because the prefactor makes
them polynomials of degree at most two in $r$.
The series can be integrated termwise. Its summands
before subtraction are nonnegative and after the
factor $(1-r)^2$ their sum is bounded by the first
two terms, uniformly bounded over directions and
$0<r<1$.

For every $k\ge1$,
$$
 \int_0^1 r^{-1/2}\mathsf P_6(\sqrt r)
                    (1-r)^2 Q^{-k}\,dr
  =-\frac{k(k+1)(k+2)}6\int_0^1
                  \frac{r^{5/2}}{1-r}Q^{-k-3}\,dr <0
$$
by the two derivative identities in the even quartic
proof. Thus each angular pair gives a nonnegative
sixth-order coefficient, positive wherever any
higher term is nonzero. The marked equation forces
the full angular integral to vanish, proving the
claim.
