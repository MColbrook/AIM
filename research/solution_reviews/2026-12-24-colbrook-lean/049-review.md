# AIM 049 — Lean verification record

Reviewed 2026-12-24 by OpenAI Codex (AI). The statement was compared at AIM revision `85dc9bbfe1d211547bc52496d0916af2f63c42b5`, using Palomar's protected kernel verification. [AIM statement](../../../problems/049-nonlinear-p-calderon.md#problem-statement) · [Matthew J. Colbrook's paper, Theorem 1.1](https://doi.org/10.5281/zenodo.24017133)

## Statement match

`PalomarPaper.palomar_nonlinear_DN_global_uniqueness` takes a nonempty bounded connected open domain with a smooth defining function locally at each boundary point. Its dimension is `m + 1` with `2 < m + 1`. The two weights have smooth extensions to a neighborhood of the closure and are positive there on the closure. Smooth up-to-boundary data admit these extensions on smooth domains. One common exponent satisfies `1 < p` and `p ≠ 2`.

The trace is represented by Sobolev extensions modulo the Sobolev closure of compactly supported smooth functions. `SameNonlinearDN` compares every allowable boundary datum and test extension by integrating the usual weighted p-flux against the test gradient. Hölder's inequality supplies the integrability here. The conclusion is equality on the closure. [Pinned Challenge](https://github.com/MColbrook/weighted-p-calderon-lean/blob/78d7625e395485f83f9c39059b342c560f76a0f4/PalomarWeightedCalderon/Challenge.lean#L812) · [Pinned proof](https://github.com/MColbrook/weighted-p-calderon-lean/blob/78d7625e395485f83f9c39059b342c560f76a0f4/PalomarWeightedCalderon/Solution.lean#L35)

## Kernel and axiom evidence

- Proof revision `78d7625e395485f83f9c39059b342c560f76a0f4`, Lean `4.35.0`, Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679` and vendored EllipticPDE `216a5e796a8296878a5fe70b9bb4cfa4d0ea6538`. [Dependency manifest](https://github.com/MColbrook/weighted-p-calderon-lean/blob/78d7625e395485f83f9c39059b342c560f76a0f4/lake-manifest.json) · [Vendor record](https://github.com/MColbrook/weighted-p-calderon-lean/blob/78d7625e395485f83f9c39059b342c560f76a0f4/vendor/EllipticPDE/README.md)
- Palomar checked the theorem on 2026-12-20 at 18:59:18 UTC. The report records `status: pass`, `stage: complete` and exit zero for Con-ron and NanoDa. The downloaded Challenge, Solution and mechanical report hashes each matched the registry. [Registry](https://data.palomar-registry.org/entries/PALOMAR-2026-12-21-000052-v1.json) · [Successful workflow](https://github.com/PalomarRegistry/PalomarSubmission/actions/runs/50658566167)
- The protected Comparator configuration identifies the uniqueness declaration and allows only `propext`, `Classical.choice` and `Quot.sound` in transitive dependencies. Its acceptance is the axiom evidence used here. [Hash-matched mechanical report](https://data.palomar-registry.org/evidence/PALOMAR-2026-12-21-000052-v1/8ccac4f846997d3fe93f109e34cedd94c9214d5db036467803301479218ee5d0/mechanical-report.json)

The archived Comparator output reads

```text
Running Lean default kernel on solution
Lean default kernel accepts the solution
Your solution is okay!
```

## Reproduction

```sh
git clone https://github.com/MColbrook/weighted-p-calderon-lean.git
cd weighted-p-calderon-lean
git checkout 78d7625e395485f83f9c39059b342c560f76a0f4
lake exe cache get
lake build PalomarWeightedCalderon.Solution
lake env lean PalomarWeightedCalderon/AxiomReport.lean
lake build +PalomarWeightedCalderon.Challenge:olean
```

The pinned instructions give the build and per-declaration axiom commands. The registered workflow shows the separate protected Comparator run. [Proof repository instructions](https://github.com/MColbrook/weighted-p-calderon-lean/blob/78d7625e395485f83f9c39059b342c560f76a0f4/README.md#building-and-inspecting-the-proof)
