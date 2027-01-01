# A leading coefficient with two inputs of each sign

1 January 2027. Use the notation of [the shell response](ONE_SIDE.md)
and [the degree argument](../20270101_principal/inverse/drop.md).

**Result.** For \(p,q,r,s\ge2\) let \(A=p+q,\ B=r+s\).
The coefficient of \(x_p x_q\bar x_r\bar x_s\) in the
\(Y_{A-2,B-2,0}\) coordinate of \(Z=-\mathcal V(-X)\) is strictly
positive. Here \(X=\sum x_j w^j+\bar x_j\bar w^j\) and the parameters
are treated as independent. Together with (5) of the shell response
this proves the top allowed sign for every mixed input through
fourth order in these modes. For \(p,q,r,s\ge3\) the displayed
coordinate is among those required to vanish by the axial laws.
Entrywise positivity has no implication of positive semidefiniteness.

## Planar coordinates for the top terms

Use an implicit radius \(R^2=\tau+2G(Rw,R\bar w)\) near one with
\(\tau\) initially close to one. The polynomial \(G\) of two
indeterminates need not be harmonic. Identify a monic even harmonic
component \(Y_{a,b,0}\) with a *label* \(w^a\bar w^b\). For this
section all products of labels are ordinary polynomial products.
Set \(E=w\partial_w+\bar w\partial_{\bar w}\) and
\[
 D_k=\frac{1}{(E+3/2)^{\overline k}}
                          \partial_w^k\partial_{\bar w}^k,
\]
where the rising factorial of the degree operator is evaluated
**after** differentiation. The decomposition of the ordinary
spherical monomial \(w^a\bar w^b\) into monic harmonics has label
polynomial \(\sum_{k\ge0} D_k(w^a\bar w^b)/k!\).
For example this follows by applying the Laplace–Beltrami operator
and comparing the coefficient of a fixed output harmonic with that
from the previous monomial. The recurrence divides \(4ab\) by
\((a+b)(a+b+1)-(a+b-2k)(a+b-2k+1)\) and reduces \(a,b,k\) by one.

Subtract the radius-\(\sqrt\tau\) ball contributions from \(X,Z\).
The first is \((\tau-1)/2\) in degree zero, the second
\((\tau^2-1)/4\) there. Denote the differences by \(X',Z'\).
Insert a scalar parameter before \(G\). The Lagrange coefficient of
order \(n\) on a product from \(G^n\) contributing after \(k\)
contractions is the corresponding harmonic projection times
\[
 \frac{2^{n-1}}n\binom{k}{n-1}\tau^{k-n+1}
 \quad\text{or}\quad
 \frac{2^{n-1}}n\binom{k+1}{n-1}\tau^{k-n+2}.
\]
Terms with vanishing binomial are omitted. This is the substitution
\(y=(R^2-\tau)/2\) in the earlier inversion argument, since the
monomials in \(G\) are homogeneous even without harmonicity.
At each order these are polynomials in \(\tau\). The linear operator
for the first coordinate is the identity plus degree-lowering
terms, hence its inverse on any degree cutoff is polynomial too.
When composing the inverse with the second coordinate, the exponent
of \(\tau\) is fixed by the total contraction count and number of
leaves, since the losses at internal nodes add. Therefore the
component of contraction \(n-2\) in the original response is obtained
by taking the **polynomial** value \(\tau=0\). No singular radial
graph is invoked. This gives
\[
 X'=\sum_{k\ge0}\frac{2^k}{(k+1)!}D_k G^{k+1},\qquad
 Z'=\sum_{k\ge0}\frac{2^{k+1}}{(k+2)!}D_k G^{k+2}.               \tag{1}
\]
The labels in \(X'\) are the prescribed sectorals, so write \(X\)
for them below.

## Quartic calculation

Let \(K=D_1,\ J=D_2\). Inverting (1) gives
\[
 G=X-K(X^2)+2K(XK(X^2))-\tfrac23 J(X^3)+O(X^4).
\]
The fourth-order term in the second coordinate is
\[
 (K(X^2))^2+4XK(XK(X^2))-\tfrac43 XJ(X^3)
             -4K(X^2 K(X^2))+J(X^4).
\]
On a label of bidegree \(i,j\), the two operators have weights
\[
 d(i,j)=\frac{2ij}{2(i+j)-1},\quad
 j_2(i,j)=\frac{4i(i-1)j(j-1)}{(2(i+j)-3)(2(i+j)-5)} .
\]
Let \(i\) range over the two occurrences \(p,q\), and \(j\) over
the occurrences \(r,s\). The desired coefficient is
\(8 F/[(1+\mathbf1_{p=q})(1+\mathbf1_{r=s})]\) where
\[
\begin{aligned}
 F={}&d(p,r)d(q,s)+d(p,s)d(q,r)+3j_2(A,B)\\
 &-\sum_i j_2(i,B)-\sum_j j_2(A,j)\\
 &+\sum_{i,j}d(i,j)\left[d(A-1,j-1)+d(i-1,B-1)-2d(A-1,B-1)\right].
\end{aligned}
\]
The [integer certificate](four.py) substitutes \(2+u_i\) for the
four variables, clears the 14 positive affine denominators with
their required multiplicities and expands by integer addition and
multiplication. Exponents are packed in base 32, safe because
total degree is at most \(14+2=16\). The resulting numerator has
4,191 positive coefficients and no negative ones, with constant
7,986,541,187,520. This proves strict positivity on the whole
orthant. The [replay](four.log) includes comparisons to seven exact
spherical computations at the original \(\tau=1\), including repeated
frequencies. No lower output sign at order \(2+2\) is assumed.
