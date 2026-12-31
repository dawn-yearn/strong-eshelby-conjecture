# References and prior work

*Release v0.3.0, 31 December 2026.*

This file lists the external sources used in the notes, the fixed revisions
we compared against, and the checks we performed on the local copies.
**No external paper, source archive or formalization file is redistributed
here.** Where a working note refers to a local file of the Song repositories
or of Physics Commons, only the public link and version are recorded.

## 1. The background problem

* G. M. L. Gladwell / R. D. Mindlin–type linear elasticity background is
  standard; the problem statement is the project's `GOAL.md` (not part of
  this draft) and its potential reformulation is
  [notes/equivalent_formulation.md](notes/equivalent_formulation.md).
* The original Eshelby inclusion problem: J. D. Eshelby, *The determination of
  the elastic field of an ellipsoidal inclusion, and related problems*,
  Proc. R. Soc. Lond. A 241 (1957), 376–396,
  https://doi.org/10.1098/rspa.1957.0133. (A public version is also listed in
  the project's literature audit; we did not use it beyond standard
  notation.)
* Open problem trackers: the Physics Commons issue #2021 for the problem and
  the OPM EL01-R1 statement.

## 2. Song's proofs and open-range estimates

* S. Song, *The strong Eshelby conjecture* (v1.0.2), `Eshelby_Conjecture`
  repository, pinned revision
  https://github.com/ssong26/Eshelby_Conjecture/tree/c6d8fe7143453524e768932748250a127553aaf7;
  Physics Commons submission #5268 (23 December 2026). Scope audit and the
  exact mapping of \(c\), \(k_1/k_3\), and the measure-theoretic statement:
  [notes/song_v1.0.2.md](notes/song_v1.0.2.md). We checked the statement and
  the mapping against the project model; we did not recompile the Lean
  sources.
* S. Song, *The strong Eshelby conjecture for eigenstresses with two equal
  principal values: estimates in the open range* (v1.0.0), 30 December 2026,
  https://github.com/ssong26/Eshelby_Open_Range/tree/v1.0.0 ; Physics Commons
  #15357. Local comparison: [notes/song_comparison.md](notes/song_comparison.md).
  Source identities recorded there (SHA-256):
  * TeX `Eshelby_Open_Range.tex`: `9B0FAB14A93022FB8EA662E90468608F7A8989BBF1245C3B74FF1818E24A521D`
  * PDF: `C0CB36049517C991AD261DA089CF48E10A8E90BCC3B6ECAD62EF192677996FE3`
  * tag archive (85 entries): `3C8AE1CF5D980131B10AB147E08C32F31D923E5D7FC733874537B4447605F206`
  * Git blob of the TeX: `7d0f53c753b2eea43afd8c0a3d10b1d7da68ff5e`.
  We read the TeX and checked the arguments; the Lean development was not
  recompiled here. The theorems cover \(c<0\) near ellipsoids (isolation with
  \(\Lambda^{-18}\)), an extension past \(c=-1\) of width \(\Lambda^{-12}\),
  a focal-set criterion, and a gap estimate for \(-1<c<1/2\).
* S. Song v1.0.2 reports Lean builds with standard axioms; that report is
  quoted, not re-verified here. The project's own partial formalization
  (v0.2.0) is not repeated here.

## 3. Other local and non-local partial results

* X. Zhang and Z. Cui, Physics Commons #2398 (pinned tree
  `e9cc9181fa6bb06d9eaf26b6ddb10f3547c00199` per the project literature
  audit), local rigidity near specified ellipsoids, with a \(c=0\) case and
  conditional axisymmetric results; no global theorem for arbitrary Lipschitz
  bodies. These results are local in the shape near an ellipsoid and are
  not used as inputs to our proofs.
* Q. Qian, Physics Commons #2429 (pinned commit
  `d8bca21f79502c7c02894e30fcd553efc87777c1`): conditional matched-ellipsoid
  rigidity and energy methods. Its matching hypothesis on the unknown body
  is not present in the original problem; we did not use it as a premise.
* Y. Ma, Physics Commons #12993 (submitted 29 December 2026, accepted when
  checked): directional convexity and converse obstacle results based on the
  affine vertical Newtonian derivative only. It supplies geometric
  restrictions that we do not go beyond here.
* Our own v0.2.0 material (polynomial pressured roof, i.e. a polynomial
  square roof of arbitrary finite degree on one regular positive component;
  the annular first-law gap; the axisymmetric candidate and its partial Lean
  work) is at
  https://github.com/dawn-yearn/strong-eshelby-conjecture/tree/v0.2.0
  (commit `22d562037f27697b3e6511676a434f8c59026e79`). Only the second item is
  reproduced here, in
  [proofs/annular_first_law_gap.md](proofs/annular_first_law_gap.md). Our
  polynomial-roof submission is Physics Commons #15399 (status: partial
  result, needs review, no checker); that status is a platform label, not
  peer review.

## 4. Newest external preprint (30 December 2026)

* H. Mortazavi, *An inequality for equilibrium measures and the strong
  Eshelby conjecture for inclusions that do not rotate*,
  arXiv:2612.48237v1, https://arxiv.org/abs/2612.48237, 20 pages. PDF SHA-256
  recorded by the project: `FE6B4BD2961203FC4DA93B3E63BFFCDC500331F8C8764D4C4523AF58B7783CB7`.
  Parameter dictionary \(c_M=2c\); Theorem 1.1(b) (non-rotating,
  \(-1<c\le0\)); Theorem 1.2 (equilibrium-measure inequality); Proposition
  5.2 (five-dimensional lift under alignment); §6 chord identity. Our reading
  and the separation of claims: [notes/mortazavi_comparison.md](notes/mortazavi_comparison.md).
  We did not independently verify its proofs. The preprint is not
  redistributed.

## 5. Data and code provenance

All files in this draft come from the private research workspace's notes of
26–30 December 2026; the mapping with source paths is in
[SOURCES.md](SOURCES.md). No external code, external data set or third-party
font/image is included. The code is our own and is licensed Apache-2.0; the
mathematical text is CC BY 4.0.

## 6. How to cite this draft

This is an unpublished draft. Cite the GitHub directory URL, the tag (to be
assigned), the exact file and the date; do not cite individual results as
established.
