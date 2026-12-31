# Independent quadrature audit of the five-dimensional exterior rays

`bridge_audit.py` recomputes, with Gauss–Legendre and adaptive quadrature
from exterior rays, the volume, the focal integrals \(H,B\), the energy
\(I\) and an adjacent-pair pressure for the emitters of
[`../../notes/five_dimensional_bridge.md`](../../notes/five_dimensional_bridge.md).
It imports the reference kernel [bridge_core.py](bridge_core.py) only to
compare; the independent emitter uses Carlson-free elliptic integrals.

The run [bridge_audit.log](bridge_audit.log) compares orders 18 and 29 for
four emitters (two ellipsoids, a pair of segments, a shifted mixture). The
volume error is below \(2.4\cdot10^{-15}\); \(H\) and \(B\) agree within
\(4\cdot10^{-10}\); \(I\) within \(10^{-14}\); the level residual is below
\(5\cdot10^{-13}\). Fifty analytic adjacent-pair comparisons have maximum
error \(1.5\cdot10^{-12}\). These numbers check the implementation only; they
are floating-point values, not interval enclosures.

```sh
python -B bridge_audit.py
```

Provenance: the original working-archive paths of `bridge_audit.py`,
`bridge_audit.log` and `bridge_core.py` are in [SOURCES.md](../../SOURCES.md).
`bridge_core.py` is the frozen kernel of the v2 protocol of 30 December 2026,
SHA-256 `49809e8f629f50bf3accc98463512284ef3ef31efa5df7aae7c7ec6e275a491c`.
The only edit to the project copies is the import path and the docstring.
