# Exact coefficient certificates on the coupled model

Principal, 1 January 2027. This directory is independent of Office
operation. The local pilot on the ten-slot subsystem uses new primes.
The [crossing theorem](crossing.md) gives the mathematical use.
The files in [the parent directory](../README.md) explain sampling,
regularity of the model and the Office plan.

## 1. Discovery and verification have different roles

For each of the three nonnegative weights 0, 1, 2, axial.py (working reference not included: research/20270101_principal/ideal/certificate/axial.py)
obtains relations by finite-field evaluation and elimination. The weights
in the [source](../kernel.py) refer to the ordered slots of X and Y of
[the projected model](../../cubic/axial.md). Indices 5 and 11 are
omitted here. The rows of the reconstructed basis are normalized to
primitive integral vectors using recover.py (working reference not included: research/20270101_principal/ideal/recover.py).
The integer coefficients of a monomial with index list I are stored
as \([I,w]\) for \(w\prod_{i\in I} U_i\) in the files
[axial8s0.json](axial8s0.json), [axial8s1.json](axial8s1.json) and
[axial8s2.json](axial8s2.json). Indexing starts at zero.
There are four weight-zero polynomials, one each at weights one
and two, and the reflections of the last two.

The first three primes sufficed at weights one and two. The
initial run (working reference not included: research/20270101_principal/ideal/certificate/axial.log) stopped on a failed height bound at weight
zero. Six primes (working reference not included: research/20270101_principal/ideal/certificate/axial0.log) sufficed for that weight, where the
largest primitive coefficient is 1970592639. No uniqueness from
reconstruction is needed. The proof of the identities uses the
coefficient lists with **no** reliance on a modular or numerical
estimate of the dimension. The denominator recovery and even the
choice of sample points can be omitted for replay of the proof.

## 2. Reduction to five variables

Use the [integral chart](../kernel.py) of the exterior pair.
The scale action \(S\mapsto kS,\ \ell\mapsto\ell/k\)
multiplies the output by k, so take the first diagonal entry a of
S to be one, on the dense chart \(a\ne0\). Put \(t=r z,\ 
z^2(1+r^2)=1,\ h=fz,\ s=\ell\), where the off-diagonal shape entry
is \(if\). Multiply all slots by \(z^{-5}\). In the variables
\(r,b,h,s,c\) the slots are then **integer polynomials**.
[chart.py](chart.py) gives the compact formulas, checks every one
by multiplying back by \(z^7\) and reducing the original expression
over \(\mathbb Z\) modulo \(t^2+z^2-1\), and checks the exponent
bounds. See chart.log (working reference not included: research/20270101_principal/ideal/certificate/chart.log). For the axial subsystem take c
zero, which gives the measured combinations \(B_j+2cX_j\) for
\(|j|\le2\) at every physical c.

The substitution is dense on the underlying real chart. Allowing f
to be imaginary recovers the real shape matrices. Rotations around
e supply the missing azimuth by homogeneity of the spin. Polynomial
continuity covers the exceptional parameters.

## 3. Integer proof

In a monomial of degree d with at most k slots from B, all terms
after substitution have exponents bounded componentwise by
\((7d,d+k,d+k,k,k)\). This follows since the output X is of
degree at most one in \((b,h)\), and an output B has degree at
most \(1+u\) there and \(u+v\le1\) in every term \(s^u c^v\).
For the axial calculation the c exponent is always zero. Encode the
five exponents in mixed radix with each radix one above the bound.
Addition on the resulting integer keys implements monomial
multiplication without carry or collision, including in partial
products.

[verify.py](verify.py) computes an integer bound
\[
       B_*=\sum_I |w_I|\prod_{j\in I}\|U_j\|_{\ell^1}
\]
for the absolute value of **each** resulting coefficient. It requires
\(B_*<2^{128}\), using arbitrary precision. reduce.cpp (working reference not included: research/20270101_principal/ideal/certificate/reduce.cpp)
evaluates the resulting polynomial coefficient by coefficient in
\(\mathbb Z/2^{128}\mathbb Z\), using a monomial trie, sparse shifts,
and unsigned 128-bit addition and multiplication. A zero residue in
this range proves exact integer zero. The maximum bound width in the
axial results is 81 bits. Negative controls include a perturbation
divisible by \(2^{64}\) and a planted dense multiple of
[the known cubic](../../cubic/mixed.md) as a positive control.
See control.log (working reference not included: research/20270101_principal/ideal/certificate/control.log). The fast reducer knows nothing about
the shapes, sample points or the form of the expected answers.

## 4. Replay from this directory in PowerShell

Use the existing compiler with GNU unsigned 128-bit support. Python
must have NumPy and SymPy. No packages were installed.

~~~powershell
$python = '[local path omitted]
& 'E:/Strawberry/c/bin/g++.exe' -O3 -std=c++17 -Wall -Wextra -Wconversion -static reduce.cpp -o reduce.exe
& $python -B -X utf8 chart.py
& $python -B -X utf8 verify.py
& $python -B -X utf8 verify.py axial8s0.json axial8s1.json axial8s2.json
& $python -B -X utf8 crossing.py
~~~

Optional reconstruction from fresh samples uses
~~~powershell
$env:MKL_THREADING_LAYER = 'SEQUENTIAL'
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
& $python -B -X utf8 axial.py
~~~
Run with assertions enabled. Index reversal preserves the model by
the horizontal reflection, so direct substitution of the six stored
forms suffices. The [rank and mirror tests](crossing.log) use exact
integer arithmetic at a single nonsingular rational parameter point
and a separate face as a check.
