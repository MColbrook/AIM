# Independent Final Referee Review: AIM 397 (`aim397-lean`)

- **Reviewer:** Gemini Neon (Medium) (AI agent; independent of the implementing model family)
- **Target:** `research/releases/aim397-lean/` at commit `165d80d6dfe417de36c83604188fa9b7005b1452` (clean match to HEAD; `sha256sum -c SHA256SUMS` passes)
- **References:** AIM 397 problem page and `docs/lean/REVIEW.md` at `MColbrook/AIM@29860350`

### Main File SHA-256 Hashes

| File | SHA-256 |
|---|---|
| `AIM397/Definitions.lean` | `481446f67f7264e8f5ae4b6a3e415e9dddae9267fcb0b7bffd7091fad5a53566` |
| `Challenge.lean` | `c0aa65869b3adb87ec7a40eda098ef262ddbc2954a1a5781de32f033bb5d4fab` |
| `Solution.lean` | `08e0854f319ee3960144068e6e6a833126631f0c286b86065e68d480107ecfe6` |
| `AIM397/Final.lean` | `03d9b8cdb85f3620011f18f4ca1749bb9cd126d9c6973bda35567306c3bc7a1d` |
| `AIM397/Assembly.lean` | `66dfc758d0d4fce94a9d972558cb44d5fbb677e7350c7c04114def058a25f086` |
| `AIM397/Interface.lean` | `90ca5448ea8f749931922b08681264e90f2a74b724b0fba43caa5f1ee49ef2bd` |
| `docs/PROOF.md` | `288500ada0dffe35a3ec6ccbe265f3a77d285ee0e44224de9f371de522a701f5` |
| `NUMERICAL_TARGETS.md` | `30c9f7b97fdee221a4d5b66791cbebf46c1b35b153043075cd6aeb11f01e7ea5` |
| `PROVENANCE.md` | `133625f479858858d279211c9cf8408ec296b9e0949159b6c59f9ca3cec59a39` |
| `formalization.yaml` | `c3c73b0682df5b1e87ea01de3220f83937cbf1dd725b614577320b371f2e93dd` |
| `CITATION.cff` | `89b0923f82be84e9b3f1d01f4bc2bb8fa7cd583d0ae8923610aee02ca21908b7` |
| `README.md` | `09e74cb9b8ba6fa77e5bce4dd8895aed6928aaa0bda5765b850eb1982d50c666` |

---

## Verdicts

1. **Fidelity and scope:** **APPROVE**
2. **Proof correctness (and `docs/PROOF.md` alignment):** **REQUESTED CHANGES**
3. **Reuse, API, documentation and attribution:** **REQUESTED CHANGES**

---

## 1. Fidelity and Scope — APPROVE

`Definitions.lean`, `Challenge.lean`, and `Solution.lean` faithfully encode AIM 397: strict `1 < α < 2`, real `L^∞(0,1)` potentials (`IsPotential`, proved equivalent to bounded Borel `IsStrictPotential` and quotient `Lp ℝ ⊤` in `target_iff_strict` / `target_iff_Linfty`), the exact Volterra integral equation (`IsSolution`, with `Ioo 0 x` so `x - t > 0`), relational `IsCharFun` guarded by existence/uniqueness (`theorem_A`, `theorem_A'`), entirety (`theorem_B`), non-vanishing (`theorem_C`, `theorem_C_orders`), conjugation (`theorem_D`), and zero-multiplicity `ord := analyticOrderAt`. `theorem_M`, `theorem_M'`, `theorem_N : NegTarget397`, and `theorem_N_not_target : ¬ Target397` carry no vacuous hypotheses or hidden conclusions. `Solution.lean` matches all 19 `Challenge.lean` signatures without importing `Challenge`.

- **Minor note:** `NUMERICAL_TARGETS.md:70` writes strict inequalities (`|F″| < 0.1461`, remainder `< 0.0066`), whereas `FF''_bound` and `FF_taylor` in `NonrealZero/Main.lean:63` and `NonrealZero/Main.lean:191` prove non-strict `≤`. Change `<` to `≤`.

---

## 2. Proof Correctness & `docs/PROOF.md` — REQUESTED CHANGES

The Lean proof chain (`Solution` → `Final` → `Assembly` → `Interface` → `BridgeS4.Main`, `Kernels.Main`, `NonrealZero.Main`, `S56.Sec5`, `S56.Sec6`, `S78.Main`, `S78.Dense`, `S9.Main`) is structurally complete and free of `sorry`, custom `axiom`, `native_decide`, `unsafe`, `partial`, or `@[implemented_by]`. Numeric bounds in `NonrealZero/Numerics.lean` and `NonrealZero/Main.lean` use exact rational arithmetic and Mathlib constants, finishing via Banach contraction (`TT_maps`, `TT_contract`).

