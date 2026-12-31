> **Release v0.3.0 note.** Internal note: stationary tensor bound.
>
> Provenance: see [SOURCES.md](../SOURCES.md). Companion notes retain the original notation: where a note writes `J` for the volume second moment matrix, the v0.3.0 summary writes `M`.

# A sharp upper bound on the pressure from all five directions

30 December 2026. This uses the [full tensor calculation](finite_parameter_pencil.md)
§13, the Schur comparison, and
[the quadrupole comparison](five_dimensional_bridge.md). The scalar bound (4)
there is too weak on arbitrary conductors, including some smooth
ordered ones. This note gives a genuinely different bound. It is
sharp on every ellipsoid with at most three distinct axes.

## 1. All adjacent pairs

Use the notation of the quadrupole note, including the normalization
to potential one at the top. Let \(P_i\) be the eigenvalues of the
capacitary second moment, with multiplicities, in an eigenbasis.
Write \(T_i=T_{ii}\) from the Schur calculation and \(Q_i=Q_{ii}\)
in that basis. Assume the clamped condition with
\(Q\succeq0,\lambda>0\) in dimension five, without any reference
ellipsoid. The bounds to follow are necessary conditions,
including when Q is merely semidefinite.

Let l and r be two nonnegative real numbers with
\((P_i-l)(P_i-r)\ge0\) for every i. For example two neighbors
in the ordered list, or the same value twice, suffice. Then
\[
 \boxed{\quad
  \sum P_i-I-3(l+r)+lr/V\ \ge\
             \lambda\sum_i\frac{(P_i-l)(P_i-r)}{V+\lambda P_i}.
       \quad}                                                \tag{1}
\]
For a nonellipsoid this is strict. In particular each pair with
a nonzero product in at least one coordinate gives a monotone
one-variable test. The strongest bound used here is the minimum
of (4) of the quadrupole note and the upper bounds from every
adjacent pair. Denote this minimum by \(L_T\). There is no
claim that an equality case exists if the data are arbitrary.

To see this let \(D_i=n_i/g,\ b_i=V/P_i,\ e_i=D_i-b_iX_i\).
Write \(\mathcal S f=G*(f\mu)\), with the kernel of the quadrupole
note, and \(\langle\cdot,\cdot\rangle\) for the charge pairing.
Set \(E_i=\langle e_i,\mathcal S e_i\rangle\). The clamped
gradient, by the two kernel derivatives, gives on the face
\[
                 \mathcal S(D_i+\lambda X_i)=((Q+\lambda I_d)X)_i .
\]
Here \(I_d\) denotes the identity matrix. The potential is C¹ across
the face. The mixed moment \(\langle e_i,X_j\rangle=0\) follows
by the divergence theorem for every j. Also
\(T_i=P_i-\langle X_i,\mathcal S X_i\rangle\).
Testing against \(e_i\) and \(X_i\), respectively, gives
\[
 \langle e_i,\mathcal S X_i\rangle=-E_i/(b_i+\lambda),
 \qquad T_i=\frac{V-P_i Q_i}{b_i+\lambda}
                              -\frac{E_i}{(b_i+\lambda)^2}.     \tag{2}
\]
One of the \(E_i\) is positive for any nonellipsoid. Otherwise
the positive layer form gives affine normalized normals and
the equality argument of the Schur note applies.

Use \(\sum T_i=I\), and in the sum of (2) subtract the
linear function
\[
 L(x)=\frac{[V(l+r)+\lambda lr]x-Vlr}{(V+\lambda l)(V+\lambda r)}
 \quad\text{from}\quad f(x)=\frac{x^2}{V+\lambda x}.
\]
Initially take \(l,r\ge0\). Since
\(f(x)-L(x)=V^2(x-l)(x-r)/[(V+\lambda x)(V+\lambda l)(V+\lambda r)]\),
the known sums \(\sum Q_i=1-2\lambda,\ \sum Q_i P_i=3V-\lambda I\)
give the following exact expression for the left minus right
in (1):
\[
       \sum_i Q_i\frac{(P_i-l)(P_i-r)}{V+\lambda P_i}
       +\frac{(V+\lambda l)(V+\lambda r)}{V^2}
                                       \sum_i\frac{E_i}{(b_i+\lambda)^2}.
                                                               \tag{3}
\]
One can also check the cancellation by using
\(\lambda(P_i-l)(P_i-r)/(V+\lambda P_i)\)
in each summand of (1). Thus require
\((V+\lambda l)(V+\lambda r)\ge0\) as well for (1), with
a strictly positive product for the strict conclusion.
In (1) and in every application below we use nonnegative l,r.
The polynomial version (3) remains an identity for arbitrary
l,r by continuation.

