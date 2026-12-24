# AIM 043 — Lean verification record

Reviewed on 24 December 2026 by OpenAI Codex (AI). The pinned Lean proof establishes the finite-precision Schur target in [AIM 043](../../../problems/043-linear-precision-schur.md). This record uses Palomar’s protected external replay.

## Pinned proof and environment

Matthew J. Colbrook’s Theorem 1.1 in [*Schur decomposition with logarithmic precision in cubic time up to squared logarithmic factors*](https://arxiv.org/abs/2611.29923v1) is formalized as `SchurFormal.main_result`. Palomar registered version 1 at source commit `6035fb72968d7a5d4cf8e86c92aa3c49d330f9a7`. [Challenge](https://github.com/MColbrook/logarithmic-precision-schur/blob/6035fb72968d7a5d4cf8e86c92aa3c49d330f9a7/Challenge.lean) · [Solution](https://github.com/MColbrook/logarithmic-precision-schur/blob/6035fb72968d7a5d4cf8e86c92aa3c49d330f9a7/Solution.lean) · [Immutable registration](https://data.palomar-registry.org/entries/PALOMAR-2026-11-23-000003-v1.json)

Lean `4.35.0-rc3` is pinned at `470d5ce1400764999581fd26d5d72b00d990b0f4`. The registration and [source manifest](https://github.com/MColbrook/logarithmic-precision-schur/blob/6035fb72968d7a5d4cf8e86c92aa3c49d330f9a7/lake-manifest.json) give the complete dependency pins.

| Dependency | Git revision |
| --- | --- |
| Mathlib | `c55e6e786f49471c72fbddbec5415808896aec1e` |
| plausible | `fb13df72ecefd8ddbf9291021d7f33a8673eb57b` |
| LeanSearchClient | `29ff470276c725ae01505d55b17148c18fc7dfd3` |
| importGraph | `7e81a29bda33a6b257bd37557a6aa6aebe175d96` |
| proofwidgets | `c643bbb3c24f8a25f9c14e3a6b1ceb13d01f3de1` |
| aesop | `a90fbf7b02ff06a0deebf74088dff9e5fe02c9ea` |
| Qq | `37b0ba0b26109cf9f9c541f0f9557e50cfa1a3b9` |
| batteries | `3b7c8101932390d60e92a3f3d917901d5b5a773b` |
| Cli | `843844fa601dd56767b1eb22b7ada5b64d5e567a` |

## Match to AIM

The quantified program and work constant precede every input. Inputs run over all complex matrices of spectral norm at most one and require no spectral separation. The machine initially rounds the input and constructs an exactly upper triangular matrix on every execution. `GoodOutput` measures both spectral-norm errors jointly against the original complex input, thereby including input rounding. Every execution satisfies the bound on work and on significand and natural control-word lengths. The model’s unrestricted binary exponents implement AIM’s exclusion of overflow and underflow.

Take the requested failure probability to be $`1/100`$ and give the program half the desired tolerance. `RequestCoverage` supplies an encoding. This gives the required success probability for the full AIM tolerance range and yields $`O(n^3\log^2(n/\delta))`$ work and $`O(\log(n/\delta))`$ significand bits as $`n/\delta`$ grows. The standard constant in the work and precision bounds for bounded $`n/\delta`$ is absorbed by the big-O conventions. [Statement fidelity review](https://github.com/MColbrook/logarithmic-precision-schur/blob/6035fb72968d7a5d4cf8e86c92aa3c49d330f9a7/reviews/main-theorem-fidelity.md)

## Successful checks and axioms

The protected run completed on `2026-11-23T00:32:55Z`. The report records `status: pass` and `stage: complete`, a successful 5,257-job build, and acceptance by the default Lean and NanoDa kernels. The protected Comparator configuration selects `SchurFormal.main_result` with an empty definition-hole list. Its allowlist agrees with the main theorem’s actual transitive axiom output in the build log. [Successful workflow](https://github.com/PalomarRegistry/PalomarSubmission/actions/runs/45082158221) · [Mechanical report and transcripts](https://data.palomar-registry.org/evidence/PALOMAR-2026-11-23-000003-v1/dbc0fc5d5255ef85750629e81bcfc31df7d60e0f6c95f314df9044f1720275bc/mechanical-report.json)

| Checked artifact | SHA-256 |
| --- | --- |
| Challenge | `f2f1320aa03071b8b970882351f03bcf74116a8f19f6f0dd6079d4191e9de04e` |
| Solution | `e8501711b4ffc56a4c8c2df06fa44bdde6f5201882425b2563fbca5db92f3cfb` |
| Mechanical report | `7fd85e763608ee5cddaee42f65f89baa3e50fc0a9463d0dd09bb13d7ddcd493c` |

```text
info: Solution.lean:13:0: 'SchurFormal.main_result' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## Reproduction

Use Linux with pinned Lean, Python 3.10 or later and Bubblewrap. The final script builds the statement and proof, inspects the selected theorem’s axioms, and runs Comparator. [Source verification instructions](https://github.com/MColbrook/logarithmic-precision-schur/tree/6035fb72968d7a5d4cf8e86c92aa3c49d330f9a7#reproduction)

```sh
git clone https://github.com/MColbrook/logarithmic-precision-schur.git
cd logarithmic-precision-schur
git checkout --detach 6035fb72968d7a5d4cf8e86c92aa3c49d330f9a7
python3 scripts/check-package.py --output verification/package-check.json
lake exe cache get
lake build
bash scripts/check-main.sh
```
