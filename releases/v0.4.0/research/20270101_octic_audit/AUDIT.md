# Independent check of the octic theorem

1 January 2027. I find the restricted theorem valid. I reviewed the [statement and certificate](../20270101_principal/angular_sos/certificate/THEOREM.md), [row conventions](../20270101_principal/angular_sos/RESULTS.md) and [checker](../20270101_principal/angular_sos/certificate/check.py). My [separate replay](replay.py) reads only the compressed integer witness. It uses a different formula for the angular integrals and keeps conjugate monomials separate. See the [log](replay.log). This was a critical audit with access to the proposed solution and the original checker.

## Scope

Use a unit loading axis and the standard whole-space kernels. Assume that the open body has radial intervals $0\le r<q(v)^{-1/2}$ with $q$ a strictly positive real even spherical polynomial of degree at most eight. Only the two potential laws near the origin at $c=1/11$ are required. In particular the axis need not align with any symmetry of $q$. For general inclusions in [GOAL](../../GOAL.md) these geometric and loading assumptions remain restrictions.

## Direct Taylor test

Take the loading axis vertical and put $t=v_3$, $w=v_1+i v_2$. For clarity about the material sign, let $\delta=k_3-k_1\ne0$, $\kappa=(\lambda+\mu)/(\lambda+2\mu)$. The displacement formula gives
$$
\mu u=(1-\kappa)k_1\nabla N+\delta e_3 N_3-\kappa\delta\nabla H_{33}.
$$
Thus the coefficient is $c=(1-\kappa)k_1/(\kappa\delta)$ in $H_{33}-cN$. Uniform strain gives affine displacement. Its curl fixes the two transverse derivatives of $N_3$ and its divergence fixes $N_{33}$ since $\mu\,\mathrm{div}\,u=(1-\kappa)(k_1+\delta N_{33})$ inside. Substitution then gives quadratic $H_{33}-cN$. This agrees with the [physical normalization](../../knowledge/EQUIVALENCE.md).

Here is a derivation directly from the two kernels, independent of plane sections. Write
$$
 Z_n(x,v)=|x|^n P_n(x\cdot v/|x|),\qquad
 T_n(x)=\int_{S^2}q(v)^k Z_n(x,v)\,dS_v
$$
for fixed $k\ge1$ and $j=2k+2$. The subscript in $[N]_j$ or $[H]_{j+2}$ below denotes homogeneous Taylor degree. Subtract the ball of radius $a$ smaller than the minimum radial length. Its interior $N,H$ are radial polynomials of degree at most two and four by the radial Laplace equations and regularity at zero. The remaining kernels are analytic near zero, uniformly for sources $sv$ with $s\ge a$. The degree-$j$ term of $|sv-x|^{-1}$ is $s^{-1-j}Z_j$. Multiplying by $s^2-2s x\cdot v+|x|^2$ and using the three-term Legendre recurrence gives the degree-$(j+2)$ term of $|sv-x|$ as
$$
 s^{-1-j}\frac{|x|^2 Z_j-Z_{j+2}}{2j+3}.
$$
The radial integral is $\int_a^{q^{-1/2}}s^{1-j}\,ds=(a^{-2k}-q^k)/(2k)$. The constant integrates to zero against both positive harmonic degrees. The two kernel signs and factors therefore give
$$
 [N]_j=\frac{T_j}{8\pi k},\qquad
 [H]_{j+2}=\frac{|x|^2 T_j-T_{j+2}}{16\pi k(2j+3)}.
$$

By the spherical harmonic addition formula the order-$m$ part of $T_n$ corresponds to the order-$m$ projection of $q^k$ with nonzero factor $4\pi/(2n+1)$. Now $\partial_3 T_j=0$ forces $T_j$ to be a planar homogeneous harmonic, supported at orders $\pm j$ only. The second law yields
$$
 \partial_3^2 T_{j+2}=(2-2c(2j+3))T_j.
$$
On order $|m|\le j-1$ the left derivative is injective. Indeed $\partial_3$ preserves order and harmonicity, and its only kernel in harmonic degree $n>0$ is at orders $\pm n$. Apply this at $n=j+2,j+1$. This proves both axial projection equations.

For the missing order evaluate the polynomial identity at complex $x=(1,-i,0)$, interpreting $|x|^2$ algebraically as $x\cdot x$. Put $A_n=2^{-n}\binom{2n}{n}$. The top two coefficients in $P_{j+2}$ are $A_{j+2}$ and $-A_{j+2}(j+2)(j+1)/(2(2j+3))$ at powers $j+2,j$. Lower terms vanish after the two derivatives at this point. Hence
$$
 Z_j=A_j\bar w^j,\qquad
 \partial_3^2 Z_{j+2}=A_j(2j+1)((2j+3)t^2-1)\bar w^j .
