> **Release v0.3.0 note.** Internal note: finite parameter pencil (tensor question).
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# The equal-capacity finite test fails even with the trace constraint

30 December 2026 UTC. This concerns the proposed five-dimensional
comparison with an ellipsoid, using the normalizations of
[two contacts](two_contacts.md) and
[the finite gap](confocal_audit.md).
All potentials on a solid are extended by their prescribed interior
values. The counterexamples here are to a proposed **inequality on
trial conductors**. They do not give counterexamples to the physical
rigidity question or to the full stationary equations.

**Subsequent development.** The independent
[dipole argument](coordinate_energy_inequality.md) proves the
strict inequality proposed in §14. See the
[audit and signed extension](shifted_dipole.md), especially
§6, and the [current summary](signed_index.md). This resolves
the indicated positive pressure sector by the full gradient
law, without needing the trial-conductor inequality.

## 1. Result and normalizations

Let \(u_L\) be the unit equilibrium potential of a smooth conductor
\(L\subset\mathbb R^5\), \(\mu_L=-\Delta u_L\), and write
\[
    m_L=\int d\mu_L,\quad P_L=\int XX^{\mathsf T}d\mu_L,\quad
    I_L=\int u_L^2,\qquad V_L=|L| .
\]
Fix a centered ellipsoid \(E\) with squared axes \(s_i\). Use
\[
 A(t)=\prod_i\sqrt{\frac{s_i}{s_i+t}},\quad
 k=\tfrac12\int_0^\infty A,\quad
 B_i=\tfrac12\int_0^\infty\frac{A(t)}{s_i+t}\,dt,\quad
 t_i=\frac{s_i B_i}{k},\qquad
 Q_i=B_i-\lambda(1-t_i).
\]
Write \(Q=\operatorname{diag}(Q_i)\),
\(\lambda_*=\min_i B_i/(1-t_i)\), and define
\[
 \begin{aligned}
 F(L)&=\tfrac12 Q:P_L-\lambda I_L,\\
 \mathcal R(L)&=Q:P_L+\lambda I_L-3V_L,\quad
 C_L=\frac{5}{2m_L}(\lambda I_L-V_L),\\
 \mathcal B(K,E)&=F(K)-F(E)+\int_K(1-u_E)
                                -\lambda\int(u_K-u_E)^2 .
 \end{aligned}
\]
Here \(C_L\) is a trial scalar fixed by the trace virial.
At a stationary solid it agrees with the actual constant.

**Claim.** For every sufficiently large \(N\), take \(E\) with
semiaxes \((N,1,1,1,1)\) and \(\lambda=\lambda_*(E)\).
There exist smooth, strictly convex, centered conductors \(K\)
arbitrarily close to \(E\), with the same coordinate reflections
and strict long-axis angular order, for which
\[
      m_K=m_E,\qquad \mathcal R(K)=0,\qquad
      0<C_K<C_E,\qquad \mathcal B(K,E)<0 .                       \tag{1}
\]
They are rotationally invariant in the transverse four-space.
For each such \(N\) the same assertion holds for \(\lambda\)
in a sufficiently small left neighborhood of \(\lambda_*(E)\),
where \(Q\) is strictly positive definite. The first-order
and second-order constraints needed for (1) are checked below.

For orientation, a simpler obstruction works without the trace
condition. At the endpoint, \(Q_1=0,\ Q_2=\cdots=Q_5>0\).
Keep this \(E\) fixed and take a prolate ellipsoid \(K\) of the
same capacity with semiaxes \((L,r,r,r,r)\), \(L\to\infty\).
The capacity formula \(m_K=|\mathbb S^4|Lr^2/k_{L/r}\),
with \(k_n\) for shape \((n,1,1,1,1)\), gives \(r^2=O(L^{-1})\).
Thus \(V_K,Q:P_K=O(L^{-1})\).
Also \(I_K=O(L^{-1}\log L)\). Indeed it is the inverse-distance
pair integral of the charge divided by \(6|\mathbb S^4|\).
The charge is the pushforward of uniform spherical measure
times its fixed mass. The difference of two independent uniform
sphere points has uniform direction independent of its length
and finite mean inverse length. The remaining angular integral
is bounded by a constant times
\(\int_0^1(r^2+(L^2-r^2)y^2)^{-1/2}dy\).
Consequently
\[
 \mathcal B(K,E)=\tfrac12 Q:(P_K-P_E)
       -2\lambda\left(I_K-\int u_Ku_E\right)+\int_K(1-u_E)
                   \longrightarrow -\tfrac12 Q:P_E<0 .
\]
The small perturbations used next also meet the scalar trace
constraint that this simple example lacks.

## 2. Endpoint asymptotics

Write \(x=X_1,\ y=(X_2,\ldots,X_5)\), and \(s_1=N^2,\ s_i=1\)
otherwise. For each \(i\), \(B_i/(1-t_i)\) is \(k\) divided
by the mean of \(t\) under the weight \(A(t)/(s_i+t)\).
The ratio of the weights for larger and smaller squared axes
is strictly increasing in \(t\), so the first axis gives the
strict minimum. Since \(\sum B_i=1,\ \sum(1-t_i)=2\), at
the endpoint \(\lambda=\lambda_*\)
\[
        Q_1=0,\quad Q_\perp=(1-2\lambda)/4>0 .
\]
For these axes
\[
 A(t)=(1+t/N^2)^{-1/2}(1+t)^{-2},\qquad
 k_N=\tfrac12+O(N^{-2}\log N),\quad
 \frac{d\log k_N}{d\log N}=O(N^{-2}\log N).
\]
The estimates follow by splitting at \(N^2\) and using
\(\partial_{\log N}A=A\,t/(N^2+t)\). Moreover
\[
   N^2\int_0^\infty\frac{A}{N^2+t}\,dt\longrightarrow1,\qquad
   N^2\int_0^\infty\frac{tA}{N^2+t}\,dt=2\log N+O(1).
\]
For the last estimate replace \((1+t/N^2)^{-3/2}\) by one up
to \(N^2\), with bounded error, and bound the remaining tail
directly. Hence
\[
                 \lambda_*\sim\frac{1}{4\log N}.                \tag{2}
\]
The equilibrium density on \(\partial E\) is
\(g=1/(k_N\sqrt{D_0})\), where \(X=(N\omega_1,\omega_\perp)\)
and
\[
      D_t=\omega_1^2/(N^2+t)+(1-\omega_1^2)/(1+t).
\]
In this parametrization \(dS=N\sqrt{D_0}\,d\omega\),
\(g\,dS=(N/k_N)d\omega\), and \(d\omega\) is ordinary
unit-sphere area. Thus \(P_{E,i}=m_E s_i/5\),
\(m_E=5V_E/k_N\). The ellipsoid satisfies
\(\mathcal R(E)=0\) by the exact virial in §7 of the
two-contact note. At the endpoint,
\[
   \frac{\lambda I_E}{V_E}-1
            =2-\frac{1-2\lambda}{k_N}=4\lambda+o(\lambda)>0 .
                                                                    \tag{3}
\]

## 3. A degree-four test with both strict signs

