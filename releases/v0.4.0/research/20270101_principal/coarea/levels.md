# Comparison of the two axial constants and a closure at the exceptional Laplacian

1 January 2027. This note combines the level sets in the period calculation (working reference not included: research/20270101_sweepcheck/PERIOD.md) with the strict boundary comparison (working reference not included: research/20270101_free02/COVARIANCE_ORDER.md). It uses no chord sign and no horizontal material equation. The matrix improvement of the level argument is recorded in affine coarea (working reference not included: research/20270101_sweepcheck/AFFINE_COAREA.md).

## 1. Scalar comparison

Use the smooth aligned setting of CHAIN (working reference not included: research/20270101_sweepcheck/CHAIN.md). Write \(R^2=2h\) for the squared half height over a bounded connected base \(D\), positive inside, with regular zero rim. The layer in dimension \(m+2\) has axis values
\[
 a_m(x)=\frac1{2\pi}\int_D
        \frac{R^{m-2}}{(R^2+|p-x|^2)^{m/2}}\,dp .
\]
The two marks mean \(a_3=a,\ a_5=b\) are constant in the base. They are then constant on the respective lifted interiors by harmonicity and radial symmetry. For fixed \(x\in D\) set \(U=R^2+|p-x|^2,\ t=|p-x|^2/U,\ D_\tau=\{t<\tau\}\), and let \(\mu_x=t_\#(dp/U)\). Write \(L_\tau\) for the area mean of \(-\Delta h/2\) in \(D_\tau\). Then
\[
 a_m(x)\ \ge\ \frac12\int_0^1
 \frac{(1-\tau)^{m/2-1}}{1-\tau+\tau L_\tau}\,d\tau,\qquad m=3,5,7,\ldots .
 \tag{1}
\]
In fact the measure bound giving (1) holds against **any nonnegative weight**, including the difference of the two marked weights.

For regular \(0<\tau<1\) put \(H=|p-x|^2-\tau U\). The level is compact in D. Its flux satisfies
\[
 \int_{\partial D_\tau}|\nabla H|\,d\ell=4|D_\tau|(1-\tau+\tau L_\tau)>0.
\]
Coarea, Cauchy and the planar isoperimetric inequality give
\[
 \frac{d\mu_x}{d\tau}=\int_{\partial D_\tau}\frac{d\ell}{|\nabla H|}
 \ \ge\ \frac{\operatorname{perimeter}(D_\tau)^2}
               {4|D_\tau|(1-\tau+\tau L_\tau)}
 \ \ge\ \frac{\pi}{1-\tau+\tau L_\tau}.
\]
Here \(\nabla H=U\nabla t\) at the level. The formula applies also to disconnected sets and holes. Sard's theorem removes critical values from the Lebesgue integral. Any remaining pushforward mass is nonnegative. Substitution of \((1-t)^{m/2-1}\) proves (1).

A constant upper bound \(L_\tau\le L\), \(L>0\), compares every \(a_m(x)\) from below with the value for the spheroid \(2h=C-L|p|^2\), since the latter has equality in (1). In particular, \(L=1\) gives \(a\ge1/3,\ b\ge1/5\), and \(a-b\ge 2/15\). The bound at just one center suffices. No monotonicity of the period densities with \(\tau\) is used.

## 2. Strict comparison and a shorter pointwise test

For a nonsphere with both marks and \(b\ge1/5\) the strict covariance order implies \(3a>5b\). One may also use MARK_GAP (working reference not included: research/20270101_free02/MARK_GAP.md), since \(200b^2/[3(5b+1)^2]\ge2/3\) there. Thus \(L_\tau\le1\) for almost every level of one center implies the strict sign for a nonsphere. This is conditional on **both** marks. The sign is not asserted for general unmarked torsion domains.

A shorter argument in the same smooth setting was noted in independent review. In DIFFERENTIATION (working reference not included: research/20270101_free02/DIFFERENTIATION.md) use \(S=h,\ K=-\nabla h-p\) and trace the last equation of (4). Here \(\operatorname{div}E=5b-1\) uses only the two marks, since \(E=bp-\nabla_p N_5\). The result is
\[
 \operatorname{tr}\Gamma_9(K,K)=-\Delta h-2+(5b-1)\phi_9,\qquad \phi_9>0.
\]
The covariance trace is strictly positive everywhere if K is nonconstant. A constant K gives a sphere by integration and the rim assumption. Thus even **one** point where \(\Delta h\ge-2\) forces \(b>1/5\) on a nonsphere. Formula (1) retains information for other Laplacians, for all higher axis potentials and for arbitrary weights.

## 3. Consequence for a planar layer

Suppose in addition that the five-dimensional layer with density datum
\[
 U_x(p)=2h(p)+|p-x|^2
\]
is independent of the vertical variables inside the solid for some \(x\in D\). The two marks imply that changing x only adds a planar layer of affine data by (1) of CHAIN. On the face \(U_x\) is squared Euclidean distance to \((x,0)\). Differentiating the Newtonian kernel twice in a unit vertical direction at this point and averaging its squared projection onto the three vertical source coordinates gives
\[
 0=\partial_q S_5 U_x(x,0)=-3a+5b,\qquad q=|y|^2/2.
\]
It follows that a nonsphere satisfying this extra condition necessarily has
\[
          b<1/5,\qquad \Delta h<-2\quad\text{everywhere in }D.
 \tag{2}
\]

This closes the missing isotropic coefficient \(-1\) in the following cases of POWERS (working reference not included: research/20270101_sweepcheck/POWERS.md). Write
\[
 h=-|z|^2/2+\Re(tz)+h_0+\Re P(z)
\]
on a single branch smooth near the closure. Each of the following gives a sphere under just the two marks.
* \(P=B(z-z_0)^k,\ |k-1|\ne1\).
* \(P=B\exp(\lambda z),\ \lambda\ne0\).
* \(P=B(z-z_0)\log(z-z_0)\) or \(B\log(z-z_0)\) with a branch near the closure.

Indeed \(S_5 P'\), \(S_5\Re(2P-zP')\), \(S_5\Im(zP')\) and affine layers are planar by the horizontal normal, dilation and rotation identities in that note. These facts precede any division by \(1+\alpha\) there. For a power, the last two real data after removal of \(z_0P'\) separate \(\Re P,\Im P\) by determinant \(2\Re k-|k|^2\). For the exponential use \(P'=\lambda P\). For the two logarithmic cases \(zP'-z_0P'\) is respectively P plus an affine function, or a constant. Dilation then suffices for \(\Re P\). Thus \(S_5 U_x\) is planar. The Laplacian is \(-2\) throughout, contradicting (2) on a nonsphere. This argument bypasses placement of the centers and any resonance of later lifts. For \(\alpha\ne-1\) the propagation argument in POWERS already gives ellipsoids for the same classes.

**Boundary of the result.** The pure power circle \(|k-1|=1\) still loses a real datum. The proof does not establish planarity of \(S_5 U_x\) for arbitrary harmonic additions or for general h. In particular this datum fails on nonspherical triaxial ellipsoids of Laplacian \(-2\).
