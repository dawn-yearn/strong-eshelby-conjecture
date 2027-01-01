# A high-frequency limit for every quartic mixed row

1 January 2027. Use [the quartic notation](FOUR.md). In addition to the exact
top sign, the following result gives strict signs for **all** output
degrees when the four frequencies are comparably large and neither
pair of parts dominates the whole other side. For general comparable
frequencies it gives strict signs away from the maximally contracted
edge. All the limits concern Taylor coefficients at the sphere.

## 1. Statement

Let \(p,q,r,s\ge2\), \(A=p+q,\ B=r+s,\ 2\le k\le \min(A,B)\).
Write
\[
 C(A,B,k)=\frac{(A)_{\underline k}(B)_{\underline k}}
 {k!\,(A+B-k+1/2)_{\underline k}}.
\]
This is the projection of \(w^A\bar w^B\) onto the monic harmonic
of indices \(A-k,B-k\). Let \(F_k\) be the coefficient of
\(x_p x_q\bar x_r\bar x_s\) in that harmonic coordinate of \(Z\),
multiplied by \((1+\mathbf1_{p=q})(1+\mathbf1_{r=s})/8\).

Let all four frequencies tend to infinity with positive limiting
proportions after division by \(N=A+B\). Suppose
\[
        \rho=\lim \frac{k(A+B-k)}{A B}\ \in [0,1].
\]
This includes bounded \(k\). In the formulas for the limit use the same
letters for the limiting proportions. Define
\[
 d(i,j)=\begin{cases}
 \frac12\left(i+j-\sqrt{(i+j)^2-4\rho ij}\right),&\rho>0,\\
 ij/(i+j),&\rho=0,
 \end{cases}
 \quad h(i,j)=d(i,j)/d(A,B).
\]
For the two occurrences \(i\in\{p,q\},\ j\in\{r,s\}\) put
\(x_{ij}=h(i,j),\ R_i=h(i,B),\ S_j=h(A,j)\).
Here \(x_{ij}\) are real numbers, independent of the formal amplitudes.
Then
\[
\begin{split}
 \lim \frac{F_k}{k(k-1) C(A,B,k)}
   ={}&x_{pr}x_{qs}+x_{ps}x_{qr}+3
      -\sum_i R_i^2-\sum_j S_j^2\\
     &+\sum_{i,j} x_{ij}(R_i+S_j-2).                              \tag{1}
\end{split}
\]
The right side is positive except at
\[
 \rho=1,\qquad
 \min(p,q)\ge B\quad\text{or}\quad \min(r,s)\ge A
\]
where the two alternatives both require \(\rho=1\) and the limit is zero.
In particular on compact subsets of the positive proportions and
\(\rho\in[0,1]\) avoiding this exceptional set, all sufficiently
large coefficients are strictly positive, by subsequence compactness.
There is no explicit frequency threshold here.

## 2. Exact contraction operators

