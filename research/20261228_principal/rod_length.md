# Height control before any compacity at transverse resonance

> Selected AI-assisted working note. Not an independently verified proof. Unreleased dependencies are explicitly marked; the selection is not a complete proof archive. Original source SHA-256: `8BEC5F4DB0E16461D148C9C947ED743F20AD0CD57C5977E29063D49F08CAB709` (before public link formatting).

28 December 2026. Candidate lemma for connected exact solutions in the
regime of LOG_PROFILE *(unreleased working reference: `research/20261228_disproof/elastic/contact3d/neck/LOG_PROFILE.md`)*.
**Omit** its assumption of confinement. All transverse axes are comparable.
Use its symbols $Q,\epsilon,L,A,J,v,d,\delta,b,M,\Lambda=\Lambda_\epsilon,
B_0=B_\epsilon,I_\epsilon$, with physical coordinates
$(\epsilon Au,y)$ and normalized probability covariance $I_3/5$.
We prove
$$
 m=\int Q\gtrsim (1+|\Lambda|)^{-1},\quad
 |I_\epsilon|\lesssim(1+|\Lambda|)^{1/3},\quad
 |B_0|(1+|I_\epsilon|)^2\lesssim 1+|\Lambda|m,
 \quad R=\max(1,\sup_D|u|)\lesssim\epsilon^{-1/5}.                \tag{1}
$$
The last bound is preliminary.
No limit of the rescaled indicators is assumed.

## 1. Uniform estimates

We use $\lesssim$ with uniform constants, and call a quantity power
small if it is $O(\epsilon^\beta)$ for some $\beta>0$.
The covariance normalization gives $m\le4/3$ by filling a ball,
$\int y^2 Q=m/5$, and $\int Q^2\le4m/5$ by filling disks.
By BELT *(unreleased working reference: `research/20261228_disproof/elastic/contact3d/neck/BELT.md`)*
the last estimate is an equality up to a power-small relative error.
Also $M_{hh}$ agrees up to a power-small error with the invertible
matrix $B_M$ of LOG_PROFILE §3. Here $dL\to0$,
$\delta L-b/2\to0$, so $1/2-c=O(1/L)$ and $\Lambda=o(L)$.

The height column obeys
$$
                 |a_y|+|M_{hy}|+|M_{yy}|\lesssim\epsilon^2 L .    \tag{2}
$$
Indeed symmetrize with the height test $y$, as in
NO_RATE *(unreleased working reference: `research/20261228_disproof/elastic/contact3d/neck/NO_RATE.md`)* §2.
The absolute pair integral to be bounded, after removing $\epsilon^2$,
has kernel at most $C/\sqrt{\epsilon^2|u-u'|^2+(y-y')^2}$.
For $|y-y'|\ge\epsilon$ use the $L^2$ area bound through distance
one, and total mass beyond. Below $\epsilon$, the region
$|u-u'|<1$ costs $O(m)$ by the density bound and the complementary
region costs $O(m)$ by the $L^2$ bound again. The denominator in
the slope test is $\pi m/5$.

With ${\cal M}$ the centered height maximal function, we have
$$
 \sup_x\epsilon^{-1}|\nabla K(\epsilon x,y)|
        \lesssim\sqrt{{\cal M}Q(y)}, \qquad
 \sup_x \epsilon^{-2}|K(\epsilon x,y)|
        \lesssim 1+(1+L){\cal M}Q(y).                               \tag{3}
$$
For the gradient, in variables $(Au',(y-y')/\epsilon)$
a ball of radius $r$ costs $O(r)$. Outside it one integrates
$C Q(y-\epsilon t)/(r^2+t^2)$, costing $O({\cal M}Q/r)$.
Optimize. For the scalar take radius one, use the same argument
with exponent $1/2$ through $|t|=1/\epsilon$, summing dyadic
intervals, and then use the mass. The gradient estimate applies
also to a portion of the source with its own area function.

## 2. Translations without bounded support

Put $f=\chi_D,\ f_0=\mathbf1_{\{|u|^2<Q(y)\}}$. Both have bounded
mass and second moments. We claim that for some $\beta>0$
$$
 \|f-f_0\|_1+\sup_{|s|\le\epsilon^{1-\beta}}
              \|f_0(u,y+s)-f_0(u,y)\|_1\lesssim\epsilon^\beta.      \tag{4}
$$
First, BELT (3) controls the height integral of the squared
section difference by a power. Truncate at height $\pm T$,
using $O(T^{-2})$ for the tail, then take $T$ a sufficiently
small negative power of $\epsilon$. The reflection estimate in
BELT §3 likewise works in a ball of radius $T$ by integrating
the cubic line estimate over its projection of area $O(T^2)$.
Outside this ball reflection costs $O(T^{-2})$.
Thus rotations through angles $|\tau|\le\epsilon$ in a plane
of one coordinate $x=u_1$ and height preserve $f_0$ up to
$O(\epsilon^\xi)$ in $L^1$ for some $0<\xi<1$.

