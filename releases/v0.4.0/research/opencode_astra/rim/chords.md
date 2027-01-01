# One scalar on an arc in the aligned problem

1 January 2027. The argument uses an elementary fact about supporting planes to a curve over a convex oval. Together with the two physical lifts this removes the affine curvature and opposite-point restrictions of the point test (working reference not included: research/opencode_astra/rim/support.md) when first transverse data are available on an arc. It also gives a sign-change alternative. All conclusions below take the original two laws and analytic boundary as hypotheses. The initial vanishing or sign conditions are additional.

## 1. Results

Assume the first response is aligned. Use the notation of the finite test (working reference not included: research/opencode_astra/rim/finite.md) and the two scalar tests (working reference not included: research/opencode_astra/rim/arc.md). After translation the body is given by $Z^2<2h(p)$ over its connected projection $D$, and $h$ extends analytically to the rim with nonzero gradient there. Write $u$ for the planar outward normal, $j$ for its positive quarter turn, $k=|Dh|$, and $\kappa$ for the signed curvature with $du/ds=\kappa j$. At the rim set
$$
     v=Dh,\qquad r=D^3h[\,\cdot\,,j,j]
          =H_1 u-\mathcal A j,\qquad
     \mathcal A=k^{-2}(k^3\kappa)' .                             \tag{1}
$$
Identify planar covectors with vectors. Here $\mathcal A$ is the constant coefficient of $T_*$ and $H_1$ the linear coefficient of $H_*$ in the transverse variable of arc.md (working reference not included: research/opencode_astra/rim/arc.md). Only the value and first transverse derivative of the recombined pair are used. In particular, for any **fixed** planar vector $a$, $a\cdot r$ is one scalar formed from those two coefficients with known geometric weights.

**Theorem A.** Suppose $\partial D$ is connected and $\kappa>0$ everywhere. If for some $a\ne0$ the function
$$
        (a\cdot u) H_1-(a\cdot j)\mathcal A                       \tag{2}
$$
vanishes on a nonempty open arc, or has one weak sign on the entire curve, the body is an ellipsoid. In particular, for any nonellipsoid satisfying the hypotheses before (2), zero must be in the interior of the convex hull of the values of $r$ on the rim, by planar separation. More generally allow holes bounded by curves with $\kappa<0$ relative to $D$, still with strictly positive outer curvature. It suffices that (2) is nonpositive on the outer curve and nonnegative on each inner curve, or vice versa. Vanishing on an open arc of each component with the same $a$ suffices by analyticity.

**Theorem B.** Suppose $\partial D$ is connected, with no curvature assumption. If $\mathcal A$ vanishes on an open arc or has one weak sign on the whole rim, either the body is an ellipsoid or $H_1$ changes sign at least **four times** around the rim. In particular $H_1=0$ on any open arc suffices in addition to the first test.

**Corollary.** With no topological or curvature assumption on $D$, it suffices that the normalized pair $R$ is $O(t^2)$ on an open arc of **each** component, where $t=n\cdot e$. For $c\ne0$ these are orders $2,2$ on the original normal derivatives; for $c=0$ they are $6,4$. Indeed the condition kills $\mathcal A,H_1$ on each such curve. Then $k^3\kappa$ is constant on each curve, of strictly positive sign on the outer and strictly negative sign on the inner curves by total turning. Apply Theorem A. This reduces by one the order in finite.md (working reference not included: research/opencode_astra/rim/finite.md) for aligned response. Section 5 below treats one outer arc in the presence of a possible star-shaped hole.

## 2. Supporting planes with arbitrarily close contacts

Let $\Gamma$ be a smooth closed plane curve bounding a strictly convex disk $K$ with everywhere positive curvature. Let $g$ be $C^2$ on the curve. There is an affine function $L$ with $L\ge g$ on $\Gamma$ and a contact $p$ where
$$
             (g-L)(p)=0,\qquad (g-L)'(p)=(g-L)''(p)=0            \tag{3}