Write \(z=w,\ v=\bar w\) as two polynomial variables. Let
\(Q_t=\sum_{u\ge0}t^u D_u/u!\) with \(D_u\) from the quartic note,
and \(Q=Q_1\). Thus \(Q\) takes ordinary polynomials to harmonic
labels. Define \(K_t=Q_t^{-1}Q_t'\), \(J_t=Q_t^{-1}Q_t''\).
Use \(K=K_1,\ J=J_1\) below, replacing the operators at zero in
the top calculation. In fact at radius one the first response is
\[
 X=\sum_{j\ge0}\frac{2^j}{(j+1)!}Q_1^{(j)}G^{j+1},\qquad
 Z-X=\sum_{j\ge0}\frac{2^{j+1}}{(j+2)!}Q_1^{(j)}G^{j+2}.
\]
These are the two binomial coefficients before (1) in the quartic
note, using Pascal's identity for the difference. Since
\(Q^{-1}X=X\) for the sectoral input, the unprojected quartic
calculation is identical with the new \(K,J\). More explicitly,
identify each occurrence \(i\) with the factor \(z^i\), and \(j\)
with \(v^j\). Let \(\mathrm{comp}(i,j)\) be the two complementary
factors \(f,g\), positive and negative respectively, and write
\(P_{ij}=z^i v^j\). Then \(F_k\) is the coefficient at \(A-k,B-k\)
after applying \(Q\) to
\[
\begin{aligned}
 &K(P_{pr}) K(P_{qs})+K(P_{ps}) K(P_{qr})+3J(P_{AB})\\
 &-\sum_i z^{A-i} J(P_{i B})-\sum_j v^{B-j}J(P_{A j})\\
 &+\sum_{i,j}\left[f K(g K(P_{ij}))+g K(f K(P_{ij}))
                          -2K(fg K(P_{ij}))\right].              \tag{2}
\end{aligned}
\]

The operator \(K_t\) lowers each exponent of \(P_{ij}\) by \(u\ge1\)
with coefficient \(t^{u-1}\kappa(i,j,u)\), where
\[
 \kappa(i,j,u)=\operatorname{Cat}_{u-1}
      \frac{(i)_{\underline u}(j)_{\underline u}}
      {(i+j-1/2)_{\underline{2u-1}}}.                           \tag{3}
\]
Here \(\operatorname{Cat}_0=1,\ \operatorname{Cat}_m=
\sum_{a=0}^{m-1}\operatorname{Cat}_a\operatorname{Cat}_{m-1-a}\).
Indeed \(2K=E-Q^{-1}EQ\), by the grading. The spherical Laplacian
on ordinary polynomials yields
\((E-2K)(E-2K+1)=E(E+1)-4\partial_z\partial_v\).
For \(u=1\) this gives \(ij/(i+j-1/2)\). For \(u\ge2\),
the coefficient in \(K^2\) must equal
\((i+j-u+1/2)\kappa(i,j,u)\).
In the convolution with first lowering \(a\) the two denominators
in (3) omit precisely \(i+j-2a+1/2\) from the final denominator.
Summing after clearing it, symmetry replaces \(2a\) by \(u\),
and the Catalan recursion proves (3). The power of \(t\) follows
from the grading. In particular \(J=K^2+K'_1\), with the latter
operator weighting each lowering in (3) by \(u-1\).

## 3. Normalization and passage to the limit

For an intermediate pair of exponents \(I\le A,\ J_*\le B\) define
\[
 \omega_u=\frac{\kappa(I,J_*,u)\,C(A-u,B-u,k-u)}
                       {k\,C(A,B,k)}\qquad(1\le u\le\min(I,J_*,k)).
\]
Set other terms to zero. The sum is at most one. To see this,
in harmonic labels \(Q_t z Q_t^{-1}=A_z+tL_z\), with the two
raising and lowering operators of [the shell note](ONE_SIDE.md)
for multiplication by \(w\), and likewise for \(v\). This follows
from the spherical multiplication rule at one by homogeneity.
Differentiating gives \(Q[K,z]Q^{-1}=L_z\), entrywise nonnegative.
The same holds for \(v\). Therefore \(Q(P_{A-I,B-J_*} K(P_{I,J_*}))\)
is bounded coefficientwise by \(Q K(P_{AB})=Q'_1(P_{AB})\).
The lower bound zero follows from (3).

If the scaled \(I,J_*\) have positive limits, then
\[
                        \sum_u \omega_u\longrightarrow h(I,J_*).
                                                                    \tag{4}
\]
For each fixed \(u\), cancellation of falling factorials gives
\[
 \omega_u=\operatorname{Cat}_{u-1}
 \frac{(I)_{\underline u}(J_*)_{\underline u}
       (k)_{\underline u}(A+B-k+1/2)_{\underline u}}
 {k\,(I+J_*-1/2)_{\underline{2u-1}}
                 (A)_{\underline u}(B)_{\underline u}} .
\]
When \(k/N\to\lambda>0\), its limit is
\(\operatorname{Cat}_{u-1}(\rho I J_*)^u/
[\lambda(I+J_*)^{2u-1}]\) in scaled variables.
Summation gives (4) from the Catalan generating function
\((1-\sqrt{1-4z})/2=\sum_{u\ge1}\operatorname{Cat}_{u-1}z^u\)
and \(d(A,B)=\lambda\). When \(\lambda=0\) only \(u=1\) survives,
giving the stated ratio for \(\rho=0\).

For clarity the tail bound also holds at the root singularity
\(\rho=1,\ I=J_*\). In the ratio \(\omega_{u+1}/\omega_u\) the factor
besides the Catalan ratio is
\[
 \frac{(I-u)(J_*-u)}{(I+J_*-2u)^2-1/4}
 \frac{(k-u)(A+B-k-u+1/2)}{(A-u)(B-u)} .
\]
For nonzero next terms the first is at most
\(1/[4(1-1/(4(I+J_*-2u)^2))]\). The product of the parenthetical
corrections is bounded by an absolute constant by summability of
inverse squares. The second is at most \(1+1/(2(M-u))\),
\(M=\max(A,B)\), using \((A-k)(B-k)\ge0\).
Multiplying the upper bounds and using
\(\operatorname{Cat}_{u-1}/4^{u-1}=O(u^{-3/2})\) yields
\[
            \omega_u\le C u^{-3/2}\sqrt{\frac{M}{M-u+1}}.
\]
The Catalan estimate follows from the central binomial formula
and Stirling's estimate. For \(u\le M/2\) the tail starting at
\(L\) is \(O(L^{-1/2})\), and the whole sum above \(M/2\) is
\(O(M^{-1/2})\). This justifies (4) with tight tails.

Now each double \(K\) term in (2), divided by \(k(k-1)C(A,B,k)\),
is a sum of \(\omega_u(k-u)/(k-1)\) times a second sum of weights.
When \(u=k\) take the contribution zero. At the second step the
totals are \(A-u,B-u,k-u\). For a disjoint pair product the new
input pair is the complementary pair. For a nested term it is the
larger pair of exponents with \(u\) subtracted from each. For fixed
\(u\) with a nonzero limiting weight these changes do not affect
the scaled proportions. The factor \((k-u)/(k-1)\) tends to one
on those terms, including \(u=1\) for bounded \(k\). The second
sum is bounded by one, so (4) gives the product of the two limiting
ratios. For a \(J\) term the two ratios coincide, and the extra
\(K'_1\) contribution is
\(\sum_u\omega_u(u-1)/(k-1)\to0\) by the same bound. These rules
in (2) prove (1).

## 4. Sign of the limit

The function \(d\) is nonnegative, increasing, jointly concave
and homogeneous of degree one. For \(0<\rho<1\) the square root is
the norm of \((\sqrt{1-\rho}(i+j),\sqrt{\rho}(i-j))\);
at \(\rho=1\) use \(d=\min\), and at zero use the rescaled limit.
In particular \(d\) is superadditive. Set
\[
 a_i=1-R_i,\quad b_j=1-S_j,\qquad a=\sum_i a_i,\quad b=\sum_j b_j.
\]
Then \(0\le a,b\le1\) by separate concavity and zero on the axes.
Also \(a+b\ge1\) by applying superadditivity to
\((p,B),(q,B),(A,r),(A,s)\), whose sum is \((3A,3B)\).
For complementary indices \(i',j'\) put
\(y_{ij}=a_{i'}+b_{j'}-x_{ij}\).
This is nonnegative by applying superadditivity to
\((i,j),(i',B),(A,j')\), summing to \((2A,2B)\).
Expanding the right side of (1) gives
\[
          ab-(a+b-1)^2 + y_{pr}y_{qs}+y_{ps}y_{qr}.
\]
Since \(0\le a+b-1\le\min(a,b)\), all contributions are
nonnegative. For \(\rho<1\) strict separate increase and concavity
give \(0<a,b<1\), so the first difference is positive. For
\(\rho=1,\ A>B\), one has \(b=1\) and \(0\le a<1\).
Then \(a=0\) exactly when \(p,q\ge B\). In that case every
\(y_{ij}=0\). The case \(A<B\) is symmetric.
If \(A=B\), then \(a=b=1\) and
\(y_{ij}=\max(i/A,j/B)>0\). This proves the sign classification.

The near-zero edge, arbitrary unbalanced growth of the four
frequencies, finite exceptions away from the edge and higher
orders are separate issues. Even all coefficient signs together
would not settle the real phase problem.