For clarity restrict now to $|(u,y)|\le S=\epsilon^{-\xi/20}$
and $|x|\ge b_1=\epsilon^{\xi/5}$.
As in BELT §3 replace the rotated transverse arguments by the
original ones. After changing the height variable to the rotated
one, the error is $O(\epsilon S^3)$, since a disk meeting the
box in the relevant boundary strip has radius $O(S)$ and the
strip width is $O(\epsilon S)$. For the remaining height
argument $y\cos\tau+x\sin\tau$ the derivative has magnitude
between $b_1/2$ and $2S$.

Consequently on the ball the mean translation difference over
$|s|\le b_1\epsilon/2$ costs $O(S(\epsilon^\xi+\epsilon S^3)/b_1)$
plus $O(b_1 S^2)$ on the discarded strip. The exterior costs
$O(S^{-2})$. To iterate to shifts longer than $\epsilon$,
use only the estimate on the retained part, first obtaining it
for every shift up to $b_1\epsilon/4$ on the ball of radius
$3S/4$ by overlap and the triangle inequality. Then iterate on
the ball of radius $S/2$ with $|x|\ge b_1$, through shifts
$\epsilon^{1-\xi/10}$, costing $O(\epsilon^{-\xi/10}/b_1)$
increments. Restore the strip and exterior just once at the end.
This gives (4).

## 3. The equation in polynomial height windows

For each fixed $n$, with $P(y)=-2+B_0(1-y^2)$, we have
$$
       Q\log Q-{\cal R}_\epsilon Q+\Lambda Q=P(y)+E,\qquad
      \|E\|_{L^1(I_\epsilon\cap[-L^n,L^n])}\text{ power small}.      \tag{5}
$$
Here ${\cal R}_\epsilon={\cal T}_\epsilon-2L$, with
${\cal T}_\epsilon$ convolution by $(s^2+\epsilon^2)^{-1/2}$.
We give details to avoid treating power-small mass as uniform
smallness of a field.

On the window and for transverse arguments $|x|\le T$, take
$T=\epsilon^{-\zeta}$, $\zeta>0$ sufficiently small. Truncate
the true sources at $|u'|\le T$ as well. The lost mass is
$O(T^{-2})$. Its scalar potential divided by $\epsilon^2$
costs $O((1+L)T^{-2})$ in $L^1_y L^\infty_x$ apart from a
power-small local singular part.

