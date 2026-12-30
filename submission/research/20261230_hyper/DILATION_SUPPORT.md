# A single affine support of a dilation or translation speed

30 December 2026. This theorem uses both marked rows of
[the Legendre note](../20261230_principal/legendre.md).
It requires no convexity, simple connectivity, central symmetry,
or location assumption on the center of the dilation. It combines
the earlier reflected derivatives with a planar inference once
one scalar function is affine.

## Statement

Let $D\subset\mathbb R^2$ be bounded, smooth and connected, and
$S=h^2/2$ be smooth up to the rim, positive in $D$, zero with
nonzero gradient on the rim. Write $v=\nabla S$. For any
$c\in\mathbb R^2$ and $e\ne0$ set
$$
 G_c(y)=2S(y)-(y-c)\cdot v(y),\qquad V_e(y)=e\cdot v(y).
$$
Suppose either scalar function $f=G_c$ or $f=V_e$ has an
affine upper or lower support at a point of $D$. Also allow
contact at a rim point if the full planar gradient agrees with
that of the support there. Then the body is an ellipsoid.

Equivalently, for a nonellipsoid and every such $f$, the error
of the tangent plane at **every** point of $\overline D$ must
assume both signs in $D$. In particular, if the base is convex
and $D^2 V_e$ has a fixed semidefinite sign throughout for
even one direction $e$, the body is an ellipsoid.

## 1. The reflected derivative

We use the [affine envelope](../20261227_foundations/03_affine_envelope.md)
and the additional dilation field of
[the common flux equations](../20261226_obstacle/moments.md).
In dimension seven the positive harmonic $k=u_t$ has trace
$g^2=(2S+|v|^2)^{-1}$. For $f=1,y_i,v_i,G_0$, there is a
decaying exterior harmonic $H_f$ such that on the lifted surface
$$
 Z_f=H_f/k=f,\qquad \nabla Z_f=(I-2n\otimes n)(\nabla f,0),
$$
where $n=g(-v,Y)$ for the vertical variable $Y\in\mathbb R^5$.
The representatives are $k,\ ky_i-(u-w)_i,\ -w_i,\ X\cdot\nabla w$,
respectively, with $X=(y,Y)$. Thus this applies to each of
the displayed functions minus its affine support. The ratio solves
$\operatorname{div}(k^2\nabla Z_f)=0$ and is regular at the
inverted point at infinity by the harmonic Kelvin transforms and
the positive monopole of $k$. A nonconstant ratio at a global
boundary extremum must have nonzero normal derivative by Hopf's
lemma. Agreement of the planar gradients precludes this, so
the supported function is affine.

We use two elementary consequences of the same argument. Adding
an affine function or taking constant linear combinations among
these traces preserves the reflection. If such a trace has the
form $L(y)+F(t)$ with $L$ affine and $t$ a linear coordinate,
where $F$ is smooth on the open projection and continuous on
the closed projection, $F$ is affine. Subtract the chord joining
the two endpoint values of $F$. Any nonzero extremum of the
remainder is attained at an interior coordinate, with vanishing
derivative. A point of $D$ projects to this coordinate, so the
preceding argument applies.

## 2. One affine translation speed

Assume $V_e$ affine. Choose orthonormal coordinates $(x,t)$
with $x$-axis parallel to $e$, so $S_x=A x+B t+C$. On every
component interval with $t$ fixed, $S$ is a quadratic in $x$,
positive between two finite endpoint zeros. Hence $A<0$.
All such intervals contain $x=-(B t+C)/A$, so there is only
one for each $t$. It follows globally that
$$
            S=A x^2/2+(B t+C)x+F(t).
$$
The trace $S_t=B x+F'(t)$ is reflected. The endpoint values
of $F'$ exist by evaluating $S_t-Bx$ along the specified
straight line of the interval maxima, which has a limit at
each endpoint. Section 1 gives $F'$ affine, as required.

## 3. One affine dilation speed

Translate $c$ to the origin and write $G_0=a+b\cdot y$.
On each component interval of a positive ray with unit direction
$\theta$, ordinary integration gives
$$
        S(r\theta)=a/2+r b\cdot\theta+r^2 J_\theta .         \tag{1}
$$
Initially $J_\theta$ might depend on the interval. Any interval
with both endpoint radii positive has two positive quadratic roots
and positive values between them. Thus it requires $a<0$,
$b\cdot\theta>0$. If $a\ge0$, every occupied interval therefore
starts at zero. In that case $0\in\overline D$, and the same
second Taylor polynomial of $S$ at zero gives (1) on every ray.

Suppose $a<0$. Every occupied interval has two positive
endpoint radii $r_-,r_+$. Their reciprocals have mean
$$
        (r_-^{-1}+r_+^{-1})/2=(b\cdot\theta)/(-a).
$$
All intervals on the ray contain $r=(-a)/(b\cdot\theta)$,
so again there is only one. In particular $b\ne0$,
$X=b\cdot y>0$ on $D$, and every occupied ray meets $D$
on the same line $X=-a$. Take any independent linear coordinate
$Y$, and let $t=Y/X$. Its image in $D$ is a bounded open
interval since the section $X=-a$ is bounded, and connectedness
supplies all intermediate values.

Now (1) makes $S-a/2-b\cdot y$ homogeneous of degree two
along each occupied ray. In local coordinates it is $X^2 J(t)$,
with $J$ smooth by evaluation at $X=-a$. Hence for each $i$
$$
                v_i-b_i=X F_i(t).
$$
The functions $F_i$ extend continuously to the endpoints
using the same transversal. If one were nonaffine, subtracting
the line through its endpoint values could give a nonzero
extremum of either sign, but not necessarily a support. To get
a support, take the parallel line through that extremum. Its
error is one-signed and vanishes at an interior parameter.
Multiplication by $X>0$ turns the line into an affine function
of $y$, contradicting Section 1 for $v_i$. Thus $v$ is
affine and $S$ is quadratic.

In all cases a quadratic positive on $D$ with a bounded
positive component and zero rim must have negative definite
quadratic part. The component is the entire positive ellipse.
This proves the assertion.

## 4. A radial test of either sign

Fix $c\in\overline D$ and set
$$
 T_c(y)=2(S(y)-S(c))-(v(y)+v(c))\cdot(y-c).
$$
This is the error of the tangent plane of $G_c$ at $c$.
Hence **either** sign of $T_c$ throughout $D$ suffices.
When the segment from $c$ to $y$ lies in $\overline D$,
with $f(t)=S(c+t(y-c))$, one has
$$
 T_c(y)=-\int_0^1 t(1-t) f'''(t)\,dt .
$$
In particular for a base star-shaped about $c$, a common
sign of the third derivative along the outgoing rays suffices.
Another sufficient condition is $D^3 S(c)=0$ and a common
sign of the fourth derivatives in the radial directions from
$c$. For instance an even squared roof with a star-shaped base
and nonpositive radial fourth derivative is covered. The sign
is an extra assumption. No assertion is made that a support as
in the theorem always exists.
