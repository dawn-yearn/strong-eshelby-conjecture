# High horizontal derivatives on a resolved surface

30 December 2026. Proof candidate building on the principal's
[invariant-cycle argument](../20261229_principal/invariant_period.md).
We use the two projective-family theorems and the resolution
input stated in Section 2 there. The changes are the choice
of the derivative, the order estimate on exceptional divisors,
the treatment of a crossing branch locus, and the trace
of the pressure form. These steps need independent review.

## 1. Claim

Take the domain, polynomial $P$ of degree $d\ge3$
and physical laws (1) of
[the pressure note](POLYNOMIAL_PRESSURE.md).
Assume $c\ne0$. Write $m_0$ for the multiplicity
of the root $[u:v]=[0:1]$ of $P_d$, with
$m_0=0$ if this is not a root. Suppose
$$
                         m_0<2(d-1)/5 .                      \tag{1}
$$
Then the interior Newtonian potential is a polynomial.
The degree is not specified. In particular all its
horizontal Hessian entries have entire extensions.

We prove this first for a sufficiently high derivative
in the first isotropic coordinate, then use real conjugation.
The first law in the interior gives $N_z=az$ and
$4N_{xy}=1-a$, with $(x,y,\zeta)$ the observation
coordinates, complexified near an interior pole. Every
horizontal derivative of order $n\ge3$ involving both
$x,y$ is zero. The second law gives the same vanishing
for $H^{\rm pot}_{zz}$, and
$$
            \partial_x^n H^{\rm pot}_{zz}=c\,\partial_x^n N .
$$
We may therefore replace $n-1$ of the $x$-derivatives
by arbitrary linear combinations of the two horizontal
derivatives, provided their $x$ coefficients are one.
This is used to make a high derivative vanish at all
problematic directions except the one in (1).

## 2. Compact surface and generic branch divisor

Write $S=\{z^2=P(u,v)\}$ and
$$
     W=uv+z^2,\quad A=u-x,\quad B=v-y,\quad C=z-\zeta,
                      \quad Q=AB+C^2 .
$$
The surface is irreducible by a regular real zero of
$P$. Take a smooth projective resolution $Z$
of its projective closure, unchanged on the smooth
affine locus, on which the graph map $[W:v:u:z:1]$
is regular. Include the projective infinity divisor
and the preimage of the affine singularities in a
simple normal crossing boundary. One may principalize
the common denominators when preparing the graph
and arrange that the pole divisor of a generic linear
combination of the five functions is supported on
this boundary with generic multiplicities
$$
     e_E=\max(0,-\operatorname{ord}_E u,
                 -\operatorname{ord}_E v,-\operatorname{ord}_E z,
                 -\operatorname{ord}_E W)
$$
for each prime component $E$. Indeed the graph
trivializes the system by its common local denominator.
The denominator divisor lies over projective infinity.
There $e_E>0$ since the map to the original
projective surface is regular.

For generic $(x,y,\zeta)$ the remaining zero
section of $Q$, after extracting these poles, is
smooth and transverse to every boundary stratum.
This is the same incidence argument as in
[the horizontal extension proof](ENTIRE_HORIZONTAL.md),
now allowing **all three** parameters to vary.
At a finite point simultaneous vanishing of the
three parameter derivatives at a zero requires
the observation to lie on the surface, which is
excluded. At infinity, the linear form on the graph
coordinates is $W'-xv'-yu'-2\zeta z'$.
If all parameter derivatives vanished at a zero,
all the graph coordinates would vanish. Thus generic
transversality follows on the smooth intersections
of boundary divisors, including the entire $Z$.
We also exclude the proper conditions for cancellation
of any prescribed generic pole order. Fix generic
$x,\zeta$ near the initial pole and vary $y$
in the resulting nonempty Zariski open set $T$
of the line. The same conditions remain valid there.

