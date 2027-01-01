# Which weighted cubic Jacobians can be divergences?

1 January 2027. A local exactness theorem. Use
\(\Xi=(P,Q)\) in the eight target coordinates of
[the scalar Jacobian](../cubic/mixed.md). Equivalently
\(P=\nabla N_e,\ Q=2D^2 K\), with
\(\operatorname{tr}Q=2P_e\) outside. Here \(P_e=e\cdot P\).
The equations for the local fields are \(N=\Delta H,\ \Delta^2H=0\)
and \(K=H_{ee}-cN\). The exterior of any inclusion satisfies
these equations. No statement about a sign along actual physical
solutions follows from a test on arbitrary local jets.

**Theorem.** A smooth three-form \(\gamma\) on the eight-dimensional
target has a pullback \(\Xi^*\gamma\) which is a local divergence
in physical space for every such H, using arbitrary smooth finite
jets and allowing explicit x dependence in the current, if and
only if \(d\gamma=0\) locally. In particular \(f(\Xi){\cal R}\)
has this property only when f is locally constant.

Closedness suffices by the local Poincaré lemma, identifying
divergence with the differential of a two-form. For necessity
use the [four-wave argument](../cubic/waves.md) with powers
\(\lambda^{-4}\) on the four biharmonic inputs. Write
\[
 M(p)=\big(p^2(e\cdot p)p,\quad 2((e\cdot p)^2-cp^2)pp^t\big).
\]
Over the same nilpotent algebra \(p^4=(p^2)^2=0\) in the scalar
length sense. Each variation of \(\Xi\) has symbol \(M(p)\).
Each variation of \(d\Xi\) has symbol \(\lambda M(p)\otimes p\).
Differentiate the asserted identity in all four directions, remove
the common exponential and apply the operator \({\cal E}_\lambda\).
At the largest possible power \(\lambda^3\), only the value at
total frequency zero enters. Three variations hit the three
differentials and one hits the coefficients of \(\gamma\).
The determinants of the three remaining wavevectors for each
omitted index i differ by alternating signs because the four sum
to zero. They are units in the algebra since every three of the
initial directions form a basis. Thus the resulting alternating
sum is precisely
\[
                  d\gamma[M(p_1),M(p_2),M(p_3),M(p_4)]=0 .
\]
Cancel the four scalar fourth powers from \(p_i=a_i(d_i+
\epsilon_i b_i)\). The pure Q components on null rays span all
trace-free symmetric matrices. At first order in \(\epsilon_i\)
the P slot is \((e\cdot d_i)d_i\), spanning three-space. Successive
mixed coefficients therefore eliminate all blocks of \(d\gamma\)
as in the proof for fifth-order tensors. This proves closedness.

For \(\gamma=f\omega\), (2) of [mixed.md](../cubic/mixed.md)
has zero kernel for wedge multiplication by a one-form. Indeed
use independent coordinates \(p_-,p_0,p_+,b_{-2},b_{-1},
T,b_1,b_2\). Any two of the four terms of \(\omega\) have at most
one differential in common. Hence the nonzero four-fold basis
monomials obtained by wedging each with a coordinate differential
cannot cancel between terms. Every differential is absent from
at least one term. Thus \(df\wedge\omega=0\) implies \(df=0\).

## The search which led to the argument

Symbol code (working reference not included: research/20270101_principal/flux/symbol.py) and output (working reference not included: research/20270101_principal/flux/symbol.log) use the
equations \(\Delta F=0,\ \Delta L=2F_e\) for \(F=N_e,L=2K\)
and spin coordinates. They identify 44 quadratic currents on
\((D^2F,D^3L)\) with no derivative of the next order in their
divergence. The linear systems sought a divergence for a homogeneous
weight in \(\Xi\) times the scalar, using coefficients one degree
higher in \(\Xi\) on those currents. No nonconstant weights
appeared through degree three modulo 1009. The proof above is
independent of the search, removes the order limit, and proves the
result over the reals. It does not rule out a nonlocal flux or a
new constraint using the physical inclusion.
