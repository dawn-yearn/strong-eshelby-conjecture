# What weight 15 can decide, and where to look for rigidity

Independent assessment for the principal agent · 2 January 2027 · no new run

**Recommendation.** Keep the exact unrestricted Gram decision at 15 as a short diagnostic. My first research priority is to measure whether the joint rows can give a **uniform bound on products that actually share amplitudes** and to compare that bound with tests evaluated on the entire occupied set. I would not order another expansion campaign on the strength of one more strictly positive finite matrix.

There are three reasons, with deductions below.

* §1: At cutoff 15 a dual tuple obeying even a weak zero-propagation rule for products is impossible, for **any fixed real material value** when the material rows are included. This covers mixtures and arbitrary complex phases. Only the signs of five already recorded scalar coefficients are used from the experiment. Consequently an unrestricted PSD witness, if found, has to violate product structure. The strict matrix question on the 60 independent coordinates remains open here.
* §2: The one-opposite rows used to remove the pair block have a dimensional obstruction on triples starting at weight **17**. There is a general bound for any fixed number of opposite letters. Even the positive pair square has exponentially small directions.
* §§3–5: At every interior pole of a general body, after normalizing an inscribed ball, the high sectoral amplitudes have a uniform squared tail of order $N^{-2}$. The same order holds for the entire vector of partition products. This gives a numerical scale for a meaningful multiplier experiment. It does **not** establish that the formal inverse gives the second physical field at that pole. A separate, direct whole-body computation can avoid this inversion problem. In particular (15) below measures how much of the squared error is still available after using all supplied volume moments.

## 0. What I used and what I think it means

The [question](../../GOAL.md) asks for one material, one load and one bounded connected Lipschitz inclusion. In the repeated branch, [the two laws](../../knowledge/EQUIVALENCE.md) say that $F=N_e$ is affine and $K=H_{ee}-cN$ is quadratic throughout the same inclusion. The high jets of $N$ are thus planar harmonic. If every third derivative of $N$ vanishes in the connected interior, $N$ is one quadratic there, the geometric endpoint. There is no license to set the quadratic background to zero by a general affine change, to impose reflection, or to choose a different $c$ at each order.

I used the [review](../20270102_review/README.md), [grading argument](../20270102_review/GRADING.md), [Gram replay](../20270102_review/gram/README.md), [series readback](../20270102_review/series/RESULTS.md), [coefficient conventions](../20270101_principal/inverse/observables.py) and the referenced mathematical derivations. The accepted 1,751 of 1,968 units include all scheduled Gram units. I did not regenerate jets, execute a verifier, or inspect any machine or job.

The order-ten negative word is especially useful because its last surviving index is 1. Higher-index corrections at that spin cannot repair it. It concerns the zero-material **defect** coordinates; it says little about signs on physical amplitudes. The two separate successes through 14 concern the **raw** germ. Their distinction from axial-only trials is suggestive, but unsuccessful projection iterations give no separation. Positive detuning Hankel minors merit a question about the detuning function alone; the negative eighth determinant of the forbidden row and the explicit phase reversal make a single scalar moment explanation of all rows implausible. Also, the project already has a [local two-field argument](../20261226_resonance/COMMON_FIELDS.md) near aligned spheroids. A substantial payoff from the inverse calculation would be a uniform mechanism or a route beyond the local chart.

## 1. A product obstruction can be decided before the free Gram problem

### 1.1 Statement and reduction

Use exactly the raw sectoral, empty-background test space in [GRADING](../20270102_review/GRADING.md), through weight 15, including the zonal rows, the material rows at index 1 and axial rows at higher indices. Heads through length **three** suffice for this argument. Write $|P|$ for the mass, $r(P)$ for the length, $S(P)$ for the set of distinct parts, and $D_{PQ}$ for the entries of a real PSD dual tuple, one matrix per mass. A complex Hermitian dual can be replaced by its real part for these real symmetric tests. The following necessary condition is weaker than requiring actual products:

$$
 D_{RR}=0,\qquad S(R)\subseteq S(P)\cup S(Q),\qquad r(P)+r(Q)\ge3
 \quad\Longrightarrow\quad D_{PQ}=0. \tag{Z}
$$

Here $|P|=|Q|$, but $R$ can be in **any** block through 15. In a positive mixture $D_{PQ}=\int\Re(x^P\overline{x^Q})\,d\mu(x)$ the zero diagonal says that a factor vanishes almost everywhere, possibly a different one at different samples. This proves (Z). No rank or phase assumption is required. The length exception allows singleton mass in a limit of normalized small amplitudes.

**Claim, conditional only on the five signs specified below and the linked coefficient identities.** The only PSD tuple annihilating the tests and satisfying (Z) is zero. In particular there is no single-product obstruction and no nonzero positive mixture of product obstructions, even allowing the equations to hold only on average. This statement does not decide unrestricted PSD feasibility.