The double cover with function field obtained by
adjoining $r=\sqrt Q$ has branch divisor on $Z$
equal to the moving zero section and the fixed pole
components with odd $e_E$. Blow up its ordinary
pairwise crossings on the base, then take the
normalized cover. This gives a smooth projective
family $S_y$ after restricting $T$ if needed.
Indeed the intersection centers form disjoint
smooth families finite étale over the base on this
open set, since there are no triple points and
the intersections are transverse. The exceptional
divisors of the blowup have even orders; the strict
branch components are now disjoint. The local model
up to a unit is a square root of a product of two
coordinates at a crossing, or of a single coordinate
on a smooth branch. The preimage of each exceptional
line of a crossing is a double cover of that line
branched at the two intersections with the strict
branch components; it is a single rational curve.
The involution $r\mapsto-r$ is denoted by $\iota$.

## 3. Derivative and absence of extra poles

Choose a product $\mathcal D$ of $n$ constant
horizontal first-order operators, each of the form
$\partial_x+b\partial_y$, with at least one
$\partial_x$. Use $n\ge3$. The precise
list will be fixed below, independently of the pole.
The pressure flux gives, up to a fixed nonzero factor,
$$
     \mathcal D H^{\rm pot}_{zz}
              =\int_\Gamma \omega,\qquad
     \omega=C\,\mathcal D(Q^{-1/2})\,du\wedge dv .            \tag{2}
$$
The operators act in the observation. This follows
from transferring a vertical derivative to the source
boundary and then taking the other derivatives at
the observation. The compact real surface is lifted
with its original distance root and continued nearby.
The form is odd and closed away from its poles.

At a generic point of an infinity divisor use the
order normalized so that $Q$ has order $-1$.
An unpaired derivative in the kernel contributes
the factor $(B+bA)/Q$. A pair hitting the
same quadratic $Q$ contributes a constant times
$1/Q$. This describes every term by the product
rule. All these orders are nonnegative, and every
pair gives order at least one if nonzero. If
$u,v$ both have normalized order greater
than $-1$, then even unpaired derivatives have
strictly positive order. Otherwise at the generic
point their leading projective direction
$[\alpha:\beta]$ satisfies $P_d(\alpha,\beta)=0$.
Indeed $z$ has order at least $-1$, while
a nonzero top form would force $z^2$ to have
order $-d$. The direction is constant since
there are only finitely many such roots. For
$\alpha\ne0$ use many copies of
$\partial_x-(\beta/\alpha)\partial_y$; each
unpaired copy has strictly positive order there.
Taking sufficiently many copies for each of those
directions, and keeping one pure $\partial_x$,
gives a net arbitrarily positive order at all
the listed divisors. Indeed a large collection of
chosen copies either gives many unpaired copies or
many pairs involving them. The number of divisors
is finite, and the orders to be offset from
$C Q^{-1/2}du\wedge dv$ are fixed. This also
treats divisors where both horizontal orders
were greater than $-1$.

Suppose now the direction is $[0:1]$, so
$v$ has normalized order $-1$ and
$u/v\to0$. Here the **pressure** form is
important. Use the unnormalized integral order,
write $e=e_E$ and set $h=1/v,\ w=u/v$.
Then $\operatorname{ord}h=e$ and
$$
    F(w,h)=h^d P(w/h,1/h)+w h^{d-2}
                         =h^d W,\qquad
           \operatorname{ord}F\ge(d-1)e .
$$
Near $w=0,\ h=0$ there are $m_0$ Puiseux
roots $w_i(h)$ with multiplicity, up to a
nonzero analytic factor. On a finite root cover
of a local coordinate at the generic point,
some $w-w_i(h)$ has order at least
$(d-1)e/m_0$, in units of the original order.
Since $dw_i\wedge dh=0$, the same bound holds
for $dw\wedge dh/h$ in the logarithmic coframe,
as in [the two-coordinate proof](REPEATED_PERIOD.md).
It follows from
$du\wedge dv=-h^{-2}dw\wedge dh/h$
that the logarithmic order of (2) is at least
$$
                      e\big((d-1)/m_0-5/2\big)>0 .           \tag{3}
