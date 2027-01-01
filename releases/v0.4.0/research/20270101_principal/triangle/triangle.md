# A triangle identity for the covariance of all occupied ranks

Principal, 1 January 2027. Exact identities. The algebraic examples
below are tests of proof methods and do not give bodies.

## 1. Geometry

Use a bounded Lipschitz body with centroid zero. In the applications
of Sections 3–4 take \(\int_\Omega XX^T\,dX=m I\). Section 2 does
not need this. Angular integrals on the sphere and circles are
probability integrals. As in the [directional inertia bound](../../../../v0.3.0/notes/chords.md)
write \(R_v(X)=\frac12\int_\mathbb R\operatorname{sgn}(s)\chi(X-sv)ds\),
an odd function of the direction. The notation for its covariance
and the residual after linear regression is
\[
 G(v,w)=m^{-1}\int_\Omega R_v R_w,\qquad
 C(v,w)=G(v,w)-b(v)b(w)v\cdot w,\quad
 m^{-1}\int_\Omega X R_v=b(v)v,\qquad b=1-\delta .
\]
The last vector formula follows by antisymmetry on each line. On
the occupied set of that line the centered rank has slope one
except for the collapsed gaps. For two ordered occupied points its
difference thus belongs to the interval from zero to their
separation. Integrating the product with the separation, using
zero mean of the rank, gives
\[
       C\succeq0,\qquad 0\le C(v,v)\le b(v)\delta(v),\qquad
       0<b(v)\le 1 .
\]
The diagonal inequality is equality for convex bodies. Identical
zero deficit implies a ball by the linked argument.

## 2. All great circles

Fix **any** oriented plane normal n and an oriented orthonormal
basis for its perpendicular plane. Write \(v(\phi)\) for the
circle, \(F_j(f)=\langle f(v(\phi))e^{ij\phi}\rangle_\phi\).
On odd real functions use the complex bilinear quadratic form
\[
        T_k(f)=\sum_{j=1,3,\ldots,2k-1} F_j(f) F_{2k-j}(f),
          \qquad k=1,2,\ldots .
\]
A quadratic form acts on a covariance by applying its symmetric
bilinear kernel to the two variables. Then
\[
                            T_k[G]=0.                              \tag{1}
\]
In each plane slice D parallel to the circle,
\(F_j(R(X))=(2\pi)^{-1}\int_D e^{ij\arg(X-Y)}|X-Y|^{-1}dY\)
for odd j. In a triple integral over D, let \(a,b\) be the arguments
of \(X-Y,X-Z\). The sum at X, before the two length denominators, is
\[
      \sum_{j=1,3,\ldots,2k-1}e^{ija+i(2k-j)b}
             ={e^{2ika}-e^{2ikb}\over 2i\sin(a-b)} .
\]
Multiplication of the sine by the lengths gives the same signed
area factor at all three cyclically ordered vertices. Reversing an
edge preserves its even phase. The three differences telescope.
The original products are absolutely integrable on this bounded
slice, including the length denominators, and the collinear set is
null. Integrate in the offset to prove (1). This also proves a
stronger assertion with an arbitrary bounded weight of the offset.

For even b let \(T_k^E(b)=\sum_i T_k(v_i b)\). In the chosen plane
the weight \(v\cdot w=\cos(\phi-\psi)\) gives exactly
\[
          T_k^E(b)=F_0(b)F_{2k}(b)
              +\sum_{j=2,4,\ldots,2k-2} F_j(b)F_{2k-j}(b).
\]
Thus \(T_k[C]=F_{2k}(\delta)-T_k^E(\delta)\) on every circle.

## 3. A dual test

Take axis e of the repeated loading, \(z=e\cdot v\),
\(L=3z^2-1+2c\). The [two laws](../../../knowledge/EQUIVALENCE.md)
give \(F=\langle zR_v\rangle,\ \nabla K-eF=-\langle L vR_v\rangle/2\)
both affine. The angular nullspace of C contains
\(W=\operatorname{span}\{z,L v_1,L v_2,L v_3\}\), and
\(\langle L\delta\rangle=0\) by the trace. At scalar inertia
the affine matrix of the vector average of \(Lv R_v\) is symmetric,
so \(e\nabla F^T\) is symmetric and the response is aligned.

Set \(s=e\cdot n\), use the projection of e as the first axis in
the circle, and average the real part of (1) against
\(s^{2p}(1-s^2)^k\) over n to get \(K_{kp}\), \(p\ge0\). The
linear term for the even function is \(\langle D_{kp}\delta\rangle\)
where
\[
 D_{kp}(z)=\sum_{j=0}^k(-1)^j {2k\choose2j}
       {(2p)!(2j)!\over4^{p+j}p!j!(p+j)!}\,
         z^{2k-2j}(1-z^2)^{p+j}.
\]
Indeed conditional on v the pair \(e\cdot n,e\cdot(n\times v)\)
is uniform on a circle of radius \(\sqrt{1-z^2}\). Expand the
real even power of \(z-i e\cdot(n\times v)\). For coefficients
a let \(\rho=L-\sum a_{kp}D_{kp}\), \(Q=M_\rho+\sum a_{kp}K_{kp}\),
and define \(Q^E\) by using \(K^E\) instead. If \(\rho\ge0\) and Q
is nonnegative on \(W^\perp\) one gets
\[
             0\le Q[C]\le\langle L\delta\rangle-Q^E(\delta).
\]
Hence strict positivity on the admissible nonzero deficits would
suffice. All averaged forms here are bounded by Cauchy–Schwarz
and disintegration. Exploratory code (working reference not included: research/20270101_principal/triangle/discover.py) uses normalized
associated Legendre functions and a linear cutting-plane algorithm.
Only the following exact calculations are used for exclusions.

