# What the last two lengths can and cannot obstruct

2 January 2027. Analytic deduction from the raw [archive construction](../20270101_principal/inverse/observables.py), with no new search. This is a theorem on the finite multiplier problem. No positivity statement on arbitrary domains follows.

## 1. The filtration

Use independent positive modes \(x_p\) of spin \(p\ge3\) and their conjugates, with empty quadratic background. Let \(Z=-\mathcal V(-X)\) be the raw map, not the material pullback. At weight M the complex vector has one entry for each partition P of M into parts at least three. Its physical entry is the product \(x^P\), but a Gram test treats the entries independently. The test family uses the real zonal rows at \(i\ge3\), and the spin-s axial row at index \(i\ge2\) multiplied by a conjugate word of weight s, plus the conjugate of this product. Optionally include the material residual at \(i=1\) with the same multipliers and one fixed c. All statements below require the full set of one-letter multipliers and available indices through the cutoff N, as in the archived search.

Assign the grades
\[
 g(P)=M-2(\ell(P)-1),\qquad h=s+i-k
\]
to a partition and a test whose conjugate word has length k. Take \(s=k=0\) for a zonal row. Every matrix entry hit by the test satisfies
\[
                    \frac{g(P)+g(Q)}2\ge h.                    \tag{1}
\]
Indeed for a nonlinear term the input count is \(n=\ell(P)+\ell(Q)-k\) and the lesser total spin before multiplication is \(M-s\). The [degree theorem](../20270101_principal/inverse/drop.md) gives \(i\le M-s-n+2\). A linear material term couples a singleton to the word itself at \(M=s\), also with equality in (1).

A positive semidefinite dual obstruction is a nonzero family of PSD matrices orthogonal in trace to every test. Existence of such a family is equivalent to failure of simultaneous strict feasibility by separating the linear image from the open product of positive definite cones. Real symmetric matrices suffice. Let G be the largest grade with any positive dual diagonal. Zero diagonals of a PSD matrix force their entire rows to vanish. A test of grade G therefore sees only same-grade entries, which in a given weight have the same length.

## 2. A positive square on every two-part block

Suppose the greatest length at the highest live grade is two. Put \(M=G+2\). For each \(s+t=M,\ s,t\ge3\), take head s, index \(i=t-1\) and multiplier coefficient
\[
                           \frac{s}{t(t-1/2)} .
\]
The grade of this test is G. It cannot see the length-one diagonal there, since a single remaining positive letter alone has zero axial output. On pairs write \(v_{p,q}=v_{q,p}\) with \(p+q=M\), \(e_{pq}=1/(1+\mathbf1_{p=q})\). Put
\[
 L(z)=\sum_{p\le q} e_{pq}v_{p,q}(z^p+z^q-2z^M).
\]
The combined form on this block, including the conjugate, is exactly
\[
 \boxed{\displaystyle 8(M-1/4)\int_0^1 z^{-3/2}|L(z)|^2\,dz.}   \tag{2}
\]

For the verification, the coefficient on \(x_px_q\bar x_t\) at index \(t-1\) is
\[
 4 e_{pq}\{2d(M,t)-d(p,t)-d(q,t)\},\qquad d(a,t)=at/(a+t-1/2).
\]
This follows by taking the next monomial of the raw cubic \(X D(X^2)-(2/3)D(X^3)\), with D the spherical degree, exactly as in the [zonal calculation](../20270101_principal/inverse/obstruction.md). The highest monomial cancels. The next coefficient of D applied to \(w^a\bar w^t\) is \(-2d(a,t)\). The bracket divided by \(t(t-1/2)\) is the integral of \(z^{t-3/2}(z^p+z^q-2z^M)\). Also
\[
 \sum_{s+t=M,\ s,t\ge3}s\,v_{s,t}z^t=(M-z\partial_z)L(z).
\]
The sum is ordered, including just one term at equality. Thus the combined form is \(8\operatorname{Re}\int z^{-3/2} L\overline{(M-z\partial_z)L}\). Integration by parts gives (2) because \(L(1)=0\) and \(L=O(z^3)\) at zero. Different partitions have disjoint proper powers, hence the form is strictly positive. Its trace against a nonzero PSD block is positive, a contradiction.

If the greatest length at G is one, use the zonal test \(i=G\), whose singleton coefficient is 2. Thus **the highest live grade must include a partition of length at least three**. This removes every dual row with \(g>N-4\). Conversely a PSD obstruction for the reduced matrices extends by zeros. Strict feasibility of the original and reduced problems is therefore equivalent. This concerns the linear family of all tests, not a single optimized witness.

## 3. Implications at the observed transition

At cutoff 15 the reduction deletes the four singletons of weights 12 through 15 and the ten pairs of weights 14 and 15. It leaves 60 of 74 coordinates across all blocks (including empty blocks if any). A putative obstruction at either certified load \(1/9,1/11\) must touch weight 15 when word lengths at least three are allowed, since the certificate through 14 replays exactly. Its maximum live grade is in \([7,11]\). The lower end is the grade of five threes.

The only five-letter head is five threes. Its material contribution has only the weight-15 singleton coupling, which is removed. Even before reduction this direction is proportional to the axial head of four threes at index 3, by the quadratic leading term and degree bound. Six letters cannot fit. This explains the observed saturation without relying on floating rank. A four-letter head survives compression only if it leaves at least one part on its own side. It must then be four threes and leave a three at weight 15. The opposite length is at least three after compression. The degree bound gives \(i\le4-\ell(P)\), so only index 1 and length three survive. There is at most **one** added direction beyond length three. In particular there is no gain from a higher degree cap past four at this cutoff.

More generally, let r be the largest length present at the highest grade G, and \(M=G+2(r-1)\). Tests with head length \(r-1\), weight \(s=M-t\) and \(i=t-r+1\) isolate that r-block at grade G whenever allowed. A shorter side cannot leave an opposite letter, and its linear alternative would require unequal lengths for \(r\ge3\). The surviving contribution is the leading single-opposite coefficient on the r positive parts against t. This connects the [edge recursion](../20270101_inverse_review/ONE_SIDE.md) to the dual matrix problem. At \(r=3,t=3\) the required row is material. At \(r=4,t=3\) no such row exists. The latter is a limitation of this elimination argument, not evidence for an inclusion.

## 4. A trap for proposed extensions

Allowing completely free mixed-sign multipliers would make finite success automatic in this germ. For each monomial \(x^P\bar x^Q\), choose a part p of P and q of Q. The axial row with leading harmonic \(w^p\bar w^q\) has leading term \(2x_p\bar x_q\) and all other terms at strictly higher frequency on both sides. Multiply by the two remaining products and symmetrize. Recursion in increasing weight generates every Hermitian target through any finite cutoff. This uses no material equation. Growth control and an identity on actual bodies, or restrictions on the multiplier class, are essential.
