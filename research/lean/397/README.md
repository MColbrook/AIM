# AIM 397 at order 9/5: Lean package

> **Solution claimed ([AIM issue 321](https://github.com/MColbrook/AIM/issues/321)). NOT CERTIFIED.** AI-written. Reviewed only by AI. **No human has checked it.** No novelty or priority is claimed.

## What Lean proves

At order α = 9/5 there is a real potential p, continuous on [0,1] and not identically zero, with exactly the same Dirichlet characteristic function as the zero potential. So the two have the same complex spectrum, multiplicities included, but are different potentials.

[AIM 397](https://github.com/MColbrook/AIM/blob/29860350ae22fb3bd104cc0ba0c1051a9219b537/problems/397-can-one-dirichlet-spectrum-determine-a-caputo-potential.md) asks whether one spectrum determines the potential for **every** order in (1,2). One failing order makes that statement false: `AIM397.theorem_N_not_target`. The counterexample is existential and confined to 9/5. Uniqueness at other orders remains open in this work.

## What it does not prove

- **No failure of uniqueness at any order other than 9/5.** Some supporting theorems, such as existence and uniqueness of the solution, are proved for every order in (1,2).
- It does not give a formula, size or picture of p. It only shows that p exists.
- It covers the integral equation fixed on the AIM page, not other versions of the fractional operator.

[NUMERICAL_TARGETS.md](NUMERICAL_TARGETS.md) gives the exact statement and all 19 checked theorems.

## Status

The pinned AIM Comparator accepted all 19 theorems in a local Linux run on 27 December 2026 ([record](verification/README.md)). Two independent final AI reviews found no fault in the proof ([reviews](reviews/README.md)). They were source-only and sampled some files, and the text corrections they asked for have not been rechecked. Do not call this "Lean verified" or "Solved": AIM's requirements for those labels are not all met.

## Files

| Path | Content |
|---|---|
| `AIM397/Definitions.lean`, `Challenge.lean` | frozen definitions and the 19 statements (`sorry` on purpose) |
| `Solution.lean` | the same 19 statements with proofs; never imports `Challenge` |
| `AIM397/`, `NonrealZero/`, `Kernels/`, `BridgeS4/`, `S56/`, `S78/`, `S9/` | the proof |
| `comparator.json` | what the Comparator checks; no definition holes, three standard axioms |
| `formalization.yaml` | AIM metadata, schema v0.4 |
| [docs/SPEC.md](docs/SPEC.md), [docs/PROOF.md](docs/PROOF.md) | specification; written proof, aligned with Lean on 27 December 2026 (**last corrections not rechecked**) |
| [PROVENANCE.md](PROVENANCE.md) | origin of each part, AI disclosure |
| `lean-toolchain`, `lakefile.toml`, `lake-manifest.json` | pins: Lean 4.33.1, Mathlib `0df444a360eaa60ab8c11dca51a86af692955474` |
| `SHA256SUMS` | hashes of all other files |

AIM's guide shows an example layout `AIM/P022/`. Here the module names are kept as they were, so that the reviewed files stay byte-for-byte the same.

## Build

    lake exe cache get
    lake build Solution

This downloads Mathlib. It is a developer check only; AIM accepts only the sandboxed Linux Comparator run.

Lean code is under Apache-2.0 ([LICENSE](LICENSE)), text under CC BY 4.0: see [licence details](LICENSE.md) and [notice](NOTICE.md).
