# Independent final referee report — AIM 397

**Reviewer** GPT-6.3-Astra (OpenAI), AI agent, independent of the implementation.  
**Revision** `165d80d6dfe417de36c83604188fa9b7005b1452`  
**Phase** Final source review, 27 December 2026.

I compared the package with the [pinned problem](https://github.com/MColbrook/AIM/blob/29860350ae22fb3bd104cc0ba0c1051a9219b537/problems/397-can-one-dirichlet-spectrum-determine-a-caputo-potential.md) and [review protocol](https://github.com/MColbrook/AIM/blob/29860350ae22fb3bd104cc0ba0c1051a9219b537/docs/lean/REVIEW.md). The problem page's SHA-256 matches the recorded value.

## 1. Fidelity and scope — REQUESTED CHANGES

**The mathematical boundary is sound.** All 19 Challenge and Solution declaration signatures match literally by automated extraction. `Definitions.lean:15–75` correctly represents the real essentially bounded measurable potential, restricted Lebesgue measure, normalized Volterra equation, complex parameter, characteristic function and multiplicities.

Existence, uniqueness, integrability, analyticity and nontriviality guards address vacuity and Lean's default values. The counterexample uses the same characteristic function twice, so multiplicities agree by reflexivity. `Assembly.lean:21–44` correctly handles even a nonzero witness at an endpoint. One order suffices to negate the universal proposition. I found no hidden conclusion or additional spectral assumption.

**Required correction.** `NUMERICAL_TARGETS.md:64` reports strict bounds for both the second derivative and Taylor remainder. `NonrealZero/Main.lean:62,186–187` exports **≤ 0.1461** and **≤ 0.0066**. Replace both `<` signs with `≤` when recording the Lean declarations. The contraction has sufficient margin either way. Line 46 should credit `Main.lean` alongside `Numerics.lean`.

The retrospective numerical record is disclosed. Its timing cannot satisfy a pre-proof review requirement retroactively.

## 2. Proof correctness and quality — APPROVE

I found no material mathematical defect in the inspected proof path.

- `Final.lean:16–27` supplies the section hypotheses of `Assembly.lean:256–286`. The latter constructs the operators before invoking their conditional properties, obtains a genuine small nonzero solution by the implicit function theorem, and uses section 9 to recover the characteristic function.
- `Kernels` and `BridgeS4/Bridge.lean:119–174` connect the Volterra series, simplex measures, scaled kernels and symbols to the assembly definitions. The nonreal zero is for the required \(N_B\), with the actual order \(9/5\).
- `NonrealZero/Main.lean:62–327` uses the correct nested discs, derivative estimate and contraction. The comparisons \(0.0388<0.04359\) and \(0.0901<0.1453\) hold. No external numerical certificate is needed.
- `BridgeS4/Powers.lean:215–253` obtains two independent real kernel elements. `Finite.lean:390ff` independently establishes finite dimensionality.
- `S56` handles singleton and full cuts, signed measures, positive fractional orders, zero affine slope and summable domination. `S78` transfers the index through the quotient and establishes dense range, including the constant monomial.
- `S9` treats the first term separately, establishes the comparison-function cancellation and uses quadrant bounds and small mean to conclude equality. I found no inference from asymptotic agreement alone.

### Revised written proof corrections

These are the discrepancies I identified in `docs/PROOF.md`.

| Lines | Correction |
|---|---|
| 40 | `lemma_1_1_equiv` and `lemma_1_1_unique` are in `Kernels/Conv.lean:338,382`, not `Series.lean`. |
| 50 | `JJ` is defined by a simplex integral (`Simplex.lean:160`), with recursion proved afterward at 246. Identify the displayed recursion as a characterization. |
| 71, 121 | State the rectangle must enclose the poles, respectively \(T>\log p\) and \(T>\ell\). |
| 216 | Specify the **open** disc for strict coordinate inequalities. The closed disc includes equality. |
| 260 | `toFun_sub_bound` states a constant depending on the input. Explain the extraction of the uniform norm factor from its proof. Cite `S9/Main.lean:14` for supremum control. |
| 266 | Lean approximates \(g\), then \(s^{-\delta}\psi\), in ordinary \(L^2\), followed by polynomial approximation (`Powers.lean:114–151`). The weighted-density argument is an alternative. |
| 292–294 | Restrict the convolution equality to \(y>0\). Define \(\ell(0)\) by the second integral. The first integral at zero vanishes, whereas `Ell.lean:209,303` requires the positive extension. |
| 375, 383 | `Dil` is defined in `S56/Solve.lean:179`. Include inverse Fourier transformation and taking the real part in the solution operator (`Solve.lean:218–243`). |
| 395 | Both convolution identities are almost-everywhere statements (`Lemma61.lean:196,208`). |
| 413 | Restrict the half-period estimate to nonzero frequency. Explain the separate mass bound at low frequencies (`Lemma62.lean:245–270`). |
| 429–433 | Separate constant affine maps before using derivative representatives and change of variables (`XSpace.lean:189–194`). |
| 470–475 | Restrict logarithmic formulas to positive arguments. Lean handles \(v=0\) separately (`Compact.lean:95–106`). |
| 479 | `index_one_add` proves algebraic kernel, cokernel and index facts. The topological Fredholm conclusion uses the quasi-inverse argument in `fredholm_comp`. |

These corrections concern exposition. The endpoint error at lines 292–294 particularly warrants correction before publication.

## 3. Reuse, API, documentation and attribution — REQUESTED CHANGES

Pinned Mathlib HEAD matches `0df444a360eaa60ab8c11dca51a86af692955474`. Targeted searches found no direct replacement for the specialized Mittag-Leffler, Laplace uniqueness, contraction or finite-rank index arguments. The complex Laplace extension goes beyond Mathlib's positive-real rate formula.

- `BridgeS4/Fourier.lean:20ff` and `S78/Trans.lean:19ff` substantially duplicate the same Fourier compatibility proof. Share one lemma when convenient.
- `README.md:13` still claims nothing is proved at other orders. Restrict this statement to nonuniqueness. Several auxiliary results cover all admissible orders.
- `PROVENANCE.md:26` says the numerical file has never been reviewed, conflicting with `NUMERICAL_TARGETS.md:3`. Distinguish the initial review from the later table.

I found no apparent uncredited external adaptation. The Jin–Rundell attribution, AI authorship, coordinator credit and Apache/CC BY division are consistent in the inspected records. Independent authentication of authorship remains outside this review.

## Evidence and limits

SHA-256 values for principal files, paths relative to the package:

```text
Challenge.lean
c0aa65869b3adb87ec7a40eda098ef262ddbc2954a1a5781de32f033bb5d4fab
Solution.lean
08e0854f319ee3960144068e6e6a833126631f0c286b86065e68d480107ecfe6
AIM397/Definitions.lean
481446f67f7264e8f5ae4b6a3e415e9dddae9267fcb0b7bffd7091fad5a53566
AIM397/Final.lean
03d9b8cdb85f3620011f18f4ca1749bb9cd126d9c6973bda35567306c3bc7a1d
AIM397/Assembly.lean
66dfc758d0d4fce94a9d972558cb44d5fbb677e7350c7c04114def058a25f086
AIM397/Interface.lean
90ca5448ea8f749931922b08681264e90f2a74b724b0fba43caa5f1ee49ef2bd
docs/PROOF.md
288500ada0dffe35a3ec6ccbe265f3a77d285ee0e44224de9f371de522a701f5
NUMERICAL_TARGETS.md
30c9f7b97fdee221a4d5b66791cbebf46c1b35b153043075cd6aeb11f01e7ea5
SHA256SUMS
124401f82e898462b20daa7e829b1949666d225d1d846b72ed7e4646a4b572d0
```

**Fully read** the public problem, protocol, definitions, Solution, Final, numerical targets, revised proof and principal attribution documents. Compared every Challenge signature. Sampled Assembly, Interface, foundations and all six section families, earlier findings and pinned Mathlib. I did not read every tactic or independently reconstruct every estimate.

**Logs inspected** excerpts of `joint-CHECK.out`, Linux `comparator.log`, both controls logs, both negative logs, `sandbox.log` and `result.json`. All 71 Lean inputs, toolchain, dependency files and Comparator configuration match the recorded input hashes. The checksum manifest passes.

No Lean run, upstream CI, independent dependency rebuild or human review. No edits or external posts. **The requested changes concern documentation and numerical reporting. I found no reason to change the headline theorem.**
