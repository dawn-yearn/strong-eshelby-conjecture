> **Release v0.3.0 note.** Internal note: clamped branches on balls.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# Nonellipsoidal bifurcations of the signed clamped problem

30 December 2026. This concerns the **relaxed five-dimensional
clamped system only**. The extra vertical normal identity of the
physical lift fails on the branches of §1. These branches are not
counterexamples to the physical rigidity problem. They do rule
out extending the [dipole theorem](coordinate_energy_inequality.md)
to arbitrary pressure signs with the clamped gradient as the only
equation.

## 1. A branch in every even zonal degree at least four

Let \(G(X)=1/(3|\mathbb S^4||X|^3)\),
\(u_K\) be the equilibrium potential of a smooth solid \(K\),
equal to one inside, and put
\[
   N_K=-G*\mathbf 1_K,\qquad J_K=-2G*u_K,\qquad
   q(\lambda)=(1-2\lambda)/5,\qquad
   \psi_K=C+\tfrac12 q(\lambda)|X|^2-N_K+\lambda J_K.
\]
For each even integer \(l\ge4\) there is a real analytic curve
of parameters and radial graphs about the unit ball,
\[
   \lambda(0)=\frac{2l+1}{6},\qquad
   K_s=\{r\omega:0\le r\le 1+f_s(\omega)\},\qquad
   f_s=sY_l+O(s^2),\qquad \int_{\mathbb S^4} f_s=0 ,
                                                               \tag{1}
\]
where \(Y_l\) is any fixed nonzero degree-\(l\) zonal harmonic
about the first coordinate. For all small \(s\ne0\), these are
strictly convex nonellipsoidal solids, invariant under all
coordinate reflections and all rotations in the last four
coordinates, with real analytic boundary. They satisfy
\[
             \psi_{K_s}=\nabla\psi_{K_s}=0\quad\text{in }K_s
                                                               \tag{2}
\]
for suitable constants \(C=C(s)\), with negative definite
far matrix \(q(\lambda(s))\,{\rm Id}\). No sign of \(\psi\)
in the exterior is prescribed here. In fact it tends to
\(-\infty\). The equation outside is
\(\Delta\psi=1-2\lambda(1-u)\), as in the clamped problem.

## 2. Shape equation and its analyticity

Fix an integer \(k\ge3\) and \(0<\alpha<1\). Use the full real
Banach space \(C^{k,\alpha}(\mathbb S^4)\) and its closed
mean-zero subspace \(\mathcal X\). Let \(\Pi\) subtract the
spherical mean. For small \(f\in\mathcal X\), let
\(X_f(\omega)=(1+f(\omega))\omega\) parametrize the face of
\(K_f\). The equation is
\[
 \mathscr F(\lambda,f)=
     \Pi\big[\omega\cdot\nabla\psi_{K_f}(X_f(\omega))\big]=0 .
                                                               \tag{3}
\]
The constant \(C\) is immaterial in (3). In the interior
\(\Delta\psi=5q-1+2\lambda=0\). If the interior harmonic
function is nonconstant, at the maximum and minimum on the face
its tangential derivatives vanish and the outward normal
derivatives have strictly opposite signs by Hopf. The radial
vector has strictly positive dot product with the outer normal.
Thus the radial derivative cannot be constant on the face.
Conversely a constant interior solution satisfies (3). After
adjusting \(C\), (3) is therefore equivalent to (2), including
the gradient trace by continuity. The ball solves (3) for
every \(\lambda\) by radial symmetry.

Here are details that justify the analytic map
\(\mathscr F:\mathbb R\times\mathcal X\to\mathcal X\) locally
at every \((\lambda,0)\). All boundary operators below act on
the pulled-back data on the fixed sphere. Let \(\Lambda_f^-\)
and \(\Lambda_f^+\) take Dirichlet data to the interior and
exterior normal derivatives, both in the direction of the
outward solid normal, with decay required for the exterior
solution. They depend analytically on \(f\) as bounded maps
\(C^{k,\alpha}\to C^{k-1,\alpha}\).