I checked the filtration in GRADING: for a nonlinear row the loss bound gives $h=s+i-k\le M-r(P)-r(Q)+2$; the linear material term has equality. In the pair square the integration by parts subtracts $1/4$ from $M$, with the repeated-part factor $1/2$ in $L$ exactly compensating the two identical powers. Thus the highest live grade $G$ must have a length $r\ge3$ and $G\le11$. The four discarded singletons and ten discarded pairs give the stated $74-14=60$ reduction. The length-four head surviving this reduction can only be four threes; it is not needed below.

At grade $G$, take the largest live length $r\ge3$, $M=G+2(r-1)$. For a partition $Q$ of that length and mass and any **distinct** part $t$ of it with $t\ge r$, remove one occurrence to form the head and take $i=t-r+1$. By the isolation argument of GRADING the trace equation, up to a common factor 2, is

$$
                \sum_{P:\ |P|=M,\ r(P)=r} E_t(P)D_{PQ}=0. \tag{1}
$$

$E_t(P)$ is the raw, ordinary coefficient on $x^P\bar x_t$ in the harmonic of indices $(M-r+1,t-r+1)$. It is strictly positive by the [one-opposite recursion](../20270101_inverse_review/ONE_SIDE.md). A head is a monomial; no multiplicity is incurred by selecting one of several identical parts. There is only one possible remainder of mass $t$ and length one. Shorter lengths at that grade cannot contribute, including the linear material alternative. In particular the value of $c$ drops out of (1), even when $i=1$. The availability of that row matters.

### 1.2 The only nontrivial block: triples of mass 15

Assume $G=11$. A diagonal on $(7,7)$ would have grade 12, so (Z) removes every triple containing 7. Name the remaining triples

$$
 A=(3,3,9),\quad B=(3,4,8),\quad C=(3,6,6),\quad D'=(4,5,6),\quad E=(5,5,5).
$$

By (Z), pairs of mass 14 or 15 forbid $A$ from coupling to $C,D',E$ and $B$ from coupling to $C,D'$. In the first case use $(9,6)$ or $(9,5)$, in the second $(8,6)$. This is where sharing actual amplitudes across masses enters. Use (1) successively as follows; a nonsingular minor kills the listed entries of a column, including its diagonal, then PSD kills that whole row and column.

| Column $Q$ | Possible rows still needed | Parts $t$ of $Q$ | Check |
|---|---|---|---|
| $A$ | $A,B$ | $3,9$ | modulo 23 |
| $B$ | $B,E$ | $3,4$ | modulo 17 |
| $D'$ | $C,D',E$ | $4,5,6$ | modulo 17 |
| $C$ | $C,E$ | $3,6$ | modulo 19 |
| $E$ | $E$ | $5$ | strict one-opposite sign |

Here and below the modular checks are short algebraic reductions, **not** numerical rank estimates. The following details permit verification by hand.

For any triple $P$ of mass $M$ put $T=t-1/2$ and

$$
 f_i=\frac{i}{i+T},\qquad g_a=\frac{a-1}{a+T-2},\qquad h_a=\frac{a}{a+T-1}.
$$

After multiplying column $P$ of the coefficient table by $\prod_j n_j(P)!$ and dividing row $t$ by $8t(t-1)$ the entry is

$$
 R_t(P)=\sum_{\{i,j\}\subset P}g_{i+j}(f_i+f_j-h_{i+j})
             +g_M\left(3h_M-2\sum_{i\in P}f_i\right). \tag{2}
$$

