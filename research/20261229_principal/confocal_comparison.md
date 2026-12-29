# A comparison with a fixed family of confocal level sets

> Selected AI-assisted working note. Not an independently verified proof. Unreleased dependencies are explicitly marked; the selection is not a complete proof archive. Original source SHA-256: `CBC0848D23F882EB7259A2220046BD5920C155F305C4A621CE381FC99F79642F` (before public link formatting).

29 December 2026. This is a finite comparison for two different solids. The Hilbert projection and the level moments come from [capacitary inertia](../20261226_geometry/CAPACITY_INERTIA.md) and [orthogonal increments](../20261226_principal/energy_gap.md). Here the coefficients of the trial field are frozen using the **comparison ellipsoid** at all levels. There is no affine interior law assumed until the application.

## 1. Inequality

Let $K$ be a bounded smooth solid in dimension five with connected exterior. Let $u$ be its equilibrium potential, one on $K$, tending to zero at infinity, and $\mu=-\Delta u$, $p_i=\int X_i^2\,d\mu$. Let $E$ be any centered ellipsoid with the same capacity, in axes with squared lengths $s_i>0$. Use $k=5|E|/\operatorname{cap} E$ as in [the two-contact note](two_contacts.md). Then
$$
    \boxed{\qquad
        |K|+\tfrac32|E|\ \le\ \tfrac{k}{2}\sum_i p_i/s_i .
            \qquad}                                             \tag{1}
$$
Equality requires $K=E$. The origin for $p_i$ is the center of $E$, with no centering requirement for $K$. A different choice of center is allowed by translating the coordinates. For the application to the conjecture the identity with a positive remainder below is more informative than just (1).

## 2. The field comparison

Use $0<t\le1$, $K_t=\{u>t\}$ for $t<1,\ K_1=K,\ V(t)=|K_t|$. Superscript $E$ denotes the corresponding data for $E$. The ellipsoid levels have axes $s_i+\ell(t)$ in squared units. More precisely, with $F(l)=\prod_i(s_i+l)^{-1/2}$, $G_0=(\prod_i s_i)^{1/2}$,
$$
 \begin{split}
 t&=\frac{G_0}{2k}\int_{\ell(t)}^\infty F(l)\,dl,\qquad
 A(t)=G_0 F(\ell(t)),\\
 f_i(t)&=\frac{G_0}{2}\int_{\ell(t)}^\infty\frac{F(l)}{s_i+l}\,dl,
 \qquad \sum_i f_i=A.
 \end{split}
