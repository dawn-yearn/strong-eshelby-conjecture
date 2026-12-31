> **Release v0.3.0 note.** Internal note: radial lift to dimension five.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# Radial lifts of the repeated-eigenvalue problem

26 December 2026. All signs use the [project normalization](equivalent_formulation.md). This is a reduction, with an explicit extra assumption in the second part. The three- and five-dimensional Newtonian potentials below have **negative** kernels. The single layer $S_j$ has **positive** kernel $G_j=1/((j-2)|\mathbb S^{j-1}|\,|x|^{j-2})$.

## Vertical stretching, with or without tilt

Write $x=(p,z)$, $p\in\mathbb R^2$, $\chi=\chi_\Omega$, $N=N_3\chi$, $H=H\chi$, $F=N_z$, $K=H_{zz}-cN$. Put $d=1-2c$. Direct differentiation of the kernel gives
$$
N_3[z\chi]=zN-2H_z,\quad F[z\chi]=dN+zF-2K.
$$
Here the bracketed variables denote source coordinates. Since $\partial_z(z\chi)=\chi-z n_z\,dS$, one has
$$
 S_3[n_z]=F,\qquad S_3[z n_z]=zF-2K-2cN.
$$
In particular, the derivative at zero of the Newtonian potential at a fixed interior point under $(p,z)\mapsto(p,e^\tau z)$ is $-S_3[z n_z]=2cN-zF+2K$. This gives a useful interpretation of the second condition. No finite deformation is justified by this infinitesimal statement.

In Fourier language, $T=\partial_{zz}\Delta^{-1}$ has symbol $\xi_3^2/|\xi|^2$. For $i=1,2,3$,
$$
 T[x_i\chi]=x_i T\chi+2\delta_{i3}F-2\partial_i K-2c\partial_i N.
$$
This follows by differentiating its symbol, or from $\Delta^{-1}(x_i\chi)=x_iN-2\partial_i H$. Consequently $T$ compressed to $\Omega$ preserves all affine functions if $c=0$. For every $c$ the images of $1$ and $z$ are affine. These are exact consequences of the original system.

## Aligned field

Assume $\nabla F=a e_3$ inside, a condition on the **response** which is not automatic for the prescribed eigenstress. Translate to put $F=az$ there. By the [vertical lemma](vertical_first_law.md), $\Omega=\{(p,z):p\in D,\ |z|<h(p)\}$ for an open planar set $D$, with the indicated strict inequalities defining the open domain. In particular the field and shape are symmetric about $z=0$. For odd $j=3,5,7$ put
$$
 \Omega_j=\{(p,w)\in\mathbb R^2\times\mathbb R^{j-2}:(p,|w|)\in\Omega\},\qquad r=|w|.
$$
Thus $\Omega_3=\Omega$. No planar convexity or connectedness of the complement of $D$ is used. Write $N_j$ for the corresponding unit-density potentials; radial functions are identified by their values at $(p,r)$.

For $r>0$, the reduced Laplacian is $L_j=\Delta_p+\partial_{rr}+(j-3)\partial_r/r$. Put $D_r=\partial_r/r$. The identities
$$
 L_3(r f)=r L_5 f,\qquad D_r L_j=L_{j+2}D_r
$$
give the global relations
$$
 N_5=N_3-2V,\qquad V=H_r/r,\quad L_5 V=\phi,\qquad \phi=D_r N_3.
$$
Indeed $N_3[z\chi]/z$ equals the five-dimensional potential by the first identity. The potential $N_3[z\chi]$ is odd and $C^1$, so this quotient is bounded near the axis. The same conclusion for $V$ follows from the kernel identity. The identities hold weakly away from the axis by testing in radial coordinates. The axis of codimension three is removable for the bounded functions with bounded right-hand sides here. For example cutting off in $r<2\epsilon$ changes the distributional tests by $O(\epsilon^{3-2})$. At infinity the quotient vanishes, using oddness and the derivative decay when $r$ is small relative to $|p|$, and the ordinary potential decay otherwise. Uniqueness then gives the asserted equality. Boundedness of $\phi$ follows from $F(p,0)=0$ and the Lipschitz estimate in the vertical lemma.

