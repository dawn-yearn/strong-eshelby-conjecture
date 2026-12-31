# Symbolic checks of the scalar reduction

`coupling_check.py` verifies, with SymPy, polynomial identities used in
[`../../proofs/variance_certificate.md`](../../proofs/variance_certificate.md)
and in the sharper and two-number criteria:

* the bulk-column coefficients \((a,b,d)\) for \(\tau>0\);
* the physical coefficient \(1-2c\);
* the all-time diagonal cancellation (the multiplication table
  \(a_0=-1,\ a_1=\beta,\ g_0=1,\ g_1=-4\beta,\ g_2=\beta^2\));
* the two roots \(7\mp4\sqrt3\) of the uniform inertia threshold;
* the endpoint obstruction polynomial in \((\Lambda,\alpha)\);
* the derivative of the active part of the outward clock;
* the moving-multiplier square coefficients \((2,1,1)\);
* the rational lower bound at \(L=128,\ s=1\), which equals
  \(260144641/34879536\approx7.46>4\).

This is an algebra check of identities, not of the analytic inequalities or of
the admissible field class. Expected output: the lines in
[coupling_check.log](coupling_check.log), ending with `PASS`.

```sh
python -B coupling_check.py
```

Provenance: original paths in [SOURCES.md](../../SOURCES.md); source digest recorded in the log.
