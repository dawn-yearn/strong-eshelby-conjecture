# Fixed cycles, ruling classes and the first Eshelby field

29 December 2026. Principal proof candidate. This uses the
boundary-period idea of structure29
but a different argument after the flux formula. The surviving
invariant classes can be analyzed by a product chart in the
**total space**, even when the direction is exceptional at
infinity. Their periods vanish by a trace over the lines through
the observation. No local singularity expansion, asymptotic
continuation on large rays or second field is needed.

## 1. Claim and scope

Use the physical domain, with a fixed vertical
axis $e=e_3$, write $N=\Delta^{-1}\mathbf1_\Omega$, and
suppose $N_z$ is affine throughout $\Omega$. Suppose also
that the boundary is contained in the nonsingular real affine
part of the projective surface $X=\{F=0\}$ of a real
homogeneous polynomial in four variables of degree $d$.
Assume the leading plane curve $Y=X\cap\{H=0\}$ is smooth
over the complex numbers, including the requirement that its
defining plane polynomial be reduced. Then the domain is an
ellipsoid.

The surface itself may have isolated complex affine singularities
away from the physical boundary. A finite list of such surfaces,
one for each closed smooth boundary component, is also allowed
in the degree at least three argument. There is no genericity
assumption on the direction, or sign, tilt or size restriction
on a second loading. The extra assumptions are on the complex
algebraic extension of the real surface. The original problem
does not give that extension.

For a single surface it suffices to consider $d\ge3$.
A plane does not bound a bounded body. Diagonalizing a quadric
with smooth section at infinity shows that the only compact
smooth real component is an ellipsoid. In these assertions
the Lipschitz boundary is a union of real surface components
by the local graph argument of the cited note.

## 2. Algebraic and topological facts used

All varieties below are over $\mathbb C$. All cycle
classes and monodromy representations use rational coefficients.
Two deep inputs are Deligne's theorems for a smooth projective
family over a smooth connected quasiprojective base.