Indeed in the scaled kernel use the density bound within distance
$T^{-1}$, then integrate in the receiver height using
$C/(|t|+T^{-1})$ for $t=(y-y')/\epsilon$, with the common
$1/\epsilon$ factor. The same argument applies to the axial
subtraction, and the gradient costs a power by (3), or directly
by $C/(t^2+T^{-2})$ outside the small ball.

For the truncated source make the three replacements of
LOG_PROFILE (2) using (4). The target ellipse at a good height
is not truncated, since we keep $Q\le T^2$. In the proof
of that estimate the kernel majorant $C/(|x-Au'|^2+t^2)$
now needs at most a fixed polynomial factor in $T$. This
follows by retaining the original potential on $|t|\le C T$
and using the subtractions at larger distances. Thus on good
heights (2) of LOG_PROFILE has power-small errors in
$L^1_y L^\infty_x$ if $\zeta$ is sufficiently small.
In detail the very near part of radius $r$ costs
$O(L^n(1+T)^k r)$, the $|t|>1/r$ tail costs
$O((1+T)^k r)$ by bounded total masses, and the rest costs
$O((1+T)^k r^{-3}\epsilon^\beta)$ for fixed $k$.
Take $r=\epsilon^{\beta/4}$, then choose $\zeta$.
The source and disk are both cut at $|u'|\le T$ in this comparison,
so (4) bounds their integrated error directly.

At good heights where the section meets its disk use the two
interior polynomial formulas of LOG_PROFILE (3). The true
intercept is determined exactly by the virial as there.
Mixed terms are power small by (2). The powers in the slope
errors absorb $T^2$ for sufficiently small $\zeta$.
This gives (5) there.

Discard heights with $Q>T^2$ or ${\cal M}Q>c_0 T^2$, with
a sufficiently small fixed $c_0$. Their measure is power small
by the maximal theorem. The contributions to (5) are power small
by Hölder, using $\int Q^2\le C$, $B_0=O(L^2)$ by (2),
and $|{\cal T}_\epsilon Q|\lesssim 1+(1+L){\cal M}Q$.
At remaining heights all actual points have $|x|\le T$ by
the invertible transverse gradient law and (2),(3).
On the heights where the section misses its disk, $\int Q$
is power small by (4). At any material point there
$$
 |x|\lesssim\sqrt Q+\epsilon L^{n+1}+
                          \text{gradient error}(y)
$$
by the planar gradient bound as in LOG_PROFILE §3. Thus
$\int|x|^2$ there is power small, using the supremum $T$ on
one factor and taking $\zeta$ small enough in the preceding
kernel comparison. For the truncated-tail gradient specifically,
one can take the small ball of radius $T^{-1}$ in the preceding
estimate to obtain $O((1+L^n)/T)$, which alone would not suffice
after multiplication by $T$. Instead use (3) for that tail:
the squared error integrates to $O((1+L^{n+1})T^{-2})$ by
weak $(1,1)$ on the finite window and the uniform $L^2$
bound for the maximal function, splitting its values at
$T^{-2},T^2$. Apply Young's inequality to the product with
$|x|$. The planar potential values cost only
$C Q(1+|\log Q|+\log T)$, so the same substitution yields (5)
on this last set. All receiver bounds are uniform over the
eligible material points.

## 4. Consequences of the intercept

For a fixed smooth test $\phi$ in a compact height subinterval
and its translates or dilates $\phi_T(y)=\phi((y-y_0)/T)$
with $T\ge1$,
$$
            \|{\cal R}_\epsilon\phi_T\|_\infty\lesssim 1+\log T .
$$
This follows by subtracting its value up to distance $T$.
Also $\int |Q\log Q|\lesssim\sqrt m$, using the $L^2$ bound
above one and Cauchy–Schwarz with $1+y^2$ below one.
On one side of zero the interval reaches at least $1/\sqrt5$
by covariance. Test (5) there with two fixed functions separating
$1,1-y^2$. This proves
$$
           1+|B_0|\lesssim \sqrt m+|\Lambda|m+o(1).                 \tag{6}
$$
On a side with extent at least $T\ge2$, $T\le L^2$, use two
tests in $1/2<|y|/T<1$ separating $1,(y/T)^2$.
The uniform inverse bound for their two moments gives
$$
 T(1+|B_0|T^2)\lesssim
     \sqrt m + m\log(2T)+|\Lambda|m/T^2+o(1),
$$
since only $O(m/T^2)$ area is present there. This rules out
extent $L^2$ and proves the other height estimates in (1).
In particular
$$
             \sup_{I_\epsilon} (|P|+|P'|)\lesssim 1+|\Lambda|m.    \tag{7}
$$

## 5. Material near a far transverse point

Assume $R\to\infty$, the only case in question, and choose
$(u_0,y_0)\in D$ with $|u_0|\ge R/2$. By (1) for heights
and (2), invertibility of $M_{hh}$ gives
$|\nabla_h K(\epsilon Au_0,y_0)|\gtrsim\epsilon R$.
Put $w=\epsilon R$. The contribution from within a ball of
physical radius $\xi w$ costs $C\xi w$, that from
$|y-y_0|>Nw$ costs $Cw/N$ by the uniform section bound
$Q\le R^2$. Choose $\xi$ small and $N$ large, fixed.
On the remainder the kernel is $O_\xi(w^{-2})$, hence
$$
           \int_{|y-y_0|\le Nw} Q(y)\,dy\gtrsim w R^2 .             \tag{8}
$$
Cauchy–Schwarz and $\int Q^2\le C$ now imply
$w R^4\lesssim1$, completing (1). In particular
$\log(1/w)\ge(4/5)L-O(1)$.

No estimate here uses control on the number of components of any
one transverse section. Connectedness enters through the full
interval of heights available for (5).

## 6. Sharper slope estimate for local changes of scale

In fact
$$
                  |a_y|+|M_{hy}|+|M_{yy}|\lesssim\epsilon^2 .     \tag{9}
$$
For the separated height multipliers $d,dv,\delta$ in
NO_RATE (3), the $L$ of (2) is paid by their $O(1/L)$
coefficients. In the remainders of the absolute pair estimates
in NO_RATE §2 order the transverse radii so that
$|u'|\le r=|u|$. At a fixed outer receiver, on
$|s|=|y-y'|\le\epsilon r$ integrate the majorant
$C(\epsilon^2|u-u'|^2+s^2)^{-1/2}$ over this cylinder.
It costs $C r^2$. On $|s|>\epsilon r$ the remainder
majorants are $O(\epsilon r/s^2)$, also costing $C r^2$
after integrating over the same transverse disk and all such
heights. Now use $\int |u|^2 f=2\pi m/5$ and the same
covariance divisor. This argument requires neither section
centering nor pointwise thickness control.
