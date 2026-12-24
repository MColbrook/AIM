# AIM 041 — Lean verification record

Reviewed on 24 December 2026 by OpenAI Codex (AI). The pinned Lean proof establishes the arithmetic-operation target in [AIM 041](../../../problems/041-deterministic-pseudospectral-shattering.md). This record uses Palomar’s protected external replay and the source release’s separate axiom audit.

## Pinned proof and environment

Matthew J. Colbrook’s Theorem 1.1 in [*Deterministic regularisation of the nonsymmetric eigenproblem*](https://arxiv.org/abs/2611.28614v2) is formalized as `DeterministicSpectralRegularisation.theorem_1_1`. Palomar registered version 1 at source commit `104ca447c6b2025c7b3fdd752b3f703b8b76dc88`. [Challenge](https://github.com/MColbrook/lean-spectral-regularisation/blob/104ca447c6b2025c7b3fdd752b3f703b8b76dc88/Challenge.lean) · [Solution](https://github.com/MColbrook/lean-spectral-regularisation/blob/104ca447c6b2025c7b3fdd752b3f703b8b76dc88/Solution.lean) · [Immutable registration](https://data.palomar-registry.org/entries/PALOMAR-2026-12-15-000009-v1.json)

Lean `4.35.0` is pinned at `eb6cafb7290e8bd5f2937522d8d804f58f02bafc`. The registration and [source manifest](https://github.com/MColbrook/lean-spectral-regularisation/blob/104ca447c6b2025c7b3fdd752b3f703b8b76dc88/lake-manifest.json) give the complete dependency pins.

| Dependency | Git revision |
| --- | --- |
| Mathlib | `56a005855ea17e0b0958f73ec801ae140b0a1679` |
| plausible | `dfa4f38190d07c37e315953e08b90fe2d95b3c24` |
| LeanSearchClient | `d6b4c7be5be75ec4917c873ac50c756dc1436372` |
| importGraph | `a41f0e9a4dea23188ea9cc1c41ac9f8bbafe0b93` |
| proofwidgets | `df72b022e558978a1c50264cfc4d7fec86fa8e04` |
| aesop | `4a174c490d8707121c4a9290800489f105d85e07` |
| Qq | `dce0ad79c486cb1fb504af04f953c3466b0c6db8` |
| batteries | `66e469188fe07963e5cf666c7d4433f45b8131c5` |
| Cli | `c24fe6078c630e89b489bffe59b3e20ac30d12c8` |

## Match to AIM

One deterministic exact real-arithmetic program works uniformly for complex matrices of dimension at least two with Euclidean operator norm at most one. The decoded perturbation has norm strictly below the supplied tolerance. The same execution gives an exact diagonalization of the perturbed matrix with distinct eigenvalues. The gap is the least separation of distinct eigenvalues and the eigenbasis condition number is the infimum over diagonalizing bases. Their ratio is polynomial in dimension and inverse tolerance. Returning just the perturbation retains all AIM guarantees.

Run the formal program at half the requested tolerance. That places every AIM tolerance in the formal range and preserves the claimed bound because doubling the inverse tolerance changes the polynomial and polylogarithmic bounds by universal constant factors. The separately checked operation-accounting theorems give at most two real field operations or comparisons per executed instruction. They are reported in the source release alongside the single registered Comparator target. [Operation accounting](https://github.com/MColbrook/lean-spectral-regularisation/blob/104ca447c6b2025c7b3fdd752b3f703b8b76dc88/RootTheoremOneOnePaperOperationCostWork.lean) · [Index semantics](https://github.com/MColbrook/lean-spectral-regularisation/blob/104ca447c6b2025c7b3fdd752b3f703b8b76dc88/RootPaperIndexInstructionSemanticsWork.lean)

## Successful checks and axioms

The protected run completed on `2026-12-13T00:19:56Z`. The report records `status: pass`, `stage: complete`, 12,119 successful build jobs, acceptance by Lean’s default kernel, and exit code 0 for con-ron and NanoDa. The Comparator configuration selects the theorem with an empty definition-hole list and permits only `propext`, `Classical.choice` and `Quot.sound`. [Successful workflow](https://github.com/PalomarRegistry/PalomarSubmission/actions/runs/49015233245) · [Mechanical report and transcripts](https://data.palomar-registry.org/evidence/PALOMAR-2026-12-15-000009-v1/1b0413b806c24fa77a607b66273146b6b967f28a11a1d010aac50c018c2b5376/mechanical-report.json)

| Checked artifact | SHA-256 |
| --- | --- |
| Challenge | `cdf66b3a97f7b099628dc55a0cfe52b2a1c3a0267ce2df861d9f87a9d323351f` |
| Solution | `f0a5f064704f0c5460fd97a828082d6404b467be75fb72275c4010ea1fdd309f` |
| Mechanical report | `d0f19c35cc2ecd32c6bf5db4159eaaa43fc0ca18c803f2b5c64e49e160b25e24` |

The published source audit prints the following transitive axiom output for the byte-matching solution entry point. Its eight separate accounting queries report the same allowed set. The audit reused checked objects for unchanged sources. The protected run provides the registered replay. [Source axiom transcript](https://github.com/MColbrook/lean-spectral-regularisation/blob/104ca447c6b2025c7b3fdd752b3f703b8b76dc88/verification/checks.json)

```text
'DeterministicSpectralRegularisation.theorem_1_1' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## Reproduction

Use Linux with the pinned Lean toolchain and Bubblewrap, as described in the source verification notes. [Verification instructions](https://github.com/MColbrook/lean-spectral-regularisation/blob/104ca447c6b2025c7b3fdd752b3f703b8b76dc88/verification/README.md)

```sh
git clone https://github.com/MColbrook/lean-spectral-regularisation.git
cd lean-spectral-regularisation
git checkout --detach 104ca447c6b2025c7b3fdd752b3f703b8b76dc88
lean --version
lake build
lake env lean verification/Axioms.lean
lake comparator --config comparator.json
```