Indeed pull back by a diffeomorphism
\[
          r\omega\longmapsto (r+\zeta(r)f(\omega))\omega
\]
with a fixed smooth cutoff equal to one near one and supported
in \((1/2,2)\). For small \(f\) this is a global diffeomorphism
and is the identity near zero and infinity. The pulled-back
Laplacian has leading coefficients analytic in the first
derivatives of the map and lower coefficients analytic in its
first two derivatives, by matrix inversion near the identity.
As an operator \(C^{k,\alpha}\to C^{k-2,\alpha}\) on the unit
ball it is an analytic perturbation of the Laplacian. For the
exterior problem apply the Kelvin transform **after** this
pullback. For a function \(w\) on the fixed exterior the
transformed unknown is \( |x|^{-3} w(x/|x|^2)\). Multiply the
transformed equation by the standard Laplacian weight so that
the unperturbed operator is the Laplacian. All perturbations
are supported in a fixed annulus away from zero, and the same
operator norm assertion follows. The regular solution on the
ball corresponds to the decaying exterior solution by inversion
and uniqueness. In both problems adjoin the Dirichlet trace
to the operator. At zero the resulting map from
\(C^{k,\alpha}\) to
\(C^{k-2,\alpha}\times C^{k,\alpha}(\mathbb S^4)\) is an
isomorphism by the ball Dirichlet problem and Schauder estimates.
The convergent operator Neumann series gives analytic inverses.
Taking the derivative traces and transforming the normal uses
only analytic operations in \(C^{k-1,\alpha}\).

The jump \(\Lambda_f^- -\Lambda_f^+\) has inverse \(\mathcal S_f\)
from \(C^{k-1,\alpha}\) to \(C^{k,\alpha}\) for \(f\) small.
At zero the jump on harmonics of degree \(j\) is \(2j+3\).
For completeness, its inverse gains the required derivative.
Up to the factor \(1/2\) it is
\[
    h\longmapsto\int_0^1 r^{1/2}\,\mathscr P_r h\,dr ,
\]
with \(\mathscr P_r\) the unit ball Poisson operator restricted
to radius \(r\). On \(C^{0,\alpha}\) the first and second angular
derivatives of \(\mathscr P_r h\) have sup norms bounded by
\(C\|h\|_{C^{0,\alpha}}(1-r)^{\alpha-j}\), \(j=1,2\).
This follows by differentiating the Poisson kernel
\((1-r^2)/(|\mathbb S^4||r\omega-\theta|^5)\), subtracting
\(h(\omega)\) in the integral of each differentiated kernel,
and using \(|r\omega-\theta|\asymp1-r+|\omega-\theta|\)
for \(r\ge1/2\). Splitting at \(1-r\) equal to the distance
between two test points gives an \(\alpha\)-Hölder bound on
the first derivative of the integral. For higher orders use
the commuting rotation generators, which span all tangent
spaces. Thus the claimed inverse is bounded. The two inverse
identities follow on the sphere by harmonic coefficients,
using Green's identity for the normal derivatives and
completeness. Inverting near zero gives analytic dependence.
The solution glued from the two harmonic extensions with
prescribed normal jump \(h\) solves
\(-\Delta v=h\,dS_{\partial K_f}\), so the inverse is exactly
the trace of the positive single layer with **surface area**
density \(h\), with no additional area factor.

In particular \(g_f=-\Lambda_f^+1\) is the equilibrium charge
density. The two boundary formulas
\[
   \nabla N_{K_f}=\mathcal S_f n_f,\qquad
   \nabla J_{K_f}=X_f-\mathcal S_f[X_f g_f]
                                                               \tag{4}
\]
follow by the divergence theorem and differentiation of
\(-2G*G=-|X|^{-1}/(3|\mathbb S^4|)\), respectively.
The gradient formula for \(J\) before taking the trace is
\(X u_K-G*(X\mu_K)\), with source coordinates in the last
convolution. These formulas apply to the common first traces
from either side. As \(n_f,g_f\) are analytic in
\(C^{k-1,\alpha}\), (4) proves the claimed analyticity of
(3) in the original Hölder space, with no loss of derivatives.

## 3. All linear modes and the two implicit equations

