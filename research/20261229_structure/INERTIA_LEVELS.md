# A signed test using the conductor's own inertia

> Selected AI-assisted working note. Not an independently verified proof. Unreleased dependencies are explicitly marked; the selection is not a complete proof archive. Original source SHA-256: `00A7ECFAB3103A854139C06279EC80A10DD5DAA0F3FE59E4BB85CCB4031EC1D5` (before public link formatting).

29 December 2026. I audited (12)–(14) of
[the confocal comparison](../20261229_principal/confocal_comparison.md)
and [the signed criterion](../20261229_principal/signed_levels.md).
I find no sign, normalization or endpoint issue in those steps.
The same scalar criterion can be used without any matching
ellipsoid. In this version the five input parameters are the
actual capacitary second moments. It is a sufficient criterion,
including in cases with indefinite far quadratic.

## 1. Statement

Let $K\subset\mathbb R^5$ be a smooth bounded solid with connected
exterior, equilibrium potential $u$ equal to one on $K$ and
zero at infinity, $\mu=-\Delta u,\ c_0=\int d\mu,\ V=|K|$.
Use the capacitary centroid as origin. Suppose that for some
$\gamma>0$
$$
             S[X\mu+\gamma\,\nu\,dS]\quad\text{is affine in }K,
$$
where $S$ is the positive Newtonian layer. This includes the
clamped equation with $\lambda=1/\gamma$ in the comparison note,
since $S[X\mu]=Xu-2\nabla\Delta^{-1}u$. Write $p_j>0$ for the
eigenvalues of $\int X\otimes X\,d\mu$, and set
$$
        L=\max p_j,\qquad m=\min p_j,\qquad
        \beta=L/(\gamma V).
$$
Then $K$ is an ellipsoid if, for every finite $y\ge0$,
$$
   W(y)(1-\beta y)+\int_0^y\frac{W(v)(1-\beta v)}{1+v}\,dv
            \ \ge\ 0,\quad
   W(v)=\frac{m/L+v}{1+v}
            \prod_j\left(\frac{p_j/L}{p_j/L+v}\right)^{1/2}.       \tag{1}
$$
In particular the uniform tests $\beta\le19/20$, or
$\beta\le7/5$ for repeated minimum, apply by Section 3
of the signed criterion. Equality in (1) at isolated parameters
is harmless in this version.

In the aligned physical setting write $a=(N_3)_z/z$ in the
solid, $\alpha=2c,\ d=1-\alpha$ with $0<c<1/2$.
Here $\gamma=\alpha/(da)$. Each of the three vertical
capacitary second moments equals $V/a$, since
$a X_j d\mu=\nu_j dS$ for those coordinates. Thus
$\beta=(d/\alpha)L/p_{\rm vert}$, giving a test on the
actual solid. In fact all the input ratios can be evaluated
from the ordinary physical volume moments. If the lateral axes
diagonalize the physical centroidal moment tensor with entries
$I_1,I_2,I_3$, then
$$
       (p_j)_{j=1}^5=\frac{2\pi}{a}(I_1,I_2,I_3,I_3,I_3).
$$
On a smooth positive-radius graph this follows by
$d\mu=R(p)\,dp\,d\omega/a$ for $\omega\in\mathbb S^2$
and $\int\omega_j^2d\omega=4\pi/3$, then integration of
the original vertical intervals. In particular if $I_3$
is largest, $c\ge10/39$ suffices, or $c\ge5/24$ if
the minimum is repeated among the five entries.

## 2. Isoperimetry with moving second moments

Use [the capacity identities](../20261226_geometry/CAPACITY_INERTIA.md)
and [orthogonal increments](../20261226_principal/energy_gap.md).
Write $V_t=|\{u>t\}|$ for $0<t<1$ with $V_1=V$, and put
$$
 s=2\int_t^1 V_r\,dr,\qquad
 M_j=p_j+s,\qquad G=\operatorname{diag}(M_j),\qquad
 \mathcal D=(1/V_t)'-\operatorname{tr}G^{-1}\ge0.
$$
The prime here is in $t$. At regular levels with
$g=|\nabla u|$, outward normal $\nu$,
$$
 R_j=\int_{\{u=t\}}\left|\nu_j/g-V_t X_j/M_j\right|^2g\,dS,
 \qquad \sum_j R_j=V_t^2\mathcal D.
$$
Indeed $\int X_j^2g=M_j,\ \int X_j\nu_j=V_t$. Regard
$V_t$ also as a function of $s$. This parameter increases
from zero to infinity as $t$ decreases from one to zero.
Normalize using the volume of the ellipsoid
with the given flux mass and inertia,
$$
 V_*(s)=|B_1|(5/c_0)^{5/2}\sqrt{\det G},\qquad z(s)=V_*(s)/V_t .
