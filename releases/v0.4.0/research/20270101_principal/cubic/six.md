# A six-degree test using only two fixed probes

1 January 2027. This strengthens the exterior cubic reduction (working reference not included: research/20270101_principal/cubic.md).
The calculation in sextic.py (working reference not included: research/20270101_principal/cubic/sextic.py) suggested a spin-three
relation of degree six with nonzero first variation. The proof here
uses ordinary Cartesian tensors and does not depend on a modular rank.

Keep the assumptions of that note. For a symmetric trace-free cubic
C set \(B_{ij}=C_{ikl} C_{jkl},\ v_i=C_{ijk}B_{jk}\). For a fixed
vector b use the scalar
\[
   \mathcal T_C(b)=
    [Bb,v,C(b,b)]+[b,(2B-(\operatorname{tr}B)I)v,C(b,b)] ,       \tag{1}
\]
where brackets are determinants of columns and the two contracted
slots leave a vector.

**Criterion.** Fix any two nonparallel nonzero probes b and d.
Suppose there are arbitrarily large radii R on which
\(\mathcal T_{D^3N(R\theta)}(b)\) has a weakly constant sign
over the whole unit sphere of \(\theta\), and likewise for d.
The two sets of radii and the choices of signs need not agree.
Then \(\Omega\) is an ellipsoid. The converse holds with zero
on the entire exterior. The material axis e can be either probe.
The signs are unproved under the original two laws alone.

## 1. The polynomial vanishes on all cubics with a zero plane

In an orthonormal frame with the normal as third axis the only
possibly nonzero entries of such a harmonic cubic, after rotating
the first two axes, are, up to permutations,
\[
      C_{113}=a,\quad C_{223}=b_0,\quad C_{333}=-a-b_0.
\]
Indeed the trace and the restriction kill all terms with an odd
number of tangent slots. Then
\[
 B=\operatorname{diag}(2a^2,2b_0^2,2(a^2+ab_0+b_0^2)),\qquad
 v=-4ab_0(a+b_0)e_3.
\]
At a test vector \((x,y,z)\) the first determinant equals
\(16 a^2 b_0^2(a-b_0)(a+b_0)xyz\), the second its negative.
This includes rank degeneracies.

## 2. Differential at the far monopole

Normalize first to the cubic \(C_0\) with \(a=b_0=1\) and
third axis n. For a general harmonic cubic perturbation D write E
for the trace-free part of the restriction of D to \(n^\perp\),
extended with zero normal slots. Then
\[
             d\mathcal T_{C_0}D (working reference not included: research/20270101_principal/cubic/b)
                         =-32[b,n,E(b,b)].                    \tag{2}
\]
To check, first take a purely planar trace-free perturbation E.
It gives zero variations of B and v by contraction with \(C_0\).
Use \(B=2I+4nn^\top,\ v=-8n\) in (1). All other perturbations
are tangent to the zero-plane family. With the plane fixed, a
symmetric two-by-two matrix of variations in the two tangent slots
gives three dimensions. Turning the plane gives both possible
planar trace parts, since on \(n^\perp\) the variation of
\(3(n\cdot y)|y|^2-5(n\cdot y)^3\) is
\(3(\dot n\cdot y)|y|^2\). These five variations span the kernel
of the map to the two entries of E. The calculation scales by
the fifth power of the nonzero monopole coefficient.

## 3. Why sign on spheres is sufficient

Use the equal-volume, equal-quadrupole ellipsoid E of
the cubic note (working reference not included: research/20270101_principal/cubic.md). Retain the notation E for that
body in this section. Suppose \(P_l,\ l\ge3\), is the first
unmatched multipole. Then, up to a common nonzero constant,
the uniform limit on the sphere of
\(R^{24+l}\mathcal T_{D^3N(R\theta)}(b)\) is
\[
            G_b(\theta)=[b,\theta,E_l(\theta)(b,b)] ,
\]
where \(E_l(\theta)\) denotes the planar trace-free part at
\(\theta\) of the cubic
\(D^3(|X|^{-2l-1}P_l(X))|_{\theta}\).
Indeed the ellipsoid contribution in (1) vanishes exactly.
Take the first variation of the remaining difference by (2).

The mean of \(G_b\) is zero. Average \(P_l\) over rotations
fixing b. By covariance and linearity this leaves the spherical
mean unchanged. The averaged polynomial is axisymmetric, so
reflection in the plane of b and \(\theta\) fixes the evaluated
vector \(E_l(\theta)(b,b)\) and the determinant vanishes. This
argument works also on every latitude about b. A continuous
function with zero mean and one weak sign vanishes. Passing to
a subsequence of one sign in the hypothesis now gives \(G_b=0\)
and similarly \(G_d=0\).

For generic \(\theta\), the projections of b and d on
\(\theta^\perp\) are nonzero and their mutual angle is not a
multiple of \(\pi/3\). Indeed the vanishing of
\[
 [\theta,b,d]\big(3(b_T\cdot d_T)^2-[\theta,b,d]^2\big)
\]
is a proper analytic condition. Approach a direction in the
plane of b and d parallel to neither. The second factor stays
nonzero while the first becomes nonzero just off that plane.
For a planar trace-free cubic the scalar in (2), divided by the
cube of the projected length, is a linear combination of the
sine and cosine of three times the argument of the projection.
This follows by differentiating its restriction to the unit
circle in the tangent direction. Thus both real entries of
\(E_l(\theta)\) vanish on a dense set and hence everywhere.

The complex tangential test (2) of the cubic note (working reference not included: research/20270101_principal/cubic.md)
therefore applies, ruling out \(P_l\). Exterior equality of the
potentials gives equality of the bodies by §4 there.

## 4. Check on the other side of the boundary

In any body satisfying the first law the interior cubic already
has zero contraction with the material axis. Its remaining
entries give a harmonic cubic in the horizontal plane, which
has real linear factors. Thus (1) vanishes in the body. There
is no assertion of continuity or continuation of (1) across the
material interface. That missing step is substantial.
