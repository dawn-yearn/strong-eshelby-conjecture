# Simultaneous single-layer prototype (`joint_smoke.py`)

A small empirical implementation of the simultaneous trace test of
[`../../notes/simultaneous_layer_test.md`](../../notes/simultaneous_layer_test.md):
on two interior spheres it evaluates twelve scalar single-layer integrals and
fits the harmonic spaces of degrees 1 and 2 for

* \(A=(1-P_1)F\), \(B=(1-P_2)\operatorname{sym}Y\), \(b=(1-P_2)u\),

with \(F_i=Sn_i\), \(Y_{ij}=S(y_in_j)\), \(u=\frac12(x\cdot F-\operatorname{tr}Y)-|x|^2/6\).
It reports \(\sigma_1,\sigma_2,\|b\|\), the clipped least-squares load, the
empirical trial value and the lower bound (2) of the note, for an ellipsoid
and two deliberately simple perturbations \(r=1+\epsilon\operatorname{Re}(\theta_1+i\theta_2)^m\),
\(m=3,5\).

The run in [joint_smoke.log](joint_smoke.log) gives, for the ellipsoid, all
quantities below \(10^{-15}\); for the degree-3 perturbation at radius 0.60
the joint RMS lies between \(8.5784\cdot10^{-5}\) and \(8.5835\cdot10^{-5}\);
for degree 5 between \(8.5875\cdot10^{-5}\) and \(8.7936\cdot10^{-5}\).
These shapes already fail the first law numerically; the prototype only
tests that the test is computable and scale-consistent. **Empirical only.**

```sh
python -B joint_smoke.py
```

Provenance: original paths in [SOURCES.md](../../SOURCES.md). The script reads no input files and uses only NumPy.
