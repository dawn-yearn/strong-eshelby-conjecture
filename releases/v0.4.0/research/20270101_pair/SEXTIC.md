# Sextics with an aligned spheroidal denominator

1 January 2027. This extends the spherical denominator in the
sextic result of [Song v1.0.0](https://github.com/ssong26/Special_Eshelby_Inclusions/blob/v1.0.0/paper/special_inclusions.tex).
Use the exact shell conversion of
[the quartic argument](../20270101_principal/song/quartic.md),
including its two-degree observation. The only finite check
below is the bivariate rational sign test
[sextic_sign.py](sextic_sign.py) with [output](sextic_sign.log).

## Statement

Let \(Q_i\) be real homogeneous polynomials of degrees \(i=2,6\)
strictly positive away from zero. Let l be any real linear form.
Assume \(Q_2\) is invariant under rotations around a unit direction
e, and put
\[
 \Omega=\{0\}\cup\{x\ne0:Q_6(x)+l(x)Q_2(x)^2<Q_2(x)^2\}.
\]
If \(N_e,H_{eee}\) are affine in a neighborhood of the origin,
then \(\Omega\) is an ellipsoid. This uses \(\Delta N=\chi_\Omega\),
\(\Delta H=N\) with whole-space fundamental solutions.
It covers the full two-law conditions at any c. The assumption
on the denominator allows any axis ratio. There is no symmetry
assumption on the sextic beyond its even degree. The addition
of l in this statement uses the principal agent's observation
about the two reciprocal power sums.

## 1. Angular orders

Normalize \(Q_2(CX)=|X|^2\) with C symmetric positive definite.
In the transformed sphere coordinates write \(t=e\cdot u\),
\(s=t^2\), \(w=u_1+i u_2\), with \(e=e_3\).
Up to positive factors the two scalar symbols use
\[
 D=1+\rho s,\quad Y=t,\qquad -1<\rho<\infty.
\]
Put \(L(u)=l(Cu)\), \(Q(u)=Q_6(Cu)>0\), and
\(P(u)=Q(u)+L(u)^2>0\). The two signed reciprocal radii
are the roots of \(z^2-Lz-Q=0\). For \(j=4,6\) the parity
sums in the shell conversion are \(2P-L^2,2P^2-L^4\),
respectively. Since the extra terms are below degree j,
the following equations hold
for \(f=P\) at \(j=4\) and \(f=P^2\) at \(j=6\),
\[
 \int_{S^2}(B_j f)t p/D=
 \int_{S^2}(B_j f)t^3 p/D^2=0,\qquad
 B_j f=\sum_{k=j,j+2,\ldots}[v^j]L_k(v)\,\Pi_k f.                \tag{1}
\]
Here \(p\) is any homogeneous polynomial of degree \(j-1\),
\(L_k\) is Legendre normalized at one and \(\Pi_k\) denotes
the degree-k spherical harmonic projection.

For a fixed angular order \(0\le m\le j-1\) where the only
degrees of f at least j are \(j,j+2\), both of those
projections vanish at that order. To recall the argument,
write \(j-m=2l+\epsilon,\ \epsilon=0,1\). The order of interest
in \(B_j f\) is \(w^m t^\epsilon h(s)\) with \(\deg h\le l+1\).
It is orthogonal to degrees at most \(l-1\) for weight
\(s^{\epsilon-1/2}(1-s)^m\). By (1) it is also orthogonal to
\(s^{1-\epsilon}q/D,\ s^{2-\epsilon}q/D^2\) with
\(\deg q\le l-1+\epsilon\), using
\(\bar w^m t^{1-\epsilon}q(s)\) homogenized on the sphere.
After clearing \(D^2\) these functions span degrees up to
\(l+1\). If D is nonconstant the two \(q=1\) terms supply
the two residues modulo \(D^2\), and otherwise the largest
allowed monomial q supplies the top two degrees. This includes
\(l=0,\epsilon=1\). Positivity gives \(h=0\) and both
Legendre multipliers are nonzero.

Apply this at \(j=4\). Necessarily
\[
 \begin{split}
 P&=q_2+2\Re\{w^4(A+Bs)+w^5 t C_5+w^6 D_6\},\\
 q_2&=a+b s+2\Re\{w t c_1+w^2d\}.
 \end{split}                                                     \tag{2}
\]
The azimuthal mean is positive, so \(a>0,\ a+b>0\).
Set \(u_*=1-s\). In \(P^2\) the products of two high orders
have absolute order at most two or at least eight. Hence
orders 3, 4, 5 still have degree at most eight. At \(j=6\)
they reduce by (1) to degree at most four. Their respective
coefficients, removing factors \(2w^3t,2w^4,2w^5t\), give
\[
 \begin{aligned}
 (A+Bs)\bar c_1+u_* C_5\bar d&=0,\\
 (a+bs)(A+Bs)+s u_* C_5\bar c_1+u_*^2D_6\bar d
                                          &=\text{constant},\\
 (a+bs)C_5+(A+Bs)c_1+u_*D_6\bar c_1&=0 .                       \tag{3}
 \end{aligned}
\]
For the first identity the actual coefficient is \(c_1d\)
plus \(u_*\) times the displayed left side. Constancy forces
the latter left side to vanish. Evaluate the first and last
at \(s=1\). Since \((A+B)\bar c_1=0\) also implies
\((A+B)c_1=0\), one gets \(C_5=0\).
The middle identity then yields
\[
        b A+(a+2b)B=0,\qquad b B+D_6\bar d=0 .                  \tag{4}
\]
In particular \(B\ne0\) requires \(b\ne0\) and \(A/B\) real.

## 2. Two real matrices

For \(m=0,2\) define a real two-vector \(T_m[f]\) by using
\(w^m f(s)\) as input to (1) at \(j=6\), and
\(p=\bar w^m t^{5-m}\). Omit a common factor \(4\pi\).
Equivalently let
\[
 G_m(t)=\sum_{k=6,8,10,12}
 [v^6]L_k(v)\,L_k^{(m)}(t)
 \frac{\int_{-1}^1(1-t^2)^m L_k^{(m)}(t) f(t^2)\,dt}
      {\int_{-1}^1(1-t^2)^m (L_k^{(m)}(t))^2\,dt}.
\]
The superscript denotes the ordinary derivative. The two entries
are the integrals over \(0<t<1\) of
\[
 (1-t^2)^m G_m(t)
 \left(\frac{t^{6-m}}D,\frac{t^{8-m}}{D^2}\right).
\]
The expression is used only for inputs of total degree at
most twelve. Denote two-vector determinants by brackets.

The order-zero equation in \(P^2\) gives
\[
 T_0[u_*^4 h]=0,\qquad h(s)=|A+Bs|^2+u_*^2|D_6|^2 .              \tag{5}
\]
Indeed \(q_2^2\) does not contribute in these degrees.
Put \(u=T_0[u_*^4],\ v=T_0[u_*^4s],\ w_0=T_0[u_*^4s^2]\),
and \(U=[v,w_0], V=[w_0,u], W=[u,v]\).
If \((U,V,W)\ne0\) the coefficients of h in ascending order
are proportional to \((U,V,W)\).

The order-two equation is
\[
 T_2[u_*^2(A+Bs)\bar d+u_*^4 D_6(\bar A+\bar B s)]=0.           \tag{6}
\]
Put \(a_2=T_2[u_*^2], b_2=T_2[u_*^2s],
c_2=T_2[u_*^4], d_2=T_2[u_*^4s]\) and
\[
 \alpha=[a_2,c_2],\quad
 \beta=[a_2,d_2]+[b_2,c_2],\quad \gamma=[b_2,d_2].
\]
Write \(\rho=4y/(1-y)^2,\ -1<y<1\).
The sign check below proves
\[
 \begin{array}{c|c}
 -1<y\le4/7 & 4\alpha\gamma-\beta^2>0,\quad W(U+V+W)>0\\
 4/7\le y<1 & V^2-4UW>0 .
 \end{array}                                                     \tag{7}
\]

In the second range (5) requires \(h=0\), since h is a
nonnegative quadratic on the **entire real line**. In the first
range the determinant
\([r a_2+b_2,r c_2+d_2]=\alpha r^2+\beta r+\gamma\)
never vanishes for real r and \(\alpha\ne0\). If \(B\ne0\)
use \(r=A/B\) in (6), giving \(D_6=0\), impossible in (4).
If \(B=0,\ A\ne0\), (6) again forces \(D_6=0\) by
\(\alpha\ne0\). Then h is a nonzero constant, contrary
to \(W\ne0\). Finally \(A=B=0\) requires \(h=0\) because
\(h(1)=0\) and \(U+V+W\ne0\). Thus all three high orders
in (2) vanish in either range. Thus \(Q=P-L^2\) agrees with
a positive definite quadratic form on the unit sphere.
Homogeneity cancels the factor \(|X|^4\) in the defining
inequality. The remaining sublevel is an ellipsoid after
completing the square.

## 3. Rational certificate for (7)

Put \(I_r=\int_0^1 t^{2r}/D\,dt\),
\(J_r=\int_0^1 t^{2r}/D^2\,dt\) for \(0\le r\le10\).
Polynomial division and an elementary derivative give
\[
 \rho I_r=1/(2r-1)-I_{r-1}\quad(r\ge1),\qquad
 2J_r=(1+\rho)^{-1}+(1-2r)I_r .
\]
The substitution \(t=(1-y)x/(1-yx^2)\) yields
\[
 I_0=(1-y)\int_0^1\frac{dx}{1+yx^2}
   =(1-y)\left(\sum_{i=0}^{11}\frac{(-y)^i}{2i+1}
                +\frac{(-y)^{12}(1+y q)}{25(1+y)}\right)
\]
for some \(0\le q\le1\). The last claim follows by bounding
\((1+y)/(1+yx^2)\) between 1 and \(1+y\) in either order
in the exact geometric-series remainder.

The script multiplies every moment by \((4y)^{10}(1+y)^2\),
computes the three fourth-degree sign expressions on the left
of (7), and cancels \(y^{40}\). These are polynomial operations
in \(y,q\) over \(\mathbb Q\). Along the actual moments the
result equals each sign expression times \(4^{40}(1+y)^8\),
including at zero by continuity of the actual remainder
parameter or its removable extension. The degrees after
cancellation are \((92,4),(94,4),(94,4)\).

For each designated interval \([a_0/a_1,b_0/b_1]\) of y
substitute \(y=(a_0+b_0 X)/(a_1+b_1 X)\) and \(q=Z/(1+Z)\).
Clear denominators by the degrees just given. The following
numbers count the nonzero coefficients, all positive.

| Expression | \([-1,0]\) | \([0,4/7]\) | \([4/7,1]\) |
|---|---:|---:|---:|
| \(4\alpha\gamma-\beta^2\) |425|465| |
| \(W(U+V+W)\) |455|475| |
| \(V^2-4UW\) | | |295|

For y strictly inside each interval and \(0<q<1\) this gives
the strict signs. At the interior joins the corresponding
constant or leading X coefficient has positive constant term
in Z. The actual remainder has \(0<q<1\) for \(y\ne0\),
since its defining integrand lies strictly between its endpoint
bounds a.e. At zero the continuous choice is \(q=2/27\),
obtained by expanding the remainder to first order. The
excluded endpoints \(y=\pm1\) represent degenerate charts.

The proof has not been extended to a general tilted or
triaxial denominator.
