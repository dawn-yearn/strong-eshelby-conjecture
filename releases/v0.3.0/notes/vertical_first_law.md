> **Release v0.3.0 note.** Established internal lemma on the first potential law alone (finite-energy/Lipschitz input to all later notes).
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# Vertical rigidity from the first potential

26 December 2026. Standalone partial result in the normalization of [the project](equivalent_formulation.md). The argument uses no assumption on the second potential. The role of Lipschitz regularity is explicit. No claim of priority is intended.

## Claim

Let $\Omega$ be nonempty, bounded and Lipschitz, let $e=e_3$, let $\chi=\chi_\Omega$ and suppose
$$
F=\partial_z N\chi=A\cdot x+b\quad\text{in }\Omega.
$$
Write $a=A\cdot e$ and $W=F-A\cdot x-b$. Then

1. $|A|^2<a<1$, $W$ is globally Lipschitz, and
   $$
   |\nabla W+e/2|\le 1/2\quad\text{a.e. in }\mathbb R^3.
   $$
   The inequality is strict in the open exterior $\mathbb R^3\setminus\overline\Omega$.
2. The open exterior is connected. Every vertical section of $\Omega$ is empty or an interval.
3. Two such sets with identical $A,b$ and identical vertical column lengths for almost every horizontal coordinate coincide. In particular, if $A=ae$, then $\Omega$ is invariant under reflection across $z=-b/a$.

Throughout, membership in a Lipschitz domain uses the one-sided local graph convention. The continuous representative of $F$ is available directly from its locally integrable convolution kernel and bounded compactly supported source. Affine equality a.e. implies pointwise equality inside and on the closure.

## Uniform derivative bound

Since $\nabla F$ has Fourier multiplier $\xi \xi_3/|\xi|^2$,
$$
\int_{\mathbb R^3}|\nabla F|^2=\int_\Omega F_z=a|\Omega|.
$$
Plancherel gives $0<a<1$ since the symbol of $F_z$ lies strictly between zero and one almost everywhere. The integral over $\Omega$ on the left equals $|A|^2|\Omega|$. The exterior contribution is strictly positive by the nonzero far-field dipole $F(x)=|\Omega|x_3/(4\pi |x|^3)+O(|x|^{-3})$. This gives $|A|^2<a$.

For completeness, each component $T\chi=\partial_i F$ has bounded mean oscillation uniformly in the ball. Indeed, for $B=B(x,r)$ split the source at $2B$. For the near source use the $L^2$ multiplier bound and Cauchy–Schwarz on $B$. For the far source subtract its value at $x$ and use the kernel derivative bound $C|y|^{-4}$ away from the origin, integrating $Cr\int_{2r}^\infty t^{-2}\,dt$. The two estimates give an absolute bound on $\fint_B|T\chi-(T\chi)_B|$.

For an exterior point $x$ with small distance $d$ to $\partial\Omega$, the uniform interior density of a bounded Lipschitz domain gives $|B(x,2d)\cap\Omega|\ge c_\Omega |B(x,2d)|$. On this fraction of the ball, $T\chi=A_i$. Thus the absolute value of the mean over $B(x,2d)$ is bounded by $|A_i|+C/c_\Omega$. The mean oscillation estimate then bounds the average of $|T\chi|$ over $B(x,d/2)$. By harmonicity this bounds $|T\chi(x)|$. Away from the boundary the bound follows from smoothness and decay. Since the weak derivative $\nabla F$ is in $L^2$, there is no extra boundary measure. This proves $W\in W^{1,\infty}_{\rm loc}$ with bounded gradient on all of space, hence the Lipschitz assertion.

## Cavities and the directional maximum argument

In a bounded exterior component $D$, $W$ is harmonic with zero continuous boundary values, hence zero. At a highest point of $\overline D$, take a sufficiently small connected graph chart of $\partial\Omega$. The local exterior side is connected, meets $D$ and is therefore contained in $D$. In this chart $W=0$ on both sides, whence $\partial_z\chi=\Delta W=0$ distributionally. This makes $\chi$ independent of $z$ almost everywhere on vertical segments in a small ball centered there. A nonempty open piece of $D$ just below the highest point then translates vertically into a set of positive volume above that point, still in the chart and outside $\Omega$ a.e. Since the boundary is null and all local exterior points belong to $D$, this contradicts the maximal height. The exterior has only its unbounded component.