Use the zonal degree-four harmonic
\[
             f(\omega)=\pm(21\omega_1^4-14\omega_1^2+1).
\]
The sign will be fixed below. Let \(Y\) be its decaying exterior
harmonic extension on \(E\). Define
\[
       A_f=\int_{\partial E} f^2/g\,dS,\qquad
       D_f=\int_{\mathbb R^5\setminus E}Y^2 .
\]
We claim at \(\lambda=\lambda_*\), for all sufficiently large \(N\),
\[
                     \frac34<\frac{2\lambda D_f}{A_f}<1 .       \tag{4}
\]
The lower bound defeats the proposed finite test. The separate
upper bound proves the strict constant comparison in (1) without
invoking a global minimizing theorem.

Use exterior confocal coordinates
\[
      X=(\sqrt{N^2+t}\,\omega_1,\sqrt{1+t}\,\omega_\perp),
                    \qquad t\ge0 .
\]
Then \(Y=R(t)f(\omega)\), where \(R(0)=1,\ R(\infty)=0\) and
\[
 R''+\left(\frac{1}{2(N^2+t)}+\frac2{1+t}\right)R'
                 -\frac{7R}{(N^2+t)(1+t)}=0 .                 \tag{5}
\]
Indeed the radial metric coefficient is \(D_t/4\) and the
volume element is
\(\tfrac N2(1+t/N^2)^{1/2}(1+t)^2 D_t\,dt\,d\omega\).
The meridional metric coefficient for \(\omega_1=\cos\theta\)
is \((N^2+t)(1+t)D_t\). For zonal functions this cancels
the \(D_t\) in the angular divergence, giving the unit-sphere
operator with eigenvalue \(-4(4+3)=-28\). One may solve
the radial equation on finite intervals with outer value zero
and pass to a limit by comparison and interior estimates.
The decaying upper barrier below then gives the required far
condition, and uniqueness gives the exterior field.

Write \(q=\omega_1\) just within this section,
\(M_0=\int (1-q^2) f^2\,d\omega,\ M_1=\int q^2 f^2\,d\omega\).
Direct polynomial integration with weight \(1-q^2\) gives
\(M_1/M_0=19/20\). Also \(A_f=k_N N(M_0+N^{-2}M_1)\).

For the lower bound take \(T=N^{9/5}\) and
\(\epsilon=10(1+T)/N^2\). On \(0\le t\le T\),
\[
              R(t)\ge(1+t)^{-1-\epsilon}-(1+T)^{-1-\epsilon}.
\]
In fact the operator in (5) on \((1+t)^{-1-\epsilon}\),
divided by that function, equals
\[
 \frac{\epsilon(1+\epsilon)}{(1+t)^2}
    -\frac{7+(1+\epsilon)/2}{(1+t)(N^2+t)}\ge0 .
\]
Subtracting the positive constant preserves the inequality,
and the endpoint order holds. Using only the
\((1-q^2)/(1+t)\) part of the volume weight, one gets
\[
 D_f\ge\tfrac N2 M_0(1-o(1))\log T .
\]
Here \(\epsilon\log T=o(1)\), and the cross term from the
subtracted constant costs only \(O(1)\) in the radial integral.
Thus the liminf of the middle ratio in (4) is at least \(9/10\).

For the upper bound put
\[
  R_b=(1+t)^{-1}(1+t/N^2)^{-b},\qquad
  L_p=\int_0^\infty\frac{(1+t/N^2)^{-p}}{1+t}\,dt .
\]
The operator in (5) on \(R_b\), divided by \(R_b\), equals
\[
       \frac{b^2+b/2}{(N^2+t)^2}
                 -\frac{15/2}{(1+t)(N^2+t)} .
\]
It is nonpositive at \(b=5/2\), giving \(R\le R_{5/2}\).
Consequently
\[
     D_f\le\tfrac N2\left(M_0 L_{9/2}+\tfrac29 M_1\right).
\]
Let \(U_N=\int_0^\infty(1+t/N^2)^{-3/2}(1+t)^{-2}\,dt\).
The exact ratio at the endpoint is
\(k_N/\lambda_*=L_{3/2}/U_N-1\), with \(U_N\le1\).
Finally \(L_p-L_{p+1}\to1/p\) by scaling \(t=N^2s\)
and dominated convergence. Hence
\[
   \liminf_{N\to\infty}\left(
      k_N/\lambda_*-L_{9/2}-\tfrac29 M_1/M_0\right)
      \ge \tfrac23+\tfrac25+\tfrac27-1-\tfrac{19}{90}
      =\tfrac{89}{630}>0 .
\]
This proves (4). Fix the sign of \(f\) so that
\[
                     A_+:=\int_{\partial E}f_+^2/g\,dS
                                \le A_f/2 .                     \tag{6}
\]

## 4. Enforcing the two constraints exactly

Hold \(Q,\lambda\) at their reference values. Let a normal
perturbation of the reference face have speed \(d=f/g\).
The derivative of \(u\) in the fixed exterior is \(Y\), with
zero interior derivative. We first check that this perturbation
is tangent to both constraints.

