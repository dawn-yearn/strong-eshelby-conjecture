# Transverse numerator at a highly multiple real direction

30 December 2026. This note supplies the order estimates
for [the transverse pressure period](POLYNOMIAL_PRESSURE.md).
The estimates apply in any degree $d\ge4$. The two
low-degree exceptions below imply an affine derivative
of the roof.

## 1. Coordinates and orders

Use the notation and the resolution in Sections 3–4
of [the repeated-root note](REPEATED_PERIOD.md). Rotate
so the highly multiple real direction is $p_1=0$.
In the $V=1$ chart this is $w=w_0=-1$ since
$p_1=(u+v)/2$.
With $h=H/V,\ \rho=sh$, use the experiment of
replacing the numerator factor $1$ in (6) there
by
$$
               \mathcal N/Q,\qquad
    \mathcal N=(w-w_0-(X+Y)h)^2-C_*\,s h(1-Yh).             \tag{1}
$$
The complex number $C_*$ is usually zero and is
specified below when needed. In the affine scaled
plane this numerator is
$(U+V-X-Y)^2-C_*s(V-Y)$.

At a vertical prime divisor over $H=0$ with $R$
finite and $w=w_0$, normalize orders by
$\operatorname{ord}\rho=e+b$. In this note write
$\nu$ for the normalized order. Put
$$
         \sigma=\nu(h)<1,\qquad \tau=\nu(Q)\le\sigma,\qquad
         a=\nu(w-w_0)>0 .
$$
One has $0\le\tau<1$. For the $m$ Puiseux
branches of $F(w,\rho)=\rho^{d-2}W=0$ at $w_0$
use
$$
        t_i=\nu(w-w_i(\rho)),\qquad t=\max_i t_i .
$$
By the degree bound and the logarithmic wedge argument
of Section 4 there,
$$
  \sum_i t_i\ge d-2+\tau,\qquad
  \nu(dw\wedge dh/h)\ge t.
$$
In particular
$$
                 t\ge (d-2+\tau)/m>\tau/2.
$$
It suffices to verify
$$
                        t+\nu(\mathcal N)>\tfrac52\tau .     \tag{2}
$$

## 2. The order without correction

First put $C_*=0$, so that $\nu(\mathcal N)$
is at least $2\min(a,\sigma)$. If $a\ge\tau$,
(2) follows at once. If $a<\tau$ and $t\le a$,
then $3t\ge3(d-2+\tau)/d$ exceeds
$(5/2)\tau$ for $d\ge6$. Indeed at $\tau=1$
the difference is $1/2-3/d\ge0$, and the
difference strictly increases as $\tau$ decreases.
For $m<d$, instead use
$t\ge(d-2+\tau)/(d-1)\ge\tau$
which rules out $t\le a<\tau$.

In fact in the case $t\le a<\tau$ a root can
approach no more closely than the distance to $w_0$.
For the low degrees $d=4,5$ with $m=d$, if
the inequality $t+2a>(5/2)\tau$ fails, then
$$
  \sum_i t_i\ge d-2+\tau,\qquad
    \max_i t_i=t\le a\le(5\tau/2-t)/2.
$$
We explain the needed root information directly.
Each root has
$\nu(w_i(\rho)-w_0)\ge t_i$.
Hence each such order is at least
$$
                         d-2+\tau-(d-1)t .
$$
For $d=5$ this is at least
$3-(7/3)\tau>2/3$ since $t\le5\tau/6$.
For $d=4$ it is at least
$2-(3/2)\tau>1/2$. A finite Puiseux exponent
below one has denominator at most $d$, since
all its conjugate branches occur. For $d=4$
the next possible exponent above $1/2$ is $2/3$.
For $d=5$ the next above $2/3$ is $3/4$.
In the latter case $3/4$ would use four branches,
all with $t_i\le3/4$ except possibly if $a=3/4$.
If $a=3/4$ here, $t_i\le a$ still holds.
If $a>3/4$ each such $t_i=3/4$.
If $a<3/4$ each is smaller. Thus
$3+\tau\le\sum_i t_i\le 3+t$, impossible since
$t\le a<\tau$. Consequently all roots have
orders at least $2/3$ in degree four or at
least $4/5$ in degree five. This is the special
roof considered in Section 4.

It remains to consider $t>a$ and $a<\tau$.
Here $a$ is the leading exponent of a Puiseux
root and lies strictly between zero and one.
Write $a=p/q$ in lowest terms, $2\le q\le m$.
At most $m/q$ branches can have $t_i>a$.
Indeed they must match the same leading coefficient
at that exponent, and all $q$ conjugate leading
coefficients occur with the same multiplicity.
Thus with $r=\#\{i:t_i>a\}$ we have
$$
       t+2a-\tfrac52\tau
       \ \ge\ 3a+\frac{d-2+\tau-ma}{r}-\tfrac52\tau .        \tag{3}
$$
In applying this inequality one may assume
$d-2+\tau-ma>0$. If it is nonpositive,
then $a\ge(d-2+\tau)/m$; for $m<d$ this
contradicts $a<\tau$, and for $d\ge6$ the
previous $3t$ computation applied to $3a$
already gives the result. In the remaining degrees
$d=m=4,5$, the following case analysis also works
when this numerator is nonpositive by retaining
the bound $t>a$ and the rational possibilities
for $a$.

