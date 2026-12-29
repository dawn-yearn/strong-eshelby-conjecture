# A rigidity criterion from the signed level error

> Selected AI-assisted working note. Not an independently verified proof. Unreleased dependencies are explicitly marked; the selection is not a complete proof archive. Original source SHA-256: `FAE524C062EB2153E06DE610B9311E361AF0419A708EF903EEAAC7A9B31A326D` (before public link formatting).

29 December 2026. With the same smooth five-dimensional clamped equation and matching ellipsoid as [the finite comparison](confocal_comparison.md), there is an exclusion even in part of the case $C_E>0$. This step uses both stationarity and the global estimate. The conductor need not be close to the ellipsoid.

## 1. Result

Let $E$ have the same capacity as $K$, the same $Q,\lambda$ with $\lambda>0$ in the clamped equation, squared axes $s_j$, $L=\max s_j,\ m=\min s_j$, and $k=5|E|/\operatorname{cap}E$. Put $\beta=\lambda L/k$ (a new dimensionless ratio in this note). Any one of the following conditions suffices for $K=E$.

1. $\beta\le 19/20$.
2. The minimum squared axis has multiplicity at least two and $\beta\le 7/5$.
3. For every finite $y\ge0$,
$$
   W(y)(1-\beta y)+\int_0^y\frac{W(v)(1-\beta v)}{1+v}\,dv >0 ,
   \quad W(v)=\frac{m/L+v}{1+v}
                 \prod_j\left(\frac{s_j/L}{s_j/L+v}\right)^{1/2}. \tag{1}
$$

For the original laws this is a partial theorem on the aligned smooth lift. Matching is available for $Q\succeq0$ as in the earlier matching proof *(unreleased working reference: `research/20261228_audit/MATCHING.md`)*. The derivation below assumes the existence of the comparison ellipsoid and does not use any sign of $Q$ separately.

## 2. Reducing the signed inequality to a scalar kernel

Use $A,f_j,\ell,H,\mathcal E$ in the comparison. Differentiation of (5) there gives ${\cal E}'=A H''$. Write $f=f_i$ for any longest axis. By (5),(8) there,
$$
 h=H'/f'\ \text{ is nonnegative and nondecreasing},\qquad f'=k/(L+\ell).
$$
It is locally absolutely continuous with finite left limit at $1$ and finite right limit at $0$. The signed identity (14) with the **shortest** squared axis gives
$$
 0\ge \int_0^1 w(t)(h f')'(t)\,dt,\quad
       w(t)=(m+\ell(t))(1-\lambda\ell(t)/k) A(t).             \tag{2}
$$
View $dh$ on $[0,1]$ as including mass $h(0+)$ at zero, none at one. Expanding and integrating in the other order gives
$$
 \int_{[0,1]}\left[w(r) f'(r)+\int_r^1 w(t) f''(t)\,dt\right]dh(r).
$$
This is legitimate because $w$ is bounded down to zero, $w(0)=0,\ f'(0)=0$, and $f''$ is nonnegative and integrable. The bracket at $r>0$ is exactly $k$ times the left side of (1) at $y=\ell(r)/L$, by $f'(t)=k/(L+\ell(t))$. The bracket at zero is the limit at infinity.

The limit is strictly positive under (1). Indeed $W'/W=-5/(2y)+O(y^{-2})$ at infinity, so the derivative of the left side is $(\beta/2+o(1))W>0$ there. Thus (2) forces $dh=0$, so $H'=0$, and equality in (1) of the comparison proves $K=E$.

## 3. Uniform scalar bounds

For $W_0=(1+y)^{-5/2}$, write $W_1=W_0\sqrt{y/(1+y)}$.
The ratio $W/W_1$ is nonincreasing on $y>0$. Indeed
$$
 (\log(W/W_0))'=
  \frac1{m/L+y}-\frac1{1+y}
       -\frac12\sum_j\left[\frac1{s_j/L+y}-\frac1{1+y}\right]
 \le \frac12\left(\frac1y-\frac1{1+y}\right).
$$
If the shortest axis is repeated then $W/W_0$ is itself nonincreasing. For $y\le1/\beta$ condition (1) is automatic. For $y>1/\beta$ the positive part of the integral occurs before its negative part, and the evaluation term is negative. We can therefore bound the left side below by its value using $W_j$ times $W(1/\beta)/W_j(1/\beta)$ whenever the corresponding ratio is nonincreasing.

Put $z=(1+y)^{-1}<\beta/(1+\beta)$, and $d_j(z)=(1-z)^{j/2}$ for $j=0,1$. The integral with $W_j$ up to infinity is
$$
 B_0=2/5-4\beta/15,\qquad B_1=\pi(1-\beta)/16
$$
by elementary beta integrals. At finite $y$ the expression in (1) with $W_j$ equals
$$
 B_j+\int_0^z(\beta-(1+\beta)v)v^{1/2}d_j(v)\,dv
      -(\beta-(1+\beta)z) z^{3/2}d_j(z).
$$
Since $d_j(v)\ge d_j(z)$ on this integration interval, the expression is at least
$$
 B_j+ d_j(z) z^{3/2}\left(-\frac\beta3+\frac35(1+\beta)z\right)
 \ \ge\ B_j-\frac{2\beta}{15}
                  \left(\frac{\beta}{3(1+\beta)}\right)^{3/2}.
$$
The last minimum uses $z=\beta/(3(1+\beta))$ in the term without $d_j$. The bound is decreasing in $\beta$ and positive for $j=0,\beta=7/5$ and $j=1,\beta=19/20$, even replacing $\pi$ by $3$ in the second case. This proves the two explicit tests.

## 4. Scope and checks

This strictly expands the algebraic data covered by the test $C_E\le0$. At $s_j=1$ one has $k=1/3,\ Q_j=(1-2\lambda)/5,\ C_E=k(6\lambda-1)/2$. Take $\lambda=1/4$ and perturb the squared axes so that the last three remain equal, the first two are different and all three groups are distinct. Continuity preserves $Q\succ0,\ C_E>0,\ \beta<19/20$. These data can themselves be realized by the aligned ellipsoids, setting $c=a/(2(a+\lambda))$. The theorem concerns arbitrary candidates matching these data.

[Direct quadrature](check_signed.py) tests the reordering for a family of monotone inputs, including an initial atom. Across 12 settings the two orders agree within $3\cdot10^{-15}$. With squared axes $(0.91,1,0.82,0.82,0.82)$ and $\beta=1.4$ the data give approximately $\lambda=0.406,\ C_E=0.209,\ \min Q_i=0.028$. The scalar test has real limitations. At equal axes and $\beta=1.49$, its minimum is negative by the exact $j=0$ calculation, and this persists for unequal nearby axes. One cannot discard the more structured features of the level errors if one uses this kernel on the full parameter range.

[Independent audit](../20261229_structure/CONFOCAL_AUDIT.md) of the finite energy inequality is supplemented by a second agent review of the signed identities and §§1–3 of this note. No gap was reported. These are internal checks.