## 4. Obstruction to strict coercivity

Take \(c=1/8,\ v_+=v_1+i v_2\) and the following real vectors
\[
 A_1=(z^2+5/7,z^4+11/21),\quad A_2=(z,z^3),\quad
 A_3=(1,z^2),\quad A_4=(z),\quad A_5=(1).
\]
Set
\[
 C_0(v,w)={1\over27904}\sum_{m=1}^5
 \Re(v_+\overline{w_+})^m A_m(z_v) B_m A_m(z_w)^T ,
\]
where the real part is taken **after** the power. In order, use
the symmetric matrices (upper triangles)
\[
 (34581,-14814,25596),\ (28636,-13948,63184),\
 (12791,-2074,62436),\ (31824),\ (6976).
\]
These are positive definite. This positive kernel kills W by
azimuth and the two elementary m=1 integrals. Directly,
\[
  D_0=C_0(v,v)={21\over6976}(1-z^2)(162z^4+437z^2+397),\quad
  \langle D_0\rangle=1,\quad\langle L D_0\rangle=0,\qquad
  T_k[C_0]=F_{2k}(D_0).
\]
For verification see rational replay (working reference not included: research/20270101_principal/triangle/primal.py) and
output (working reference not included: research/20270101_principal/triangle/primal.txt). For \(n=(\sqrt{1-s^2},0,s)\),
\(v_+=-s\cos\phi-i\sin\phi,\ z=\sqrt{1-s^2}\cos\phi\).
All tested differences are real by reflection, even in s by
reflection and orientation reversal, and polynomials of degree
at most ten. Six distinct squared s suffice. Azimuth and choice
of frame follow by covariance. All terms vanish for \(k>5\).
Consequently every dual Q above has \(Q[C_0]=0\). Strict
coercivity even at this **nonresonant sphere parameter** is
impossible. This calculation tests the infinitesimal constraints
on the covariance and the diagonal only. In particular a physical
body with a genuinely finite rank spectrum would instead be rigid
by the spatial transport argument (working reference not included: research/20261229_principal/rank_spectrum.md).

## 5. Finite-amplitude obstruction with the exact diagonal

In fact the nonlinear test system with the **convex** rank equality
also has nonphysical solutions. Still \(c=1/8\), put
\[
 D(z)=15(1-z^2)(7z^2+5)/64,\quad 0<t\le1/10,\quad
 \delta=tD,\qquad C=t B(t).
\]
Then \(0<b=1-tD\le1\), \(\langle D\rangle=1\), \(\langle LD\rangle=0\).
We exhibit polynomial kernels of degree at most seven in each argument,
odd in each, positive definite on the entire allowed bandwidth
orthogonal to W and vanishing at the poles. They solve
\[
 B(t)(v,v)=D(v)-t D(v)^2,\qquad
 T_k[B(t)]=F_{2k}(D)-t T_k^E(D).                              \tag{2}
\]
Consequently \(G=C+b(v)b(w)v\cdot w\) has diagonal b, kills every
triangle test, and has the stated regression on abstract orthonormal
position variables. Indeed take three orthonormal vectors for positions
and put the residual Gram realization in their orthogonal complement.
This solves even the angular laws as vector equalities in that space.

Use the block formula of Section 4 (no prefactor), with \(m=0,\ldots,7\)
and these bases multiplying \(v_+^m\).
* For \(m=0\) use \(P_7-P_5\) (ordinary Legendre polynomials).
* For \(m=1\) use \(z^j-I_j/I_0\) for \(j=2,4,6\), with
  \(I_j=6/((j+3)(j+5))-(3/4)2/((j+1)(j+3))\).
* Otherwise use \(z^j\) with \(j\ge0,\ m+j\le7\) odd in total,
  in increasing j.

The real symmetric matrices have 27 upper entries. Order by m
and then lexicographically by row and column. Set the last eight
entries, those with \(m\ge4\), in units of \(1/1000\) to
\[
\begin{array}{c|rrrrrrrr}
0&970&-1860&7400&30&220&2990&1090&130\\
1/10&780&-1549&5500&4&-40&3360&1494&235
\end{array}
\]
respectively and interpolate linearly in t. Determine the other
19 by (2). For an explicit replay use
[certificate.py](certificate.py), finite.py (working reference not included: research/20270101_principal/triangle/finite.py) and
primal.py (working reference not included: research/20270101_principal/triangle/primal.py) with SymPy. [Output](certificate.txt).
It suffices to check the eight diagonal coefficients and
\(s=0,1/8,\ldots,7/8\) for each \(1\le k\le7\) by the same
even-polynomial argument (degree at most 14). For assembly write
\(\mathscr T(B)=T_k[B]-F_{2k}(\operatorname{diag} B)\).
The diagonal and circle right sides for \(B(t)\) are
\((D,0)-t(D^2,\mathscr T(D(v)D(w)v\cdot w))\). The latter
rank-three kernel is the sum of the m=0 term on \(z D\) and
m=1 term on \(v_+D\). The 64 by 27 matrix has the first 19
columns as pivots and no further pivots. Every equation and every
leading principal minor at both endpoints has been checked in
rational arithmetic. Linearity and positive definiteness by
convexity prove (2) throughout. Search (working reference not included: research/20270101_principal/triangle/search.py) was numerical
before exact projection and is dispensable. Direct symbolic
rank via generic elimination was slow and was abandoned in favor
of rational row reduction.

In particular even a nonstrict odd form together with a strictly
positive even form as in Section 3 cannot work in this case.
The example cannot be the angular covariance of a real body.
Vanishing of the trace of the high-frequency tail of that
covariance forces a finite angular rank expansion at almost every
material point, which the cited spatial argument excludes. Thus
spatial information, possibly from the unaveraged slices of (1),
cannot be ignored.