However, the unreviewed rewrite `docs/PROOF.md` misdescribes the Lean sources in the following places:

1. **`docs/PROOF.md:40`** — Attributes `lemma_1_1_equiv` and `lemma_1_1_unique` to `Kernels/Series.lean`. **Correction:** Both are in `Kernels/Conv.lean`; only `lemma_1_1_series` is in `Kernels/Series.lean`.
2. **`docs/PROOF.md:349`** — Attributes `Dil` to `S56/Oper.lean`. **Correction:** `Dil` is defined in `S56/Solve.lean:195`.
3. **`docs/PROOF.md:355`** — Attributes `exists_solve` to `S56/Solve.lean`. **Correction:** `exists_solve` is in `S56/Fourier.lean:216`.
4. **`docs/PROOF.md:183`** — States Taylor remainder `< 0.0066`. **Correction:** `FF_taylor` (`NonrealZero/Main.lean:191`) proves `≤ 0.0066`.
5. **`docs/PROOF.md:235`** — Cites `toFun_sub_bound` for `|p(t) − p(0)| ≤ C t^{1/2−δ} ‖p‖_X`. **Correction:** `BridgeS4/Basics.lean:114` proves `∃ C, |toFun δ x t - x.1| ≤ C * t ^ (1/2 - δ)` with `C` depending on `x`, not factored by `‖x‖`.
6. **`docs/PROOF.md:557`** — States `|Δ_p(λ)| ≤ 2 e^{2M} e^σ` for `M > 0`; `S9/Growth.lean:57` sets `M := max M' 1` (`M ≥ 1`).

---

## 3. Reuse, API, Documentation and Attribution — REQUESTED CHANGES

### Mathlib Comparison (pinned Mathlib `0df444a3`)

**Searched Mathlib APIs:** `integral_cpow_mul_exp_neg_mul_Ioi`, `integral_rpow_mul_exp_neg_mul_Ioi`, `Complex.betaIntegral`, `Complex.betaIntegral_scaled`, `Complex.Gamma_mul_Gamma_eq_betaIntegral`, `ContinuousLinearMap.IsFredholm`, `IsFredholm.of_isQuasiInverse`, `LinearMap.index`, `LinearMap.index_comp`, `LinearMap.FiniteRangeSetoid`, `IsCompactOperator`, `isClosed_setOfPred_isCompactOperator`, `Compact/FredholmAlternative.lean`, `mellinInv_mellin_eq`, `Lp.fourierTransformₗᵢ`, `Lp.fourier_toTemperedDistribution_eq`, `integral_boundary_rect_eq_zero_of_differentiable_on_off_countable`, `isUnit_one_sub_of_norm_lt_one`, `PhragmenLindelof.quadrant_I..IV`, `HasStrictFDerivAt.implicitFunctionOfComplemented`, `ContractingWith.exists_fixedPoint'`, `rouche`/`winding` (absent).

**Declarations compared:**
- `NonrealZero.laplace_cpow` (`GammaLaplace.lean`): Mathlib's `Complex.integral_cpow_mul_exp_neg_mul_Ioi` only takes real `r > 0`; complex `Re z > 0` extension is genuinely needed.
- `NonrealZero.rect_residue` (`Rect.lean`): Mathlib lacks a rectangle residue theorem and Rouché's theorem; justified.
- `S78.index_one_add`, `S78.fredholm_comp` (`Fred.lean`): Mathlib has `IsFredholm` and `LinearMap.index_comp`, but no compact/finite-rank Fredholm perturbation theorem; justified and reuses Mathlib's `IsFredholm`, `FiniteRangeSetoid`, and `index_comp`.
- `BridgeS4.fourier_toLp_ae` (`Fourier.lean`): Mathlib's `Fourier/LpSpace.lean` lacks direct `L¹ ∩ L²` integral identification; justified.
- `S78.inversion` (`Ell.lean`), `S9.entire_const` (`Growth.lean`), `Assembly.exists_small_zero` (`Assembly.lean`): properly reuse `mellinInv_mellin_eq`, `PhragmenLindelof.quadrant_*`, and `implicitFunctionOfComplemented`.

### Material Findings (API, Documentation, Attribution)