$$
Here $C$ costs at most $e$, $Q^{-1/2}$
gains $e/2$, and no derivative factor costs
anything. At a divisor with even pole order,
positive logarithmic order is enough for ordinary
holomorphicity since the order is integral on
the cover and the log coframe costs at most one
power. We can arrange strictly positive logarithmic
orders also in the preceding cases. At finite
exceptional divisors the functions $u,v,z$
and their differentials are holomorphic and
$Q$ is generically a unit. Thus (2) is holomorphic
on the resolved cover outside the strict branch
curves and the exceptional curves over branch
crossings. This last conclusion follows from absence
of other divisorial poles on a smooth surface.

## 4. From a period to invariant compact classes

Delete the strict branch curves and the exceptional
curves over branch crossings from $S_y$. Restriction
to this open set is an isomorphism on the odd part
of $H^2$, with rational or complex coefficients.
Here is a check including the crossings. First remove
the finitely many pairwise intersections of the
deleted curves. This does not change $H^2$
of a smooth complex surface. The curves to be
deleted are now disjoint smooth punctured curves.
The groups in the restriction sequence adjacent to
$H^2$ are their $H^0,H^1$ by the Thom
isomorphism. Both are invariant. The strict
branch curves are fixed pointwise; each exceptional
rational curve is invariant with its two removed
points fixed individually. The action on the
$H^1$ of that punctured rational curve is
therefore trivial. This proves the assertion.
In particular the odd form of (2) defines a unique
odd compact class, and its periods on odd cycles
in the open set depend only on compact homology.

Replace $\Gamma$ by half the difference with
its image. The period is independent of $y$,
since $\mathcal D H^{\rm pot}_{zz}=c\partial_x^n N$
in the initial polydisk. The argument in Sections
4–5 of [the invariant-cycle proof](../20261229_principal/invariant_period.md)
now applies, with the following details of the open
chart and compact support. Transport the odd cycle
in the affine complement along paths in $T$
by lifts tangent to all divisor components as before.
Its period is constant. Semisimplicity of compact
cohomology monodromy applied to the span of its
orbit reduces the claim to the periods on the
duals of fixed odd classes of $H^2(S_y)$.

Over the nonsingular affine surface with $u\ne x$
the total space extends over **all** $y$ by
$$
                     y=v+\frac{(z-\zeta)^2-r^2}{u-x}.
$$
It is a product with the affine $r$-line there.
One may compactify by taking the closure of the
family in a projective graph model of the normalized
double cover and the blowups above, retaining this
affine product, then resolving away from the smooth
open part. More explicitly one can first close the
disjoint crossing centers in $Z\times\mathbb A^1_y$,
blow up those closures and normalize in the quadratic
field extension. The centers all lie over projective
infinity since the only odd fixed components are
poles. Thus the indicated affine chart is unchanged
and its normalization is the displayed smooth
product. A smooth projective compactification of
the smooth locus contains both the smooth projective
family and this chart as open sets. By the global
invariant cycle theorem the fixed class extends to
that compactification. On the common smooth open
part take the odd part of the extension. Restriction
to the product vanishes since $r\mapsto-r$ is
homotopic to the identity there. Thus a fixed
odd class on the fiber is supported over the
boundary of the smooth affine surface or over $u=x$.
The kernel of restriction is spanned by divisor
classes, as in Section 2 of the invariant-cycle proof.

Any odd contribution from a boundary divisor has
zero period. Indeed an irreducible component
preserved by the involution has no odd divisor
class. A pair exchanged over a boundary component
can arise only if the double cover of that
component splits. After the crossing blowups
the strict nonbranch boundary is transverse to
the branch, so in that case it is disjoint from
the branch. Moreover such a component misses the
exceptional curves of branch crossings: at a
crossing only the two branch components were
present by simple normal crossings of the full
system. Thus the form is holomorphic there and
integrates to zero on each of the two complex
curves. The exceptional curves of the crossing
blowups themselves are invariant.

