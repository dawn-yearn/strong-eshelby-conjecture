# Multiplication on a moving shell and a positive recursion

1 January 2027. Independent review of [the degree argument](../20270101_principal/inverse/drop.md).
Use its projections, with the signs
\[
 X=-U,\qquad Z=-V,\qquad W=D_XZ .
\]
The derivative takes one transverse input in addition to all background
inputs. Initially use formal series at a sphere. Section 4 gives a
convergent polynomial version of this derivative.

## 1. An exact operator identity

Let \(f=\delta\log R\). Introduce the operator on shell velocities
\[
 (S f)_l=\Pi_l(R^{2-l} f).
\]
Then \(\delta X=S f,\ \delta Z=S(R^2 f)\), including the logarithmic
degrees. Write \(w=v_1+i v_2\) and \(t=v_3\) on the sphere. If
\(y=Rv\), then
\[
 S((y_1+i y_2) f)_l=
 \Pi_l(w\,\delta X_{l-1})+\Pi_l(w\,\delta Z_{l+1}).                  \tag{1}
\]
Indeed both inputs to the products with \(w\) are projections of
\(R^{3-l} f\). Only the indicated two projections contribute, with a
negative degree interpreted as zero. This identity uses ordinary
integrals on any bounded radial graph bounded away from zero.
The following elimination of \(f\) uses the formal inverse of \(S\)
whose constant coefficient is the identity.

On a solid harmonic \(Y_l\) define operators
\[
 L Y_l=\frac{(\partial_1+i\partial_2)Y_l}{2l+1},\qquad
 A Y_l=(x_1+i x_2)Y_l-|x|^2 L Y_l.
\]
The second expression is harmonic by the product rule. Hence
\[
 M=S(y_1+i y_2)S^{-1}= A+L W,\qquad
 W=S|y|^2 S^{-1}.                                                   \tag{2}
\]
Here the coordinates between \(S\) and \(S^{-1}\) act by multiplication.
There are analogous identities for all three real coordinates. Their
operators commute and their squares sum to \(W\). The denominator in
\(L\) is for **input** degree \(l\), in projection coordinates.

## 2. Evaluation on one holomorphic background

Take \(X=h(w)=\sum_{p\ge 2} x_p w^p\). The formal radial solution satisfies
\[
             R^2=1+2h(Rw).
\]
This follows from (4) of the degree argument with \(T=-h\). On products
of holomorphic powers no contractions occur. Thus only the linear term
in \(X(T)\) survives, and \(Z=h+h^2\) on this background. Multiplying
the shell equation by the velocity and applying \(S\) gives
\[
              \boxed{W=I+2\sum_{p\ge 2} x_p(A+LW)^p.}              \tag{3}
\]
The order of the factors matters. The right side determines each
positive order in \(x\) from strictly lower orders.

Use \(Y_{a,b,e}\) for the harmonic projection in homogeneous polynomials
of \(w^a\bar w^b t^e\), with \(a,b\ge 0,\ e=0,1\). On the sphere these
are the cylindrical monic basis of the two programs. For example on
spin \(a-b\ge 0\), the polynomial in \(w\bar w\) multiplying
\(w^{a-b}t^e\) is monic of degree \(b\). With \(l=a+b+e\),
\[
 A Y_{a,b,e}=Y_{a+1,b,e},\qquad
 L Y_{a,b,e}=
 \frac{2b(2b+2e-1)}{(2l-1)(2l+1)}Y_{a,b-1,e}.                      \tag{4}
\]
Set the latter to zero at \(b=0\). To check it, the harmonic polynomial
is \(w^a\bar w^b t^e-|x|^2(2ab/(2l-1))w^{a-1}\bar w^{b-1}t^e\)
modulo \(|x|^4\). Take \(2\partial_{\bar w}\) and reduce modulo
\(|x|^2\). The resulting leading coefficient determines the harmonic
derivative. In particular \(L\) has positive coefficient at every
allowed lowering, bounded by one.

## 3. Exact support and strict sign

Let \(r\ge 1\), \(P=p_1+\cdots+p_r\). In the coefficient
\[
       [x_{p_1}\cdots x_{p_r}]\, W Y_{a,b,e}
\]
the outputs are exactly
\[
       Y_{a+P-k,b-k,e},\qquad r-1\le k\le\min(P,b),                 \tag{5}
\]
and **every** listed coefficient is strictly positive. An empty range
means zero. In particular for \(a=e=0,\ b=q\) this computes every
coefficient of \(Z\) with one input \(\bar w^q\) and \(r\) holomorphic
inputs, including repeated frequencies. The complex conjugate result
holds on interchanging the signs.

To see this, expand (3) recursively. Every occurrence of a parameter
\(x_p\) gives a node with \(p\) ordered slots. Each slot is either
\(A\), \(L\) followed algebraically on its right by the identity,
or \(L\) followed on its right by another nonconstant node.
There are \(r-1\) mandatory lowerings to connect \(r\) nodes, with
all other slots optional. Conversely, place the nodes in a chain,
then choose any \(k-r+1\) other slots to lower. Every such composition
is nonzero if \(k\le b\), since the only movements of \(b\) are the
lowerings. The weights are positive. This proves (5) with no need to
divide by multiplicities or estimate cancellations.

