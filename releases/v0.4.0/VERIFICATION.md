# Reproducibility and verification status

The strongest standalone new finite certificate is in [THEOREM.md](research/20270101_principal/angular_sos/certificate/THEOREM.md). Both integer verifiers use only Python 3.10+ standard library; neither reads optimizer output or requires an SDP solver. From this release directory:

~~~sh
python -B research/20270101_principal/angular_sos/certificate/check.py research/20270101_principal/angular_sos/certificate/resonance.json.gz
python -B research/20270101_octic_audit/replay.py
~~~

The compressed witness SHA-256 is 6db5af2c8393abf2ecf0afac58f1f7ef9d70eb4f3176d888c8cec9d3e9245100.
The checks were rerun in the public staging copy and both reported PASS; the integer witness hash matched. The SWITCH27 Node.js check was also rerun, yielding 253,440 strictly positive integer coefficients (minimum 321121026653525583593472000000000000000000). The original checks record 20,529 equation multiples, 29 surviving labels, Gram side total 2,325; both report floor(bound/residual) = 918277 and PASS. The independent verifier uses Rodrigues differentiation and separate conjugate monomials; the two implementations agreeing does not substitute for scrutiny of the preceding analytical shell conversion. See [original log](research/20270101_principal/angular_sos/certificate/resonance.log), [independent replay log](research/20270101_octic_audit/replay.log), and [audit](research/20270101_octic_audit/AUDIT.md).

Other reproducible steps:

~~~sh
node research/opencode_astra/src/check_switch27.js
python -B research/20270101_principal/angular_sos/rank.py
python -B research/20270101_principal/angular_sos/dual.py
python -B research/20270101_pair/sextic_sign.py
python -B research/20270101_pair/sextic_cubic_rows.py
python -B research/20270101_pair/sextic_cubic_sign.py
~~~

Review per-script dependencies (some use SymPy, NumPy or SciPy and local output paths). Results record their own scope: the ratio-27 verifier checks exact integer positivity of the finite coefficient table; it does not verify the upstream PDE argument. The quartic and sextic notes explain the corresponding shell/rank prerequisites and audit status. The angular degree-four obstruction rules out a class of certificates; it does not show infeasibility of higher-degree schemes.

The [decic evidence](research/20270101_principal/ideal/certificate/decic.md) includes selected integer coefficient files and scripts, but some archived modular production tables and supporting dependencies are not included. The [inverse campaign](research/20270101_principal/inverse/EXPERIMENT.md) contains the scientific plan and selected kernels; operational launch and collection tooling, active experiment output, and private host configuration are excluded. Unpublished links are explicitly marked rather than implying a complete proof. All original/released SHA-256 values of selected sources appear in [SOURCES.json](SOURCES.json).
