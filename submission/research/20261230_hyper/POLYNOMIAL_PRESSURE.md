# All polynomial squared roofs under the two physical laws

30 December 2026. Proof candidate using the two physical
laws, embedded resolution and analytic continuation of
a transverse derivative. This uses the full horizontal
pressure law for $c\ne0$.

## 1. Theorem

Suppose $P(u,v)$ is a degree-$d$ polynomial real
on the physical slice $v=\bar u$, with
$u=p_1+i p_2,\ v=p_1-i p_2$. Let $D$
be a nonempty bounded connected component of
$P(u,\bar u)>0$ with smooth regular zero boundary.
Take the body
$$
         \Omega=\{(p,z):p\in D,\ z^2<P(u,\bar u)\}.
$$
Assume the [physical potential laws](../../knowledge/EQUIVALENCE.md)
$$
             N_z\ \text{affine},\qquad
             H^{\rm pot}_{zz}-cN\ \text{quadratic}
                          \quad\text{in }\Omega .             \tag{1}
$$
Then **$\Omega$ is an ellipsoid**. There is no
restriction on the degree or top form of the
polynomial. The polynomial roof hypothesis is a
substantial extra condition beyond (1). The new
[higher period proof](HIGH_PERIOD.md) addresses
the case of a highly multiple real direction in
the presence of isotropic factors. That step uses
the invariant cycle theorem and needs independent
adversarial review.

## 2. An entire expression with positive value at the original pole

Translate the horizontal origin into $D$. Reflection
forces $N_z=az$ in (1). The cases $d\le2$
are immediate by boundedness and the regular rim,
and $d=3$ follows from
[the single-row cubic argument](ODD_SPHERE.md).
When each leading multiplicity is at most
$2(d-1)/3$, use
[the repeated-root theorem](REPEATED_PERIOD.md).
Take $d\ge4$ with a factor exceeding the stated
threshold. It is a real direction since its multiplicity
exceeds half of $d$. Rotate so this direction is
$p_1=0$; in isotropic coordinates it is $u+v=0$.
In fact the remaining factors have individual
multiplicity $< (d+2)/3\le 2(d-1)/3$. The
claim for $d\le6$ follows since two isotropic
factors would leave at most $d-2\le2(d-1)/3$
copies of any real factor.

At a horizontal pole $p$ on the midplane put
$$
     B(q,p)=P(q)+|q-p|^2,\qquad
     F(p)=\frac1{2\pi}\int_D
               \frac{\sqrt{P(q)}(q_1-p_1)^2}{B(q,p)^{5/2}}\,dq .
$$
Here $P(q)$ denotes the actual real roof polynomial
at $q$. This gives $F(0)>0$. The first axial
derivative of $H^{\rm pot}$ can be transferred
to the boundary and the next one taken at the pole,
yielding
$$
  H^{\rm pot}_{zz}(p,0)
          =-\frac1{4\pi}\int_D\sqrt{P(q)}B(q,p)^{-1/2}\,dq .
$$
Differentiating twice horizontally and using (2)
of the repeated-root proof gives
$$
                  H^{\rm pot}_{11zz}(p,0)
                         =a/2-3F(p)/2 .                      \tag{2}
$$
Thus $F$ has an entire extension on the complex
horizontal plane. For $c=0$ this is because it
is constant. Otherwise, if both isotropic directions
are absent from $P_d=0$, (1)–(2) reduce the
claim to the [entire horizontal Hessians](ENTIRE_HORIZONTAL.md).
When the isotropic directions occur, their common
multiplicity is less than $(d+2)/6<2(d-1)/5$
by the high multiplicity already assumed and
$d\ge4$. Thus the
[higher period proof](HIGH_PERIOD.md) gives a
polynomial $N$, again sufficient by (1)–(2).

For later use, (1) supplies both marked rows in
[the dilation support theorem](DILATION_SUPPORT.md).
Indeed $T=\partial_t,\ t=z^2/2$ satisfies
$T H^{\rm pot}=(N_3-N_5)/2$ globally in the
common radial coordinates. The two sides have
five-dimensional Laplacian $T N_3$ and both
decay, so this follows by Liouville. With $A=T
H^{\rm pot}$, one has $H^{\rm pot}_{zz}=A+2tT A$.
By (1) the latter is affine in $t$ with constant
coefficient inside, since $N_3(p,t)=N_3(p,0)+at$.
The regular solution for $A$ is affine in $t$
as well, with constant coefficient. Hence $T N_5$
is constant.

