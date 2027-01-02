# Gram readback, el_01n_inverse

The accepted prefix contains all 20 planned multiplier units. Of 98 searches, 16 supplied strict positivity certificates. [Replay](replay.py) checked all 16 by exact rational Schur complements using only the collected version 1 coefficients and the analytic singleton material residual. [Log](replay.log). The script checks the recorded configurations, inventory hashes, seals and file hashes against the collected archive. It assumes the archived coefficients and the monic response and residual conventions of the [experiment](../../20270101_principal/inverse/EXPERIMENT.md). It imports no production code and generates no Taylor coefficients.

| Cutoff | Unit | c = 1/9 | c = 0 | c = 1/11 |
|---:|---:|---|---|---|
| 11 | 0007 | 2 | untested | untested |
| 12 | 0042 | 1, 2, 3 | 2, 3 | 2, 3 |
| 13 | 0047 | 2, 3 | 2, 3 | 2, 3 |
| 14 | 0066 | 3 | none | 3 |

Entries list certified multiplier lengths. At 11 only length 2 was tried. At 12–14 all lengths 1–3 were tried. The axial-only searches yielded no certificate. No search at cutoffs 15–18 succeeded. The extra c = −1/4 runs cover only 17 and 18 at lengths 2 and 3. The 82 unsuccessful searches exhausted their allocated iterations and supply no infeasibility certificate.

The two weight-14 witnesses each use 151 nonzero integer multipliers. Each gives 57 strictly positive pivots in blocks of sizes 1, 1, 1, 2, 2, 3, 4, 5, 6, 9, 10, 13. A single vector works simultaneously across those blocks at its own fixed c. This is strict positivity on independent partition coordinates, including arbitrary phases of the underlying products. The calculation assumes sectoral modes of frequency at least three, empty quadratic background and the raw formal germ. It provides neither a tail estimate nor continuation to a physical body.

Weight 15 is the first cutoff where a length-five multiplier can appear. The only such word is (3,3,3,3,3). Removing it leaves a pure sectoral row, with zero positive-index coefficients in the archived table. The singleton (15) still has a nonzero linear material residual at both tested loads, so the one extra label affects only the coupling of (15) to (3,3,3,3,3) and its transpose. No length-six word fits. In 0324 the label count goes from 240 to 241 while the numerical rank stays 205. The best recorded minimum stays at −0.23804 for c = 1/9 and −0.25064 for c = 0, with worst block 15. This numerical rank is not an exact dependence test. In 0071 all three material searches at length 3 also report weight 15 as worst.

From the project root in PowerShell

```powershell
& 'python' -B 'research/20270102_review/gram/replay.py'
```