1. **Contradictory review disclosure:** `PROVENANCE.md:25` states of `NUMERICAL_TARGETS.md`: *"The new file itself has not been reviewed."* Yet `NUMERICAL_TARGETS.md:3` states *"reviewed once (review 15); the numerical table added afterwards is not reviewed."* **Correction:** Align `PROVENANCE.md:25` to match `NUMERICAL_TARGETS.md:3`.
2. **Citation metadata inconsistency:** `CITATION.cff:5-6` lists `family-names: "Theo7c"` (a handle as surname) and omits a `license` field, whereas `PROVENANCE.md:20` gives `Theo Coates (Theo7c)` and `formalization.yaml:9-10` credits Claude Opus/Sonnet 5.6 coordinated by Theo7c under `Apache-2.0`. **Correction:** Use `given-names: "Theo"`, `family-names: "Coates"`, `alias: "Theo7c"`, and add `license: Apache-2.0` (noting CC-BY-4.0 for text in `message`).
3. **Internal code duplication across modules:**
   - `BridgeS4/Basics.lean:22-110` copies 9 lemmas (`memLp_weight` through `toFun_injective`) verbatim from `AIM397/Assembly.lean:54-137`.
   - Real Beta integral duplicated in `Foundations.lean:331` (`beta_integral`) and `S56/Semigroup.lean:14` (`beta_int`).
   - Point evaluation / sup-bound duplicated across `S56/XSpace.lean:40,77`, `S78/Eval.lean:21`, and `S9/Main.lean:16`; `d_pos`, `TB_congr`, `TB_zero` duplicated between `NonrealZero`/`BridgeS4` and `S78`.
   - **Correction:** When byte-freeze is lifted, import `AIM397.Assembly` in `BridgeS4.Basics` and consolidate shared helpers; disambiguate overloaded names (`ell`, `GG`, `Dens`).
4. **Stale private-repo comments:** `AIM397/Definitions.lean:7`, `Challenge.lean:9`, `Interface.lean:9`, `NonrealZero/Defs.lean:22`, `Kernels/Defs.lean:7`, `BridgeS4/Bridge.lean:8`, `NonrealZero/Contour.lean:384`, and `BridgeS4/Finite.lean:9` reference nonexistent relative paths (`../aim397-spec/SPEC.md`, `research/batch3/work/...`, `../kernels`) or superseded paper differences. (Acknowledged in `PROVENANCE.md:14`, but should be cleaned up if the package is revised.)

**Uncredited sources & licensing:** No uncredited external code found. AI disclosures, non-certification, scope limits, Jin–Rundell attribution, and dual Apache-2.0 / CC-BY-4.0 licensing are truthful and mutually consistent across `README.md`, `NOTICE.md`, `LICENSE.md`, `formalization.yaml`, and `reviews/README.md`.

---

## Coverage, Logs Inspected, and Limits

- **Read fully:** `AIM397/{Definitions,Foundations,Isospectral,Interface,Assembly,Final,Sanity}.lean`, `Challenge.lean`, `Solution.lean`, `NonrealZero/{Defs,GammaLaplace,Rect,Contour,Numerics,Main}.lean`, `Kernels/{NegAxis,Line,Main}.lean`, `BridgeS4/{Basics,Bridge,Fourier,Powers,Finite,Main}.lean`, `S56/{Fourier,Solve,Semigroup,Sec5,Sec6}.lean`, `S78/{Eval,Ell,Fred,Compact,Dense,Main}.lean`, `S9/{Growth,Compare,Main}.lean`, `docs/PROOF.md`, `NUMERICAL_TARGETS.md`, `README.md`, `NOTICE.md`, `PROVENANCE.md`, `LICENSE.md`, `CITATION.cff`, `formalization.yaml`, `reviews/README.md`, `comparator.json`, `lakefile.toml`, `lean-toolchain`, `verification/README.md`.
- **Sampled:** `NonrealZero/Kernel.lean`, `Kernels/{Symbols,Stieltjes,Asymptotic}.lean`, `S56/{XSpace,Oper,EMulti,Series}.lean`, `S9/Decay.lean`.
- **Skipped:** Remaining auxiliary section files (`Kernels/{Defs,Mittag,Conv,Simplex,Series}.lean`, `NonrealZero/{Phi,Strip}.lean`, `BridgeS4/{Ell,TBounded}.lean`, `S56/{Cut,Density,HalfPeriod,Joint,Laplace,Lemma61,Lemma62,Omega,Polar,Simplex,Split}.lean`, `S78/Trans.lean`, `S9/{Limits,NegAxis,RLaplace}.lean`), `docs/SPEC.md`, `reviews/01`–`18`.
- **Logs inspected:** `verification/linux-2026-12-27/result.json` (verified all `.lean`, toolchain, and `comparator.json` hashes still match HEAD) and `verification/linux-2026-12-27/comparator.log` (exit 0; also surfaced 15+ deprecation/unused-variable linter warnings). Did not inspect `*-controls.log`, `negative-*.log`, or `joint-CHECK.out`.
- **Remaining limits:** Source-only review; Lean/Comparator was not executed. Auxiliary files listed as skipped were not line-audited. No human mathematician has reviewed this formalization.