$$
After substitution the equation is
$$
 \int_{S^2}q^k\bar w^j(1-2c-(2j+1)t^2)\,dS=0.
$$
At $c=1/11$ multiply by 11 to get the integer row. For $j=4$ its factor is $9(1-11t^2)$, proportional to $P_6^{(4)}(t)$ with a nonzero negative multiplier. This kills degree six at orders $\pm4$ and leaves degree four at those orders free. The two axial tests kill degrees four and six at orders $-3,\ldots,3$. Exactly 29 labels, counting signs, survive. There is no inference that one can discard the order-four degree-four pair at this step.

## Exact arithmetic

The checker uses $L_n=2^nP_n$, so $nL_n=2(2n-1)tL_{n-1}-4(n-1)L_{n-2}$, with $L_0=1,L_1=2t$. Degrees and coefficient order of the padded arrays agree. Differentiation and division by the positive coefficient gcd preserve the required basis convention. The azimuthal integral requires total signed order $m$ in $q^k$ and produces an exponent $g=(\sum |m_i|+m)/2$ of $(1-t^2)$. This is integral. The full integrand degree is at most $8k+2k+4\le64$, hence every even-power mean denominator divides $\mathrm{lcm}(1,3,\dots,65)$. The code's degree guard is sufficient. Each word of multiplicities $a_i$ has coefficient $k!/\prod a_i!$. Primitive normalization applies to the entire row before multiplying by the degree-$(6-k)$ word.

The replay derives the eliminated labels from all first-power integrals, forms the harmonics by Rodrigues differentiation, and uses
$$
 \frac12\int_{-1}^1t^{2b}(1-t^2)^g\,dt
 =\frac{(2b-1)!!(2g)!!}{(2b+2g+1)!!}
$$
with common multiplier $65!!$. It constructs twice the real part by adding both a formal word and its conjugate even when the two agree. Each Gram block is built by summing column outer products and adding the diagonal. All ordered entries of the resulting matrix are subtracted with factor $2D$. This checks the original checker's off-diagonal factor of two and orbit convention independently. On self-conjugate words the doubled real polynomial convention still gives twice the original coefficient. On a conjugate pair the sum of absolute coefficients is twice the original absolute orbit coefficient.

Both computations use $x_i=s_i X_i$, where $s_i$ are positive integers and equal on conjugate pairs. Thus real shapes map to points satisfying $X_{l,-m}=\overline{X_{lm}}$. The powers of $s_i$ multiply only the equation side, since the Gram cubics are already in $X$. The witness search, its floating-point scaling and numerical conditioning play no role in this identity.

There are 20,529 multiples, 25 Gram blocks of total size 2,325, and 44,442 nonzero formal residual words counting both conjugates separately. The reconstructed $E$ and $D\min d$ agree digit for digit with the [original log](../20270101_principal/angular_sos/certificate/resonance.log), with $\lfloor D\min d/E\rfloor=918277$. No term of defect count below two survives.

Each residual word splits into two triples by assigning one defect to each and filling both with two remaining factors. Their spins sum to zero. Conjugating a negative-spin triple puts its absolute value in a listed cubic block. Thus the absolute value of the real part of the word is at most $S=\sum_r\|z_r\|^2$ even if both triples correspond to the same entry. The replay verifies a split for each nonzero word. On a solution of the equations one has $0\ge(D\min d-E)S$, forcing every cubic containing a defect to vanish. This includes the cube of each defect up to conjugation. Pure quadratic variables remain unrestricted. A positive even spherical polynomial of degree at most two is the restriction of a positive definite quadratic form, proving equality of the open body with an ellipsoid.

## Reproduction

Run from the project root in PowerShell.

~~~powershell
python -B "research/20270101_octic_audit/replay.py"
~~~

Python 3.10.20, standard library only. The checked witness SHA-256 is 6DB5AF2C8393ABF2ECF0AFAC58F1F7EF9D70EB4F3176D888C8CEC9D3E9245100. The inspected checker SHA-256 is 449E93B9B33BBF8C9E38D35BB734549951FEC201BBF83425F11915A78A40DBEB. A minor parser point in that version is that a trailing null block could pass its iterator-end test. The replay requires exact list lengths and the fixed witness has no such extra block. This has no effect on the polynomial bounds.