$$
in arclength. This assertion concerns just the curve and has no field hypothesis.

Take the convex hull of the compact space curve $(p,g(p))$ and let $U$ be its upper height over $K$. It is concave, agrees with $g$ on $\Gamma$ since every boundary point is extreme in $K$, and admits an affine majorant touching it at any chosen interior point. The last statement is the supporting-plane theorem for a finite concave function on the open disk, or follows by separating the hull from the point raised by $\epsilon$ and taking a limit; a vertical supporting plane cannot pass through a point over the interior. Any such majorant contacts $g$ at two or more distinct points: a convex representation of the upper point uses only contacts and its projection is interior.

We claim that some affine majorants have distinct contacts arbitrarily close in arclength. Otherwise the infimum $\delta$ of the shorter arclength between any two distinct contacts of one majorant is positive and attained. Indeed along a minimizing sequence the two contacts stay separated; unbounded affine coefficients, upon division by their norm, would give a nonzero affine function nonnegative on $K$ with two separated zeros on its boundary. Strict convexity excludes this. Compactness now gives a minimizing majorant $L_0$ with contacts $p,q$ and an intervening arc of length $\delta$ containing no further contact.

Cut off this open arc by the chord $pq$ and choose an interior point in the cap on its side. The upper height there is strictly below $L_0$, since all contacts of $L_0$ lie in the opposite closed half-plane. A new supporting majorant $L_1$ there has at least two contacts and at least one of them in the open arc, by convex representation of the upper point. At that contact $L_1-L_0<0$. It is nonnegative at $p,q$ and strictly positive on the complementary open arc: a segment joining the first contact to a point of that arc crosses $pq$, where the affine difference is nonnegative. Thus all contacts of $L_1$ lie on the closed arc of length $\delta$, including an interior one. Two are closer than $\delta$, a contradiction.

Now take majorants with pairs of contacts coalescing at $p$. Their gradients are bounded. In an arclength chart the dot products of each gradient with the tangent at the first contact and the difference quotient of the two tangents equal the corresponding first derivative and difference quotient of first derivatives of $g$. The limiting two vectors are the unit tangent and the nonzero curvature vector. This bounds both gradient components and hence the intercepts. A limiting majorant gives (3) by the same equations. This proves the claim without assuming an analytic curve or uniqueness of any supporting plane.

## 3. From a supporting plane to rigidity

Use the maximum principle proved in support.md, §2 (working reference not included: research/opencode_astra/rim/support.md) from the common flux equations (working reference not included: research/20261226_obstacle/moments.md). For every function in the span
$$
                  1,\quad p_i,\quad v_i,\quad G=2h-p\cdot v       \tag{4}
$$
a nonconstant function takes its maximum over $\overline D$ only on the rim, with strictly positive derivative along $u$ at every maximizing point. The two different lifted dimensions are important for the simultaneous presence of $p_i$ and $v_i$ in (4).

Here is the consequence needed. If $g$ belongs to (4) and
$$
          D^2 g[j,j]\le0\ \text{on the outer curve},\qquad
          D^2 g[j,j]\ge0\ \text{on every inner curve},             \tag{5}
$$
under the curvature assumptions of Theorem A, then $g$ is affine on $D$. Indeed choose $L$ as in (3) for its outer trace and put $f=g-L$. If nonconstant, its maximum cannot be on an inner curve: at such a point
$$
          0\ge (f|_{\Gamma})''=D^2 g[j,j]-\kappa\,Df\cdot u>0 .  \tag{6}
$$
Thus its maximum is zero on the outer curve. At the contact in (3),
$$
             0=D^2g[j,j]-\kappa\,Df\cdot u<0 ,                  \tag{7}