## 3. The large pole and the correction

Use the compact cycle of Section 2 and the scaled
coordinates of Sections 3–4 of
[the repeated-root note](REPEATED_PERIOD.md).
Specifically the isotropic observation is
$(X/s,Y/s)$, the scaled coordinates
$U=su,\ V=sv$, and
$$
          R=s^2P(U/s,V/s),\qquad Q=R+(U-X)(V-Y).
$$
Up to a fixed nonzero factor the form for $F$ is
$$
       \frac{R^{1/2}}{Q^{5/2}}
                         (U+V-X-Y)^2\,dU\wedge dV.
$$
The carried period is unchanged on replacing the
squared numerator by
$$
                     (U+V-X-Y)^2-C_* s(V-Y) .                \tag{3}
$$
Indeed the term with $V-Y$ is proportional to the
derivative in the first observation coordinate of
the period for $N_{zz}$. This derivative is zero
near the initial pole and stays zero along each
continuation. The factor of $s$ is allowed on
every fixed fiber. The number $C_*$ depends
only on the branches of the fixed polynomial
$P+uv$, as specified by
[the transverse order calculation](TRANSVERSE_ORDERS.md).
The exact coefficient of the differentiated period
does not matter since the derivative is zero.

The entire expression just established means the
value of this period along the complex line is
single-valued, even if the transported cycle itself
depends on the path.

## 4. Decay

In the affine scaled chart at a prime divisor above
$s=0$, the estimate for the form without the
factor (3) divided by $Q$ already has positive
order by Section 4 of the repeated-root proof.
The extra factor has no pole there since $Q$
is either a pole or generically nonzero. At a prime
divisor above the projective line at infinity $H=0$
where $R$ has a pole, the form again has positive
order. Here and below use (3) homogenized to
degree two.

At a divisor over infinity with $R$ finite
and limiting projective direction **different**
from the exceptional one, the previous estimate (7)
there must be modified by subtracting $\operatorname{ord}Q$.
For a root of multiplicity $m$ it remains positive
if $m\le 2(d-1)/5$. This follows directly from
$$
 \frac{(d-2)(e+b)+c_0}{m}-\frac52 c_0
       \ \ge\ \frac{d-2}{m}e+
                  \left(\frac{d-1}{m}-\frac52\right)b ,
 \quad e=\operatorname{ord}s,\quad b=\operatorname{ord}H,
 \quad c_0=\operatorname{ord}Q\le b .                        \tag{4}
$$
[The second-direction estimate](SECOND_DIRECTION.md)
handles a different root above this smaller threshold.
The only possible degree and multiplicity pairs for
that root are $(5,2)$ and $(8,3)$. There one
subtracts a compactly localized exact differential
along each fixed fiber to give the same positivity.

At the exceptional direction the new form differs
from (6) of the repeated-root proof by precisely
the factor (1) divided by $Q$ in the transverse
order calculation. That calculation gives positive
order there unless a horizontal derivative of
$P$ is affine. In that event the marked rows
just proved give an ellipsoid by the dilation
support theorem, contrary to $d>2$.

Whenever the orders at all vertical prime divisors
are positive, [compact transport](PERIOD_TRANSPORT.md)
gives decay of the continued period as $s\to0$,
uniformly in the argument of $s$. For uniformity,
first transport the compact cycle around a single
small circle $|s|=s_0$. This is a compact family
of initial cycles away from all horizontal divisors.
Use the same radial construction for each starting
angle. The bounds, including those for derivatives
of the initial maps, are uniform by compactness.
All paths are evaluating the same entire function
$F(X/s,Y/s)$. Thus $t\mapsto F(tX,tY)$
is entire in one variable and tends to zero
uniformly at infinity. Liouville's theorem forces
it to vanish, contradicting $F(0)>0$.