Both sums use **occurrences**, the first over the three unordered pairs. To derive this, take three positive labels and one negative in the [fourth-order expression](../20270101_inverse_review/FOUR.md#quartic-calculation). The squared $K(X^2)$ vanishes on this sign pattern. The nested $4XK(XK(X^2))$ gives $\sum g_{i+j}(f_i+f_j)$ after the stated division. The $-4XJ(X^3)/3$, $-4K(X^2K(X^2))$ and $J(X^4)$ terms give the remaining three terms of (2) respectively. This uses $d(i,t)=t f_i$ and $j_2(a,t)=t(t-1)g_a h_a$ in that note's notation.

Here are explicit row scalings and residues for the table. Reduction follows cancellation of the indicated denominator, so all reduced entries are defined. A single nonzero minor after rational row and column scalings establishes rational nonsingularity.

* Modulo 23 multiply rows $3,9$ by $T+9,T+3$ respectively. At $T=-9$ the $A$ residue is $9(2\cdot11-7)=135$; the $B$ residue is $10(-1/2-8-11)=-195$. At $T=-3$ they are $6(5+11/7-14/5)$ and $3(3+5/3-14/5)$. The reduced matrix is $\left(\begin{smallmatrix}20&12\\20&1\end{smallmatrix}\right)$, determinant $10$ modulo 23.
* Modulo 17 multiply row $t$ by $T+9-t$. In columns $B,E$ the first row $t=3$ is $(42,0)$ from the $h_7$ pole. Row 4 has nonzero $E$ entry $75/2$. In columns $C,D',E$ the rows $4,5,6$ give $\left(\begin{smallmatrix}0&15&75/2\\0&65/9&0\\18/5&0&0\end{smallmatrix}\right)$. For example the residue of a single $f_i$ at $T=-i$, with complementary parts $j,k$, is $i(i+1)(1/(j-2)+1/(k-2)-2/(j+k-2))$ when no other poles interfere. Sum over repeated occurrences.
* Modulo 19 multiply row 3 by $T+7$ and leave row 6 unchanged. The first row on $C,E$ is $(-252,0)$ from the two occurrences of $g_9$. In the second row $T=-4$ modulo 19 and the $E$ entry is $3[(9/4)(10-2)+(14/9)(3/2-10)]=43/3$. Both pivots survive.

This excludes all triples of grade 11. A maximum consisting only of shorter lengths is already impossible, so $G\le10$.

### 1.3 Descent and the only archive dependency

* $G=10$: $(5,5,5)$ is now zero, so 5 disappears from nonsingleton products, as does 7. Of the triples at mass 14 only $(3,3,8)$ and $(4,4,6)$ remain. They cannot couple by $(6,8)$ of mass 14. Each is killed by a single row (1). No length four fits at this grade.
* $G=9$: $(6,6)$ of grade 10 removes 6. The sole possible length-four partition of mass 15 is $(3,4,4,4)$. Its part 4 supplies (1) with index 1. Once it is gone, 3 and 4 cannot occur together by (Z). Among the triples of mass 13, $(3,3,7),(3,4,6),(3,5,5),(4,4,5)$ are already excluded. Use the pair and singleton argument again if necessary.
* $G=8$: at mass 14 the length-four alternatives $(3,3,3,5),(3,3,4,4)$ are gone. At mass 12 the only possible triple is $(4,4,4)$ and (1) kills it. Hence $G\le7$.
* At $G\le7$ every nonsingleton entry with a part other than 3 vanishes: use the eliminated repeated powers of $4,5,6,7$ and the singleton diagonals for parts $\ge8$. This also removes a cross entry between $(6)$ and $(3,3)$ by (Z) with $R=(6,6)$. Only singleton diagonals and the diagonals on repeated threes remain. The zonal index 3 is strictly positive on every singleton of mass $m\ge3$ by the harmonic projection of $2|w|^{2m}$ (see the positive coefficient $C(m,m,m-3)$ in [BULK](../20270101_inverse_review/BULK.md)). It is strictly positive on $(3)^j$, $1\le j\le5$, by the first five raw `z3.signs` in [unit 0083](../20270101_office/inverse/results/office/el_01n_inverse/collected/science/0083/result.json). The [series extraction](../20270101_principal/inverse/observables.py) starts at $j=1$ for this index and uses $-V[3]/(D(j!)^2)$. Thus this last trace cannot vanish for a nonzero tuple.

This is a finite deduction using those archived signs; before promotion, independently regenerate just the four nonlinear repeated-three coefficients and audit (2). It needs neither the strict certificates through 14 nor a chosen numerical face at 15. It does not cover an axial-only search: parts $t=r$ were used.

### 1.4 A closed convex strengthening and what separation buys

For $\sum |x_m|^2\le1$ let $S=\sum_m D_{(m),(m)}$. For each instance of (Z), with $a=1/16$, impose

$$
                |D_{PQ}|\le D_{RR}^{a} S^{1-a}. \tag{3}
$$

This holds for all positive mixtures. Pointwise, extract $|x^R|^{2a}$ from $|x^P x^Q|$: no exponent goes negative because $r(R)\le5$. Bound the remaining product by $\|x\|_2^{r(P)+r(Q)-2a r(R)}\le\|x\|_2^{2(1-a)}$. Integrate by Hölder. Repeated rotated second-order cone inequalities implement (3) with rational data. Only the handful of exclusions used above need be imposed, and larger exponents are possible in individual rows. For a fixed larger ball rescale the bound by its known power. The cone is homogeneous in $D$, so trace normalization is harmless.

On the compact trace-one PSD slice satisfying (3), the image under the finite test map is convex, compact and misses zero. Separation gives a **single linear combination** with a positive margin against that strengthened slice, hence on the normalized products. Use all 74 coordinates for this quantitative separation: zeroing 14 entries was justified only for an exact annihilator, and those entries can be nonzero on actual products. The argument uses rows independent of $c$ after the descending restrictions; the separating combination before those restrictions can depend on $c$. On a compact interval of loads a finite cover by local certificates is possible by continuity. This says nothing quantitative about the margin, nor that a witness works on the unrestricted cone. Determining the cost of this strengthening is more informative than asking whether one recovered matrix has rank one.

## 2. Two tests for any proposed arbitrary-order square

### 2.1 A rank ceiling, even with every head of the specified lengths

Restrict attention to a single block of mass $M$ and length $r$, at its own grade $G=M-2r+2$. Write $d_r(M)$ for its dimension. In (1) every one-opposite row on the first side is one of the same vectors $E_t$, regardless of the head on the other side. The indices available with material are

$$
                 \max(3,r)\le t\le M-3(r-1).
$$

If their number is less than $d_r(M)$, take a nonzero real vector $v$ orthogonal to all of them. Then $vv^T$ is invisible to **all** these tests: a head selects a coordinate on the other side but the first pairing is always zero. No choice of their scalar multipliers can give a positive definite form on the unrestricted block.

For triples, $d_3(M)$ is the number of partitions of $M-9$ into at most three parts, the nearest integer to $(M-6)^2/12$ (or sum the choices of the smallest part). At $M=15,16,17,18$ the dimensions are $7,8,10,12$ and the numbers of possible vectors are $7,8,9,10$. The first strict shortfall with material is 17 and it persists. Axial-only loses one more vector. Equality of counts at 15 or 16 guarantees neither independence nor a symmetrizing positive combination.

More generally leave $q$ opposite letters after removing a head of length $r-q$. A tail $B$ of mass $t$ has index $t-r-q+2$ at equality in the filtration. Its vector on the first side depends only on $B$. Each head contributes a sum over such tails, one coordinate on the second side for each tail. For $1\le q\le q_0<r$ the total first-side span is bounded by

$$
        \sum_{q=1}^{q_0}\ \sum_{t\le M-3(r-q)}d_q(t)=O_{r,q_0}(M^{q_0}). \tag{4}
$$

The generating function for $d_r$ is $z^{3r}/\prod_{j=1}^r(1-z^j)$, so $d_r(M)\sim M^{r-1}/(r!(r-1)!)$ for fixed $r\ge2$. Thus for $q_0\le r-2$ there is an eventually large common kernel. A general construction confined to the leading grade on independent coordinates has to face tails of length at least $r-1$, or use other information. In the triple case, compress **the one-letter heads with two letters left, and the zonal row** to the common kernel first. If they work there, the couplings back to the range and to shorter live lengths still have to be handled. A rank-one witness for (4) says nothing by itself about all grades, the shorter heads, or the product condition (Z).

### 2.2 A quantitative problem already on pairs

Use the notation of the [pair square](../20270102_review/GRADING.md). For $n\ge1$, $M=2n+7$, take the unit vector on the distinct pairs

$$
 v_{3+j,M-3-j}=(-1)^j\binom nj /\sqrt{\binom{2n}n},\qquad 0\le j\le n.
$$

The two sets of parts are disjoint. The sum of the entries vanishes, and

$$
 L(z)=\binom{2n}n^{-1/2}(1-z)^n\big[z^3+(-1)^n z^{n+4}\big].
$$

Since $|L(z)|\le2z^3/\sqrt{\binom{2n}n}$, the square on this vector is bounded by $64(M-1/4)/(11\binom{2n}n)$. It is exponentially small. In fact **every** leading one-letter head has first pairing bounded by $8t(t-1/2)/[(t+5/2)\sqrt{\binom{2n}n}]$ by the integral before integration by parts in GRADING. Hence any polynomially bounded collection of these multipliers still gives an exponentially small absolute Rayleigh quotient on this vector. The vector of pair products at this mass alone is realizable up to scaling by choosing each disjoint pair of factors. Other masses and the singleton costs of doing so matter.

This obstruction concerns uniform Euclidean coercivity from those rows on this block. Exact descent at a finite last grade never needs a lower bound independent of grade. Infinite descent has no last grade, and these estimates make naive inversion of the pair square particularly unattractive. The [indefinite limiting kernel](../20270101_inverse_review/EDGE.md) is a further reason to test interactions across lengths and masses.

## 3. A uniform input estimate on every real body

Fix any interior pole $a$, put $\delta=\operatorname{dist}(a,\Omega^c)$, and use lengths in units of $\delta$. For $v=(\sqrt{1-t^2}\cos\phi,\sqrt{1-t^2}\sin\phi,t)$ let $c_m(r,t)$ be the $m$th complex Fourier coefficient in $\phi$ of $\chi_\Omega(a+\delta r v)$, with probability measure. Put $b_u=\int_{-1}^1(1-t^2)^u\,dt/2$. These are local symbols unrelated to the material pencil. The coefficient $x_m$ of $w^m$ in the physical $X=-U$ of [drop](../20270101_principal/inverse/drop.md) is

$$
 x_m=\frac1{b_m}\int_1^\infty\int_{-1}^1 r^{1-m}(1-t^2)^{m/2}c_m(r,t)\,\frac{dt}2\,dr,\qquad m\ge3. \tag{5}
$$

The unit ball is full, and the other harmonic orders are orthogonal in longitude. This needs no radial graph and no field assumption. The first law makes these and their conjugates the complete high part of $X$.

**Uniform bound.** For every integer $L\ge3$,

$$
             \boxed{\displaystyle \sum_{m\ge L}|x_m|^2\le\frac1{4(L-2)^2}.} \tag{6}
$$

Indeed at each $r,t$, Parseval and the indicator property give $\sum_{m\ge1}|c_m|^2=(c_0-c_0^2)/2\le1/8$. Write $k_m=r^{1-m}(1-t^2)^{m/2}$. By Cauchy with measure $k_m\,dr\,dt/2$,

$$
 |x_m|^2\le\frac{b_{m/2}}{(m-2)b_m^2}\int k_m |c_m|^2\,dr\,dt/2.
$$

Here $b_{m/2}\le\sqrt2 b_m$ by $\sqrt{1-t^2}\le1-t^2/2$ and a change of variable. Also $(m-2)b_m$ increases since $b_{m+1}/b_m=(m+1)/(m+3/2)$. Replace the prefactor by $\sqrt2/((L-2)b_L)$ and $k_m$ by $k_L$, sum by Parseval, and use the same $b$ bound once more. In particular the physical positive-spin vector is in the ball of radius $1/2$ used within (3).

For the full partition vector $v_M=(x^P)_{|P|=M}$ one gets

$$
   \sum_M\|v_M\|^2\le\tfrac13,\qquad
   \sum_{M\ge L}\|v_M\|^2\le\frac{44}{3L^2}. \tag{7}
$$

To see this, overcount by ordered words and let $q=\sum_m|x_m|^2\le1/4$. The first sum is bounded by $q/(1-q)$. A word of length $j$ and mass at least $L$ has some part at least $L/j$. The tail from (6) at real threshold $u>0$ is bounded by $9/(4u^2)$, using the total bound when $u\le3$. Sum $9j^3q^{j-1}/(4L^2)$ over $j\ge1$. No partition-count exponential is needed here.

**What this would buy.** Suppose the formal rows were justified at the physical input, with all low data accounted for, and an exact consequence had matrices $A_M$ with $\|A_M\|_{\rm op}\le C M^\beta$ for $0\le\beta<2$. The absolute tail starting at $L$ would be at most

$$
             \frac{44\,C\,2^\beta}{3(1-2^{\beta-2})}\,L^{\beta-2} \tag{8}
$$

by dyadic summation. One can use just a lower bound on the omitted sum to prove positivity. Even a sequence of different tests could suffice: after fixing a unit positive lower bound on $|x_3|^2$ on the retained product cone, a uniform bound (8) for their omitted parts would force $x_3=0$ at that pole. Applying this at every pole under the first law gives $D^3 N=0$. At a single pole the third jet alone is insufficient. If the tests control all singleton energies, one pole suffices by analyticity.

There are two separate gaps: neither a suitable joint bound on the weighted matrices nor the physical identification of $-\mathcal V(-X)$ has been proved. The inscribed-ball normalization can have large low moments even on an ellipsoid. Shrinking the reference ball improves the high coefficients and changes those low moments simultaneously. Positivity of (6) or convergence of a scalar series cannot establish the identification. The moving-shell derivative $W=S|y|^2S^{-1}$ in [ONE_SIDE](../20270101_inverse_review/ONE_SIDE.md) suggests seeking a norm in which repeated operators are controlled by real multiplication. The conditioning of $S^{-1}$ and a justified path of shells are both missing. A valid bound with a different exponent or with product-specific cancellations could also work; (8) is a concrete sufficient benchmark.

## 4. A direct physical alternative: polynomial kernels with a certified error

Here is a way to pose the joint positivity question without evaluating an inverse series. It gives a quantitative finite consequence of the exact laws using only **ordinary moments of the one body**, including the receiver. Compare the [volume gradient projections](../20261229_mechanics/bounded/DEGREE.md), [common-axis trace test](../20261230_principal/joint_trace.md), [physical kernels](../20261227_first_principles/origin/CONTACT_GRAPH.md), and [pair obstructions](../20270101_pair/REALIZABLE.md). The important change for a relaxation is that no independent distribution of midpoints or of pairs has to be fitted.

### 4.1 A matrix inequality across radial scales

Let $T\ge\operatorname{diam}\Omega$, $V=|\Omega|$, $P$ an optional upper bound for surface area, and $\Pi$ the componentwise affine orthogonal projector in $L^2(\Omega,dx/V)$. Set $a=e\cdot v$ for unit $v$ and

$$
 b_e(v)=\tfrac12[(1-3a^2)v+2ae],\qquad
 \psi(v)=(a,\ b_e(v)-cv)\in\mathbb R^4.
$$

For a scalar profile $p$ define the field and its residual by

$$
 A_p(x)=\int_0^1\!\int_{S^2}p(s)\psi(v)\chi_\Omega(x-Ts v)\,d\omega(v)\,ds,
 \qquad R_p=(I-\Pi)A_p, \tag{9}
$$

where $d\omega$ is probability area. Direct differentiation of the volume kernels gives $T A_1=(F,\nabla K)$. Consequently the full two laws are exactly $R_1=0$: an affine gradient has symmetric slope, and connectedness fixes the integration constant. With the separate three-component choice $\psi_0(v)=v$, $T A^0_1=\nabla N$; write $D=\|R^0_1\|_2$. Vanishing of $D$ is the desired Newtonian endpoint. No axis of the body or restriction on $c$ is used here.

For $p(s)=s^5 Q(s^2)$, $Q$ a polynomial of degree $d$, $A_p$ on $\Omega$ is a polynomial in $x$ of degree at most $3+2d$. In the volume integral the kernel is $p(|x-y|/T)\psi((x-y)/|x-y|)/(4\pi T|x-y|^2)$. The two angular degrees 1 and 3 leave the factors $|x-y|^2(x-y)$ or a cubic in $x-y$. Thus the entire residual Gram for such profiles of degree parameter at most $d$ uses volume moments through $2(3+2d)$, and the inverse of just the affine moment matrix. It is a nonlinear constraint in the moments. A free PSD matrix for these products would again discard important information.

Let $h>0$ with $h,h^{-1}$ integrable on $[0,1]$, $\Gamma=\int\psi\psi^T d\omega$, $C(r)=\int_{S^2}\int\chi(x)\chi(x-rv)\,dx\,d\omega(v)$, and

$$
 H=\tfrac12\int_0^1 h(s)(1-C(Ts)/V)\,ds,\qquad
 B_{ij}=\int_0^1 (p_i-\mu_i)(p_j-\mu_j)\,h^{-1}ds .
$$

For arbitrary real constants $\mu_i$, on **every exact solution** one has

$$
 \boxed{\qquad \left[\int_\Omega R_{p_i} R_{p_j}^{T}\,dx/V\right]_{ij}
                    \preceq H\, B\otimes\Gamma .\qquad} \tag{10}
$$

Indeed replace $p_i$ by $p_i-\mu_i$ using $R_1=0$, contract each row with a fixed vector $u_i$, and drop the orthogonal projection in the squared norm. Oddness of $\psi$ allows replacing $\chi(x-Ts v)$ by half the difference of that indicator and $\chi(x+Ts v)$. Cauchy in $(s,v)$ gives a first factor $\int |\sum_i(p_i-\mu_i)u_i^T\psi|^2/h$. The second factor is the integral of $h/4$ times the squared indicator difference. On averaging over $x\in\Omega$, it is at most $H$, since the squared difference is bounded by the sum of the two vacancies. This proves (10), including all mixed components and scales. For **any** body the same inequality holds with $R_{p_i}-\mu_i R_1$ on the left, including for $\psi_0$. The optimal simultaneous constants in (10) are the $h^{-1}$-weighted means of the profiles.

For example choose $h=(1+n^2s^2)^{-2}$. The [translation inequality](../20270101_pair/PAIR.md#3-recovering-unit-density-at-zero-load-on-a-perimeter-box) gives $V-C(r)\le Pr/4$. Hence

$$
              H\le\min\left\{\frac{\pi}{8n},\,\frac{PT}{16V(1+n^2)}\right\}. \tag{11}
$$

The first bound alone requires no perimeter parameter. The second is rational for rational box data. $B$ and $\Gamma$ are polynomial integrations with rational coefficients for rational polynomial profiles, axis and load. One may fix $e=e_3$ by rotation. The factor $4\pi$ in the original kernels must be retained or enclosed when comparing the two sides. The same occupancy difference controls all the tests. Indeed, if $G$ denotes the left side of (10), Bessel's inequality strengthens (10) to $\operatorname{tr}[(B\otimes\Gamma)^\dagger G]\le H$ with the same range restriction. Orthogonalize the test functions $(p_i-\mu_i)\psi_a/\sqrt h$ in $ds\,d\omega$ and sum their squared pairings with the half-difference times $\sqrt h$. The dagger denotes the Moore–Penrose inverse. Contrasts with zero net constant already hold on every body; the part testing the laws is the extension to a missing constant profile with **zero** residual.

### 4.2 Explicit convergence, also at zero material

Here is a simple comparison profile; no numerical fit is needed. Put

$$
 q_n(t)=\left(\frac{\sin(n\arcsin t)}{nt}\right)^8,\qquad
 p_n(s)=\frac{\int_0^s t^4 q_n(t)\,dt}{\int_0^1 t^4 q_n(t)\,dt},\qquad n=1,2,\ldots .
$$

The removable value at zero is one in $q_n$. By the Chebyshev formula of the second kind, $q_n$ is a rational-coefficient polynomial in $t^2$ of degree $4(n-1)$. Thus $p_n$ is admissible and requires moments through $16n-10$. Also $q_n\le\min(1,(nt)^{-8})$ and $q_n\ge 2^{-8}$ for $0\le t\le 1/(2n)$ by the elementary sine bounds. The denominator is at least a fixed positive multiple of $n^{-5}$, while the numerator of $1-p_n(s)$ for $s\ge1/n$ is at most $n^{-8}s^{-3}/3$. Consequently

$$
 0\le 1-p_n(s)\le C_*\min(1,(ns)^{-3}),\qquad
 B_{nn}(\mu_n=1)=\int_0^1(1-p_n)^2(1+n^2s^2)^2\,ds=O(n^{-1}). \tag{12}
$$

For actual thresholds use the exact last polynomial integral or minimize it by weighted least squares over $s^5 Q(s^2)$ at the same degree, with constant target 1. The displayed profile proves the rate for the minimum. In particular for every body

$$
 \|R_{p_n}-R_1\|_2\le (H B_{nn}\operatorname{tr}\Gamma)^{1/2}
      =O_c(n^{-1}), \qquad O_c\!\left(\sqrt{PT/V}\,n^{-3/2}\right)
                   \ \text{with perimeter control}. \tag{13}
$$

The same holds for the Newtonian residual with $\operatorname{tr}\Gamma_0=1$. Thus a positive excess above the error for the measured pair excludes a solution for that body and load. The Newtonian error separately certifies a lower or upper bound on $D$. For a fixed body the squared residual of the pair is quadratic in the **one** parameter $c$; comparing this quadratic with the squared error gives an interval or union of intervals to intersect across profiles. A profile-dependent best fit to the load is insufficient.

### 4.3 Subtract the error already determined by the body

For a sharper test I would use the following second application of Bessel's inequality. It gives an explicit remaining squared norm from volume moments alone. It can also be imposed at each receiver before taking any spatial average.

Use the scalar test space $\mathcal H=L^2(ds\,d\omega/h)$ and its finite-dimensional subspace $U_k=\{s^2 q(sv):\deg q\le k\}$, with projector $P_k$. For $x\in\Omega$ define

$$
 L_x(u)=\int u(s,v)\big(\chi(x-Tsv)-\tfrac12\big)\,ds\,d\omega .
$$

Its squared dual norm is **exactly** $\int_0^1 h/4$ at every receiver by the indicator property. For $u=s^2q(sv)$,

$$
 L_x(u)=\frac1{4\pi T^3}\int_\Omega q((x-y)/T)\,dy-\tfrac12\int u\,ds\,d\omega . \tag{14}
$$

In particular these are known polynomials in $x$. Take an orthonormal basis $(u_j)$ of $U_k$, and form

$$
 W_k(x)=\tfrac14\int_0^1 h-\sum_j L_x(u_j)^2,\qquad
 Z_k(x)_a=L_x(P_k\psi_a),\qquad
 E_{ab}=\langle (I-P_k)\psi_a,(I-P_k)\psi_b\rangle_{\mathcal H} .
$$

On an exact solution there is one affine vector field $\ell=A_1$ such that

$$
 \boxed{\quad (\ell(x)-Z_k(x))^T E^\dagger(\ell(x)-Z_k(x))\le W_k(x),\quad
 \operatorname{tr}\!\left[E^\dagger\int_\Omega (I-\Pi)Z_k\,((I-\Pi)Z_k)^T\,dx/V\right]
 \le \int_\Omega W_k\,dx/V .\quad} \tag{15}
$$

Require the discrepancy to be in the range of $E$ as well. In fact the first bound holds on every body with the actual $A_1$ in place of $\ell$, since oddness gives $L_x(\psi_a)=(A_1)_a$. After projection to $U_k$, the remaining squared norm of the representing vector is precisely $W_k$. Pair it with the four residual test functions. The minimum squared norm for those pairings is the quadratic form on the left by orthogonal projection onto their span. Projecting off affine functions in $x$ gives the second inequality under the laws. All integrated quantities use moments through degree $2k$ for $k\ge1$. Orthogonal basis changes can be avoided using the inverse Gram of the monomials. For fixed $h$ the spaces $U_k$ are dense: multiplication by $s^2$ identifies the approximation with polynomial approximation on the unit ball for the pushforward of $s^4 ds\,d\omega/h$, with the origin null. Thus $W_k$ decreases to zero. The comparison profile of §4.2 gives an independent degree estimate since $p_n\psi_a\in U_{8n-5}$.

The pointwise inequality allows localization by any nonnegative polynomial of the receiver, using correspondingly more moments. It can expose a small region of large error hidden in an average. The second inequality removes all unknown affine coefficients at once. A useful computational comparison is whether these subtractions materially improve the universal bounds (11)–(13). If the occupied centers and the sources are allowed separate fitted moments, the justification for (14)–(15) as a test on one physical body is lost.

### 4.4 Scope of a limiting test

One can use these necessary conditions on unknown bodies too. On a compact chart family as in [PAIR §4](../20270101_pair/PAIR.md#4-a-compact-hierarchy-with-exactly-the-original-domain-class), use box domination, the occupied/vacant cone exclusions and the polynomial Poincaré tests. In the cone exclusions use the actual product $m\otimes(dx-m)$, e.g. vanishing products on pairs of separated rational subballs, with boundary-null restrictions implemented by approximation. Keep the common moment products in (10). Fix lower bounds on volume and on $D$, an upper diameter bound and a compact load interval. Impose $\|R^0_{p_n}\|_2\ge D_{\min}-\sqrt{H_{\rm upper} B_{nn}}$ and (10) with the upper bound for $H$. At all orders these tests recover the two laws and $D\ge D_{\min}$ by (13). The chart and connectivity conditions are essential for recovering the domain class from weak limits. Without them, even the scalar occupancy assumption at zero load can be lost. This observation gives a convergent formulation for fixed boxes; it supplies no practical degree bound and no simultaneous exclusion as the boxes degenerate or $D_{\min}\downarrow0$.

## 5. What I would authorize next, in order

1. **Audit the short deductions first.** Check the normalization in (2) by the independent shell recursion, the four nonlinear repeated-three signs in 0083 and the four small minors. If any fails, reopen the product question at exactly that step. If they pass, the material-augmented product question at 15 is settled for the specified truncation. Retain 0324 versus 0071 and the exact free primal/dual decision as a bounded diagnostic if inexpensive. For a dual, locate the first broken implication of (Z); for a primal, measure the price of extending its multipliers. Keep axial-only as a genuinely different control. No new jets are needed.

2. **For arbitrary order, use the stored 15–18 blocks to test a quantitative claim.** At 17 and 18 compute the exact nullspace from §2 before fitting multipliers. Test the remaining leading rows there, then restore the off-diagonal couplings. Compare the free PSD cone, the few restrictions (3) actually used in the descent, and further product restrictions only as needed. Normalize a witness by its lower bound on the singleton energy, or just $|x_3|^2$, on the product cone. Freeze it and evaluate its matrices on later available weights, recording $\|A_M\|_{\rm op}/M^\beta$, the negative contribution on bounded products, and the pair vectors in §2.2. Include the analytic zero-material and axial-only controls; check actual archive support for each. A large operator norm need not imply a large negative product tail. A scalable result would explain the common kernel and establish a uniform omitted-weight estimate by an identity or majorant. A successful fit on four weights cannot do this. I would stop expansion if all progress requires increasingly ill-conditioned inversions with no compensating product estimate.

3. **For global rigidity, give the main experimental budget to (9)–(15) and a complementary physical inequality.** First use ordinary moments of exact balls and tilted triaxial ellipsoids, where the true residuals are zero but the profile residuals generally are not. Use an independent [single-layer test](../20261230_principal/joint_trace.md) on nonellipsoids, including a resonant sectoral perturbation and a strongly tilted first-law approximation. Check whether the matrix constraint excludes a common load at manageable degrees, with the Newtonian defect independently bounded below. Use rational integration or enclosures for the final bounds; evaluate in orthogonal coordinates to control cancellation. If the error dominates, diagnose the rate and anisotropy before attempting any unknown-body search. A useful first target is an exclusion with a fixed positive $D_{\min}$ on a stated family, followed by an inequality explaining that exclusion. An unrestricted shape search with small sampled residuals cannot supply it.

   I would also retain the [signed-primitive covariance proposal](PRIMITIVE_COVARIANCE_20270101.md) as a smaller, analytically structured test for scalar inertia and $c=1/8$. It targets an exact equality case and has explicit adverse controls, whereas the polynomial kernels give a universal error estimate and retain the spatial indicator. Another analytical route is the [all-pole transport energy](../20261230_duality/hierarchy.md): the known opposite signs for large order at fixed nonzero $c$ still need a comparison for a sign-changing spherical harmonic, and the transport coefficient vanishes at zero. Neither route should be credited with a global sign in advance.

The decisive distinction is between enforcing consistency across products, controlling the full series, and enforcing consistency across physical source and receiver points. Weight 15 is informative about the first issue. The other two determine whether the calculation can lead to the original conjecture.

**Status:** advisory derivations and proposed checks only. No new experiment, computational verification, job inspection or remote action was performed. The unrestricted weight-15 decision, arbitrary-order coercivity and global conjecture remain open here.