For generic $x$ the curve $z^2=P(x,v)$
is irreducible. A regular real zero on a smooth
closed real rim ensures an odd factor of $P$
depending on $v$, since purely vertical lines
$u=\mathrm{constant}$ meet the real slice
only in a point. That factor has simple roots
as a polynomial of $v$ over $\mathbb C(u)$,
and its distinct roots remain separate from the
other factors at generic $x$. Thus the only
remaining classes, modulo the boundary classes,
come from the difference of the two strict lifts
$$
                         u=x,\qquad r=\pm(z-\zeta).
$$
In the next section we show their difference has
zero period as well.

## 5. Trace of the higher pressure derivative

Let $H$ here denote the projective homogenizing
coordinate on the original surface, and use
$A=U-xH,\ B=V-yH,\ C=Z_3-\zeta H$,
where $Z_3$ is the projective vertical coordinate.
There is a morphism from the compact cover to
$$
           \mathcal Q=\{[A:B:C:r]:r^2=AB+C^2\}
$$
given by the indicated direction. In fact the
affine root times the local homogenizing coordinate
is integral over the base of the cover, so it is
regular on the normalization in each frame. There
is no simultaneous zero since the observation
is off the surface. The pullbacks of the two ruling
lines $A=0,\ r=\pm C$ differ by the preceding
strict lifts modulo boundary divisors, with
multiplicity one at a generic affine point.
Thus it suffices to integrate the odd form on
the inverse image of the sphere in $r=1$
representing the ruling difference up to a
nonzero factor. This is the sphere and transversality
construction of Section 6 of the invariant-cycle proof.
It misses all deleted curves since strict branches
map to $r=0$, as do the exceptional curves of
crossings. For the latter assertion, they lie above
a branch divisor on which the homogeneous $Q$
vanishes; the affine pole order there was odd,
strictly less than twice the local vanishing order
of the homogenizing coordinate.

On the sphere let $\mathcal T_n(A,B,C)$ denote
the angular factor from the $n$ derivatives of
the inverse distance at unit radius. It is a
spherical harmonic of degree $n$, possibly zero,
by the harmonic Taylor expansion of the Newtonian
kernel. Equivalently one may take arbitrary
linear combinations of the null-power expansion.
In the projective chart $r=1$, (2) has the form
$$
   C\,\mathcal T_n\, H^{n-3}
    \left(H\,dA\wedge dB
          -B\,dA\wedge dH-A\,dH\wedge dB\right).             \tag{4}
$$
Here $\mathcal T_n$ uses its polynomial expression
on the complex direction quadric as well. Indeed the
inverse-distance derivative contributes $H^{n+1}$,
the vertical factor $C/H$, and the horizontal
wedge a factor $H^{-3}$. Compute the trace over
the $d$ generic sheets, obtained by solving the
original homogeneous surface equation in
$(A+xH,B+yH,C+\zeta H,H)$ for $H$.
The leading coefficient is nonzero. The power sum
$L=\sum H^{n-2}$ is homogeneous polynomial
of degree $n-2$ in $A,B,C$, by Newton's
identities since the equation is homogeneous.
The trace of (4) is
$$
     C\,\mathcal T_n
       \left(L\,dA\wedge dB
            -\frac{B\,dA\wedge dL+A\,dL\wedge dB}{n-2}\right).
$$
By Euler's identity the bracket equals
$$
   \frac{L_C}{n-2}
        (A\,dB\wedge dC+B\,dC\wedge dA+C\,dA\wedge dB).
$$
This trace extends across the discriminant in the
unit chart. Its integral on the sphere is zero,
because the parenthesized form is a constant
multiple of area there and $C L_C$ has degree
at most $n-2$. Smooth perturbation of the sphere
to be transverse to the generically finite map,
avoiding the finitely many positive-dimensional
fibers and the singular points of the reduced
discriminant, justifies change of variables sheet
by sheet as in the earlier proof. Exceptional
images of the boundary curves can be included
among the curves to which transversality is taken.

Thus every required invariant period is zero.
It follows that $\partial_x^n N=0$ at generic
interior observations, hence throughout the body.
Conjugation gives $\partial_y^n N=0$; all other
order-$n$ derivatives vanish by the first law
and the constant Laplacian. This proves the claim.
