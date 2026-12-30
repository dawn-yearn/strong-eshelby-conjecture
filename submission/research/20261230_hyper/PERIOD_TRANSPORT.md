# An estimate for transported compact periods at a normal crossing fiber

30 December 2026. The issue is the growth of derivatives
of a transported cycle, since an arbitrary bounded vector
field lifting a logarithmic radial motion can cost a
negative power of the parameter. A family of smooth maps
of the cycle suffices. We need no one-parameter group of
ambient diffeomorphisms as we approach the singular fiber.

## 1. Setup

Take a proper holomorphic map $s:Z\to\Delta$ to a disk
from a smooth complex manifold. Suppose $s^{-1}(0)$
is a union of smooth divisors $D_i$, possibly with
multiplicities $m_i$, having simple normal crossings.
Assume also that an extra divisor $H$ has simple normal
crossings together with the $D_i$, with no common
components. In a neighborhood of the central fiber use
local coordinates
$$
          z_i,\ w_j,\ u_l,\qquad
          s=\prod z_i^{m_i}.
$$
Here the $z_i$ define the locally present vertical
divisors, the $w_j$ define the locally present
components of $H$, and the $u_l$ complete the
coordinates. A unit in the displayed equation can be
absorbed in one vertical coordinate after shrinking
the chart. Use finitely many such charts with nested
relatively compact subcharts covering the central fiber.

For all sufficiently small $s_0>0$, any fixed compact
smooth parametrized cycle in $\{s=s_0\}\setminus H$
has a smooth transport through $\{s=s_0e^{-\tau}\}
\setminus H,\ \tau\ge0$, satisfying the following
estimates on compact subcharts along the transported maps:

1. The images stay a fixed positive distance from $H$.
2. Pullbacks of $dz_i/z_i,\ dw_j/w_j,\ du_l$ have
   size $O(1+\tau)$ in any fixed smooth metric on the
   initial cycle. Constants may depend on that cycle and
   $s_0$.

The estimates hold for finite sums of such cycles and
for compact parametrized chains with matching faces, using
the same maps on the common boundaries.

## 2. The maps with weights fixed at the initial point

In each chart $\alpha$ and for each vertical index
$i$ present there, let $W_{\alpha i}$ be the real
vector field contracting $z_i$ at logarithmic speed
$1/m_i$ and fixing all the other complex coordinates.
It lifts $\dot s=-s$. On any overlapping relatively
compact chart its components measured in the logarithmic
coframe above have the following form:
$$
  (dz_j/z_j)(W_{\alpha i})=-\delta_{ij}/m_i+O(\rho_i),
 \qquad
  (dw_j/w_j)(W_{\alpha i}),\ du_l(W_{\alpha i})=O(\rho_i).
                                                               \tag{1}
$$
Here $\rho_i$ is the norm of the canonical section of
$D_i$ in a fixed smooth Hermitian metric. Every error
term has derivatives $O(\rho_i)$ in the real and
imaginary logarithmic frame, including the ordinary
directions belonging to the $u_l$. Indeed two defining
coordinates for a common component differ by a nonzero
smooth holomorphic factor. The action of the vector
field on its logarithm contains an undifferentiated
factor $z_i$ or its conjugate, and so do its
logarithmic derivatives. A component absent from a
chart has a defining section bounded away from zero
on compact subcharts, where the estimates follow
directly. The same argument gives
$$
       W_{\alpha i}\log\rho_j=-\delta_{ij}/m_i+O(\rho_i)
$$
for the global vertical norms where positive, and
$O(\rho_i)$ for logarithmic norms of horizontal
sections. The ordinary ambient norm of $W_{\alpha i}$
is also $O(\rho_i)$.

