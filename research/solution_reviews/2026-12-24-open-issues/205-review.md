# AIM 674 · Lean verification record

This record combines an AI comparison of [AIM 674](../../../problems/674-one-shared-value-with-multiplicity-among-four-meromorphic-shared-values.md) with the formal theorem and independently run Palomar verification. Quanyu Tang reported the [manuscript of Fang, Hu, Li, Tang and Zhang](https://hexagonmath.org/2611.00568v2) and formalization in [issue #205](https://github.com/MColbrook/AIM/issues/205). The kernel evidence below comes from the two linked external runs.

## Pinned source and verifier evidence

- [Palomar entry v2](https://data.palomar-registry.org/entries/PALOMAR-2026-11-17-000010-v2.json) pins `2874a773c15da244347c6a6ccdc1a30e9bdd2a26`. Its [independent successful run](https://github.com/PalomarRegistry/PalomarSubmission/actions/runs/44273121150) verified that revision at `2026-11-18T09:20:46Z` with verifier commit `14aa8d6b3c2f14a8540605e37144560b9a00e7e7`. The [mechanical report](https://data.palomar-registry.org/evidence/PALOMAR-2026-11-17-000010-v2/25008cd2f0e4f9e29bc22e173d308e5dedcee23f5361fe6e9143b0b373945151/mechanical-report.json) has `status: pass` and `stage: complete`, with empty error and warning lists. The transcript records acceptance by NanoDa and the Lean default kernel.
- The upstream [2026-11-19 axiom and kernel run](https://github.com/QuanyuTang/three-im-one-cm-formalization/actions/runs/44478271208/job/135403978138) succeeded at `be1db0490fb346c70ddccb835b16636c18395476`. The Challenge, Solution, toolchain and manifest match the registered files byte for byte. The intervening changes affect the CI and supporting material. This run completed the build, printed the transitive axioms below and also passed the con-ron Comparator check with an increased memory budget.
- Lean is [`leanprover/lean4:v4.35.0-rc2`](https://github.com/QuanyuTang/three-im-one-cm-formalization/blob/2874a773c15da244347c6a6ccdc1a30e9bdd2a26/lean-toolchain), commit `11acb17ec6b07a8f9e9173e6845197929540936b`. The pinned [Lake manifest](https://github.com/QuanyuTang/three-im-one-cm-formalization/blob/2874a773c15da244347c6a6ccdc1a30e9bdd2a26/lake-manifest.json) lists every dependency revision, including Mathlib `065356127b1dc0016f66b7283ce0ce2c4055aa55`.

| Checked input | SHA-256 |
| --- | --- |
| [Challenge.lean](https://github.com/QuanyuTang/three-im-one-cm-formalization/blob/2874a773c15da244347c6a6ccdc1a30e9bdd2a26/Challenge.lean) | `c62be673401f65555c971eae41e4c3ef7b78df4b608c7967a9a43898186b0ffc` |
| [Solution.lean](https://github.com/QuanyuTang/three-im-one-cm-formalization/blob/2874a773c15da244347c6a6ccdc1a30e9bdd2a26/Solution.lean) | `6aec68418c7b6c57472c597b329507a2572297b25849f869a6de36324ba08e9a` |
| Palomar mechanical report | `4da1c1a21bbf93ec124f9dac912d4f2af2521ec7854d9a407c08aa325d5062f5` |

## Match to the AIM statement

The exported theorem is `ThreeIMOneCM.three_IM_one_CM`. The Challenge and Solution use the same definitions. The Solution imports the substantive proof and gives definitional equalities that connect the published specification to it.

| AIM hypothesis or conclusion | Verified formal analogue |
| --- | --- |
| Two nonconstant meromorphic functions on the whole plane | `IsNonconstMeroOn f univ` and the same hypothesis for `g`. By the meromorphic identity principle, a locally constant germ on the plane would force global constancy. |
| Four distinct sphere values | An injective `Fin 4 → WithTop ℂ`. |
| Finite multiplicity and pole order | The positive part of the zero order of `f-c` for finite `c` and the positive part of the negated order of `f` at infinity. These are orders of meromorphic germs. |
| Three IM fibres and the fourth CM | Equal positive-multiplicity supports for the first three indices and equal multiplicities at every point for the fourth. Empty fibres are permitted by those definitions. |
| Multiplicity conclusion at all three remaining values | All four values are CM in the conclusion. The theorem allows identical pairs and imposes no growth hypothesis. |

## Axioms and reproduction

The upstream successful run printed the two proof roots below. The registered Palomar protected configuration selected the public theorem and confined it to the same ordinary Lean axioms.

```text
'ThreeIM.three_IM_one_CM' depends on axioms: [propext, Classical.choice, Quot.sound]
'ThreeIMOneCM.three_IM_one_CM' depends on axioms: [propext, Classical.choice, Quot.sound]
```

To reproduce the upstream run on Linux, use the pinned Lean toolchain, Python 3, Git and the checked workflow's sandbox and kernel prerequisites. The following commands build the solution, print the axioms, and run the independent comparator.

```sh
git clone https://github.com/QuanyuTang/three-im-one-cm-formalization.git
cd three-im-one-cm-formalization
git checkout be1db0490fb346c70ddccb835b16636c18395476
python3 scripts/check-lean-sources.py
python3 scripts/check-release-layout.py
lake exe cache get
python3 scripts/build-topological.py --execute --report .ci-output/build.json
lake env lean -j1 -M8192 verification/Audit.lean
bash scripts/verify-comparator.sh
```

Reviewed 2026-12-24.