On a comparison ellipsoid,
\(Q_i=B_i-\lambda(1-t_i)\) in the notation of the contact note.
At \(\lambda=\min B_i/(1-t_i)\) a Q entry vanishes on a
longest axis. Indeed the ratio for squared axis s is
\(k\int F(u)/(u+s)\,du\big/\int u F(u)/(u+s)\,du\).
As s increases the normalized weight puts relatively more
mass at larger u. Thus for three distinct axes choose l,r to
be the other two moments. In (3) both terms vanish, with a
strictly increasing right hand side in (1). This proves
sharpness. For two distinct axes use the scalar bound, or
repeat the smaller moment. On a sphere use \(\lambda\le1/2\).

## 2. Relation to the level velocity deficit

Write \(P_i(t)=P_i+s(t)\), \(s(t)=2\int_t^1 V_v\,dv\),
\(l_t=l+s(t),\ r_t=r+s(t)\).
Using the notation in the orthogonal increments
put
\(\mathcal D(t)=(1/V_t)'-\sum 1/P_i(t)\ge0\).
The left side of (1) is exactly
\[
        \int_0^1\left[\sum_i\frac{(P_i-l)(P_i-r)}{P_i(t)}
                                +l_t r_t\mathcal D(t)\right]dt. \tag{4}
\]
Indeed differentiate
\(t\sum P_i(t)-I_t-3t(l_t+r_t)+l_t r_t/V_t\);
the \(tV_t\) terms cancel since there are five coordinates.
The remaining first derivative before expanding \(\mathcal D\)
is \(\sum P_i(t)-5(l_t+r_t)+l_t r_t(1/V_t)'\).
All terms in the primitive vanish at zero by the monopole estimates.

For perspective, suppose Q and P are simultaneously diagonal.
Let \(Z_i\) be the minimum Dirichlet extension of the coordinate,
\(C_i=\|\nabla Z_i\|_2^2\). Then
\(Q_i+\lambda=(V+\lambda P_i)/C_i\), by the jump of
\(\mathcal S(D_i+\lambda X_i)\) and the moment integral
against \(X_i\). Put \(L_i=C_i^{-1}-\int_0^1dt/P_i(t)\ge0\),
as follows also by minimizing on trials \(X_i f(u)\) with
\(f(0)=0,\ f(1)=1\). Combining (3) and (4) yields
\[
 \int_0^1 l_t r_t\mathcal D(t)\,dt
   =\sum_i(P_i-l)(P_i-r)L_i+
      \frac{(V+\lambda l)(V+\lambda r)}{V^2}
                                    \sum_i\frac{E_i}{(b_i+\lambda)^2}.
                                                               \tag{5}
\]
Thus two of the coefficients in (5) carry the signed moment
identities from the older projection proof, with
\(\gamma=1/\lambda\); the constant coefficient at \(l=r=0\)
isolates a sum of physical surface errors. The new use is to
eliminate unknown pressure entries by secant bounds, including
in the finite comparison. The identity is not an additional
independent moment sequence.

## 3. Interpretation of the numerical test

At regular nonellipsoidal data in the pressure sector
\(H(1)-L_T B\le0\) is necessary, where
\(B=2\int_0^1 H(t)\,dt\). At the top level the preceding
inequality follows from (3) of the quadrupole note and \(B\ge0\).
The stored objective is that difference times \(Z/V^2\), with
\(Z=I-2p\), positive in the admissible nonspherical case. The
earlier scalar expression \((H Z-BZ'/2)/V^2\) is kept separately.
An input violating \(p<3V\) or (1) at zero cannot be tested as a
possible nonellipsoid by interpreting the clipped numerical
upper bound as a physical load.

## 4. Limit of the bound

The bound (1) is necessary. A strict lower bound
\(H(1)>L_T B\) fails on trial bodies even with angular order by
[the axial extension test](five_dimensional_obstruction.md) §§2–4 and 7.
The calculation does not impose (2) pointwise or the first-law
normal relation. Thus a negative computational margin is a
diagnostic of what data the comparison loses. It is not evidence
by itself for a solution of the elastic problem.