The volume derivative vanishes since
\(\int_{\partial E}d\,dS=k_N N\int fD_0\,d\omega=0\).
The capacity derivative is \(\int_{\partial E}gf\,dS=0\)
by harmonic Green's formula, equivalently by the absence of
the monopole of \(Y\). Also \(I'=2\int u_EY=0\) by the
confocal volume element since \(u_E\) is radial in \(t\)
and \(D_t\) has angular degree at most two. The exact gap
identity at \(E\) in [the stationary audit](confocal_audit.md)
gives \(F'=-C_E m'\), because both face terms and the squared
norm are second order. Thus \(Q:P'=0\) as well. In particular
\(\mathcal R'=0\).

For transversality, vary the aspect \(n\) among ellipsoids with
semiaxes \((s n,s,s,s,s)\), choosing \(s=s(n)\) to keep
capacity fixed, \(s(N)=1\). Set
\[
      \kappa=\left.\frac{d\log k_n}{d\log n}\right|_{n=N},
        \qquad x=\left.\frac{d\log s}{d\log n}\right|_{n=N}
                       =(\kappa-1)/3 ,
\]
where we used \(m=|\mathbb S^4|s^3 n/k_n\).
For derivatives in \(\log n\) at \(N\), \(F'=0\) and
\(\mathcal R'=3((Q:P')/2-V')\). At the endpoint \(Q_1=0\),
so \(Q:P'=2x Q:P_E\). Therefore
\[
     \frac{\mathcal R'}{3V_E}
        =\left(\frac{1-2\lambda_*}{k_N}-5\right)x-1
        =\tfrac43\lambda_*+o(\lambda_*)>0 .                    \tag{7}
\]
This and the nonzero capacity derivative under common scaling
give rank two on the two ellipsoid parameter directions.

Use normal graphs over \(\partial E\) spanned by \(d\) and the
two smooth normal speeds just described. The scalar capacity
and trace maps are continuously differentiable there. One
justification is to extend the displacements to compactly
supported diffeomorphisms, pull the exterior Dirichlet problem
back to the fixed domain, and solve in the homogeneous energy
space after subtracting \(u_E\). Its bilinear form is
\[
    \int \nabla v\cdot
       [(\det D\varphi)(D\varphi)^{-1}(D\varphi)^{-\mathsf T}]
              \nabla w .
\]
It is a small smooth perturbation of the Dirichlet form, hence
the inverse is differentiable by the Neumann series.
The energy gives capacity, the volume uses the Jacobian,
and each \(P_{ij}\) is obtained by testing \(-\Delta u\)
against a compactly supported function equal to \(X_i X_j\)
near all the faces. For \(I\), differentiated \(L^2\) control
on bounded sets follows by the Sobolev inequality after
pullback. Outside a common sphere all solutions and derivatives
are harmonic with the \(O(r^{-3})\) bound from their trace
on that sphere. The trace and its derivatives there are
controlled by interior harmonic estimates, since the maps are
identity in this region. This bound is square integrable.
The fixed-exterior derivative is harmonic with trace \(g d\),
as follows by differentiating the zero variation of the
pulled-back boundary value. This argument can also be made
with smooth boundary estimates in the normal charts. The
fixed-coordinate difference quotient converges in \(L^2\)
over all space to the zero extension of that derivative,
because the swept layer has volume \(O(|s|)\) and pointwise
changes in the potential are \(O(|s|)\).

By the ordinary implicit function theorem, for small positive
\(\epsilon\) the normal graph with displacement
\(\epsilon d+o(\epsilon)\) in every fixed smooth norm can be
chosen with \(m_K=m_E\) and \(\mathcal R(K)=0\) exactly.
Indeed the two correction coefficients have zero first
derivative by tangency and (7). These graphs are strictly convex
by proximity for fixed \(N\) and have the two invariant factors
\(O(1)\times O(4)\). The strict angular order is stable here.
For example the inverse squared radius on rays is a smooth
function of \(\omega_1^2\in[0,1]\), with derivative
\(N^{-2}-1<0\) at the reference. The perturbed functions
converge in \(C^1\) in that variable by even smooth dependence
at both ends. This proves the preservation of order including
the axes.

## 5. Finite strict inequalities

Apply the stationary gap formula with the **reference ellipsoid**
as the stationary solid. For the exactly constrained graphs,
\[
 \begin{aligned}
 F(K)-F(E)&=\epsilon^2(A_f/2-\lambda D_f)+o(\epsilon^2),\\
 \int_K(1-u_E)&=\epsilon^2 A_+/2+o(\epsilon^2),\\
 \int(u_K-u_E)^2&=\epsilon^2 D_f+o(\epsilon^2).
 \end{aligned}
\]
For the first expansion the two face terms are
\(\int\psi_E\,d\mu_K\), with exterior second normal derivative
one at \(\partial E\), and \(\int_E(1-u_K)\). They respectively
give one half the positive and negative squared normal speeds
weighted by \(g\). The middle expansion integrates the linear
outward growth of \(1-u_E\) over the added layer. Therefore
\[
 \begin{split}
       \lim_{\epsilon\downarrow0}
           \frac{F(K)-F(E)}{\epsilon^2}
               &=A_f/2-\lambda D_f>0,\\
       \lim_{\epsilon\downarrow0}
           \frac{\mathcal B(K,E)}{\epsilon^2}
               &=\tfrac12(A_f+A_+)-2\lambda D_f<0 ,
 \end{split}
\]
by (4) and (6). The exact trace identity gives
\(F(L)=-3m_L C_L/5\) for \(L=E,K\), so the first strict sign
and (3) give \(0<C_K<C_E\) for small enough \(\epsilon\).
This proves (1). For fixed sufficiently large \(N\) the strict
signs in (3), (4), (7) persist when \(\lambda\) is decreased
slightly from the endpoint. The same construction works then
with \(Q\succ0\).

The argument concerns the proposed scalar relaxation only.
Requiring \(\psi_K\ge0\) globally in addition to both equalities
in (1) and the prescribed value of \(C_K\) is already much
stronger. In fact the integral of \(\psi_K\) against \(\mu_K\)
vanishes algebraically under the trace constraint, so global
nonnegativity implies \(\psi_K=0\) on the face, and then
throughout the solid by harmonicity. The perturbed conductors
have not been claimed to meet those conditions or the distinguished
vertical charge law of the physical lift.

## 6. Splitting the coincident transverse axes

The same obstruction holds for ordered ellipsoids with three
distinct representative axes, and with arbitrarily small smooth
ordered perturbations preserving reflections and rotation in the
last three coordinates. Here are details since the extra transverse
symmetry in the construction above could otherwise be restrictive.

Keep \(N\) fixed after (4) and replace the squared axes by
\((N^2,1+\eta,1,1,1)\). For small \(\eta>0\) choose the new
\(\lambda_*\), or a value sufficiently close to it from below.
The ellipsoid coefficients depend continuously on \(\eta\).
At the endpoint \(Q_1=0\), \(0<Q_2<Q_3=Q_4=Q_5\).
Indeed for \(s_i<s_j\) with \(Q_j\ge0\),
\[
     Q_i-Q_j=\frac{s_j-s_i}{2}
         \int_0^\infty \frac{A(t)(1-\lambda t/k)}
                                  {(s_i+t)(s_j+t)}\,dt>0 .
\]
Use strict positive covariance of the two decreasing functions
\(1-\lambda t/k\) and \(1/(s_i+t)\) under the weight
\(A(t)/(s_j+t)\). The order persists just below the endpoint.

Transport the smooth speeds of Section 4 by the diagonal
parametrization, and solve again for the two correction parameters.
The rank condition persists by continuity, with the same regularity
argument for the pulled-back Dirichlet forms. The derivative of
the corrected normal speed at \(\epsilon=0\), meaning the tangent
to the corrected path of solids, converges to \(d\) as
\(\eta\downarrow0\) at the endpoint. Consequently the two strict
quadratic signs in Section 5 persist for each sufficiently small
fixed \(\eta\), and subsequently for sufficiently small decreases
of \(\lambda\). The coefficients are continuous in the speed
by the fixed-domain exterior Dirichlet problem and the boundary
integrals, including the positive part. For each fixed \(\eta>0\)
the inverse squared radial function of the reference ellipsoid
has strict angular derivatives in the squared direction coordinates
for all pairs of unequal axes. Small smooth even deformations
preserve these signs up to coordinate planes by division of the
odd derivatives by their respective coordinates. The construction
may thus keep the full three-class order. It still does not impose
the vertical charge condition.

## 7. A nearby inward homothety repairs the local failure

This section addresses the principal's proposal to try other
homotheties of \(E\). It applies to any fixed nondegenerate
reference ellipsoid and any smooth normal deformation satisfying
the two scalar constraints exactly, irrespective of the prolate
asymptotics. Let
\[
 \psi_L=C_L+\tfrac12 X^{\mathsf T}QX-N_L+\lambda J_L,\quad
 J_L=-2(-\Delta)^{-1}u_L,\qquad
 \mathcal A_K(r)=r^{-3}\int\psi_K\,d\mu_{rE}
                  =\int_{\partial E}\psi_K(rX)\,d\mu_E(X).
\]
Then \(\mathcal A_K(1)=-\mathcal B(K,E)\) by expansion, using
\(\mathcal R(K)=0\) and the definition of \(C_K\).
For \(K=K_\epsilon\) approaching \(E\) with first normal speed
\(d\), put \(h=X\cdot\nu_E(X)>0\) on \(\partial E\).
For any fixed \(L>\max_{\partial E}|d|/h\), as
\(\epsilon\downarrow0\) one has
\[
 \boxed{\quad
  \mathcal A_K(1-L\epsilon)
       =-2\big[F(K)-F(E)\big]+o(\epsilon^2).
       \quad}                                                   \tag{8}
\]
Thus a single nearby inward scale detects every perturbation
with a strictly positive second variation along the path.
This includes all the counterexamples of Sections 3–6. The sign
of \(\mathcal A_K(1)\) alone can miss this obstruction.

For the proof, write \(X_K=X+\epsilon d\nu_E+o(\epsilon)\)
for the smooth normal parametrization. We use
\[
      \int_{\partial K} X\cdot\nabla\psi_K\,d\mu_K
                    =Q:P_K-3V_K+\lambda I_K=0 .                \tag{9}
\]
This follows by the homogeneity pairings of §7 in
[two contacts](two_contacts.md), which
need no stationarity. Specifically
\(\int X\cdot\nabla N_K\,d\mu_K=3V_K\) and
\(\int X\cdot\nabla J_K\,d\mu_K=I_K\).
For smooth perturbations the equilibrium density and first
field jets pulled back to the face converge smoothly to their
reference values. In particular \(\nabla\psi_K(X_K)=O(\epsilon)\)
and the pulled charge changes by \(O(\epsilon)\), so
\[
        \int_{\partial E} X\cdot\nabla\psi_K(X_K)\,d\mu_E
                                                  =O(\epsilon^2).
\]
These regularity estimates can be obtained on fixed smooth
normal charts by pulling back the equilibrium Dirichlet problem.
For the volume potentials, the gradient of \(N_K\) is a smooth
single layer with density \(\nu_K\), and \(J_K\) solves
\(\Delta J_K=2u_K\) globally with continuous Hölder source.
Their one-sided second jets vary continuously in these charts.
Alternatively, for (8) only \(o(1)\) convergence of the gradient
and \(O(\epsilon)\) variation of the charge and position in (9)
are necessary.

At the reference, \(D^2\psi_E=0\) on the inner side and
\(D^2\psi_E=\nu_E\otimes\nu_E\) on the exterior side of the face,
since clamping holds and \(\Delta\psi_E=1\) there from outside.
Consequently, uniformly for \(-L\le\tau\le0\),
\[
 \nabla\psi_K((1+\tau\epsilon)X)
   =\nabla\psi_K(X_K)+\epsilon(\tau h-d)_+\nu_E+o(\epsilon).
\]
For instance Taylor-expand the two smooth one-sided extensions
about \(X_K\). The sign is determined by the normal displacement
\(\epsilon(\tau h-d)+o(\epsilon)\), also giving the formula
when the first-order displacement vanishes. Integrate in the
radius and use (9). This gives
\[
 \mathcal A_K(1)-\mathcal A_K(1-L\epsilon)
  =\epsilon^2\int_{\partial E}h\int_{-L}^0
                 (\tau h-d)_+\,d\tau\,d\mu_E+o(\epsilon^2)
  =\frac{\epsilon^2}{2}\int_{\partial E}d_-^2\,d\mu_E+o(\epsilon^2).
\]
Combine this with the two second-order formulas of Section 5
to obtain (8). There is no assertion of a global lower bound
for the optimized inward comparison.

## 8. A different obstruction survives every centered homothety

The failure in §1 is local. Here is a separate, global family
that the remedy of §7 cannot detect. In addition to the equal
capacity, trace, and strict constant conditions in (1), the new
examples satisfy
\[
 \boxed{\qquad
 \int_{\mathbb S^4}\psi_K\bigl(r\sqrt{S+tI}\,\omega\bigr)\,d\omega>0
             \quad (0\le r<\infty,\ -1\le t<\infty).
       \qquad}                                                  \tag{10}
\]
Here \(S=\operatorname{diag}(N^2,b^2,1,1,1)\) and \(b=4\).
In particular every centered homothety of \(E\), every confocal
ellipsoid, and every homothety of every such ellipsoid passes
the necessary positivity test. At the focal degeneration \(t=-1\)
the measure here is the normalized confocal limiting charge up to
the fixed sphere-area factor. The \(r=0\) case says
\(\psi_K(0)>0\), so these trial conductors violate clamping.
As before there is no physical counterexample.

Write the five coordinates as \((x,y_1,y_2,y_3,y_4)\), with \(x\)
the long direction. For a fixed parameter \(a>1\) let \(T_a\)
denote the four-dimensional ellipsoid of semiaxes
\((a,1,1,1)\). Let \(q\) be a smooth even polynomial, strictly
concave on \([-1,1]\), with \(q(0)=1,\ q(\pm1)=0\).
Use the family
\[
 L_M=\{(x,y): |x|\le M,\ y\in\sqrt{q(x/M)}\,T_a\},\quad
 v_a=|T_a|=\pi^2 a/2,\quad
 k_a^{(4)}=\frac{a}{a+1},\quad m_a^{(4)}=2\pi^2(a+1),\quad
 c_a=\frac{(a+1)^2}{a} .
\]
We use \(k_a^{(4)}\) and \(m_a^{(4)}\) for the four-dimensional
confocal integral and capacity. For brevity let \(k_a,m_a\)
denote these numbers throughout §§8–11. Let \(H_j=\int_{-1}^1 q^j\).
We take \(q(z)=1-(1-\delta) z^{40}-\delta z^2\) with sufficiently
small fixed \(\delta>0\), so
\[
     \gamma=\frac{5H_2}{4H_1}-1>
                  \frac{b^2}{5(b^2-1)} .
                                                               \tag{11}
\]
Indeed at \(\delta=0\) the ratio \(H_2/H_1=80/81\).
The solids are smooth and strictly convex. Their defining
polynomial is \(1-q(x/M)+y_1^2/a^2+|y'|^2-1\).
The derivatives with respect to the squared coordinates are
strictly ordered in the required three classes for large \(M\),
since the first is \(O(M^{-2})\) on the solid and the others
are \(a^{-2},1,1,1\). These solids have all the coordinate
reflections and the last-three-coordinate rotational symmetry.

### 9. Elementary slender limits

For fixed \(a,q\), as \(M\to\infty\),
\[
 \begin{aligned}
  V_{L_M}&=M v_a H_2,&
  m_{L_M}&=M(m_a H_1+o(1)),\\
  (P_{L_M})_{y_i y_i}&=M(m_a e_i H_2/4+o(1)),&
  I_{L_M}/V_{L_M}&=(c_a+o(1))\log M ,
 \end{aligned}                                                 \tag{12}
\]
where \(e_i=(a^2,1,1,1)_i\). Uniformly for \(z\) in compact
subintervals of \((-1,1)\) and \(y\) bounded,
\[
 \begin{aligned}
     -N_{L_M}(Mz,y)&\longrightarrow U_{\sqrt{q(z)}\,T_a}^{(4)}(y),\\
     -J_{L_M}(Mz,y)/\log M&\longrightarrow (a+1)q(z)/2 .
 \end{aligned}                                                 \tag{13}
\]
Here \(U_D^{(4)}=(-\Delta_4)^{-1}\chi_D\). On all of space
\(0<-J_{L_M}\le C(1+\log M)\).

We supply details since replacing the charge by a cross-sectional
one without a limit argument could alter the trace in this test.
Denote by \(G_n(X)=|X|^{2-n}/((n-2)|\mathbb S^{n-1}|)\) the
positive fundamental solution. In four dimensions
\[
 A_a^{(4)}(t)=\frac{a}{\sqrt{a^2+t}(1+t)^{3/2}},\qquad
 \tfrac12\int_0^\infty A_a^{(4)}(t)\,dt=\frac{a}{a+1}.
\]
The integral follows by differentiating
\(\sqrt{(a^2+t)/(1+t)}\). The interior potential is
\[
 U_{T_a}^{(4)}(y)=\tfrac12(k_a-y^\top B_a y),\qquad
 B_{a,1}=(1+a)^{-2},\quad B_{a,i}=(1-B_{a,1})/3\quad(i>1),
                                                               \tag{14}
\]
with diagonal matrix \(B_a\). The first coefficient follows
by differentiating \(k_a\) in \(a\), using
\(\partial_a k_a=k_a/a-a B_{a,1}\). The confocal formula
for \(U_{T_a}^{(4)}\) has integrand
\(A_a^{(4)}(t)(1-\sum y_i^2/(e_i+t))/4\), beginning at zero
inside and at the positive confocal parameter outside.
This also verifies (14) directly by taking the Laplacian,
matching first jets and using decay. In particular
\[
       R_a(y)= U_{T_a}^{(4)}(y)-\tfrac12(k_a-y^\top B_a y)
\]
is nonnegative everywhere, strictly positive outside \(T_a\).
The corresponding equilibrium solution has integrand
\(A_a^{(4)}/(2k_a)\) with the same lower limit. Thus its
charge is the uniform spherical pushforward of total mass
\(|\mathbb S^3|a/k_a=m_a\).

Write \(\mu_M=\mu_{L_M}\). On any unit axial slab the mass
of \(\mu_M\) is bounded uniformly in \(M\), since its support
has bounded transverse radius and \(G_5*\mu_M\le1\).
Translate any sequence of points \(x=M z_M\) to axial zero,
where \(z_M\to z\in(-1,1)\). The translated potentials converge
locally uniformly to the equilibrium potential of the infinite
cylinder \(\mathbb R\times\sqrt{q(z)}T_a\). In fact each compact
interior region eventually has value one, and every compact
exterior region admits harmonic subsequential limits. At boundary
points use equilibrium potentials of fixed balls strictly inside
the limiting cylinder and approaching an interior tangent ball,
which gives continuity with value one, also along any converging
sequence of observation points. Uniform slab bounds give uniform
decay \(O(|y|^{-2})\) for \(|y|\ge2a+1\) by summing \(G_5\).
The only bounded harmonic exterior limit with these boundary
values and transverse decay is the transverse equilibrium
potential. For uniqueness, a positive supremum of a difference
is approached at bounded \(y\), away from the cylindrical face
by the uniform ball comparison. Translate in the axial direction
and pass to a harmonic limit attaining that maximum, which is
impossible by transverse decay and the strong maximum principle.
The same argument handles the negative infimum.

Taking distributional Laplacians proves local weak convergence
of the translated measures to axial Lebesgue measure times the
four-dimensional equilibrium charge. In particular on each
unit axial interval starting at \(Mz\), the mass is
\(m_a q(z)+o(1)\) and the transverse second moments are
\(m_a e_i q(z)^2/4+o(1)\), uniformly on compact subintervals
by the sequence argument. The two end intervals of relative
length \(\eta\) contribute \(O(\eta M+1)\) by the slab bound.
Summing over slabs and then letting \(\eta\downarrow0\) gives
the mass and moment limits in (12).

The first limit of (13) follows from the volume kernel by
local convergence, local integrability and the summable axial
tail, using \(\int_{\mathbb R}G_5(x,y)\,dx=G_4(y)\).
For the other limit use
\[
      -J_{L_M}(X)=\frac1{3|\mathbb S^4|}
                        \int |X-Y|^{-1}\,d\mu_M(Y).
\]
The part with axial difference at most one is bounded using
\(G_5*\mu_M\le1\) at distances below one and the slab bound
elsewhere. The remaining slabs sum to \(O(1+\log M)\) globally.
For bounded \(y\) at \(x=Mz\), the two ranges of axial
differences from one to \(\eta M\) contribute
\[
    [2m_a q(z)+O(\eta)+o(1)]\log M+O_\eta(1)
\]
to the inverse-distance integral. This uses the uniform
unit-slab mass limit and the summable \(O(j^{-2})\) kernel
error in replacing the inverse distance by \(1/j\) on slab \(j\).
Larger differences cost \(O_\eta(1)\). This proves (13) since
\(2m_a/(3|\mathbb S^4|)=(a+1)/2\).
Finally \(-\int J_{L_M}\,d\mu_M=2I_{L_M}\), so applying
the uniform limit away from the ends, then the global bound
on the ends, gives \(I_{L_M}\sim (a+1)m_a M H_2\log M/4\).
This is (12).

### 10. Exact tuning of the trace and the capacity

Take \(E=E_N\) of squared axes \(S\) as in §8, and initially
\(\lambda=\lambda_*(E)\). By the same monotone ratio as in §2,
the first axis gives the endpoint and \(Q_1=0\). Write
\(Q_y\) for the transverse four entries. Directly,
\[
 \begin{aligned}
 k_E&=k_b+O(N^{-2}\log N),&
 Q_y&= B_b+O(\lambda),&
 \lambda_*&\sim (c_b\log N)^{-1},\\
 \frac{Q:P_E}{V_E}&=2-c_b\lambda+o(\lambda),&
 C_E&\sim k_b c_b\lambda/2>0 .
 \end{aligned}                                                 \tag{15}
\]
Indeed \(A_E=A_b^{(4)}(1+t/N^2)^{-1/2}\), with
\(A_b^{(4)}\sim b/t^2\), so \(N^2 B_{E,1}=k_b+o(1)\) while
\(N^2(1-t_{E,1})\sim b\log N/k_b\). The transverse \(B\)
converge with the same error bound as \(k_E\). Also
\[
   \sum e_i(b) B_{b,i}=2k_b,\qquad
   \sum e_i(b)(1-e_i(b) B_{b,i}/k_b)=b+1=c_b k_b ,
\]
where \(e(b)=(b^2,1,1,1)\). This proves (15) by the trace
identity on \(E\).

Fix \(1<a<b\), sufficiently close to \(b\) as chosen below.
Define
\[
   \Delta_a=\frac1{(a+1)^2}-\frac1{(b+1)^2}>0,\qquad
   d_a=\frac{(a^2-1)\Delta_a}{k_a}>0,\qquad
   p_0=(1+d_a)c_b/c_a>1 .
\]
At \(M=N^p\), for fixed \(p>1\), (12) gives
\[
 \frac{Q:P_{L_M}}{V_{L_M}}=\frac{\sum e_i(a)B_{b,i}}{k_a}+o(1)
                  =2-d_a+o(1),\qquad
 \frac{\lambda I_{L_M}}{V_{L_M}}=p\,c_a/c_b+o(1).
\]
Choose \(1<p_-<p_0<p_+\). The residual
\(\mathcal R(L_M)/V_{L_M}\) has opposite strict signs at
\(M=N^{p_-},N^{p_+}\). The terms vary continuously under
axial stretch. For instance, pull the equilibrium problem
back by the stretch to obtain continuous Dirichlet solutions
in the energy norm. The moments are continuous by testing
the distributional Laplacian against cutoff polynomials, and
\(I\) is continuous by local convergence and uniform far
decay on a bounded stretch interval. Thus choose \(M=M_N\)
between the endpoints with exact trace zero. The same limits
then give \(\lambda\log M\to (1+d_a)/c_a\). All of this works
with strict \(Q\succ0\) as well by choosing instead
\(\lambda=(1-N^{-4p_+})\lambda_*\). Then \(Q_1=N^{-4p_+}B_{E,1}\)
and the extra axial term is \(O(Q_1 M^2)=o(1)\) even at the
upper endpoint. Formula (15) also persists.

Now set \(\rho=(m_E/m_{L_M})^{1/3}\) and \(K=\rho L_M\).
Under dilation, capacity has degree three, \(P,I,V\) have
degree five and \(\psi_{\rho L}(\rho X)=\rho^2\psi_L(X)\).
Consequently \(m_K=m_E,\ \mathcal R(K)=0\). In addition
\[
 C_{L_M}\longrightarrow
      \frac{5 d_a k_a}{8}\frac{H_2}{H_1}>0,\qquad
 \rho^2\asymp(N/M)^{2/3}=o(1/\log N).
\]
This gives \(0<C_K<C_E\). Even the two-contact comparison
of constants holds. The inner scale of \(E\) touching \(K\)
is at most \(\rho\) from a short axis, and the outer scale is
at least \(\rho M/N\) from the long axis. Their squares times
\(C_E\) thus lie strictly on opposite sides of \(C_K\) for
large enough \(N\).

### 11. Uniform positivity over the tests

Absorb \(\rho\) into the arbitrary scale in (10), so the solid
to be tested is now \(L_M\). Every testing point can be written
\[
 X=(R h_N(t)\omega_1,Y),\quad
 Y=R(b\omega_2,\sqrt\theta\,\omega_3,\sqrt\theta\,\omega_4,
                \sqrt\theta\,\omega_5),\quad
 h_N(t)=b\sqrt{\frac{N^2+t}{b^2+t}},\quad
 \theta=\frac{b^2(1+t)}{b^2+t}.
\]
Thus \(0\le\theta\le b^2,\ h_N=O(N)\), uniformly in \(t\ge-1\).
We can even let these two shape parameters vary independently
within those bounds. Use normalized spherical expectation
\(\mathbb E\) in this argument. For \(R\) large, \(Q_1\ge0\),
\(-N_{L_M}\ge0\), the uniform global bound in (13), and
\(Q_y\to B_b\succ0\) show that
\(\mathbb E\psi_{L_M}(X)\ge c R^2-C>0\) uniformly in \(t,N\).
It suffices to treat bounded \(R\). Then \(x/M\to0\)
uniformly, and (13)–(15) give
\[
 \begin{aligned}
   \mathbb E\psi_{L_M}(X)
   &=\frac{k_a d_a\gamma}{2}
            +\tfrac12\mathbb E[Y^\top(B_b-B_a)Y]
            +\mathbb E R_a(Y)+o(1)\\
   &=\frac{k_a d_a\gamma}{2}
            -\frac{\Delta_a(b^2-\theta)R^2}{10}
            +\mathbb E R_a(Y)+o(1).                          \tag{16}
 \end{aligned}
\]
In the first line the term \(\lambda J_{L_M}\) tends to
\(-(1+d_a)k_a/2\) by (13), and the axial quadratic
vanishes uniformly in the limit.

To fix \(a\), choose \(R_0>1\) so close to one that
\(b^2R_0^2<5\gamma(b^2-1)\) by (11). For all \(a<b\) close
enough to \(b\), the first two terms in (16) have strictly
positive sum for \(0\le R\le R_0\), since
\(k_a d_a=(a^2-1)\Delta_a\). For \(R>R_0\), the last main
term admits a positive lower bound of order \(R^2\), uniformly
in \(\theta\) and in \(a\) near \(b\). Indeed on the fixed
spherical cap \(|\omega_2|\ge(1+1/R_0)/2\), one has
\(|Y_1|/a\ge (R_0+1)/2>1\). For bounded \(R\ge R_0\)
the desired bound on that cap follows from continuity and
strict exterior positivity of \(R_a\). For unbounded \(R\)
it follows from (14), positivity of \(U_{T_a}^{(4)}\), and
uniform positive definiteness of \(B_a\). As
\(\Delta_a\to0\), this cap contribution dominates the negative
term for \(a\) close enough to \(b\). Fix such an \(a<b\)
before taking \(N\to\infty\). This proves (10), including strict
positivity at \(r=0\).

The family does have a detectable sign defect. For example in
the normalization of (16), choose \(x=0\) and \(y=(a,0,0,0)\).
The limit of \(\psi_{L_M}\) there is
\(\Delta_a[(a^2-1)\gamma-a^2]/2<0\). Thus a measure which
concentrates more heavily on the second axis can reject it.
Positivity over all centered confocals and their homotheties
is genuinely weaker than global nonnegativity.

## 12. The trace-free quadrupole test also fails on trial conductors

Consider the separate [quadrupole proposal](five_dimensional_bridge.md),
§4, with \(p=\lambda_{\min}(P)\), \(D=5(P-p\,{\rm Id})/m\),
\(\nu=m(D^{1/2})_\#\operatorname{Unif}(\mathbb S^4)\), \(h=G_5*\nu\).
Its two coefficients and proposed upper test parameter are
\[
     A=p/2+V-\int_K h,\qquad B=p+2I-2\int uh,\qquad
     L(K)=(3V-p)/(I-2p).
\]
For the solids of §§8–11, for all sufficiently large \(N\),
\[
                    A-L(K)B< A-\lambda B<0 .                  \tag{17}
\]
Thus even using the actual \(\lambda\) supplied by the
pressure-matched comparison together with the trace identity
cannot repair this test on this trial class. A second choice
of \(a,q\) below gives \(A-L(K)B<0\) with the quadrupole
emitter strictly interior. No physical charge condition is used.

Here is a direct calculation. Use the normalization \(K=L_M\),
since \(A,B\) have degree five and \(L\) degree zero in scale.
In this section take any profile as in §8 and \(a>1\).
Extend \(q\) by zero off \([-1,1]\). By the same slab limits
as in (12),
\[
 \frac{p}{V}\to\frac1{k_a},\qquad
 M^{-2}D_{xx}\to l^2=\frac5{H_1}\int_{-1}^1 z^2 q(z)\,dz,\qquad
 D_{y_1 y_1}\to e^2=\frac{5(a^2-1)H_2}{4H_1} .
\]
All three remaining axes in \(D\) vanish exactly by symmetry
and the strict ordering of the other two moments at large \(M\).
The normalized emitter \(\nu/M\) in coordinates \((z=x/M,y)\)
therefore converges to the pushforward of \(m_a H_1\) times
probability area by
\(\omega\mapsto(l\omega_1,e\omega_2,0,0,0)\).
Its marginal in \(z\) has density \(m_a f(z)\), where
\[
          f(z)=\frac{3H_1}{4l}(1-z^2/l^2)_+,\qquad
          W=1-\frac{\int q f}{H_2}.
\]
If \(q\ne f\) then \(W>0\). To see this, let \(\bar f\)
be the quadratic expression before taking positive part.
The mass and second moment of \(q,f\) agree, so
\(\int q f\ge\int q\bar f=\int f\bar f=\int f^2\).
Hence \(H_2-\int q f\ge\int(q-f)^2>0\).

The volume limit of (13) also holds at and beyond the ends
with \(q=0\), by local volume convergence and the same kernel
bound. The \(J\) limit holds for \(|z|>1\) with limiting
coefficient zero by axial separation. The two exceptional
points \(z=\pm1\) have zero limiting emitter mass, and the
global bound in (13) permits dominated convergence on the
parametrizing sphere. By reciprocity,
\[
 \begin{split}
  \frac{\int uh}{V\log M}
     &=-\frac{\int J_K\,d\nu}{2V\log M}
                         \ \longrightarrow\ c_a(1-W),\\
  \frac{\int_K h}{V}
     &=\frac{\int (-N_K)\,d\nu}{V}
        \ \longrightarrow\
      2(1-W)-\frac{(a^2-1)B_{a,1}}{2k_a}+\mathfrak r .
 \end{split}
\]
Here \(\mathfrak r\ge0\) is the integral against the limiting
emitter, divided by \(v_a H_2\), of the remainder
\[
       U_{\sqrt{q(z)}T_a}^{(4)}(y)
          -\tfrac12(k_a q(z)-y^\top B_a y).
\]
For \(q(z)>0\) nonnegativity follows from (14) by scaling.
For \(q(z)=0\) this is \(y^\top B_a y/2\).
The displayed moment term uses
\(\int y_1^2\,d\nu=P_{y_1 y_1}-p\). Since
\((a^2-1)B_{a,1}=2k_a-1\), one obtains
\[
       A/V\to 2W-\mathfrak r,\qquad
       B/(V\log M)\to 2 c_a W,\qquad
       c_a L(K)\log M\to 2-1/a>1 .                            \tag{18}
\]
In particular for every \(a>1\) and nonparabolic \(q\) in this
class the scalar comparison in §4 of the quadrupole proposal
fails, since the limit of \((A-L(K)B)/V\) is
\(-2(1-1/a)W-\mathfrak r<0\). For the tuned family in §10,
\(c_a\lambda\log M\to1+d_a\), with \(0<d_a<1-1/a\)
by the explicit expression for \(\Delta_a\). This gives (17).

For a strictly internal emitter, take instead
\[
                 q(z)=(1-z^2)(1-\eta z^2),\quad 0<\eta<1/5 .
\]
This is strictly concave on the unit interval and its negative
counterpart, and \(l<1\) since the factor \(1-\eta z^2\)
strictly decreases the expectation of \(z^2\) under the weight
\(1-z^2\). At \(\eta=0\) one has \(l=1\). Choose \(a>1\)
so close to one that \(e^2/a^2<\min_{|z|\le l}q(z)\).
For all large \(M\) the full support of the quadrupole
measure is then strictly inside \(L_M\), and \(\mathfrak r=0\).
The negative sign in (18) persists. This variant can be tuned
to the trace and capacity constraints with any fixed \(b>a\)
as in §10, without invoking (11). The all-homothety assertion
of §11 is only claimed for its original profile.

## 13. A different exact defect for the full tensor virial

The previous counterexamples impose just the trace. There is
a related nonnegative discrepancy which sees the full clamped
gradient. Use the notation \(V=V_t,\ \mu=\mu_t,\ P=P_t,\ T=T(t)\)
of the Schur note,
on a regular level of \(u\), with \(T\) there given by the
Newtonian pair differences. Put
\[
 \mathcal S f=G_5*(f\mu),\quad
 \langle f,h\rangle=\int f h\,d\mu,\quad
 R_i=\langle X_i,\mathcal S X_i\rangle=tP_i-T_{ii},\qquad
 D=n/|\nabla u|,\quad b_i=V/P_i .
\]
The \(P_i\) are the diagonal entries in the fixed diagonalizing
frame of the second moments, the same at all levels. Define
\[
     e_i=D_i-b_i X_i,\qquad E_i=\langle e_i,\mathcal S e_i\rangle,
       \qquad \Gamma(t)=\sum R_i/P_i-3t .
\]
Then for arbitrary centered smooth solids in dimension five
with connected exterior,
\[
       \boxed{\quad
       \Gamma(t)=2t-\sum T_{ii}/P_i
                =2\int_0^t\frac{\sum E_i}{V_s}\,ds\ \ge0 .
       \quad}                                                   \tag{19}
\]
Equality at the top requires an ellipsoid. At a clamped solid
with diagonal \(Q\), \(\lambda>0\), one has the additional
exact relation
\[
 \boxed{\quad
            2\int_0^1\frac{\sum E_i}{V_t}\,dt
           =\sum_i\frac{E_i(1)}{V_1(b_i(1)+\lambda)} .
       \quad}                                                   \tag{20}
\]
Here \(E_i(1)=0\) for every distinguished direction satisfying
\(n_i/g=b_i X_i\), as in the three vertical directions of the
physical lift. Relation (20) uses the pointwise gradient law.
Showing a strict upper bound on the left by the right on the
pertinent class would suffice for exclusion.

Indeed set \(U_i=\langle D_i,\mathcal S X_i\rangle\). By the
mixed pairing of the Schur note, \(U_i=tV-W_{ii}\),
\(\sum\langle D_i,\mathcal S D_i\rangle=V\), and
\(T_{ii}'=4U_i-2tV\). Since \(P_i'=-2V\),
\[
 R_i'=P_i-4U_i,\qquad
 \Gamma'=2-4\sum U_i/P_i+2V\sum R_i/P_i^2
          =2\sum E_i/V .
\]
Here \(R_i/P_i\) lies in \([0,t]\) since the layer has constant
row sum \(t\) and is positive in energy. Thus \(\Gamma(0+)=0\).
Absolute continuity on interior level ranges follows from that
of \(P,T\). This proves (19). If the integral vanishes, positive
definiteness of the single layer forces \(D_i=b_i X_i\) at
almost every regular level. Consequently these levels are
centered ellipsoids, giving an ellipsoid by passage to the top.

For (20), work on the top level. There
\(\mathcal S D_i=\partial_i N_K\) by the divergence theorem
and \(\mathcal S X_i=X_i-\partial_i J_K\) by the Newtonian
commutator, so the clamped gradient says
\[
         \mathcal S (D_i+\lambda X_i)=(Q_i+\lambda)X_i .
\]
Since \(\langle e_i,X_i\rangle=0\), this implies
\(\langle e_i,\mathcal S X_i\rangle=-E_i/(b_i+\lambda)\),
and therefore
\[
    V-\sum b_i U_i
       =\sum\langle e_i,\mathcal S D_i\rangle
       =\lambda\sum E_i/(b_i+\lambda).
\]
On the other hand \(U_i=Q_iP_i+\lambda T_{ii}\), so by
\(\operatorname{tr}Q=1-2\lambda\),
\(1-\sum U_i/P_i=\lambda\Gamma(1)\). This gives (20).

The same tensor identity rejects the tuned family in §10.
In that normalization, \(T_{xx}/I\to1\) since the axial term
alone carries the logarithmic inverse-distance integral
(the transverse numerator is bounded at large separations).
Also \(U_x/V\to1\). Indeed
\[
 U_x=\int_{K}\int
       \frac{(x-x')^2}{|\mathbb S^4|\,|X-X'|^5}\,
                d\mu(X')\,dX,
\]
by the formula \(\mathcal S D_x=\partial_x N_K\) and
\(\nabla u=0\) in the interior. The integrand kernel is at
most \(3G_5\). For interior scaled points \((Mz,y)\) the
local translated charge limit of §9 applies, since the point
has positive distance from the support and the tails are
summable. The axial integral of the displayed kernel is \(G_4\)
as for \(G_5\), by integration by parts in the axial difference.
The limiting inner integral is thus one in the local interior.
Dominated convergence using \(3u\) proves the assertion.
Consequently \(Q_x P_x=U_x-\lambda T_{xx}\) would require
\(0\le1-(1+d_a)+o(1)\), which is impossible for \(a<b\).

## 14. Elimination of both the pressure and the inertia

Here is a sharper scalar proposal arising from §13. At the top
level write
\[
    A_{ij}=\langle D_i,\mathcal S D_j\rangle,\qquad
    U_{ij}=\langle D_i,\mathcal S X_j\rangle,\quad
    W=V\,{\rm Id}-U,\qquad R_{ij}=\langle X_i,\mathcal S X_j\rangle,
    \qquad T=P-R .
\]
These are all symmetric, with
\(\operatorname{tr}A=V,\ \operatorname{tr}U=3V,\
\operatorname{tr}W=2V,\ \operatorname{tr}T=I\).
In particular, for \(\mathcal P\) the Fourier multiplier
\(\xi\xi^\top/|\xi|^2\),
\[
       A=\int\chi_K\,\mathcal P\chi_K,\qquad
       W=2\int\chi_K\,\mathcal P u,\qquad
       T=I\,{\rm Id}-4\int u\,\mathcal P u.
\]
The first follows from
\(D_i\mu=-\partial_i\chi_K\) and Plancherel, and the latter
two from the Schur identities.

For these formulas assume the ordered reflection setting, so all
the matrices are diagonal in the same frame, and omit doubled
indices. The following reduction is exact:
\[
 \boxed{
 \begin{aligned}
    \mathcal F_\sharp
       &:= T:A+\operatorname{tr}(W^2)-2V^2
        =\sum_i(T_i A_i-U_i W_i)\\
       &=\sum_i\left[T_i E_i+\langle e_i,\mathcal S X_i\rangle^2\right]
                                                     -V^2\Gamma(1) .
 \end{aligned}}                                                \tag{21}
\]
Indeed \(\sum U_i W_i=2V^2-\operatorname{tr}(W^2)\). In one
coordinate suppress the index. Since
\[
 R=P-T,\quad b=V/P,\quad E=A-2b U+b^2 R,\quad
 d=\langle e,\mathcal S X\rangle=U-bR,
\]
one obtains
\[
 T E+d^2
  = T A+U^2-2V U+V^2 R/P
  = T A-U W -V d .
\]
Summing uses \(\sum d=3V-V\sum R_i/P_i=-V\Gamma(1)\).

At a clamped solid, use \(d_i=-E_i/(b_i+\lambda)\)
and \(U_i=Q_iP_i+\lambda T_i\) from §13. They give
\[
      (b_i+\lambda)T_i=V-P_i Q_i-E_i/(b_i+\lambda).
\]
Together with (20), (21) gives the negative sign
\[
   \boxed{\qquad
     \mathcal F_\sharp
        =-\sum_i\frac{Q_i P_i E_i}{b_i+\lambda}\ \le0
                  \quad\text{when }Q\succeq0 .
          \qquad}                                             \tag{22}
\]
Thus the proposed **strict inequality**
\[
                 T:A+\operatorname{tr}(W^2)>2V^2              \tag{23}
\]
on the pertinent nonellipsoids suffices. It contains neither the
candidate load nor a choice of comparison ellipsoid. Every
ellipsoid attains equality by \(e_i=0\). The clamped energy
relations used here are also the top-face identities in the
[earlier physical calculation](schur_estimate.md) §4
and in [the tensor bound](tensor_bound.md).
The new step in (21)–(22) is the cancellation removing both the
unknown load and the capacitary covariance. The level identity
(19) gives the alternative form
\[
 \frac{\mathcal F_\sharp}{V^2}
   =\sum_i\frac{T_i E_i+d_i^2}{V^2}
      -2\int_0^1\frac{\sum_i E_i(t)}{V_t}\,dt .
\]
A sufficient condition, possibly stronger than needed, is
strict positivity of the right side after omitting \(d_i^2\).
The subsequent dipole proof establishes (23) itself. The
version omitting \(d_i^2\) is not used.

There is also a direct interpretation via the physical
projection error. For the vector fields
\(p=\nabla\Delta^{-1}\chi_K,\ v=\nabla\Delta^{-1}u\)
and Dirichlet norm \(\|\cdot\|_{\dot H^1}\), one has
\[
 \mathcal F_\sharp=V(I-2V)
              -4\sum_i A_i\min_{\alpha\in\mathbb R}
                         \|v_i-\alpha p_i\|_{\dot H^1}^2 .
\]
This is immediate by Plancherel, with the minimizing coefficient
\(W_i/(2A_i)\) since \(A_i>0\). Replacing \(\chi_K\) by a
general function in the Fourier forms loses substantial
information. In particular the quadratic inequality
\[
  T:\int f\mathcal P f+
       4\left\|\int f\mathcal P u\right\|_{\rm Frob}^2
                             \ge2\left(\int fu\right)^2
\]
fails at \(f=u\), where the left side equals
\(\operatorname{tr}[(I\,{\rm Id}-T)(T+I\,{\rm Id}-T)]/4=I^2\)
after using \(\operatorname{tr}T=I\).
