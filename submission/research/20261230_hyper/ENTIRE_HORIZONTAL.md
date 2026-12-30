# Entire horizontal Hessians by varying the height of the pole

30 December 2026. This lemma is for the pressure period
argument. It permits multiple directions and singularities
of the complex surface. The restriction is at the two
isotropic directions in the top binary form.

## 1. Statement

Use the physical domain of [the repeated-root
period](REPEATED_PERIOD.md). Suppose
$$
                    P_d(1,0)P_d(0,1)\ne0 .
$$
If $N_z$ is affine, then each entry of the horizontal
Hessian of the interior Newtonian potential has an entire
extension to the complexified horizontal plane. Specifically
in isotropic coordinates $(x,y)=(X_1+iX_2,X_1-iX_2)$
the two derivatives $N_{xx}$ and $N_{yy}$ extend to
entire functions of $x$ and $y$, respectively, and
$N_{xy}$ is constant.

The proof uses a compactification of the fixed surface,
rather than a large-pole asymptotic argument. The vertical
coordinate of the pole is allowed to vary over complex
values. This removes the ordinary affine tangencies in
the horizontal continuation.

## 2. A fixed system of divisors

Write
$$
       S=\{z^2=P(u,v)\}\subset\mathbb C^3,\qquad
       W=uv+z^2,\qquad
       Q=(u-x)(v-y)+(z-\zeta)^2 .
$$
The affine complex surface is smooth near the real
physical cycle. A regular zero of $P$ rules out a
polynomial square and hence $S$ is irreducible.
In a polydisk of interior observations in
$(x,y,\zeta)$, the function $N_{xx}$ is represented
up to a nonzero fixed factor by the compact boundary
period of
$$
                     \frac{(v-y)\,dv\wedge dz}{Q^{3/2}} .    \tag{1}
$$
This follows by transferring the first horizontal
derivative to the boundary by divergence in the
source, then differentiating once more with the
denominator bounded away from zero. The branch is
continued from the positive real distance. Locally
the function depends only on $x$, since
$4N_{xy}=1-N_{zz}$ is constant and $N_z$ is
affine. Thus $\partial_y N_{xx}=\partial_\zeta
N_{xx}=0$.

Use a smooth projective compactification of the
nonsingular affine part of $S$, with a simple
normal crossing boundary, on which the graph map
$$
                          [W:v:u:z:1]
$$
is a morphism. This follows by graph closure,
resolution and embedded resolution, keeping the
smooth affine part unchanged. The boundary over the
affine singularities can be separated as strata from
the boundary over projective infinity by resolving
the inverse image of the hyperplane at infinity
as well. The moving section for $Q$ is the
pullback of the hyperplane with coefficients
$$
                (1,-x,-y,-2\zeta,xy+\zeta^2).
$$

## 3. No exceptional value of the first coordinate

Fix **any** finite $x$. For generic $(y,\zeta)$
the section is transverse to every stratum, including
the open nonsingular affine part. To see this, on
the affine part the derivatives in $y,\zeta$
can vanish simultaneously only if $u=x,\ z=\zeta$.
Take $\zeta\ne0$ and exclude the pole on the
surface. At such a point $du$ is a nonzero
covector on the surface since $z\ne0$, and the
section has differential $(v-y)du\ne0$.
On strata over affine singularities one has $z=0$,
so the derivative in $\zeta$ is nonzero.

At infinity write the graph coordinates
$[W':v':u':z':0]$. A zero of the section at
which both parameter derivatives vanish would
require
$$
                  u'=z'=0,\quad W'=xv',\quad v'\ne0.
$$
This would be a limit of affine points with
$|v|\to\infty,\ u/v\to0,\ z/v\to0$.
But then $P(u,v)/v^d\to P_d(0,1)\ne0$,
incompatible with $P=z^2$ for $d\ge3$.
This proves smooth incidence in the total variables
of each stratum and the two parameters at fixed
$x$. Generic transversality follows by Sard
applied to the projection of each such incidence.

More explicitly, the set $T$ of triples where the
section is transverse to every stratum is Zariski
open. One checks transversality on the compact
smooth intersections of the boundary components,
including the entire compactification. Failure on
such an intersection is a closed incidence, and
failure of transversality at a point of that
intersection also fails on the smallest stratum
there. The preceding argument shows every fiber
$T_x$ is a nonempty Zariski open subset of
$\mathbb C^2$. It is path connected, for example
by joining points inside their complex affine line
after omitting finitely many points.

## 4. Analytic continuation

Start in the initial physical polydisk at a triple
in $T$. Along any compact path in $T$ there
is smooth transport of the complement of the fixed
boundary and the moving hyperplane section. This
follows by lifting the parameter derivative tangent
to all divisor components in normal crossing
coordinates and patching the local lifts, using
compactness. Piecewise smooth paths suffice, or one
can use local trivializations for continuous paths.
The roots in (1) continue on the transported cycles.
Freezing a nearby projected cycle as in Section 3
of the repeated-root note gives analytic continuation
of the germ. The two derivative identities persist,
so every continued local germ is still a function
of the first coordinate alone.

Every path in the finite $x$-plane permits such
continuation. On a short interval the other two
coordinates can be kept fixed because $T$ is
open. On the whole compact path take a finite
subdivision subordinate to these choices. At a
junction change the auxiliary pair along a path in
the common fiber $T_x$. The germ as a function
of $x$ is unchanged during that motion, by the
two vanishing derivatives and a chain of overlapping
polydisks. Thus one has ordinary analytic continuation
along the given path in $x$. The monodromy theorem
on $\mathbb C$ gives an entire extension.
Exchanging the roles of $u,v$ proves the statement
for the other derivative as well.