## 4. Realization by convergent complex radial graphs

For a fixed polynomial \(h\) sufficiently small in its coefficients,
consider
\[
 R^2=1+2h(Rw)+2\epsilon K(Rv)
\]
where \(K\) is any finite sum of harmonic polynomials. The root near
one exists analytically, uniformly on the real sphere, by the implicit
function theorem and compactness. Take \(K=Y_{a,b,e}\) homogeneous.
Differentiating the first formula (4) of the degree argument with
the signs here, the derivative of \(X\) is a sum of projections
\[
 2^r\binom{k}{r}\,\Pi_{a+b+e+P-2k}
            (K\,x_{p_1}\cdots x_{p_r}w^P)
\]
over ordered tuples of \(r\) background factors, including \(r=0\).
Spin and parity require \(k\le b\). At \(r=0\) the answer is \(K\).
For \(r>0\), \(k\ge r\) so the output index \(b-k\) strictly decreases.
Thus the derivative from \(K\) to \(\delta X\) is the identity plus
a locally nilpotent operator on polynomials. Its inverse takes every
polynomial to a polynomial by a finite sum. The corresponding
derivative of \(Z\) has \(\binom{k+1}{r}\), hence is finite too.
Analyticity of every projected integral in the coefficients of \(h\)
turns these finite Taylor formulas into exact identities on a common
small neighborhood. This realizes (3) on each finite transverse
input, with no infinite-dimensional analytic inverse required.

## 5. A linearized exclusion on this branch

Suppose \(h\ne0\) has a term of degree \(p\ge 2\). Impose both angular
support restrictions in Section 1 of the degree argument on
\(\delta X,\delta Z\). If \(\delta X\) is a finite polynomial, it has
no negative sectoral component of degree \(q\ge3\). Indeed take the
largest such \(q\). In \(\delta Z\) the coefficient of \(Y_{p,q,0}\)
is exactly \(2x_p\) times the coefficient of \(Y_{0,q,0}\) in
\(\delta X\), by (5). Lower \(b\) inputs cannot reach \(q\).
The stated output is forbidden since \(p+q\ge5\) and
\(|p-q|<p+q-2\). This also allows arbitrary low-degree variations.

For the monomial background \(h=\alpha w^p\) one can remove the
finite cutoff in the coefficient operator just proved. Let \(u_q\)
be the negative sectoral coefficients of \(\delta X\) with
\(\sup_{q\ge3}|u_q| B^{-q}<\infty\) for some \(B>0\).
At \(Y_{p,q,0}\) the output is
\[
       2\alpha u_q+\sum_{r\ge2} c_{r,q}\alpha^r u_{q+(r-1)p}.
\]
The weights \(c_{r,q}\) are bounded uniformly in \(q\) by the
coefficient of \(z^r\) in the analytic root \(g=1+2z(1+g)^p\) at
zero. Indeed replacing \(L,A\) by 1 in all terms gives this
majorant, by (4). For fixed \(p,B\), sufficiently small nonzero
\(\alpha\) makes the sum of the tail bounds
\(\sum_{r\ge2}[z^r]g\,|\alpha|^{r-1}B^{(r-1)p}<2\).
The weighted supremum estimate forces \(u=0\). This concerns the
coefficient operator on sequences. Identification with arbitrary
variations in a larger topological space is a separate issue.

For \(p\ge3\) the background itself satisfies the complexified
physical relation (2) of the degree argument at \(c=1/(2p+3)\),
because \(Z=h+h^2\) has no degree \(p+2\) component of spin \(p\).
Such a nonzero holomorphic input alone cannot be the data of
a real inclusion. Neither the exclusion nor the coefficientwise
positivity controls the simultaneous presence of arbitrarily many
inputs of both signs with phases. No general rigidity follows.

## 6. Audit and replay

The normalization in the degree argument agrees with the shell
integrals and the derivative at a zero denominator. For the loading
row use \(D_z^2[((2m+3)z^2-|x|^2)w^m]=4(m+1)w^m\) and
\(\|((2m+3)t^2-1)w^m\|_2^2/\|w^m\|_2^2=4(m+1)/(2m+5)\).
This yields exactly the factor
\(2[1-(2m+3)c]/(2m+1)\). The Lagrange coefficient \(b\) for the
first coordinate and \(b+1\) for the second and the shifted degree
addition in composition are correct.

In the programs the basis recurrence follows from the Euclidean
Laplacian lowering \(w^a\bar w^b t^e\) by \(4ab\) and the spherical
eigenvalue \(l(l+1)\). The first program stores ordinary coefficients.
The second differentiates powers divided by their factorials,
uses a distinguished occurrence in the product rule, and removes
the label factorials in its rational output. Conjugation preserves
the cylindrical coefficients. The one-sided implementation
[check.py](check.py) applies (3) independently of radial inversion.
The [exact replay](check.log) compares 1,419 coefficients from
276 rows of the second program and 136 coefficients from 48 rows
of the first, including odd transverse directions. These checks
support the implementation and do not enter the proof.