For a positive numerator replace $r$ by $m/q$.
The lower bound as a function of $\tau$ strictly
decreases, and at $\tau=1$ gives
$$
                    (3-q)a+q(d-1)/m-5/2 .                  \tag{4}
$$
For $m\le d-1$ this is nonnegative. For $q=2$
use $a=1/2$, and for $q\ge3$ use $a\le1$.
For $m=d$ and $q\ge3$ it is at least
$$
                            3/2-3/q-q/d
$$
using $a\le1-1/q$. When $d\ge6$ this is
nonnegative by concavity in $q\in[3,d]$ and
the endpoint values. For $d=m=4,5,\ q\ge3$
use $r=1$ directly in (3), with either sign
of the numerator. At $\tau=1$ this gives
$$
                         d-7/2-(d-3)a .
$$
It is strictly improved at $\tau<1$, so only
$a>1/2$ in degree four or $a>3/4$ in
degree five need further treatment. The rational
possibilities are $2/3,3/4$ in degree four
and $4/5$ in degree five. In each case the
conjugate group of $q$ branches accounts for
all roots or all but one. A single remaining
branch has integral exponent or vanishes
identically relative to $w_0$. These cases
again give the roof of Section 4.

Finally let $m=d,\ q=2$. The numerator in
(3) is $d/2-2+\tau$, positive when
$a=1/2<\tau$. At $\tau=1$ the right side
is $-1+(d/2-1)/r$, so it suffices that
$r\le d/2-1$. For odd $d$ it may also
happen that $r=(d-1)/2$, and for even $d$
the remaining case is $r=d/2$. We address
both by one correction.

## 3. A correction fixed by the branches

Put $n=\lfloor d/2\rfloor\ge2$. Whenever
there are $n$ branches with leading term
$w_i-w_0=C\rho^{1/2}$ and $n$ with the
opposite leading term, use $C_*=C^2$ in (1).
Here $C\ne0$. The choice is independent of
the vertical prime divisor. This situation requires
$m=d$ in the cases needing a correction, and
we use the correction only when $m=d$. In odd
degree the remaining branch has integral order
at least one or is identically $w_0$.

The added term has order at least $1$.
If $a<1/2$, all $t_i=a$, impossible since
$\sum t_i\ge d-2+\tau$ for $d\ge4$.
If $a>1/2$, the $2n$ displayed branches
have $t_i=1/2$. For even $d=2n$ this
requires $n\ge 2n-2+\tau$, hence $n=2$
and $\tau=0$, harmless. For odd $d=2n+1$
the possible remaining contact has order at least
$n-1+\tau$. Thus $t+1>5\tau/2$, and since
$\nu(\mathcal N)\ge\min(1,2\sigma)$, (2) follows.
When $a=1/2$ and neither leading term matches,
all $t_i=1/2$, giving at most the same harmless
even case. We may therefore suppose one of the
two leading terms matches, say $C\rho^{1/2}$.

Write $a'=\nu(w-w_0-C\rho^{1/2})>1/2$.
The opposite group and any remaining odd branch
have contact $1/2$. In particular
$$
  t\ \ge\  \frac{d-2+\tau-(d-n)/2}{n}
              \ \ge\ \tfrac32-\frac{2-\tau}{n}
              \ \ge\ \tfrac12+\tfrac12\tau .
$$
This suffices for all the terms of the corrected
numerator except possibly
$(w-w_0)^2-C^2\rho$, whose order is
$1/2+a'$. It also suffices for that term when
$a'\ge1$, or when
$a'\ge3/2-(2-\tau)/n$.
In the remaining case at most $n/2$ branches
of the matching group have contact greater than
$a'$. The next exponent $a'$ would then
have to occur in the Puiseux expansion, and
the conjugates fixing $\rho^{1/2}$ give at
least two different coefficients there because
$1/2<a'<1$. If none has greater contact,
the lower bound on the group's mean just derived
already contradicts the remaining case. Otherwise
the sum bound improves to
$$
             t\ge 3-a'-2(2-\tau)/n .
$$
It follows that $t+1/2+a'-5\tau/2$
is at least $3/2-3\tau/2>0$ for $n\ge2$.
This proves (2) after correction.

## 4. Low-degree exceptions

In the outstanding cases of Section 2 all $d$
branches have $w_i-w_0=O(\rho^{a_0})$, with
$a_0=2/3$ for $d=4$ and $a_0=4/5$
for $d=5$. The polynomial $F(w,\rho)$ is
monic up to a nonzero constant in $w$ since
$m=d$. Taking the elementary symmetric polynomials
of its roots relative to $w_0$ shows that
$$
       W_{\rm phys}=P(u,v)+uv
             =\sum c_{ij}(u+v)^i v^j,\qquad
                 i(1-a_0)+j\le d(1-a_0)
$$
for every nonzero coefficient. Indeed the corresponding
term of $F(w,\rho)$ is
$c_{ij}(w+1)^i\rho^{d-i-j}$, and its exponent
of $\rho$ must be at least $a_0(d-i)$.
Thus $j\le1$, and $j=1$ allows only $i\le1$.
As $u+v=2p_1,\ v=p_1-i p_2$, the derivative
$\partial_{p_2}P$ is affine. A body with both
marked rows is an ellipsoid in this case by Section 2
of [the dilation support theorem](DILATION_SUPPORT.md).
This is incompatible with $d>2$.