Choose a sufficiently small $\epsilon>0$ after fixing
the charts and all these bounds. At each **initial**
point $x$ choose smooth partition weights
$\lambda_{\alpha i}(x)\ge0$, summing to one, supported
in the smaller charts and where $\rho_i(x)<\epsilon$.
They exist on a neighborhood of every sufficiently small
nonzero fiber by compactness and the cover of the central
fiber. The support in the smaller chart leaves a fixed
positive margin to the boundary of the larger one.
For each initial point follow the equation
$$
      \dot y=\sum_{\alpha,i}\lambda_{\alpha i}(x)
                              W_{\alpha i}(y),\quad y(0)=x.
$$
Only active fields are used. One can extend them with
cutoffs outside the larger charts, preserving the
definition on the neighborhoods used below.

Put $\Lambda_i=\sum_\alpha\lambda_{\alpha i}(x)$,
$A=\sum_{\Lambda_i>0}\rho_i(y)$, and
$B=\sum_i\Lambda_i\rho_i(y)$. As long as all active
charts remain valid, (1) implies
$$
       \dot A\le -B/\max_i m_i+C A B,\qquad
       |\dot y|\le C B .
$$
The first sum is only over the fixed active indices.
Since $A(0)\le\epsilon$ times the number of vertical
divisors, it follows by choosing $\epsilon$ small
that $A$ stays small and $\int_0^\infty B\le C'A(0)$
on the interval of validity. The total displacement is
thus smaller than all prescribed chart margins, by a
further initial reduction of $\epsilon$. This closes
the estimate for every finite $\tau$, since vertical
coordinates remain nonzero for finite time and the
logarithmic norms of horizontal sections change by
at most $C\int B$. In particular a compact initial
cycle disjoint from $H$ stays uniformly away from it.

For the derivative estimate work on a neighborhood of
each initial point in one chart with margin containing
its whole trajectory. Use local logarithms of the
nonzero divisor coordinates, for which differentials
are unambiguous. The derivative of the right side of
the logarithmic equation with respect to the current
logarithmic coordinates has norm at most $C B$
by (1). The additional term from differentiating
the initial weights has bounded norm, since they are
fixed smooth functions and the logarithmic components
of the fields are bounded. The variation equation and
$\int B<\infty$ now give $O(1+\tau)$. A finite
cover of the compact initial cycle suffices. This
proves the stated estimates.

## 3. Consequence for a period

Suppose a multivalued holomorphic form of fiber degree
$k$ is defined by finitely many continued roots and
is closed on their cover. Assume in the logarithmic
coframe along fibers its coefficients are bounded,
away from $H$, by
$$
                        C\prod_i |z_i|^{b_i}
$$
on compact subcharts, where all $b_i>0$.
Then the period on a compact lifted cycle goes to
zero along the above continuation. Indeed its absolute
value is bounded by a constant times
$s^\delta(1+|\log s|)^k$, with any positive
$\delta\le\min_i b_i/m_i$.
Root choices continue along the transport by the
covering property. Smooth maps suffice since for
nearby parameters the cycles can be compared by
homotopy in a common trivialization of the pair,
and closed forms have the same integrals on homologous
cycles. In applications where the projection to the
original affine coordinates is fixed, one can simply
freeze each compact projected cycle for a small change
of parameter and use holomorphic dependence there.

## 4. Relative cycles

One may allow some designated horizontal components
as locations of the boundary of a transported chain,
provided the forms have no poles there and are zero
upon restriction to those components. Work with
$dw_j$ in place of $dw_j/w_j$ for these
components. Every local field is tangent to them,
and in the overlapping charts the corresponding
ordinary coordinate has velocity $w_j O(\rho_i)$.
Its derivatives in the revised frame are still
$O(\rho_i)$, including differentiation in $w_j$.
The other logarithmic components in (1) have the
same estimates under ordinary derivatives in these
coordinates by smoothness of the transition units.
Thus the construction and all derivative bounds
apply up to the designated horizontal components.
Disjointness is required only from the remaining
horizontal divisors. For a relative period one
uses homotopies preserving the designated components,
so the extra boundary terms integrate to zero by
the restriction hypothesis.
