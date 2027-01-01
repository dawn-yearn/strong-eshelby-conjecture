# Inverting the Newtonian moments and the loss of two degrees per extra input

1 January 2027. The computation [formal.py](formal.py) suggested a cancellation on every tested mixed input. The argument below proves it at every order, in dimension three with no restriction on the axis or on the angular degrees. This is an identity of formal expansions. It does not establish convergence, a global continuation, or rigidity for an arbitrary body.

## 1. Two coordinates of a single source

Use spherical harmonic projections \(\Pi_l\) on the unit sphere. About a star center put \(s=\log(1/R)\). Define
\[
 (F_a(s))_l=\Pi_l\frac{\exp((l-a)s)-1}{l-a},\quad
 U=F_2(s),\quad V=F_4(s),                                      \tag{1}
\]
with s itself at a zero denominator. More generally for **any** interior pole of a bounded domain use the same U,V defined by projecting
\[
 \int_0^\infty [\mathbf1_{r<1}-\chi_\Omega(rv)]\,r^{a-l-1}\,dr
\]
in each degree l. It is an ordinary finite integral since the difference vanishes near zero and for large r. Formula (1) requires a single radial graph. The moments give the interior analytic fields through the shell expansion. In particular the degree l difference from the centered ball in the Newtonian Taylor series is \(U_l/(2l+1)\), extended as a solid harmonic.

By the interior expansion (working reference not included: research/20261227_radial/INTERIOR.md) or the all-pole transport (working reference not included: research/20261230_duality/hierarchy.md), write \(w=v_1+i v_2,\ t=v_3,\ d=1-2c\) with loading direction \(e_3\). The physical conditions at the pole mean exactly
* \(U_l\) has only orders \(\pm l\) when \(l\ge3\).
* \(V_l\) has only orders with \(|m|\ge l-2\) when \(l\ge5\).
* For every \(m\ge3\),
\[
 \int V_{m+2} ((2m+3)t^2-1)\bar w^m
   =\left(\frac{(2m+3)d}{2m+1}-1\right)\int U_m\bar w^m.       \tag{2}
\]
Here and below sphere integrals use a common area convention. The real d must be shared at every order. The factor \(1/(m-2)\) in both sides cancels. These restrictions, interpreted on the Taylor coefficients, use no assumption of a smooth star center. Their sufficiency uses analyticity on the connected open body.

Our experiment prescribes U satisfying the first restriction and examines how the two remaining restrictions can hold. No cutoff on the degree of the inverse radius is built into the expansion. At every finite perturbation order, finitely supported input modes generate finitely many output modes. The first derivative of (1) at zero is the identity, so \(V=\mathcal V(U):=F_4(F_2^{-1}U)\) exists formally there and each homogeneous term is identified without solving an optimization problem.

## 2. The torsion coordinate

Represent a perturbation of the unit ball implicitly by a harmonic polynomial T, or by a formal series of harmonic polynomials with no constant **parameter** term, through
\[
              R(v)^2=1-2T(R(v)v).
 \tag{3}
\]
This variable has geometric meaning independent of Taylor expansions. On a bounded Lipschitz body let \(\psi\) be the weak Dirichlet solution of \(-\Delta\psi=3\) with zero boundary data. Then \(T=(1-|x|^2)/2-\psi\) is harmonic in the body and has the trace used in (3). This definition does not imply analytic continuation across the boundary. Conversely a small real polynomial perturbation in (3) defines a smooth sphere-like component by the implicit function theorem, with that T by uniqueness of the torsion problem.

Let \(T_l\) denote its homogeneous solid harmonic components restricted to the sphere. Use ordered products in the following identities. Write \(L=l_1+\cdots+l_n\), \(b=(L-l)/2\). A nonzero projection to degree l needs b a nonnegative integer. Then
\[
\begin{split}
 U_l(T)&=\sum_{n\ge1}\frac{(-2)^{n-1}}{n}
  \sum_{l_1,\ldots,l_n}\binom b{n-1}\Pi_l(T_{l_1}\cdots T_{l_n}),\\
 V_l(T)&=\sum_{n\ge1}\frac{(-2)^{n-1}}{n}
  \sum_{l_1,\ldots,l_n}\binom {b+1}{n-1}\Pi_l(T_{l_1}\cdots T_{l_n}).
                                                                    \tag{4}
\end{split}
\]
To prove this insert a scalar parameter z in front of T and set \(y=(1-R^2)/2\). Then \(y=z\sum_k(1-2y)^{k/2}T_k(v)\). The derivative of \(((1-2y)^{(a-l)/2}-1)/(l-a)\) with respect to y is \((1-2y)^{(a-l-2)/2}\), also at the logarithmic case. Lagrange inversion gives \(1/n\) times the coefficient of \(y^{n-1}\) in the product of this derivative and the n-th power of the right side divided by \(z^n\). Equivalently this follows by changing variables in coefficient extraction by formal residues and integrating a formal derivative. The exponent on each ordered product is \(b+(a-2)/2\), proving (4).

## 3. The degree theorem

In the order n multilinear part of \(T(U)\), inputs of degrees \(l_1,\ldots,l_n\) generate only
\[
                  l\le 2+\sum_i(l_i-2).
\]
Indeed the first line of (4) has that property since \(b\ge n-1\), its linear part is the identity, and substitution preserves the bound by addition of the shifted degrees. Likewise
\[
 \boxed{\qquad [\mathcal V]_{n}(U_{l_1},\ldots,U_{l_n})
                   \text{ has degree at most }4+\sum_i(l_i-2),
                   \quad n\ge2 .\qquad}                        \tag{5}
\]
The second line of (4) has \(b\ge n-2\). Composing it with the inverse of the first proves the assertion. In particular
\[
           \mathcal V(U)= U-U^2+O(U^3)
\]
by subtracting the two lines, and for an input consisting entirely of nonnegative highest orders \(w^k\) the remainder vanishes identically since the spin already equals L. The analogous statement holds for the opposite orders. An input supported in degrees at most two gives \(V_l=0\) for all \(l>4\) to all orders, in agreement with ellipsoids.

Suppose now the normalized input consists only of pure sectoral modes of degrees at least three. For a product with total positive and negative orders A and B, let \(n\) be its number of factors. The possible even-in-t outputs have spin \(A-B\) and degree \(|A-B|+2i\) with
\[
                       i\le\min(A,B)-n+2.                       \tag{6}
\]
Thus the mixed row of degree \(p+q\) and spin \(p-q\), \(p,q\ge3\), has quadratic term \(-2 U_{p,p} U_{q,-q}\) in the monic cylindrical basis. All remaining terms have \(A=p+h,\ B=q+h\) for \(h\ge n-2\ge1\). This is a triangular statement in **total frequency**. The unresolved issue is control at infinite frequency, and the free low-degree data of the ellipsoid background. In particular, vanishing of the formal series term by term along a one-parameter family is far stronger than the original vanishing at one body.

## 4. Countertests

The [initial direct calculation](mode3.log) uses (1), without (3) or (5). For one signed pair of sectorals all tested coefficients of \(-\mathcal V(-U)\) in the monic basis were nonnegative. This has no automatic implication for arbitrary phases. In the zonal component of degree six the matrix on the equal-weight partitions \((3,3),(6)\) already has negative determinant. The mixed signs of the evaluated phase products must be retained. A quadratic input containing a tilted order one or a zonal degree two can also invalidate the unmodified coefficient sign. The campaign seeks relations, valid factorizations and further obstructions. It does not treat individual signs as a proof.
