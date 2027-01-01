# No scalar zonal test is positive at each frequency

1 January 2027. An exact obstruction discovered in the mixed Taylor tables. Use [the degree theorem](drop.md) at a spherical background, and put \(X=-U,\ Z(X)=-\mathcal V(-X)\). Restrict the input to \(X=\sum_{m\ge3}(x_m w^m+\overline{x_m}\bar w^m)\). The output is even under reflection of t. In spin m use the monic harmonic basis with leading monomial \(w^{m+i}\bar w^i\) for \(m\ge0\), and the conjugate for negative m. This means the basis is monic in \(u=w\bar w\) after removing \(w^m\). Write \(Z_{ii}\) for the coefficient at degree \(2i\) and spin zero. The second axial law requires \(Z_{ii}=0\) for \(i\ge3\).

A scalar test may take any real linear combination \(\sum_{i\ge3}h_i Z_{ii}\). Its component of weight M consists of products \(x^\lambda\overline{x^\mu}\), where \(\lambda,\mu\) are partitions of M into parts at least three. Here \(x^\lambda\) denotes the product over the parts. Only \(i\le M\) enter, so no convergence is needed. A test is positive by weight if **each** of these real polynomials evaluates nonnegatively for every choice of complex inputs.

**Theorem.** The only test positive by weight is the zero test. This conclusion even allows arbitrary relations between products of coefficients in the evaluation. It does not rule out positivity after summing weights on a restricted domain of convergence, nonzonal equations, nonlinear multipliers, or the material law.

## 1. Finite obstruction

Let \(C_i(\lambda,\mu)\) be the coefficient of the specified monomial in \(Z_{ii}\). These are real and symmetric. Write \(s_j(i)=C_i((j),(j))\). The second-order term \(X^2\) gives \(s_j(j)=2\), and \(s_j(i)=0\) for \(i>j\). Positivity by weight implies \(h\cdot s_j\ge0\), by turning on only \(x_j\) at weight j.

At weight 11 restrict to the three partitions of length two
\[
                         (3,8),\quad(4,7),\quad(5,6).
\]
Define \(b(i)=(3,-8,5)\ C_i|_{\mathrm{these\ three}}\ (3,-8,5)^\top\).
Then \(h\cdot b\ge0\). Indeed set \(x_3=x_4=x_5=\epsilon\), \((x_8,x_7,x_6)=\epsilon(3,-8,5)\), and all other entries zero. There is no singleton and the leading term at weight 11 is \(\epsilon^4 h\cdot b\). The higher-length terms are of higher order in this auxiliary \(\epsilon\).

By degree loss b is supported at \(i\le9\). On \(i=3,\ldots,9\), exact rational computation gives
\[
               b+\sum_{j=3}^9 \alpha_j s_j=0,\qquad
                     \text{all }\alpha_j>0.                       \tag{1}
\]
See [the fractions](zonalfail.log) and [the short verifier](zonalfail.py) with the independent direct recursion [formal.py](formal.py). It computes only terms through four inputs, using (1) of the degree theorem. The sign convention is \(C_i=(-1)^{n+1}[V_i]_{n}\). Starting at \(j=9\) it adds \(-b(j)s_j/2\), with b updated each time, and checks strict positivity of all seven multipliers. Equation (1) forces \(h\cdot s_j=0\) for all seven indices. Triangularity gives \(h_3=\dots=h_9=0\).

## 2. Propagation

Suppose \(h_3=\dots=h_{j-1}=0\) and \(j\ge10\). Put \(M=j+1=a+b\) with \(a=3,\ b=M-3\). At weight M, the terms with four or more factors vanish by (6) of the degree theorem. The coefficient on \(x_a x_b\bar x_M\) at \(i=M-1\) is
\[
   \frac{4}{1+\mathbf1_{a=b}}\big(2d_M-d_a-d_b\big)>0,\qquad
                d_r=\frac{2r M}{2(r+M)-1}.                       \tag{2}
\]
To see this, write D for spherical degree. Expanding (1) in the degree note to third order and composing gives
\[
       Z=X+X^2+X D(X^2)-\tfrac23 D(X^3)+O(X^4).
\]
On \(w^r\bar w^M\) the top-degree action of D is \(r+M\), and the next monomial has coefficient \(-2d_r\). Indeed the Laplace–Beltrami operator on this monomial has leading eigenvalue \(-(r+M)(r+M+1)\) and lower coefficient \(4rM\), by the polar Laplacian of a homogeneous polynomial. Passing to the two highest harmonic grades gives the asserted formula. The coefficient in degree \(2M\) of the cubic cancels. Extracting degree \(2M-2\) gives (2), strictly positive since \(d_r\) increases in r.

Turn on just \(x_a=x_b=1,\ x_M=t\) real. Since \(a,b\) are distinct and \(M>6\), the only surviving terms at this weight are a multiple of \(t^2\) and \(2t h_j\) times (2). Positivity for t of either sign near zero forces \(h_j=0\). Induction completes the proof.