$$
At infinity $z\to1$ by the monopole asymptotics. Indeed the
large levels are asymptotic to a sphere of radius $r$,
with $M_j\sim c_0 r^2/5$. Logarithmic differentiation gives
$$
              -(\log z)_s=\tfrac12\mathcal D,
              \qquad z\ge1.                                    \tag{2}
$$
The crucial strengthening is
$$
   \boxed{\qquad
       -z_s\ge\frac{5z}{2(L+s)}(z^{2/5}-1)
                \ge\frac{z-1}{L+s}.
       \qquad}                                                  \tag{3}
$$
The second inequality is strict for $z>1$ by strict convexity
of $z^{7/5}$. For the first, Cauchy and isoperimetry applied
to $G^{-1/2}\{u>t\}$ give
$$
 \begin{split}
    \sum_j M_j R_j+5V_t^2
     &=\int_{\{u=t\}}\frac{\nu^\top G\nu}{g}\,dS\\
     &\ge\frac1{c_0}
            \left(\int_{\{u=t\}}\sqrt{\nu^\top G\nu}\,dS\right)^2
       \ge 5 V_t^2 z^{2/5}.
 \end{split}
$$
This yields (3) from (2) since $\max M_j=L+s$.
Local absolute continuity follows from coarea and
$ds/dt=-2V_t$. Thus
$$
                         h(s)=(L+s)(z(s)-1)
$$
is nonnegative, nonincreasing, and strictly decreasing wherever
positive.

## 3. Applying the signed moments

For $j=1,2$, orthogonal increments give
$$
  \int_0^1(\gamma V-s)^j\mathcal D\,dt
        =\sum_i (p_i+\gamma V)^j L_{ii},
            \qquad L_{ii}\ge0
$$
with $L_{ii}$ as in that note. Multiply the first identity by
$m+\gamma V$ and subtract the second. As
$\mathcal D|dt|=(-z_s)ds/V_*(s)$, this proves
$$
     0\ge\int_0^\infty
          \frac{(m+s)(\gamma V-s)}{V_*(s)}(-z_s)\,ds.            \tag{4}
$$
Write $-z_s=(-h_s)/(L+s)+h/(L+s)^2$. Replace $h(s)$
by the tail of the positive measure $-dh$, allowing a mass
$h(\infty)$ at infinity. Fubini in (4) gives the integral
of the left side of (1) at $y=s/L$ against that measure,
times the positive factor $\gamma V/V_*(0)$.
Indeed $V_*(0)/V_*(s)$ is exactly the product in (1).
The integrands are absolutely integrable thanks to
$h(0)<\infty$ and $V_*(s)\asymp s^{5/2}$ at infinity.

If $z(0)>1$, (3) gives positive $-dh$ on a small
interval about zero, where the kernel in (1) is strictly
positive. This contradicts (4) under (1). Thus $z(0)=1$,
forcing $z\equiv1,\ \mathcal D=0$. The vanishing of all
$R_j$ then gives ellipsoidal levels as in the capacity note,
and $K$ itself is an ellipsoid.

## 4. What centering does

In the chosen centroid coordinates in fact $h(\infty)=0$.
Let $r=(c_0/(3|\mathbb S^4|t))^{1/3}$. The far multipole
expansion, with no dipole, gives the level radius in direction
$\theta$ as
$$
  r\left(1+r^{-2}Y_2(\theta)+r^{-3}Y_3(\theta)+O(r^{-4})\right),
$$
where $Y_j$ are degree $j$ spherical harmonics, with
differentiated estimates. The density of $g\,dS$ under this
parametrization is $c_0/|\mathbb S^4|$ times
$1+O(r^{-2})$ and its total integral is $c_0$.
The zero spherical means therefore give
$V_t=|B_1|r^5(1+O(r^{-4}))$,
$\operatorname{tr}G=c_0r^2(1+O(r^{-4}))$.
Since $G=(c_0r^2/5)I+O(1)$, its determinant has no relative
term of order $r^{-2}$ or $r^{-3}$. Consequently
$z=1+O(s^{-2})$.

Centering alone does not remove the finite negative interval
of the kernel outside (1). A possible further improvement would
be a quantitative strengthening of (3) from harmonic moments.
The isoperimetric proof of (3) itself only uses the flux mass,
the second moments and the first two signed moment identities.

## 5. A finite exclusion at arbitrary positive parameter