At the ball the equilibrium solution is \(u=r^{-3}\) outside.
For a velocity \(h\) of degree \(j\) its shape derivative at
fixed exterior points is the decaying harmonic extension
\[
                        \dot u=3r^{-j-3}h(\omega).
\]
Indeed the differentiated boundary data equal
\(-h\partial_r u=3h\). The interior derivative is zero.
In differentiating \(G*u\) there is no jump term in the value
of \(u\). One can differentiate at fixed points strictly inside
the ball by dominated convergence. The difference quotients
of \(u\) are uniformly bounded on a fixed face annulus, by the
pulled-back exterior solution and its bounded first derivatives,
including the region traversed by the face. They are uniformly
\(O(r^{-3})\) at infinity by exterior comparison or the Kelvin
transform. On a smaller interior ball the quotients vanish.
The same argument works for the observation gradient of the
potential at those points.

Inside the unit ball the derivative of \(-N\) is the spherical
single layer of density \(h\), equal to \(r^j h/(2j+3)\).
For a shell of radius \(s>1\) with density \(h\) on directions,
the same field is \(s^{1-j}r^j h/(2j+3)\) by scaling.
Consequently the derivative of \(J\) is
\[
    -\frac{6r^j h}{2j+3}\int_1^\infty s^{-2j-2}\,ds
            =-\frac{6r^j h}{(2j+3)(2j+1)} .
\]
The interior computation determines the differentiated gradient
trace in (3). Indeed \(\nabla\psi\) is componentwise harmonic
inside and has analytic pulled-back Dirichlet data by (4).
At zero its interior value vanishes identically, so its
material derivative on the fixed ball is the ordinary interior
shape derivative and is the harmonic extension of the derivative
of those data. Thus there is no separate exterior evaluation
term or choice of a one-sided Hessian at the moving face.
Taking the radial component gives the full linearization
\[
       L_\lambda h=D_f\mathscr F(\lambda,0)h
        =\frac{j}{2j+3}\left(1-\frac{6\lambda}{2j+1}\right)h,
                          \qquad j\ge1 .                       \tag{5}
\]
The omitted constant mode is precisely the dilation removed
by the fixed spherical mean condition. In particular translations
are degree one, with zero eigenvalue only at \(\lambda=1/2\).
They do not interfere at the parameters (1). The affine
ellipsoid variations of degree two likewise have no zero
eigenvalue at (1), since the far matrix here is constrained to
be scalar.