$$
again impossible. This proves the consequence. In particular the signs in (5) may both be reversed by replacing $g$ by $-g$. Throughout, $D^2g[j,j]$ uses a fixed Cartesian direction at the point; it is not the second derivative of the trace along the curve.

Apply this with $g=a\cdot v$, whose tangential Hessian is (2). It remains to show that just one affine component of $v$ suffices. Rotate horizontal coordinates to make that component $h_x=Ax+By+C$. Every nonempty open horizontal interval at fixed $y$ has both endpoints on the rim, with $h=0$ at the endpoints and $h>0$ between. Its quadratic expression in $x$ forces $A<0$ and midpoint $-(By+C)/A$. Two disjoint such intervals at the same $y$ are impossible, so the sections are single intervals. On each, $h_y-Bx$ depends only on $y$. This function belongs to (4). Subtract an affine function of $y$ matching its values at the two extreme heights of $D$ (planar $y$ coordinate). The values there are well defined by continuity: the outer strictly convex curve has just one point at either extreme. Any nonzero maximum or minimum of the difference is then attained at an intermediate $y$ and hence also in the open section, impossible by the maximum principle. Thus $h_y$ is affine as well.

Integration on the connected base makes $h$ a single quadratic. Its zero set contains the outer compact regular curve, so it is a concave quadratic positive in the ellipse it bounds. There are no inner zeros there, and $Z^2<2h(p)$ describes exactly an ellipsoid. This proves Theorem A without invoking a separate projection uniqueness theorem.

## 4. Four changes of sign

Under the first test of Theorem B, $k^3\kappa$ is a positive constant as in the corollary. The rim is therefore strictly convex with $r=H_1u$. Suppose that $H_1$ has at most two changes of sign. The identically zero case follows from Theorem A. Otherwise the zeros are isolated by analyticity. For a point $a$ of the plane consider
$$
       G_a=2h-(p-a)\cdot v,\qquad
       D^2G_a[j,j]=-(p-a)\cdot r=-((p-a)\cdot u)H_1 .            \tag{8}
$$
If $H_1$ has one weak sign, take $a$ inside the oval. If there are two sign changes, take the intersection of the tangent lines there, provided they are not parallel. It lies outside $K$ and these are the only two supporting lines through it, by strict convexity and the two extreme rays of the cone over $K$ from $a$. The factor $(p-a)\cdot u$ has simple zeros there, since its arclength derivative is $\kappa(p-a)\cdot j\ne0$. Thus the product has one weak sign. In either case (5) shows that $G_a$ is affine. Equation (8) now implies $H_1\equiv0$, so Theorem A applies. For parallel tangents use a fixed nonzero vector $a$ parallel to them. Then $a\cdot u$ has exactly the two simple zeros and Theorem A applies directly. This proves Theorem B.

## 5. A possible hole, with only an outer test

Suppose $\mathcal A=0$ on an outer arc and $H_1\ge0$ along the outer curve, with alignment as above. Suppose the projection has a single hole star-shaped with respect to an interior point $a$ of the hole. On the outer curve $G_a=(p-a)\cdot u\,k>0$ and $D^2G_a[j,j]\le0$. On the inner curve $G_a\le0$, since $v$ points out of the hole. Any affine majorant of the outer trace of $G_a$ is strictly positive on the entire filled oval. Thus for the majorant from (3), the maximum of $G_a-L$ cannot occur on the inner curve. Its outer maximum contradicts (7) unless $G_a=L$ everywhere, which is impossible on the inner curve. This rules out such a hole without any data on it. In particular if the projection is known to have at most one hole, star-shaped when present, the order-two test on an outer arc alone suffices. This also strengthens the single-hole application of support.md, §4 (working reference not included: research/opencode_astra/rim/support.md).

**Scope.** These are conditional statements for the aligned problem. The support argument gives genuine restrictions on the possible signs of the measured coefficients. It does not force a fixed scalar combination to vanish, and the common flux maximum principle used here is unavailable in this proof for general response tilt.