* Its rational cohomology monodromy in each degree is
  semisimple. See [Arapura, Corollary 4](https://www.math.purdue.edu/~arapura/preprints/delgab.pdf#page=5).
* The monodromy invariants of the cohomology of a smooth
  fiber are the restrictions from any smooth projective
  compactification of the total space. See
  [Voisin, Theorem 5.10](https://webusers.imj-prg.fr/~claire.voisin/Articlesweb/hodgeloci.pdf#page=28).

We also use resolution of singularities over the complex
numbers, isomorphic over the smooth locus, and the resulting
existence of a smooth projective compactification of a smooth
quasiprojective variety, as in
[Abramovich, slide 3](https://www.math.brown.edu/dabramov/PAPERS/Resolution-Seminar-handout.pdf#page=3).
When $X$ is already smooth the initial surface resolution
below is the identity.

Here are two elementary uses of topology in complex dimension
two. For a compact smooth complex surface $S$, the kernel
of restriction in $H^2$ on deleting a union of curves is
spanned by the classes of the irreducible curves. Indeed
one can first delete their finitely many singular points
and intersections, which does not change $H^2$, and
then apply the exact sequence and Thom isomorphism for
the disjoint smooth curves. Removing finitely many points
from a smooth connected complex curve leaves it connected.
If the deleted divisor is a smooth branch curve of a
double cover, the restriction is an isomorphism on the
minus part under the covering involution. The adjacent
relative cohomology groups in degrees two and three are

$H^0,H^1$ of that curve, invariant since the involution
fixes it pointwise and preserves normal orientation.
Consequently an odd closed form on the complement gives
a unique odd class on the compact surface, and its periods
on odd cycles depend only on their compact homology classes.

## 3. A one-parameter family

Use homogeneous coordinates $[U:V:Z:H]$, with first two
coordinates $X_1+iX_2,X_1-iX_2$. Use lower-case letters
$u,v,z$ in the chart $H=1$. The observation coordinates
are $(x,y,\zeta)$, initially $(x,\bar x,\zeta)$ with
real height, then independently complexified near an
interior point. Put
$$
 A=U-xH,\quad B=V-yH,\quad C=Z-\zeta H,\quad
 Q=AB+C^2,\qquad \beta=H\,dV\wedge dZ-Z\,dV\wedge dH
                                      -V\,dH\wedge dZ .
$$
Choose generic $x,\zeta$ in the initial polydisk and vary
$y$. Use a smooth projective resolution
$\widetilde X\to X$, with these sections pulled back to it.
The infinity curve is smooth and irreducible, since two
positive-degree plane curves would intersect. In particular
$X$ is irreducible and nonsingular at infinity. It has at
most finitely many singular points, since a projective
curve of them would meet infinity.

The plane section $A=0$ is smooth for generic $x$.
In the affine part avoid the finitely many singular points
and take a regular value of $u$ on the smooth part, by
Sard's theorem. At infinity $U=0$ meets $Y$ in
finitely many points. At each one $dH$ on $X$ is
nonzero in a local frame, so at most one $x$ can give

$dA=0$. The resulting section is an irreducible plane
curve by the same intersection argument. Its pullback
to $\widetilde X$ is unchanged.

For generic $y$, the divisor $Q=0$ on
$\widetilde X$ is smooth. At infinity the null conic
$UV+Z^2=0$ meets $Y$ in finitely many points since
$d\ge3$. At points with $U\ne0$ varying $y$
ensures $dQ\ne0$, and at $U=0$ we have $Z=0$,
$V\ne0$, $dQ=V\,dA\ne0$. In the affine part with
$u=x$, $Q=0$ requires $z=\zeta$, a finite set
for generic $\zeta$. There $dQ=(v-y)du$, nonzero
unless the observation is on $X$, which we exclude.
On $u\ne x$ apply Sard to the function
$v+(z-\zeta)^2/(u-x)$ on the smooth resolution.
Only finitely many $y$ are bad, since the condition
of singularity is algebraic closed by projectivity, and
the incidence of the observation with $X$ is likewise
proper and closed. This gives a nonempty Zariski open
subset $T$ of the affine $y$-line.

Consider the smooth projective family over $T$ with
fibers
$$
                 S_y=\{R^2=Q\}\longrightarrow\widetilde X .
$$
Here $R$ is a fiber coordinate of the line bundle
pulled back from $\mathcal O(1)$. This is a finite
cover and the total morphism to $T$ is smooth by the
branch condition. Its deck involution is $R\mapsto-R$.
All forms and projections below use these conventions.

## 4. Reduction to invariant cycles

In the initial polydisk, $4N_{xy}=1-N_{zz}$ is constant
by the first field. Hence $K=N_{xxx}$ is independent
of $y$. The boundary flux formula is
$$
             K=-\frac3{32\pi i}\int_\Gamma\omega,\qquad
             \omega=\frac{B^2\beta}{R^5}.                      \tag{4}
$$
Indeed the first horizontal derivative in $x$, transferred
to the source by the divergence theorem, gives
$-1/(8\pi i)$ times the integral of
$dv\wedge dz/\sqrt{Q}$ in affine coordinates. The
small-sphere term goes to zero, since the Newtonian kernel
has only an inverse-distance singularity. Two more
derivatives give the displayed coefficient. The real
boundary is lifted with its positive square root and
continued to nearby observations, choosing an initial
$y_0\in T$ there. Homogeneous changes of frame scale
$\beta$ by the cube of the frame change, so (4)
defines a holomorphic top form off the branch, including
at infinity there. It is closed and odd. Replace the
cycle by half its difference with its deck image.

Transport over $T$ is along smooth pairs with their
smooth branch curves, using local smooth lifts tangent
to these curves and compactness. The continued integral
is holomorphic locally, since cycles away from the branch
can be fixed in the base $\widetilde X$ in sufficiently
small parameter disks, continuing the roots. Thus
continuation around every loop has the original constant
value. The integral defines a linear functional on the
odd compact homology by Section 2. On the rational span
of the monodromy orbit of the odd cycle it takes the
same value on every generator and is therefore invariant
there.

Semisimplicity applies to the compact family and hence
to this subrepresentation by Poincaré duality. Split it
as its fixed part and a sum of nontrivial simple modules.

An invariant functional to $\mathbb C$ is zero on
the latter summands, since they have no trivial quotient
over $\mathbb Q$. It suffices to show that (4) pairs
to zero with all fixed odd classes of $H^2(S_{y_0})$
under Poincaré duality. The same reduction applies
to a sum of periods on a finite disjoint union with common
$T$, even if only their sum is constant.

## 5. A product in the total space

Allow **all** $y$ in the algebraic double cover equations,
and let $\mathcal U$ be the smooth locus of that total
space. It contains the given family and also the entire
open chart $H\ne0,\ u\ne x$. Indeed on this chart
$$
            y=v+\frac{(z-\zeta)^2-R^2}{u-x},
$$
so it is the product of that open part of $\widetilde X$
with an affine line in $R$. The chart includes smooth
points over excluded parameters. The involution acts
there by a sign in the line factor, homotopic to the
identity.

Choose a smooth projective compactification of
$\mathcal U$. It is also a compactification of the
smooth projective family over $T$, as that family
is open and dense. For density, the product chart is
dense by the finite flat double cover over
$\widetilde X\times\mathbb A^1$, or by the monic
equation and dimension. By the global invariant cycle
theorem a fixed class on $S_{y_0}$ extends over this
compactification. Restrict it to $\mathcal U$ and
take the odd part there. This still extends the given
odd class, without needing an equivariant compactification.
The restriction to the product is zero. On $S_{y_0}$
our odd class is consequently supported on
$$
                    H=0\quad\text{or}\quad A=0 .
$$

The preimage of $H=0$ is irreducible. Otherwise the
section $UV+Z^2$ on $Y$ has a rational square root
in $\mathcal O_Y(1)$, necessarily regular since $Y$
is smooth. Every section of $\mathcal O_Y(1)$ is the
restriction of a linear form by
$H^1(\mathbb P^2,\mathcal O(1-d))=0$, see
[Stacks, Lemma 30.8.1](https://stacks.math.columbia.edu/tag/01XS).
The conic would coincide with a linear form squared on
$Y$, impossible since $d\ge3$ and the conic is
nonsingular. Thus this divisor has invariant class.
The preimage of $A=0$ splits into exactly the two
irreducible curves
$$
                   A_\pm=\{A=0,\ R=\pm C\}.
$$
By the restriction kernel in Section 2, all fixed odd
classes are therefore in the span of
$[A_+]-[A_-]$.

## 6. The trace on the direction quadric

Fix $y=y_0$. The morphism
$$
  \pi:S_y\longrightarrow \mathcal Q=
       \{[A:B:C:R]\in\mathbb P^3:R^2=AB+C^2\}
$$
exists everywhere since the observation is off $X$.
It has generic degree $d$. Its fibers away from
exceptional images are obtained by solving
$$
             F(A+xH,B+yH,C+\zeta H,H)=0                       \tag{5}
$$
for $H$ in a local frame. The coefficient of $H^d$
is nonzero. The classes of $A_\pm$ are the pullbacks
of the two corresponding ruling lines on the smooth
quadric. There are no extra curve components or
multiplicities since $A=0$ avoids the singular points
of $X$ and cuts it transversely.

In the chart $R=1$ of the quadric take the sphere
$$
      \mathcal S=\{(A,B,C)=(n_1+i n_2,n_1-i n_2,n_3):
                                             n\in S^2\}.
$$
Its class is odd under $R\mapsto-R$, which acts here
by the antipodal map. It is nonzero, since it meets
the line $A=0,C=R$ transversely at just the north
pole. The quadric is $\mathbb P^1\times\mathbb P^1$
by the rank-one matrix description
$AB=(R-C)(R+C)$. Its two rulings are exchanged by
the involution (the two indicated lines meet). Hence
the Poincaré dual of this sphere spans precisely the
difference line of the two ruling classes. It remains
to integrate $\omega$ over the pullback of this
oriented sphere.

Perturb the sphere slightly in $R\ne0$ to be transverse
to the map and to the discriminant curve of (5), avoiding
the finite exceptional images and singular points of the
reduced discriminant. Such perturbations exist by smooth
transversality. The inverse image is a smooth compact
oriented cycle representing the Poincaré dual of the
pulled-back class, disjoint from $R=0$. Off finitely
many points of the perturbed sphere the integral is
obtained by summing over the $d$ sheets. This is
legitimate by change of variables there, since the
inverse image of the excluded points is finite and the
form smooth on the compact cycle. All orientations
of unramified sheets are those of the inverse image
of the oriented sphere under a complex local isomorphism.

In the chart, $\beta=H\,dB\wedge dC-C\,dB\wedge dH
-B\,dH\wedge dC$, unchanged by the translation in its
two arguments $V,Z$. The sum of the
roots $H$ of (5) is a linear form

$$
 L=-\frac{F_U A+F_V B+F_Z C}{F}(x,y,\zeta,1)
$$
where only coefficients are evaluated at the observation.
By linearity of differentiation the trace is therefore
$$
  \pi_*\omega=
     L_A\,\frac{B^2}{R^5}
      \left(A\,dB\wedge dC-C\,dB\wedge dA-B\,dA\wedge dC\right).
$$
Indeed the terms of $L$ in $B,C$ separately cancel
in this expression. The trace extends holomorphically
off $R=0$, so it can be integrated on the original
sphere instead. There the bracket is $-2i$ times
the oriented area form. Its integral weighted by
$(n_1-i n_2)^2$ vanishes by a quarter-turn. This
proves the required zero pairing.

It follows that $N_{xxx}=0$ for generic initial
observations, hence everywhere in the original polydisk.
Reality gives $N_{yyy}=0$, and the mixed horizontal
third derivatives vanish by constant horizontal Laplacian.
The remaining ones vanish by affine $N_z$. Analytic
continuation through the connected body makes $N$
quadratic there, and [the directional proof](../20261226_principal/chords.md)
then gives equality of the open domain with an ellipsoid.

## 7. Review points

The reduction uses neither global analytic continuation
of a physical roof as a graph nor a classification of
singularities of the one-variable period. The points to
check independently are the use of the full smooth locus
including bad parameter values in Section 5, the reduction
of the odd support to one ruling difference, and the
trace on a noncomplex cycle in Section 6. A direct
alternative to the trace was suggested by structure29,
using cylinders on the companion lines $B=0$.