$$
Indeed the equilibrium field of $E$ is the single layer given by differentiating its Newtonian potential under dilation, divided by $k$. Differentiating the integral gives the indicated level parameter. The relations are
$$
  A(1)=1,\quad \ell'=-2k/A,\quad f_i'=k/(s_i+\ell),\quad
                 A f_i''=2(f_i')^2.                              \tag{2}
$$

In the full-space Dirichlet vector norm take
$$
 w_i(X,t)=X_i f_i(\min(t,u(X))),\qquad
 {\cal E}(t)=\|w(\cdot,t)-A(t)\nabla N_{K_t}\|_{\dot H^1}^2 .
$$
The equilibrium of the trial body $K$ is used inside $w$. For $E$ the error is identically zero by the integral formula for $N_{E_t}$, since the lower confocal parameter on the original scale is the larger of the two parameters.

One has for every $t$
$$
 {\cal E}(t)=
   \int_0^t\sum_i f_i'(v)^2
        \left[p_i+2\int_v^1 V(r)\,dr\right]\,dv - A(t)^2 V(t).   \tag{3}
$$
Indeed the crossed term follows by integration over $K_t$ of $\operatorname{div}w=A(t)$. The squared norm of $\nabla N_{K_t}$ is $V(t)$ by Plancherel. For $w_i=X_i b_i$, the terms apart from $X_i^2|\nabla b_i|^2$ in the squared gradient integrate to zero by the divergence theorem. The coarea formula and testing $\Delta(u-v)_+$ against $X_i^2$ give the bracket, which is the corresponding second moment of the surface flux on the level $v$. These operations are justified as in the two notes cited above, or by approximation first cutting off close to $v=0$. Here $f_i(v)=O(v^{5/3})$ and $u=O(|X|^{-3})$. The distributional Laplacian of the truncation used for the moment is $-\mu+|\nabla u|\,dS_{\{u=v\}}$ for regular $v$. The exterior critical set has zero volume by analyticity, so $V$ is locally absolutely continuous away from $0$, up to $1$ by the smooth boundary and Hopf. Continuity extends the field identity to the critical levels as well.

## 3. A derivative with a nonnegative remainder

Take differences $K-E$ denoted by $\delta$, and put
$$
       G(t)=\int_t^1\delta V(r)\,dr,\qquad
       H(t)=A(t)G(t)+\tfrac12\sum_i f_i(t)\delta p_i.
$$
Subtract the zero-error version of (3) and differentiate. By (2),
$$
   {\cal E}'=\sum_i(f_i')^2(\delta p_i+2G)+(A^2G')'
                        = A H''.                               \tag{4}
$$
Equal capacity means the leading monopoles agree at infinity. Hence
$\delta V(t)=O(t^{-4/3})$ as $t\to0$, by enclosing both low level surfaces in the same spherical annulus of bounded width at radius comparable with $t^{-1/3}$. In particular $G=O(t^{-1/3})$. Here $A\asymp t^{5/3},\ A'=O(t^{2/3})$, so $H=O(t^{4/3}), H'=O(t^{1/3})$, and (3) by subtraction gives $\mathcal E=O(t^2)$. Therefore
$$
 \boxed{\displaystyle
 H'(t)=\frac{\mathcal E(t)}{A(t)}
            +\int_0^t\frac{A'(s)}{A(s)^2}\mathcal E(s)\,ds
               \ge0 .}                                         \tag{5}
$$
At $t=1$, $H'(1)=-(|K|-|E|)+\tfrac k2\sum_i\delta p_i/s_i$. Since each $p_i^E=s_i|E|/k$, this proves (1).

Equality forces $w(\cdot,1)=\nabla N_K$ everywhere by (5), with the decaying representatives. On the exterior side of the boundary the curl of $w$ therefore vanishes. This makes $(X_i f_i'(1))_i$ parallel to $\nabla u$, which is a nonzero normal by Hopf. Every boundary component lies on a level of $\sum_i X_i^2/s_i$, and the level cannot be zero. Each such component is open and closed in its level ellipsoid, so is that entire ellipsoid. Nested boundary components would disconnect the exterior. The only possible scale is one by equal capacity.

An additional consequence helpful for integration in the level parameter is
$$
 \begin{split}
 H(t)&=\int_0^t
   \left[\frac{1}{A(s)}+(t-s)\frac{A'(s)}{A(s)^2}\right]
                                         \mathcal E(s)\,ds,\\
 tH'(t)-H(t)&=\frac{t\mathcal E(t)}{A(t)}
   +\int_0^t\frac{sA'(s)-A(s)}{A(s)^2}\mathcal E(s)\,ds\ge0.
 \end{split}                                                     \tag{6}
$$
The last inequality uses convexity of $A$ with $A(0)=0$. Thus $H(t)\le t H(1)$. Vanishing of $H(1)$ also forces equality in (1) by continuity.

## 4. A quadratic objective with the prescribed exterior coefficients

Let $Q$ be the Hessian produced by the ellipsoid $E$ with parameter $\lambda$ in (3) of the [contact note](two_contacts.md), without a sign assumption on $Q$. It is convenient to write
$$
 Q_i=f_i(1)-2\lambda\int_0^1 \frac{f_i(t)}{A(t)}\,dt.
$$
Indeed $J_E=2\int_0^1 N_{E_t}\,dt$ by the layer cake, with interior Hessian entries $2\int_0^1 f_i/A$. The representation follows by convolution of the equilibrium potential with the negative Newtonian kernel. The potentials are locally integrable even after integration down to zero, since the large level body's potential is $O(t^{-2/3})$ on compact sets. Write
$$
 {\cal F}(K)=\tfrac12\int X^\top QX\,d\mu-\lambda\int u^2 .
$$
The layer cake gives $\int u^2=2\int_0^1 tV(t)\,dt$, and therefore
$$
               \delta{\cal F}=H(1)-2\lambda\int_0^1 H(t)/A(t)\,dt.
                                                                \tag{7}
$$
In particular if $\lambda>0$ and $C_E\le0$, then $E$ is the **unique global minimizer** of this objective at fixed capacity. In fact (6) bounds (7) below by
$$
       H(1)(1-2\lambda\int_0^1 t/A(t)\,dt)
                      = -\frac{2 C_E}{k}H(1)
$$
because $V_E(t)=|E|/A(t)$ and (9) of the contact note holds for $E$. Equality in $H(t)\le tH(1)$ at all levels would give $H(1)=0$ by the small-level estimate.

## 5. Sharp improvement using anisotropic surface area

The positive-constant restriction in §4 can be removed **for the minimization assertion**. Choose $i$ with $s_i=\max s_j$, so the same axis is longest on every confocal level. Then
$$
       \boxed{\qquad \left(\frac{H'}{f_i'}\right)'\ge0,\qquad
                  \frac{H(t)}{f_i(t)}\le\frac{H(1)}{f_i(1)} .\qquad}       \tag{8}
$$
This uses no contact assumption at any level. We give the details since the comparison is sensitive to the choice of axis.

At a regular $t$ abbreviate
$$
   b_j=\frac{f_j'(t)}{A(t)},\quad B=\operatorname{diag}(b_j),
   \quad b=b_i=\min b_j,\quad C_*=B^2-bB\succeq0.
$$
Use $\Sigma=\partial K_t,\ g=|\nabla u|,\ V=V(t),\ V_* = V^E(t)$.
The flux $\int_\Sigma g=\operatorname{cap}K$ is denoted by $m$.
The moment $M_j(t)=\int_\Sigma X_j^2 g$ equals the bracket of (3).
In particular $M_j^E=V_*/b_j$, and $-(V^E)'=V_*\operatorname{tr}B$.
The identities follow from the ellipsoid integral or from
$V_*=|E|/A,\ m=5|E|/k$ and $M_j^E=m(s_j+\ell)/5$.
Differentiating $H'=\frac12\sum f_j'\delta M_j-A\delta V$ using $M_j'=-2V$, $A'=A\operatorname{tr}B$, $f_i''/f_i'=2b$, gives

$$
 \frac{H''-2bH'}{A}=
   \int_\Sigma\left(\frac1g+X^\top C_*X\,g\right)dS
         -2(\operatorname{tr}B-b)V+3bV_* .                       \tag{9}
$$
Here $-V'=\int_\Sigma 1/g$ almost everywhere.

For every $l\ge0$ one has
$$
 \begin{split}
 \frac1g+(l+X^\top C_* X)g
    &\ge 2\sqrt{l+X^\top C_* X}\\
    &\ge 2(B-bI)X\cdot\nu+2\sqrt{lb}\sqrt{\nu^\top B^{-1}\nu}.
 \end{split}
$$
The second inequality is Cauchy applied to
$(\sqrt{C_*}X,\sqrt l)$ against the unit vector
$(\sqrt{C_*}B^{-1}\nu,\sqrt{b\,\nu^\top B^{-1}\nu})$.
The sign $b=\min b_j$ is essential. Integrate and optimize in $\sqrt l$, using the divergence theorem. The result is
$$
 \int_\Sigma\left(\frac1g+X^\top C_* X\,g\right)
 \ge 2(\operatorname{tr}B-5b)V+
       \frac b m\left(\int_\Sigma\sqrt{\nu^\top B^{-1}\nu}\right)^2 .
$$
The last surface integral is the ordinary area of
$B^{1/2}K_t$ divided by $\sqrt{\det B}$. By the Euclidean isoperimetric inequality it is bounded below by its value on $E_t$ times $(V/V_*)^{4/5}$, since $B^{1/2}E_t$ is round.

On $E_t$, $X\cdot\nu=\sqrt{k/A}\sqrt{\nu^\top B^{-1}\nu}$.
Thus its squared integral of the latter square root, divided by $m$, equals $5 V_*$. Inserting this bound in (9) yields
$$
     \frac{H''-2bH'}A
       \ge b V_*\left[5(V/V_*)^{8/5}-8(V/V_*)+3\right]\ge0.       \tag{10}
$$
The last function is strictly convex and minimized at one. Since the derivatives are locally absolutely continuous as needed, this is the first assertion of (8). The second follows by integrating against $f_i'$ starting at zero. In particular it is the normalized derivative $H'/f_i'$ that is averaged.

If $H/f_i$ is constant on the whole interval, equality holds in (10) almost everywhere, $V(t)=V^E(t)$, and almost all the $K_t$ are translates of $E_t$ by the equality case of isoperimetry. The translations are independent of $t$, since testing $\Delta(u-t)_+$ with linear functions gives the same first flux moments at all regular levels and the masses are equal. Hence $K$ is a translate of $E$ by taking $t\uparrow1$. Equality in the Cauchy step even confines the translation to the longest-axis space. Indeed its optimal $l$ is $b k/A$ at equal volume. Equality then requires $\sqrt{C_*}X=\sqrt{C_*}(X-X_0)$ by the normal equation for an ellipsoid centered at $X_0$.

## 6. Consequence for the clamped system

For any $\lambda>0$, with $Q$ as in §4, (7),(8) imply
$$
   \boxed{\quad
      {\cal F}(K)-{\cal F}(E)
          \ge \frac{Q_i}{f_i(1)} H(1) .
          \quad}                                                \tag{11}
$$
In particular if $Q_i\ge0$ for the longest axis, $E$ globally minimizes $\mathcal F$ at fixed capacity. If $Q_i>0$ it is the unique minimizer, and at equality of that coefficient to zero the other minimizers are precisely translations along longest axes. This is a genuine finite statement about all smooth conductors of the same capacity, including those with no overdetermined data and no convexity. It covers positive $C_E$ as well. Translation of $E$ along a longest axis gives equality in (11), so the coefficient is sharp without a centering requirement.

For a candidate $K$ of [the contact note](two_contacts.md) with the same $Q,\lambda$ as $E$, (9) there gives
$$
        {\cal F}(K)=-\tfrac35\,m C_K .
$$
Thus, normalizing capacities to be equal, for a centered nonellipsoidal candidate with $Q\succeq0$ we have the strict remaining interval
$$
                  0<C_K<C_E .
$$
The first inequality is the nested-contact result. The second follows from (11) and its equality case. Matching in the closed positive sector uses MATCHING *(unreleased working reference: `research/20261228_audit/MATCHING.md`)*.

The overdetermined laws give a stationary condition. They have not been shown to imply minimization. A proof of that implication would give rigidity in this sector. Inferring uniqueness of stationary points merely from (11) would be invalid.

## 7. The pointwise error driving the comparison

There is an exact nonnegative formula for ${\cal E}'$. With $B$ the matrix of §5 and $r=\nu/g-BX$ at a regular level,
$$
    {\cal E}'(t)=A(t)^2\int_{\Sigma_t}|r|^2 g\,dS\ge0 .            \tag{12}
$$
This follows either by differentiating (3) and using the divergence theorem, or by the full-space identity for divergence and curl applied to $w-A\nabla N_{K_t}$. In $K_t$ its divergence and curl vanish. On an exterior level the divergence of $w$ is $A g\,\nu\cdot r$, the skew derivatives are $A g(\nu_j r_l-\nu_l r_j)$. The identity uses the sum over $j<l$, with no extra factor two.

The proof of (10) can be strengthened using exactly this error. For $L=s_i$ the longest squared axis, expand the right hand side of (9) as
$$
 \sum_j\frac{L-s_j}{L+\ell}\int_{\Sigma_t} r_j^2g
   +b\int_{\Sigma_t}\frac{\nu^\top B^{-1}\nu}{g}
   -8bV+3bV_* .
$$
Cauchy with $\int g=m$ and the same isoperimetry bound the last three terms below by the scalar expression in (10). Thus a nonspherical reference retains directional control of the departure from confocal normals, with the longest directions omitted.

## 8. Exact cancellation for a stationary body

Assume both $K,E$ solve the clamped equations (1) of [the contact note](two_contacts.md) with the same $Q,\lambda$. For each $j$, let $Z_j$ be the full-space Dirichlet minimum extension of $X_j$ on $K$, and set
$$
 T_j=X_j f_j(u)-f_j(1) Z_j,\qquad D_j=\|\nabla T_j\|_2^2,
 \qquad \omega_j=1+\lambda s_j/k,\quad a(t)=1-\lambda\ell(t)/k.
$$
These test errors vanish on $K$. Then
$$
       \boxed{\qquad
        \sum_j\omega_j^p D_j=
         \int_0^1 a(t)^p\,{\cal E}'(t)\,dt,\qquad p=1,2 .
                       \qquad}                                 \tag{13}
$$
The two scalar identities parallel the older [orthogonal increments](../20261226_principal/energy_gap.md) calculation, but here the comparison axes fix the coefficients, without fitting the capacitary inertia.

To verify this let $R=\nabla N_K-\lambda\nabla J_K+\lambda X u$ with $J_K=2\Delta^{-1}u$. In the interior $R=(Q+\lambda I)X$, and in the exterior its components are harmonic and decay, so $R_j=(Q_j+\lambda) Z_j$. Since $Q_j+\lambda=\omega_j f_j(1)$ and $\omega_j f_j'=a f_j'+\lambda$,
$$
             \sum_j \omega_j f_j(t)=a(t)A(t)+3\lambda t .
$$
The last equality follows by differentiating, since $a'=2\lambda/A$, then taking limits at zero.

Write $Y_j=\omega_j T_j$. In the exterior, the divergence and curl of $Y$ are $a(u)$ times those of $w=w(\cdot,1)$ because the divergence of $R$ is $3\lambda u+\lambda X\cdot\nabla u$ there, and the gradient part of $R$ has zero curl. In the interior $Y=0$. Now use the full-space divergence and curl pairing for $Y$ with itself and with $w$. The latter pairing is $\sum_j\omega_j D_j$ by orthogonality of $T_j$ to $Z_j$, proving (13). The integrals are finite by those same pairings.

For example one obtains the necessary signs
$$
    \int_0^1 (s+\ell)a(t){\cal E}'(t)\,dt
        =\sum_j(s-s_j)\omega_j D_j,\quad
        s=\min s_j\ \text{or}\ \max s_j .                       \tag{14}
$$
The first choice gives a nonpositive answer, the second a nonnegative one. Although (10),(12) control the positive measure ${\cal E}'(t)\,dt$, $a(t)$ changes sign. At a fixed regular level the full vector identity in the proof retains more information than (13). In particular $Y$ has zero divergence and curl on the level where $a=0$, without needing any smallness. Neither (13) nor this level observation as yet suffices for rigidity.

## 9. Checks

The [numerical checks](check_confocal.py) perform 24 independent equal-capacity comparisons between ellipsoids with different orientations, axes and centers and 24 longest-axis translations. The parameter straddles the sign change of the longest-axis coefficient $Q_i$. The code uses confocal quadrature for both level families. It tests (10) away from the smallest levels, compares (7) and the layer cake against the central-potential formula, and tests (11), including exact translations. The largest integrated discrepancies in these runs were below $7\cdot10^{-14}$, the translation gap below $3\cdot10^{-16}$. This is an algebra and normalization test only. A [separate analytic audit](../20261229_structure/CONFOCAL_AUDIT.md) of §§1–6 also records the stationary second variation.