Fix any nonzero $p\in\mathbb R^3$ and put
$$
s(p)=\frac{|p|-p\cdot e}{2}.
$$
We show $\partial_p W\le s(p)$ in the exterior. At infinity the derivative tends to $-p\cdot A<s(p)$ by $|A-e/2|<1/2$. If its supremum $M$ exceeded $s(p)$, harmonicity and the strong maximum principle would give exterior points $x_j$ approaching the boundary with $\partial_p W(x_j)\to M$. Choose closest boundary points $y_j$ and put $d_j=|x_j-y_j|\to0$. Pass to a chart about a cluster point of $y_j$. The scaled domains $(\Omega-y_j)/d_j$ converge locally, along a subsequence, to one side of a global Lipschitz graph. This follows by applying Arzelà–Ascoli on compact subsets of the chart base to the rescaled graph functions of uniformly bounded Lipschitz constant and value zero at the origin. Their indicators converge in $L^1_{\rm loc}$ to an indicator $\chi_\infty$. No rotation of $e$ or $p$ is needed.

The functions $W_j(X)=W(y_j+d_j X)/d_j$ converge locally uniformly along a further subsequence by their uniform Lipschitz bound and $W_j(0)=0$. Their limit $W_\infty$ vanishes on the inner side and satisfies $\Delta W_\infty=\partial_z\chi_\infty$. On the open exterior side convergence is smooth on compact sets by harmonicity. A limit point of $(x_j-y_j)/d_j$ is an exterior point at distance one from the graph. Hence $\partial_p W_\infty$ attains $M$ there and is constant $M$ throughout the connected exterior side. The Lipschitz bound gives, as distributions on all of space,
$$
\partial_p W_\infty=M(1-\chi_\infty),\qquad
(M\Delta+\partial_p\partial_z)\chi_\infty=0.
$$
For every unit $\xi$ one has $(p\cdot\xi)(e\cdot\xi)\ge(p\cdot e-|p|)/2$. Thus the displayed constant-coefficient operator is elliptic for $M>s(p)$. A graph indicator with two nonempty sides cannot satisfy this equation, by interior elliptic regularity (or a linear change to the Laplace operator and Weyl's lemma). This proves the upper bound.

The strong maximum principle and the strict far-field inequality now give $\partial_p W<s(p)$ at every exterior point, for each $p\ne0$. These inequalities are exactly $|\nabla W+e/2|<1/2$ there. In particular $-1<W_z<0$ in the exterior, while $W=0$ on $\overline\Omega$.

## Vertical sections

On every vertical line the continuous function $W$ decreases strictly on each component outside $\overline\Omega$ and is zero on the closed section of $\overline\Omega$. A bounded complementary interval between two points of this section would contradict strict decrease and equal endpoint values. Thus the closed section is an interval whenever nonempty. In particular $W$ is nonincreasing on every line. For two points of $\Omega$ on the same vertical line, perturb the common horizontal coordinate in a small disk so both endpoints remain inside. All intermediate segments are in $\overline\Omega$ by the closed-section assertion. The interior of this cylinder lies in $\operatorname{int}\overline\Omega=\Omega$, proving the open-section assertion.

## Uniqueness for fixed projected density

Write $\chi_1,\chi_2$ for two such indicators with common affine field and equal column lengths, $f=\chi_1-\chi_2$ and
$$
v(x',z)=\int_{-\infty}^z f(x',s)\,ds.
$$
The primitive is bounded and compactly supported up to null sets by the column hypothesis. On a line with the first interval lower, $v\ge0$, and where $v>0$ the point is above the first lower endpoint and below the second upper endpoint. Thus $W_1\le0\le W_2$ there. Reversing the order reverses both signs. Consequently
$$
-\int_{\mathbb R^3} |\nabla N f|^2
=\int_{\mathbb R^3} f Nf
=-\int_{\mathbb R^3} v (W_1-W_2)\ge0.
$$
One-dimensional integration by parts on the bounded support suffices for the last equality. The first follows by the Newtonian equation and decay at infinity. Therefore $f=0$ distributionally, and equality of the regular open Lipschitz domains follows. If $A=ae$, reflection in $z=-b/a$ preserves the prescribed affine vertical derivative and all column lengths, proving the last assertion.

## Scope

These results constrain only the first potential, so a horizontal harmonic part of $N\chi$ is still possible. Vertically symmetric toroidal shapes are not excluded by this note. Reflection across a tilted plane generally changes the distinguished direction, so the symmetry conclusion does not extend by that argument when $A$ has nonzero horizontal component.
