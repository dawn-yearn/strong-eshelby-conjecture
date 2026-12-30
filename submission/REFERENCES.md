# Sources and comparison

The comparison covers the [PC-90197 record](https://openrsi.foundation/openrsi-physics/commons/p/PC-090197/) and the following submissions. It makes no priority claim beyond this comparison.

- [Original problem #2021](https://github.com/OpenRSI-Foundation/physics-commons/issues/2021). One double-eigenvalue eigenstress, no adjustable second experiment.
- [Zhang and Cui #2398](https://github.com/OpenRSI-Foundation/physics-commons/issues/2398) concern local stability near ellipsoids. A assumes a polynomial squared height without a smallness condition.
- [Qian #2429](https://github.com/OpenRSI-Foundation/physics-commons/issues/2429) uses matched ellipsoidal data for the conditional rigidity result. A assumes no reference ellipsoid.
- [Siyuan Song #5268](https://github.com/OpenRSI-Foundation/physics-commons/issues/5268) and [pinned normalization](https://github.com/ssong26/Eshelby_Conjecture/tree/c6d8fe7143453524e768932748250a127553aaf7) cover $c\le-1$ or $c\ge1/2$ without our roof hypothesis. The additional parameter scope of A is the middle interval under the extra geometry.
- [Yue Ma #12993](https://github.com/OpenRSI-Foundation/physics-commons/issues/12993), [pinned proof](https://github.com/yuema137/physics-commons-tasks/blob/e6061b8266a7e850eaa24296b3f5c9e0c99876ee/results/pc-090197-eshelby-columns/eshelby-columns.md). Connected fibers, a reflection criterion and the off-axis obstacle characterization do not impose polynomial height. A assumes reflection explicitly. B constructs a first-law family and computes the signed energy. We claim no new directional convexity result.
- [Prior project snapshot](https://github.com/dawn-yearn/strong-eshelby-conjecture/tree/1af5e3d97eb1adfa8d9fb75271d8278943c11a66) treats an axisymmetric candidate. A permits nonrotational shapes. B and the earlier two-law conjecture are compatible.

## Mathematical inputs

For A see the precise applications in [audit §§2–3](research/20261230_periodcheck/REVIEW.md). Deligne, [Théorie de Hodge II](https://www.numdam.org/article/PMIHES_1971__40__5_0.pdf), Theorem 4.1.1(ii), Proposition 4.2.5 and Theorem 4.2.6, provides invariant cycles and semisimplicity for the smooth projective family. Włodarczyk, [Simple Hironaka resolution in characteristic zero](https://arxiv.org/pdf/math/0401401), Theorems 1.0.1–1.0.3, supplies resolution and principalization. The [historical period argument](research/20261229_principal/invariant_period.md) contains supplementary references to Voisin and Arapura. For B the complementary-modulus expansion uses [NIST DLMF §19.12](https://dlmf.nist.gov/19.12), equations 1–2.
