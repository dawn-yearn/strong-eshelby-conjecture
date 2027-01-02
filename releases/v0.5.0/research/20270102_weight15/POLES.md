# Removing the last archived signs from the weight-15 product argument

2 January 2027. Hand derivation in the raw sectoral germ with empty quadratic background. The two primes below certify nonvanishing of rational numbers. No experimental coefficients or numerical rank tests enter.

## The two rows needed

Take the conclusion of the descent through grade eight in [the product argument, §1.3](../opencode_astra/WEIGHT15_REVIEW_20270102.md). With the zero-propagation condition (Z), only singleton diagonals and diagonals indexed by \(P_j=(3)^j\), \(2\le j\le5\), can remain. In particular, the coupling of \((6)\) and \((3,3)\) vanishes by (Z) applied to \((6,6)\).

Write \(x=x_3,\ y=\bar x_3\) as independent formal variables. Let \(a_j\) be the ordinary coefficient of \(x^j y^2\) in the \(Y_{2j,6-j,0}\) coordinate of \(Z=-\mathcal V(-X)\) at \(X=xw^3+y\bar w^3\). The input masses are \(3j,6\), and the number of inputs is \(j+2\). The loss of \(j\) units on each side saturates the [degree bound](../20270101_principal/inverse/drop.md#3-the-degree-theorem).

| \(j\) | Conjugate head | Spin \(s\) | Index \(i\) | Grade \(h=s+i-(j-2)\) | Harmonic |
|---|---|---:|---:|---:|---|
| 5 | \((3,3,3)\) | 9 | 1 | 7 | \(Y_{10,1,0}\) |
| 4 | \((3,3)\) | 6 | 2 | 6 | \(Y_{8,2,0}\) |

Apply the rows in this order. A head of length at least two misses every singleton diagonal. In the first row, the linear material term couples \((9)\) to \((3,3,3)\), an entry already zero. By the [grading inequality](../20270102_review/GRADING.md), \(g(P_l)=l+2\) must be at least \(h=j+2\) to contribute. After the larger diagonals have been removed, the sole possible term in the trace is therefore \(2a_j D_{P_jP_j}\). The factor two comes from adding the conjugate. Removing an identical subword introduces no binomial factor.

We prove \(a_5\ne0\) and \(a_4\ne0\) below. This removes both diagonals. For \(P_3\) take head \((3,3)\), spin 6 and index 1, of grade 5. The coefficient on \(x^3 y\) in \(Y_{7,1,0}\) is strictly positive by [the one-opposite recursion](../20270101_inverse_review/ONE_SIDE.md#3-exact-support-and-strict-sign). The linear coupling was excluded above. The pair and singleton argument in [GRADING](../20270102_review/GRADING.md#2-a-positive-square-on-every-two-part-block) finishes the descent. Thus the five archived zonal signs in §1.3 are dispensable. The conclusion still requires (Z) and the material rows. It does not decide the unrestricted PSD problem.

## Leading coefficients by contraction

Use the planar labels and the polynomial specialization \(\tau=0\) of [FOUR, equation (1)](../20270101_inverse_review/FOUR.md#planar-coordinates-for-the-top-terms). This specialization retains the term with \(n-2\) contractions at order \(n\) in the second map, exactly the coefficient needed here. In the formulas below \(w^a\bar w^b\) labels the monic harmonic \(Y_{a,b,0}\). Multiplication inside the operators is ordinary polynomial multiplication. Set
\[
 F(G)=\sum_{m\ge0}\frac{2^m}{(m+1)!}D_m(G^{m+1}),\qquad
 B(G)=\sum_{m\ge0}\frac{2^{m+1}}{(m+2)!}D_m(G^{m+2}),
\]
\[
 D_m(w^a\bar w^b)=d_m(a,b)w^{a-m}\bar w^{b-m},\qquad
 d_m(a,b)=
 \frac{a^{\underline m} b^{\underline m}}
 {(a+b-2m+3/2)^{\overline m}}.
\]
The numerator uses falling factorials and the denominator a rising factorial. Terms with \(m>\min(a,b)\) vanish. For final bidegree \((A,B_0)\) and \(m\ge1\) the largest doubled denominator factor is \(2(A+B_0)+2m+1\).

Put \(u=xw^3\), and solve \(F(G)=u+y\bar w^3\) as
\[
 G=u+yK+y^2H+O(y^3).
\]
Here \(F(u)=u\). The linear operator \(F'(u)\) has identity constant term in \(x\). Ordinary coefficient extraction gives
\[
\begin{aligned}
 F'(u)L&=\sum_{m\ge0}\frac{2^m}{m!}D_m(u^m L),\\
 F'(u)K&=\bar w^3,\\
 F'(u)H&=-\sum_{m\ge0}\frac{2^m}{m!}D_{m+1}(u^m K^2),\\
 {}[y^2]B(G)&=
 \sum_{m\ge0}\frac{2^m}{m!}D_m(u^m K^2)
 +\sum_{m\ge1}\frac{2^m}{m!}D_{m-1}(u^m H).
\end{aligned}                                                    \tag{1}
\]
In the third line the coefficient is \(2^{m+1}\binom{m+2}{2}/(m+2)!=2^m/m!\) after shifting the contraction count by one. The same binomial factor gives the first sum on the last line. In the other sum exactly one input is \(H\).

The bidegrees in (1) force
\[
 K=\sum_{\ell=0}^3 k_\ell x^\ell w^{2\ell}\bar w^{3-\ell},
 \qquad
 H=\sum_{\ell=1}^5 h_\ell x^\ell w^{2\ell-1}\bar w^{5-\ell}.
\]
Indeed \(L\mapsto D_m(u^m L)\) shifts a label's bidegree by \((2m,-m)\). The source for \(H\) has one additional contraction, and its constant term in \(x\) is zero since \(D_1(\bar w^6)=0\). The first two equations for \(K\) give
\[
 k_0=1,\qquad
 k_1=-2d_1(3,3)=-2\,\frac{3\cdot3}{6-2+3/2}=-\frac{36}{11}.
\]

## Denominators of the correction terms

Fix \((j,p)=(4,29)\) or \((5,31)\). A rational number is \(p\)-integral if its reduced denominator is prime to \(p\). All factorials in the terms considered below have arguments at most five. The triangular solves in (1) divide only by the constant diagonal 1.

* For \(k_\ell\) with \(\ell\le3\), the final total degree is \(\ell+3\), and at most \(\ell\) contractions occur in a single application. The largest doubled denominator factor is at most \(4\ell+7\le19\). All \(k_\ell\) are \(p\)-integral.
* For \(h_\ell\) with \(\ell\le j-1\), the final total degree is \(\ell+4\), and the source has at most \(\ell+1\) contractions. The bound is \(4\ell+11\le4j+7<p\). Induction gives \(p\)-integrality of these \(h_\ell\).
* In the last sum of (1), \(H\) starts at order one and \(m\ge1\), so \(m\le j-1\) and only \(h_\ell\) with \(\ell\le j-1\) occur. The output has total degree \(j+6\) and at most \(j-2\) contractions. The bound \(4j+9\) is 25 for \(j=4\) and 29 for \(j=5\). Thus this whole correction is \(p\)-integral.

## The surviving denominator

Write \(b_i=\sum_{\ell+\ell'=i} k_\ell k_{\ell'}\), so \(b_0=1,\ b_1=2k_1\). The first sum on the last line of (1) contributes \(\sum_{i=0}^j T_i\), where
\[
 T_i=b_i\frac{2^{j-i}}{(j-i)!}d_{j-i}(3j-i,6-i).
\]
The doubled denominator factors for \(D_{j-i}\) start at \(2j+15\) and end at \(4j+13-2i\) in steps of two, with the empty product for \(i=j\).

For \(j=4\), \(T_0\) has factors \(23,25,27,29\). Its numerator has no factor 29 since both falling factorials start below 29. All \(T_i\) with \(i\ge1\) are 29-integral. Hence \(v_{29}(a_4)=-1\).

For \(j=5\), \(T_0\) has factors \(25,27,29,31,33\). Its numerator is prime to 31. Only \(T_1\) can also have a factor 31 in its denominator. Both summands have the same final bidegree, so the rising factorial for \(T_1\) omits exactly the last factor of that for \(T_0\). Cancelling gives
\[
 \frac{T_1}{T_0}
 =2k_1\,\frac{j}{2}\,
 \frac{2j+13/2}{(3j)\cdot6}
 =k_1\frac{2j+13/2}{18}
 =-\frac{36}{11}\frac{33/2}{18}=-3.
\]
Thus \(T_0+T_1=-2T_0\) has valuation \(-1\) at 31, and the remaining terms are 31-integral. Hence \(v_{31}(a_5)=-1\). Both required coefficients are nonzero.