The potential $K$ is even. In $\Omega$ write $N_3=f(p)+ar^2/2$, $K=k(p)+K_{zz}r^2/2$ with $k$ quadratic and put $P=K_{zz}+ca$. Integration from $0$ to $r$ in each fiber yields
$$
 V=k+cf+P r^2/6,\qquad
 N_5=d f-2k+\tfrac12 b r^2,\qquad b=a-\tfrac23P.
$$
Thus $D_rN_5=b$ inside. In particular, with $W=V-cN_3=dV-cN_5$,
$$
 W=k+(P-3ca)r^2/6\quad\text{in }\Omega_5.
$$
The constants satisfy $0<P<a<1$ since $P$ and $a$ are the averages of $s^2$ and $s$ against $|\widehat\chi|^2d\xi$ normalized to a probability, $s=\xi_3^2/|\xi|^2$. In particular $a/3<b<a$.

## The two exterior capacitary problems

Away from the rotation axis the distributional equations in dimensions 5 and 7 are
$$
 -L_5 \phi=\frac{n_r}{r}\,dS_5,\qquad
 -L_7 \psi=\frac{n_r}{r}\,dS_7,\qquad \psi=D_r N_5.
$$
In this notation $n_r$ is the radial component of the outward normal in the common generating half-space. The formulas follow by $D_r\chi_j$ interpreted after lifting the radial distribution. In a local graph chart off the axis the area elements carry the corresponding radial Jacobian. The same equations hold across the axis. For $\phi$ use boundedness, for $\psi$ even the crude bound $O(1/r)$ from $C^1$ of $N_5$ suffices in codimension five. The measures have finite mass by the radial Jacobian and finite area of the generating Lipschitz surface. Neither acquires an axis mass. The weak identities, decay and fundamental solution therefore give positive single layers for both fields (the sign $n_r\ge0$ follows from the interval fibers). They are constant inside, equal to $a,b$ respectively. The exterior functions $u=a-\phi$ and $v=b-\psi$ have coincident outward normal derivatives $n_r/r$ on smooth boundary patches, and the same flux law in the indicated weak sense. The two operators, far limits, and surface measures differ. Inferring identical level sets from this boundary information remains an unproved step.

## A layer characterization involving the loading

Set $\mu_5=(n_r/r)dS_5$, $\eta=\mu_5/a$ (unit potential, not unit mass). In dimension five $V$ is the convolution of $\mu_5$ with $-|x|^{-1}/(6|\mathbb S^4|)$. Its Laplacian is $\phi$ and it vanishes at infinity; these two properties fix it. Consequently
$$
 2\nabla V=x\phi-S_5[y\mu_5],\qquad \nabla N_5=S_5[n\,dS_5].
$$
When $d\ne0$, the simultaneous conditions imply
$$
 S_5[\eta]=1,\qquad S_5[y\eta+q\,n\,dS_5]=x-\frac{2}{da}\nabla W,\qquad q=\frac{2c}{da}
 \quad\text{in }\Omega_5.
$$
The right side is affine with symmetric linear part of trace $3+q$. The special value $c=0$ gives a positive equilibrium measure multiplied by the coordinate vector. This opens an affine comparison with an ellipsoid. For general $c$, the additional normal density is signed componentwise and cannot be discarded. On a centered ellipsoid with squared axes $t_i$, including three equal radial entries $t_r$, the normal density is $n_i\,dS_5=(a_E t_r/t_i)y_i\eta_E$. For a general lifted set this proportionality is precisely one of the missing geometric conclusions.

This reduction does not justify rotating $\nabla F$ to the third axis while keeping the eigenstress fixed. Even ellipsoids may have $\partial_{13}N\ne0$ in the eigenstress basis.
