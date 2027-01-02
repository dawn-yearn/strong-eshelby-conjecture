# Dot independent audit of A15_02

2027-01-02. Source files and the pinned overnight archive matched all registered SHA-256 digests. A15_01 stopped before scientific output when the unactivated conda DLL search path caused SciPy QR to exit with 0xC06D007F. A minimal QR/minimize test reproduced the failure and passed after prepending the pinned environment Library/bin, Scripts and root to the process PATH. No experiment sources were changed. A15_02 used that process-local environment and finished normally in 36.281 s on one numerical-library thread.

## Exact decision and independent replay

- ninth (c=1/9): undecided.
- eleventh (c=1/11): undecided.
- zero (c=0): certified_primal, 142 common rational multipliers, 74 positive Schur pivots across weights 3 through 15. Intermediate flag layers 1,1,5,1,5,1,60 proved existence as well.
- axial: undecided.

The approved separate exact replay, runs/replay_20270102T060006779630, returned state replayed, identical gate, four validation receipts and postprocessing hash. This is not a new optimizer search.

An additional verifier was independently assembled from the raw hexadecimal rows, without importing exact.py or validate.py: verify both raw input rows.gz hashes (0324 and 0071) against the pinned terminal archive inventory, decode signs, denominators and repeated-label factorials using exact Fraction arithmetic, assert the tables identical, check the zero proposal SHA against summary.json, enumerate all integer partitions with parts at least three by mass, rebuild every matrix entry by explicitly removing each nonempty head in both orders and applying the original c=0 linear material term. Clear denominators by a positive per-block LCM and use integer fraction-free Bareiss elimination. By Sylvester's criterion all leading principal minors must be positive. Counts for M=3,...,15 were 1,1,1,2,2,3,4,5,6,9,10,13,17; total 74, all strictly positive. No floating optimization acceptance was used.

The positive certificate is restricted to the specified finite raw sectoral, empty-quadratic-background germ, with c=0. It is not a theorem for all physical inclusions and does not prove any of the three undecided free-cone questions.

## Frozen extension (registered exact replay)

For this specific frozen certificate at M=16,17,18, all three matrices fail PSD, and all six registered common-product lower bounds are nonpositive. Max normalized multiplier is approximately 3.234e79. Normalized row-sum upper bounds at 16,17,18 are approximately 4.621e81, 1.147e83, 1.639e84; these are upper bounds, not optimal lower bounds on any possible certificate. Material single-opposite triple ranks at M=15,16,17,18 are 7/7,8/8,9/10,10/12; axial ranks 6/7,7/8,8/10,9/12. These are finite observations only. No free dual was certified.

Under the registered decision rule, this supports prioritizing the shared-source whole-body physical moment route while preserving the finite certificate and obstruction evidence. The principal agent should determine the next research direction independently.

Run summary: runs/A15_02/summary.json. Original zero certificate SHA256: 1b8be2c47822656f5df9b8044f16daf5a50e1314882051634dd352549072e854. Post SHA256: feec6311dd4d6f269beb42fe861cf7407c89b56aa67f9b4631d1981041496cc6.