Formula (5) is an operator identity on the full Hölder space,
interpreted by harmonic coefficients. For example, approximate
in \(C^{k,\alpha'}\) with \(0<\alpha'<\alpha\), where the same
operator construction applies. Smooth approximants have rapidly
convergent harmonic series and the coefficients pass to the
limit. No density of smooth functions in the full
\(C^{k,\alpha}\) norm is used. In fact
\(L_\lambda-\frac12{\rm Id}\) is compact in \(C^{k,\alpha}\).
Its multiplier is a linear combination of
\((2j+3)^{-1},(2j+1)^{-1}\), and the Poisson integral argument
of §2 gives boundedness into \(C^{k+1,\alpha}\) in each case
(the latter integral has weight \(r^{-1/2}\)). The embedding
back into \(C^{k,\alpha}\) is compact.

Put \(\lambda_l=(2l+1)/6\) and let \(E_l\) be the full space
of degree \(l\) spherical harmonics. In \(\mathcal X\) write
\(f=v+w\), \(v\in E_l\), with \(w\) orthogonal to \(E_l\)
in spherical \(L^2\), and let \(\Pi_l\) be projection to \(E_l\).
The complement is closed, and \(L_{\lambda_l}\) is an
isomorphism on it by (5) and the Fredholm alternative for the
compact perturbation of \(\frac12{\rm Id}\). The only kernel
in \(\mathcal X\) is \(E_l\). Thus the equation
\[
        (1-\Pi_l)\mathscr F(\lambda,v+w)=0
\]
has the unique small analytic solution \(w=w(\lambda,v)\)
in the complement, with \(w(\lambda,0)=0\) and
\(D_v w(\lambda,0)=0\) for all nearby \(\lambda\).
The latter follows since (5) preserves \(E_l\).
Equivariance under all orthogonal transformations gives
\(w(\lambda,Rv)=R w(\lambda,v)\) by uniqueness, where the
natural action is composition with \(R^{-1}\). This is valid
on a group-invariant neighborhood, using the uniform boundedness
of the action on the Hölder spaces.

The subspace of \(E_l\) fixed by the rotations of the last four
coordinates and reflection of the first coordinate is
one-dimensional for even \(l\). Indeed the invariant solid
polynomial is a sum of \(x_1^{l-2j}|x'|^{2j}\), whose coefficients
are fixed up to the leading one by the harmonic equation.
For \(v=sY_l\) the remaining equation is therefore
\(\Pi_l\mathscr F=\gamma(\lambda,s)Y_l=0\).
The scalar \(\gamma\) vanishes at \(s=0\), so \(\gamma/s\)
extends analytically and has value
\[
           \frac{l}{2l+3}\left(1-\frac{6\lambda}{2l+1}\right)
\]
there. Its \(\lambda\) derivative at \((\lambda_l,0)\)
is \(-6l/((2l+3)(2l+1))\ne0\). The second implicit function
theorem gives (1) and (2).

For each small solution the boundary is real analytic even
though the inversion was in a fixed Hölder space. In fact the
orbit map of that particular solution is
\[
    R\longmapsto Rv+w(\lambda,Rv),
\]
analytic into \(C^{k,\alpha}\) because \(E_l\) is finite
dimensional with analytic rotation action. Evaluating at a
fixed point and using a local analytic section of the rotation
action gives local real analyticity on the sphere. This argument
does not assume the action on a general Hölder function is
analytic.

Strict convexity follows by \(C^2\) closeness to the sphere.
The solutions are not ellipsoids. In the indicated symmetry class
the center would have to be zero, and the squared inverse radial
function of a centered ellipsoid has only degrees zero and two.
Here \(\Pi_l(1+f_s)^{-2}=-2sY_l+O(s^2)\), nonzero for small
nonzero \(s\).

## 4. The additional normal condition and the optimized shift

The following calculation also checks that the zonal branch
cannot be used as a physical counterexample. Write \(H_l\)
for the homogeneous harmonic polynomial of trace \(Y_l\),
and \(D=n/g\) at the top face. The first normal and flux
variations along (1) are
\[
      \dot n=-\nabla_{\mathbb S^4}Y_l,\qquad
      \dot g=3(l-1)Y_l .
\]
For the second, differentiate the exterior radial derivative
using \(u_0''(1)=12\) and \(\partial_r\dot u(1)=-3(l+3)Y_l\).
Since \(g_0=3\), this gives
\[
       \frac{d}{ds}\bigg|_0\left(D_i-\frac13 (X_{f_s})_i\right)
                           =-\frac13\partial_i H_l(\omega).
                                                               \tag{6}
\]
The derivative on the right is a harmonic of degree \(l-1\),
orthogonal to all coordinates. Hence allowing the coefficient
\(1/3\) to vary cannot cancel a nonzero such harmonic. Any
coefficient in an exact proportionality \(D_i=a X_i\) would
equal \(V/P_i\), smooth along the branch. For each of the
last four coordinates the right side is nonzero, since the
zonal harmonic depends nontrivially on the transverse radius.
In particular the three vertical identities fail for all
sufficiently small nonzero \(s\).

One can also see the resonance directly in the exact scalar
shift of [the signed dipole variant](shifted_dipole.md).
On every fixed regular level interval bounded away from zero,
the unperturbed sphere has \(b=5/3,\ r=3/5\). In a coordinate
with the right side of (6) nonzero, at the top
\(a_i=t\sigma_i-b_i X_i\) is proportional to \(e_i\)
by the clamped equation. Its first nonzero term therefore
has harmonic degree \(l-1\). The same holds on every fixed
lower level: the equilibrium perturbation there has relative
radial amplitude \(t^{l/3}Y_l\) by the exterior formula of §3,
and \(t\sigma_i-b_iX_i\) scales by radius under homothety.
The layer eigenvalue on that degree is \(3t/(2l+1)\), so
\[
       \frac v\kappa \ \longrightarrow\
          b\,\frac{2l+1}{3}.
\]
Indeed \(\|a_i\|^2=P_i v\) and
\(\langle a_i,S a_i\rangle=tP_i b_i\kappa_i\).
These statements use shape differentiation on a fixed positive
level and do not assert a uniform estimate as \(t\downarrow0\).
The limiting constant-coefficient shift equation is
\[
      t\alpha'+(b-1+\rho)\alpha=b\rho,\qquad
              b=5/3,\quad \rho=(2l+1)/3 .
\]
Its unique solution bounded at zero is
\(\alpha=b\rho/(b-1+\rho)\). This coincides with the
required top shift \(\lambda_l/(q(\lambda_l)+\lambda_l)\).
The actual nonlinear branches already disprove any universal
rigidity assertion for these signs in the relaxed clamped class.

## 5. A horizontal branch whose vertical defect begins at second order

For each **odd** \(l\ge3\), take
\[
     Y(\omega)=\operatorname{Re}(\omega_1+i\omega_2)^l,
      \qquad B_k=\Pi_k(Y^2).
\]
Use the dihedral group generated by rotation by \(2\pi/l\)
in the first two coordinates and reflection in the second,
together with all rotations and reflections of the last three
coordinates. Its degree-\(l\) invariant harmonic subspace is
exactly the span of \(Y\). Indeed the horizontal angular order
is a multiple of \(l\), order zero is impossible by the odd
degree and vertical invariance, and reflection excludes the
sine component. Thus the proof of §3 gives a branch with this
symmetry and tangent \(Y\). Its centroid is again zero by
symmetry and it is nonellipsoidal for small nonzero amplitude.
The symmetry here does not include both horizontal coordinate
reflections. Reflection of all coordinates sends the tangent
to its negative and preserves the equation, so uniqueness in
the two implicit steps gives \(\lambda(-s)=\lambda(s)\).

By (6) the vertical normal constraint is satisfied through
first order. The second-order defect is explicit. With \(i\)
any one of the last three indices and \(X=X_{f_s}\), one has
\[
  \boxed{\quad
    \Pi_{2l-4}\left(3D_i/X_i\right)
       =s^2\left(4+\frac{10(4l-1)}{(l-2)(4l+1)}\right)B_{2l-4}
                  +O(s^3),\qquad B_{2l-4}\ne0 .
       \quad}                                                  \tag{7}
\]
The quotient extends across \(X_i=0\) by reflection and
smoothness, with the error valid for example in \(C^0\).
Thus even the first-order compatible branches in this family
are ruled out by the vertical constraint.

Here is the calculation. Write \(f_s=sY+s^2 h+O(s^3)\),
\(h_k=\Pi_k h\). The exterior equilibrium expansion has
coefficients at orders zero and one as in §3, and at order two
the decaying exterior harmonic function
\[
      \sum_k 3r^{-k-3}\big(h_k+(l+1)B_k\big).
\]
This follows by differentiating its value one at \(r=1+f_s\).
For instance the coefficients of \(s^2\) in the zeroth and
first exterior terms on the perturbed face are
\(-3h+6Y^2\) and \(-3(l+3)Y^2\). The shape coefficients may
be differentiated in smooth normal charts by the construction
in §2. At fixed interior observation points the global order-two
source for \(u\) includes also \(-3Y^2/2\) times area on the
unit sphere. This term is obtained by moving the lower
integration endpoint in the exterior integral of \(u-1\).
The derivative of the zeroth exterior term contributes
\(+3Y^2/2\) and the value of the first-order term contributes
\(-3Y^2\). This calculation uses only an annulus about one
with kernels smooth in the source radius. One may extend the
pulled-back exterior functions across the fixed face by a
bounded smooth extension of finite order, Taylor-expand there,
and use the bounds after Kelvin inversion on the far region.

Consequently, after factoring \(r^k/(2k+3)\) from interior
degree \(k\), the coefficients of order \(s^2\) in \(-N\)
and \(J\) are respectively
\[
    h_k+\frac{1-k}{2}B_k,\qquad
    -\frac6{2k+1}\big(h_k+(l+1)B_k\big)+3B_k .
\]
For the first coefficient one integrates the spherical shell
weight \(r_{\rm source}^{1-k}\) to the moving endpoint.
For the second use the exterior integral in §3 and the just
computed surface term. The change of \(\lambda\) at order
two multiplies the constant interior combination
\(J_{\rm ball}-|X|^2/5\). Thus the clamped equation at every
positive even \(k\) gives
\[
      h_k=c_k B_k,\qquad
      c_k=\frac{k(2k+1)}{4(k-l)}-(l+1).                       \tag{8}
\]
Odd degrees in \(h\) vanish by the inversion symmetry.

For \(R=1+f_s\) and
\(\mathcal D_i=(\nabla_{\mathbb S^4})_i/\omega_i\) the exact
formula for the normal quotient is
\[
   \frac{D_i}{X_i}=
    \frac{1-R^{-1}\mathcal D_i R}
       {-R\,\partial_r u(R,\omega)
                    (1+|\nabla_{\mathbb S^4}R|^2/R^2)} .
\]
Here \(\mathcal D_i Y=-lY\). The numerator is
\(1+s lY-s^2(\mathcal D_i h+lY^2)+O(s^3)\).
The denominator divided by three is
\[
    1+s lY+s^2\sum_k
       \left[k h_k+\tfrac{k(2l-k-1)}2 B_k\right]+O(s^3).
\]
This uses the listed exterior coefficients and
\(\Pi_k|\nabla_{\mathbb S^4}Y|^2=
[l(l+3)-k(k+3)/2]B_k\), by the product rule.
Thus the negative of the order-two term in \(3D_i/X_i\) is
\[
       \sum_k\left[(\mathcal D_i+k)h_k+
                       \tfrac{(2l-k)(k+1)}2B_k\right].
                                                               \tag{9}
\]

Let a tilde denote solid harmonic extension. For any of the
vertical-invariant terms here,
\((\mathcal D_i+k)h_k\) is the restriction of
\(\partial_i\widetilde h_k/X_i\), a polynomial of degree
\(k-2\). To project onto degree \(2l-4\) only the two highest
such terms matter. Since the polynomial \(\widetilde Y^2\)
is independent of the vertical coordinates, write
\[
       \widetilde Y^2=\widetilde B_{2l}
            +|X|^2\widetilde B_{2l-2}
            +|X|^4\widetilde B_{2l-4}+\cdots .
\]
Apply \(\partial_i/X_i\) to this identity and also to its
Laplacian, and restrict to the sphere. Denote the projections
onto degree \(2l-4\) of the first two differentiated solid
harmonics by \(L_0,L_1\) respectively. Then
\[
      L_0+L_1+4B_{2l-4}=0,\qquad
      2(4l+1)L_1+8(4l-1)B_{2l-4}=0 .
\]
The second equality uses
\(\Delta(|X|^{2j}\widetilde B_k)
    =2j(2k+2j+3)|X|^{2j-2}\widetilde B_k\).
Now \(c_{2l}=l-1/2\) and
\(c_{2l-2}=l-1/2+5/[2(l-2)]\). Substitution in (9) gives
\[
    c_{2l}L_0+c_{2l-2}L_1+(4l-6)B_{2l-4}
        =-\left[4+\frac{10(4l-1)}{(l-2)(4l+1)}\right]B_{2l-4}.
\]
This proves (7). In fact \(\Delta^2(\widetilde Y^2)\) is a
nonzero homogeneous polynomial of degree \(2l-4\) depending
only on the first two coordinates, since
\(\Delta^2(\widetilde Y^2)=4|D^2\widetilde Y|^2\).
Its top harmonic projection is therefore nonzero. Otherwise
it would be divisible by \(|X|^2\) as a polynomial in all
five variables. By the same Laplacian formula its top
harmonic is a nonzero multiple of \(\widetilde B_{2l-4}\).

An independent rational check
uses the Cartesian quotient \(-\partial_i u/(X_i|\nabla u|^2)\)
and orthogonal polynomials in
\(x=\omega_1^2+\omega_2^2\) for the marginal Beta\((1,3/2)\)
measure. For \(l=3,5,7,9,11,13\) the exact ratios in (7)
were respectively
\[
      162/13,\quad 442/63,\quad 170/29,\quad
      198/37,\quad 410/81,\quad 2842/583 .
\]
The check also gives zero in the two higher axial projections.
The all-degree proof above is separate from these examples.