Even where (1) fails, a large enough discrepancy of the actual
inertia from the ellipsoid value is impossible. In physical
variables the discrepancy is particularly simple,
$$
             z_0=z(0)
                 =\frac{|B_3|\,5^{3/2}\sqrt{I_1 I_2 I_3}}
                              {|\Omega|^{5/2}}\ge1 .
$$
This follows by substituting the five moment entries and
$c_0=2\pi|\Omega|/a,\ V=2\pi I_3$ in the volume ratio.
The same formula applies with $z_0=V_*(0)/V$ for arbitrary
five-dimensional conductors satisfying the signed condition.

Set $w(y)=(1+y)(1-\beta y)W(y)$, $q=z_0^{-2/5}$, and
$F_q(y)=((1+y)/(q+y))^{5/2}$. Writing $z(Ly)$ as
$\widehat z(y)$, the **first** inequality in (3) gives
$$
      \big[(1+y)(1-\widehat z^{-2/5})\big]'\le0,\qquad
                  1\le\widehat z(y)\le F_q(y).
$$
By (4), after a positive rescaling, one has
$$
  0\ \ge\ \int_0^\infty w(-\widehat z')\,dy
    = w(0)(z_0-1)+\int_0^\infty w'(\widehat z-1)\,dy
    \ \ge\ w(0)(z_0-1)
         +\int_0^\infty \min(w',0)(F_q-1)\,dy .                 \tag{5}
$$
The last lower bound must be strictly negative for a
nonellipsoid, as verified at the end of this section.

The lower bound in (5) is positive as $z_0\to\infty$ at any
fixed input ratios and $\beta>0$. Indeed $w(0)=m/L>0$;
on a fixed interval about zero the negative integral costs
$O(1+q^{-3/2})=O(1+z_0^{3/5})$, and away from zero it is
uniformly bounded. Consequently (5) gives an upper bound for the
physical inertia discrepancy for every fixed positive parameter
and moment ratios.

If the minimum is repeated then $w'<0$ before a single point
$y_*>1/\beta$, and $w'>0$ thereafter. In fact two minimal
factors in $W$ cancel $m/L+y$ in $w$, leaving
$w=C(1-\beta y)\prod_{j=1}^3(a_j+y)^{-1/2}$ with $a_j>0$.
Thus $y_*$ is the unique root of
$\sum_{j=1}^3(y-1/\beta)/(a_j+y)=2$ in $y>1/\beta$.
In this case the last bound in (5) is exactly
$$
      w(y_*)[F_q(y_*)-1]
                  +\int_0^{y_*}w(y)(-F_q'(y))\,dy .             \tag{6}
$$
For isotropic inertia $y_*=2+3/\beta$ and the last integral
is elementary, with integrand
$(5/2)(1-q)(1-\beta y)(q+y)^{-7/2}$.

For the strictness in (5), equality would require
$\widehat z=F_q$ wherever $w'<0$, in particular in a whole
neighborhood of $y=1/\beta$, since $w'<0$ there. If
$z_0>1$, then $F_q>1$ there and the first inequality in
(3) is an equality almost everywhere on this interval. This
forces equality in Cauchy and isoperimetry above. A regular
level is then an ellipsoid, possibly translated. Its equilibrium
flux is the given level flux divided by $t$, by exterior
uniqueness, and its center is the fixed flux centroid by testing
the level truncation against linear functions. For such a centered
ellipsoid $V_t=V_*(s)$, contradicting $\widehat z>1$.

### One explicit consequence

Suppose the minimum is repeated and $\beta\le3/2$. Then
$$
                         z_0<10/9 .
$$
Indeed $w$ is bounded below by a positive multiple of
$w_b=(1-3y/2)/(1+y)^{3/2}$. First increase $\beta$
to $3/2$, which decreases $w$. Then use that the ratio
of the factors multiplying $1-3y/2$ is nonincreasing, by
the three factors displayed above, and take its value at $2/3$.
Apply (5)–(6) with $w_b$ in the integral against
$-\widehat z'$. Its turning point is $4$, and (6) reduces to
$$
       (1-q)^2 q^{-5/2}+1/\sqrt5-1/\sqrt{4+q}.
$$
This is positive for $0<q\le959/1000$. Equivalently,
$(1-q)\sqrt{5(q+4)}(\sqrt5+\sqrt{q+4})/q^{5/2}>1$.
The ratio decreases in $q$ by logarithmic differentiation,
and at $959/1000$ the strict inequality follows already from
$\sqrt5>2.236,\ \sqrt{4.959}>2.2268,\ \sqrt{.959}<.9793$.
Hence $q>959/1000$, giving the claimed bound on $z_0$.
