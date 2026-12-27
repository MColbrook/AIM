# AIM 397 Adversarial Source-Only Review: `s5-s6/`, `Sec6` Interface Change, `final/`, and Statement Fidelity

- **Reviewer:** Gemini (AI, independent source-only adversarial review)
- **Date:** 2026-12-27
- **Base commit reviewed:** `dec6e8fd3af089582c5120ae15c2df25f225cf38`
- **Verdict:** **PASS WITH FIXES**
  - `s5-s6/` (`sec5`, `sec6`): **PASS** (source-only)
  - `assembly/AIM397/Interface.lean` & `Assembly.lean` (`Sec6` change): **PASS**
  - Frozen `Definitions.lean` / `Challenge.lean` statement fidelity & non-degeneracy: **PASS** (with explicit scope boundaries documented below)
  - `final/` (`Final.lean`, `Match.lean`, `check.sh`): **FIXES REQUIRED** (1 build-breaking omission in `final/check.sh`, plus audit-hardening and `Challenge` coverage fixes in `Match.lean` / `Final.lean` / `check.sh`)

---

## 1. Required Fixes in `final/`

### 1.1 [BLOCKING] `final/check.sh` omits `AIM397/Sanity.lean`, breaking clean builds

- **Evidence:**
  - `research/batch3/work/aim397-proofs/s5-s6/S56/Simplex.lean:1` has `import AIM397.Sanity`.
  - `research/batch3/work/aim397-proofs/s5-s6/S56/XSpace.lean:2` has `import AIM397.Sanity`.
  - `research/batch3/work/aim397-proofs/final/check.sh:34` only builds `mods "$P/assembly" AIM397 Interface Assembly`, omitting `Sanity` (compare `s5-s6/check.sh:33`, which builds `Interface Assembly Sanity`).
  - `research/batch3/work/aim397-proofs/final/check.sh:40-42` also omits `AIM397/Sanity.lean` from the forbidden-word scan.
- **Impact:** From an empty `$OUT`, `final/check.sh` will fail when compiling `S56/Simplex.lean`.
- **Fix:** Change `final/check.sh:34` to `mods "$P/assembly" AIM397 Interface Assembly Sanity`, and include `"$P"/assembly/AIM397/Sanity.lean` (or the directory `"$P"/assembly/AIM397`) in the forbidden-word scan.

### 1.2 [HIGH] `final/Match.lean` and `final/check.sh` audit hardening (ways `Match.lean` / `check.sh` can be fooled)

1. **Axioms are only printed, not asserted (`final/Match.lean:27-29`):**
   `#print axioms AIM397.Final.theorem_M` (and `theorem_N`, `theorem_N_not_target`) prints to stdout but never fails Lean if `sorryAx`, `Lean.ofReduceBool`, `Lean.trustCompiler`, or a custom axiom is present. A caller checking only `check.sh`'s exit status would be fooled.
   - **Fix:** Inside the `run_cmd` block of `Match.lean`, call `Lean.collectAxioms` on each exported theorem and `throwError` if any axiom is outside `[``propext, ``Classical.choice, ``Quot.sound]`.
2. **Missing universe-parameter checks on final theorems (`final/Match.lean:13,19,22`):**
   `Match.lean:10` checks `a.levelParams.isEmpty` for the frozen `Challenge` statements, but never checks `levelParams.isEmpty` on `AIM397.Assembly.StatementM`, `AIM397.Final.theorem_M`, `AIM397.Final.theorem_N`, or `AIM397.Final.theorem_N_not_target` (unlike `assembly/Match.lean:18` and `foundations/Match.lean:15`).
   - **Fix:** Check `s.levelParams.isEmpty`, `m.levelParams.isEmpty`, and `t.levelParams.isEmpty`.
3. **Avoid the `StatementM` alias & `_proof_i` `Expr.replace` hack (`final/Final.lean:15`, `final/Match.lean:13-20`):**
   `Final.lean:15` types `theorem_M` as `StatementM`, forcing `Match.lean:15-18` to do a single-pass `Expr.replace` substituting `AIM397.Assembly.StatementM._proof_i` constants (and without checking `s.safety` or reducibility). While safe against the current `Interface.lean`, stating `theorem_M` in `Final.lean` directly with the literal frozen type `∃ p : ℝ → ℝ, ContinuousOn p (Icc (0 : ℝ) 1) ∧ ...` (which is definitionally equal to `StatementM`) lets `Match.lean` compare `m.type == (← frozen `theorem_M)` directly with no substitution logic.
4. **`Challenge.lean` compiled before `Final.lean` (`final/check.sh:30`):**
   `final/check.sh:30` compiles `AIM397/Challenge.lean` into `$OUT/AIM397/Challenge.olean` *before* compiling any proof module. Putting `Challenge.olean` on `LEAN_PATH` during proof compilation weakens isolation; it should be compiled *after* `Final.lean`, immediately before `Match.lean`. (Source scan confirmed none of the 68 modules imported by `Final.lean` currently imports `Challenge`.)
5. **Non-failing, incomplete forbidden-word grep (`final/check.sh:40-42`):**
   The grep only echoes `"FOUND (check whether only comments)"` without exiting nonzero, omits `AIM397/Sanity.lean`, and omits trust-escape keywords `csimp`, `extern`, `set_option`, `elab`, `macro`, `syntax`, `opaque`, `partial`, `ofReduceBool`, `trustCompiler`, `sorryAx`.
6. **VM-subversion note on `run_cmd`:**
   Because `Match.lean:7` executes `run_cmd` in the Lean VM/elaborator inside the same environment that imports `Final`, a malicious `@[implemented_by]`, `@[csimp]`, `extern`, `macro`, or `elab` in any imported module could in principle subvert `Match.lean` itself. Source inspection across all 71 `.lean` files confirmed none of these constructs appear anywhere in the codebase (see Section 5), and a clean upstream Comparator run remains mandatory per `SPEC.md` §1.

### 1.3 [MEDIUM] `final/` only exports and matches 3 of 19 frozen `Challenge.lean` theorems

- **Evidence:**
  - `research/batch3/work/aim397-boundary/AIM397/Challenge.lean` declares 19 frozen theorems (`gamma_pos`, `integrand_integrable`, `theorem_A`, `theorem_A'`, `theorem_Q`, `theorem_B`, `theorem_C`, `theorem_C_orders`, `theorem_D`, `theorem_M`, `theorem_M'`, `theorem_N`, `theorem_N_not_target`, `target_iff_strict`, `target_iff_Linfty`, `sanity_series`, `sanity_shift`, `sanity_strictMono`, `sanity_constants`).
  - `research/batch3/work/aim397-proofs/final/Final.lean:15-24` and `final/Match.lean:21-29` only export/check `theorem_M`, `theorem_N`, and `theorem_N_not_target`.
  - `final/check.sh` does not even build `isospectral/AIM397/Isospectral.lean` (which proves `theorem_B`, `theorem_C`, `theorem_C_orders`, `theorem_D`, `target_iff_strict`, `target_iff_Linfty`).
- **Why this matters:** As `research/batch3/work/aim397-spec/SPEC.md` Section 4 explicitly stresses, `theorem_N_of_M` (`assembly/AIM397/Assembly.lean:38-42`) sets `D₁ = D₂ = D` and proves `∀ lam, ord D₁ lam = ord D₂ lam` by `fun _ => rfl`, so `theorem_N`'s proof term does not invoke `theorem_B` or `theorem_C`. Exporting and matching all 19 frozen theorems in the single final build is what certifies that `IsCharFun` and `ord` are non-degenerate.
- **Fix:** Add `AIM397.Isospectral` to `final/check.sh`, re-export all 19 theorems in `Final.lean` (from `Foundations`, `Isospectral`, `Assembly`, and `Final`), and verify all 19 against `AIM397.Challenge` (plus axioms) in `final/Match.lean`.

---

## 2. Review of `s5-s6/` and the `Sec6` Interface Change

### 2.1 `Sec6` change in `assembly/AIM397/Interface.lean` and `Assembly.lean`

- `assembly/AIM397/Interface.lean:238-250` (commit `a5ac55fb`) strengthens `Sec6` by requiring, for every `x` with `‖x‖ < r₀`, a uniform summable majorant `B : ℕ → ℝ` with `|PhiTerm (toFun δ x) m v| ≤ B m` for all `m : ℕ` and `v ∈ Ioo 0 1`, in addition to pointwise absolute summability and `Yfun δ T (Φ x) v = PhiFun (toFun δ x) v`.
- `assembly/AIM397/Assembly.lean:273` updates the projection to `((hΦ x (hxε.trans_le (min_le_left _ _))).2 v hv).2`.
- `Assembly.lean:254-290` (`theorem_M_of_sections`) cleanly combines `Sec3`, `Sec4`, `Sec6`, `Sec7`, `Sec8`, `Sec9` via `exists_small_zero` (`HasStrictFDerivAt.implicitFunctionOfComplemented` on Banach spaces `X` and `Y T = X ⧸ T.ker`, with `L.ker.ClosedComplemented` from Fredholmness and `2 ≤ finrank ℝ L.ker` from `prop_8_2`) and `Foundations.theorem_A'` at `q = 0`. No gaps or hidden hypotheses found.

### 2.2 `s5-s6/` (`Sec5` and `Sec6`)

All 20 files in `research/batch3/work/aim397-proofs/s5-s6/S56/` (5,097 lines) plus `Audit.lean`, `check.sh`, and `CHECK.out` were read in full.

- **Section 5 chain (`Simplex.lean`, `Polar.lean`, `Split.lean`, `Cut.lean`, `Joint.lean`, `Density.lean`, `Laplace.lean`, `Sec5.lean`):**
  - `Simplex.lean` and `Polar.lean` establish polar coordinates (`lintegral_cone`) and simplex splitting (`lintegral_simplex_split`) cleanly at the `ENNReal` measure level before converting to Bochner integrals (`Split.lean:62-91`).
  - `Split.lean:109-252` (`chain`) proves `∫_Σ ∏ p(x_h) = (∫₀¹ p)^n / n!` by reverse induction on `Fin (n + 1)` and FTC.
  - `Cut.lean` and `Joint.lean` couple `simplex Finset.univ` with `ray S` and push forward along `psi S` via `withDensity` (`Ker.joint`, `Joint.lean:166-223`), matching the exact `cutMeasure`, `Lam`, `cutLen`, and `Dens` definitions of `Interface.lean`.
  - `Density.lean:94-171` (`Ker.density`) proves that on measurable `s ⊆ Ico 0 1`, the pushforward of `c^|S| g dl ⊗ ray S` under `Vfun S` has density `Dens p n S`.
  - `Sec5.lean:345-372` (`sec5 : Sec1Kernels → Sec5`): extends `p` from `[0, 1]` to `ℝ` via `projIcc 0 1`, uses `AIM397.Assembly.E_one` for `n = 1`, splits signed pushforward measures into `muP` and `muN` supported on `[0, ∞)` (`pos_Iio`), proves total variation bound `≤ 2^(n+1) M^n / n!` (`Ker.mu_mass`, `Sec5.lean:183-222`), shows `S = univ` contributes `0` on `[0, 1)` because `Vfun univ ≥ 1` a.e. (`Ker.V_univ`, `Sec5.lean:134-138`, `253-259`), and derives the Laplace identity (`fTerm_eq` + `Ker.laplace`). Every clause of `Sec5` in `Interface.lean:221-233` matches.
- **Section 6 chain (`XSpace.lean`, `Omega.lean`, `EMulti.lean`, `Semigroup.lean`, `Series.lean`, `Fourier.lean`, `Solve.lean`, `HalfPeriod.lean`, `Oper.lean`, `Lemma62.lean`, `Lemma61.lean`, `Sec6.lean`):**
  - `XSpace.lean`: bounded point evaluation `evL`, algebra/product bounds (`InX.mul`, `InX.prod`), affine composition (`InX.comp_affine`), and `aemeasurable_X` via separable evaluation on `[0, 1] ∩ ℚ` (uses Polish/Lusin `Continuous.measurableEmbedding` on `X`).
  - `Omega.lean`: constructs the `ENNReal` majorant `om δ S z`, proves `∫⁻ om ≤ 2(n+1)² AA^(n+1)` (`Ker.lintegral_om`, `Omega.lean:321-383`) and the pointwise bound `t^δ (tail (cutLen ...) h)^(-δ) ≤ om.toReal` (`Good.om_bound`, `Omega.lean:386-481`), handling both `Fin.last n ∈ S` and `Fin.last n ∉ S` (the delicate case from `SPEC.md` §6, using `∃ i ∈ S, θ_i ≥ 1/|S|` and `1 - Λ ≥ (1/|S|) r_i/(1+r_i)`).
  - `EMulti.lean`: constructs `E_n` as a `ContinuousMultilinearMap` on `X` via Bochner integration (`DX`) with geometric-times-cubic norm bound `CE h1 n` (`Ker.exists_EX`, `EMulti.lean:245-301`).
  - `Semigroup.lean`: proves `RL κ (RL lam f) = RL (κ + lam) f` on `[0, 1]` for continuous `f` via Fubini and `Complex.betaIntegral_scaled`.
  - `Series.lean`: assembles `ps : FormalMultilinearSeries ℝ X (Y T)` with `ps 0 = 0`, `ps 1 = L`, `ps (m + 2) = G m ∘ EX (m + 2)`, proves positive convergence radius `ρ⁻¹`, `ContDiffOn ℝ 1` via `HasFPowerSeriesOnBall.analyticOnNhd.contDiffOn_of_completeSpace`, `Φ 0 = 0`, `HasFDerivAt Φ L 0`, and the uniform geometric dominating bound `B m` (`Series.lean:171-190`) matching the updated `Sec6` interface.
  - `Fourier.lean` & `Solve.lean`: proves `exists_solve` on `L²(ℝ; ℂ)` via Plancherel (`Lp.fourierTransformₗᵢ`), transfers to `L²(0, 1; ℝ)` via `t = e^{-x}` (`exists_U`, `exists_V`), and solves forward dilation equations `Dil μ (R f) =ᵐ Dil ν f` (`exists_solve01`, `Solve.lean:219-248`) using `μ (Iio 0) = ν (Iio 0) = 0`.
  - `HalfPeriod.lean` & `Oper.lean`: avoids Stirling via the elementary half-period cancellation bound `|∫₀^∞ φ(y) e^{iωy} dy| ≤ ∫₀^{π/|ω|} φ` (`half_period`, `HalfPeriod.lean:17-105`), giving `|sym (mβ δ) ξ| = O(‖P‖^{-β})`.
  - `Lemma62.lean`: solves `I^β = T_B ∘ R` by writing `t^β p` via `G : X →L[ℝ] H1` (`t^δ (t^β p)'`) and solving `Dil (mker δ b) (R₂ g) =ᵐ Dil (mβ δ) g`.
  - `Lemma61.lean`: solves `T_A J = T_B A₀` by splitting off the constant `p(1)` (matched by `(mA / mB) p(1)` using `mB > 0` from `Sec1Kernels`) and solving `Dil (cv (mker δ b) (mE δ)) (R₁ q) =ᵐ Dil (mker δ a) q` where `sym (mE δ) ξ = (pt δ ξ - 1)⁻¹`, using `‖N_A P / N_B P‖ ≤ C₃ ‖P‖⁻²` from `Sec3` and upgrading a.e. equality on `(0, 1)` to `[0, 1]` by continuity (`Ker.TA_cont`).
  - `Sec6.lean:14-18` (`sec6 : Sec1Kernels → Sec3 → Sec6`) joins `lemma61`, `lemma62`, and `Ker.series`.
- **Minor non-blocking observations in `s5-s6/`:**
  - `s5-s6/CHECK.out` (recorded at commit `5831c9f`, after the last edit to `S56/*.lean`) shows exit status 0 and standard axioms `[propext, Classical.choice, Quot.sound]` for `sec5` and `sec6`, but contains a tactic suggestion message (`Try this: ring_nf`) during `Lemma62` (`CHECK.out:107-113`) and minor linter warnings (`Split.lean:247`, `Series.lean:95`, `Fourier.lean:133`, `Solve.lean:214`, `Lemma61.lean:106`).
  - `s5-s6/check.sh:25` does not pass `-DautoImplicit=false`, whereas `final/check.sh:22` does; all modules should be verified under `-DautoImplicit=false` in the joint build.

---

## 3. Statement Fidelity & Degeneracy Audit (Frozen Boundary vs `SPEC.md`)

Freeze integrity was verified via `sha256sum -c FREEZE.sha256` in `research/batch3/work/aim397-boundary/`: all five files (`AIM397/Definitions.lean`, `AIM397/Challenge.lean`, `Audit.lean`, `check.sh`, `../aim397-spec/SPEC.md`) match `FREEZE.sha256`.

| Frozen definition (`AIM397/Definitions.lean`) | Comparison with `SPEC.md` & adversarial attack result |
|---|---|
| `IsPotential` (`Definitions.lean:15-17`) | `AEMeasurable q` on `volume.restrict (Ioo 0 1)` + essential bound `∃ M, ∀ᵐ t, \|q t\| ≤ M`. Exact representative class of `L^∞((0,1); ℝ)`; `M ≥ 0` is forced since `volume (Ioo 0 1) = 1 > 0`. Matches `SPEC.md` §2.1. |
| `IsStrictPotential` (`Definitions.lean:21-22`) | Borel measurable on subtype `Ioo (0 : ℝ) 1` and everywhere bounded on `(0,1)`. Matches `SPEC.md` §2.4. `theorem_M'` puts the counterexample `p` in this stricter class too. |
| `PotentialEq` (`Definitions.lean:25-26`) | `q₁ =ᵐ[volume.restrict (Ioo 0 1)] q₂`. Null-set perturbations cannot satisfy `¬ PotentialEq`; `theorem_M'` proves `¬ PotentialEq p 0` for continuous nonzero `p` on `[0,1]`. Matches `SPEC.md` §2.4, §3. |
| `volterraIntegrand` & `IsSolution` (`Definitions.lean:30-40`) | `u x = x + (1/Γ(α)) ∫ t in Ioo 0 x, (x - t)^(α - 1) * (q t - lam) * u t` for `x ∈ Icc 0 1`, `ContinuousOn u (Icc 0 1)`. **No junk values:** on `Ioo 0 x` (`x ∈ [0,1]`), `0 < t < x ≤ 1` so `x - t > 0` (no negative-base real power) and `(x - t)^(α - 1)` is continuous and bounded by `1` for `α ∈ (1,2)`; `Real.Gamma α > 0` (`gamma_pos`); the integrand is always Bochner-integrable (`integrand_integrable`), so Lean's `∫ = 0` convention for non-integrable functions is never triggered. At `x = 0`, `Ioo 0 0 = ∅` forces `u 0 = 0`. **Fractional derivative fidelity:** for `1 < α < 2`, applying `I^α` to `-^C D_{0+}^α u + q u = λ u` with `u(0) = 0, u'(0) = 1` yields `u(x) - x = I^α((q - λ) u)(x)` (with free term `x` distinguishing Caputo from Riemann–Liouville, and reducing at `α → 2` to `-u'' + q u = λ u`, `D₀(λ) = sin(√λ)/√λ`). Moreover, `p ∈ X ⊂ AC([0,1])` has `t^δ p' ∈ L²`, so `u' ∈ AC([0,1])` and `u'' ∈ L¹(0,1)`, meaning the classical Caputo derivative `I^{2-α} u''` also exists literally for the counterexample. |
| `IsCharFun` (`Definitions.lean:44-45`) | `∀ lam : ℂ, ∃ u, IsSolution α q lam u ∧ u 1 = D lam`. **Not degenerate:** `Foundations.theorem_A` & `theorem_A'` prove existence and uniqueness of `u` on `[0,1]` and hence a unique `D` for every `α ∈ (1,2)` and every `IsPotential q`; `sanity_series`, `sanity_shift`, and `sanity_constants` confirm `D` genuinely depends on `q` (`D_{α,c}(λ) = D_{α,0}(λ - c)` and distinct constants give distinct `D`). |
| `ord` (`Definitions.lean:51-52`) | `analyticOrderAt D lam : ℕ∞`. Mathlib assigns `0` where `D` is non-analytic and `⊤` where `D ≡ 0` locally. **Not trivially equal:** `Isospectral.theorem_B` proves `Differentiable ℂ D` (entire, hence analytic everywhere), `theorem_C` proves `(D (-s)).re ≥ 1` for `s ≥ ‖q‖_∞`, and `theorem_C_orders` proves `ord D lam ≠ ⊤` and `ord D lam = 0 ↔ D lam ≠ 0` for every potential. |
| `Target397` & `NegTarget397` (`Definitions.lean:56-67`) | Exact universal statement over `α ∈ (1,2)` and its exact existential negation. `9/5 ∈ (1,2)` strictly avoids the classical endpoint `α = 2`. `q₂ = 0` rules out classical reflection symmetry `q(1 - t)`. |

**Scope boundaries to keep explicit:**
1. `Target397` quantifies universally over `α ∈ (1, 2)` (`Definitions.lean:56`). `theorem_M` / `theorem_N` refutes this universal statement at the single order `α = 9/5` with `q₂ = 0`; it does not assert non-uniqueness for any other `α ∈ (1, 2)`.
2. `SPEC.md` §5 optional sanity check 4 (proving `Δ_{α,0}` has at least one zero in `ℂ`) is not in `Challenge.lean`. Even without it, `theorem_M` establishes exact equality of entire characteristic functions `D_p = D_0` (strictly stronger than zero-multiset coincidence), and mathematically `E_{9/5, 2}(-λ)` has order `5/9 ∉ ℕ`, hence infinitely many complex zeros.
3. Because `theorem_N` uses `fun _ => rfl` from `D₁ = D₂ = D`, certifying non-degeneracy of `ord` in the final package requires exporting and checking `Foundations` + `Isospectral` alongside `Final` (Section 1.3 above).

---

## 4. Joint Wiring Check (`final/Final.lean`)

- `Final.lean:15-24` correctly wires:
  - `BridgeS4.sec3 : Sec3` (`bridge-s4/BridgeS4/Bridge.lean:164`)
  - `BridgeS4.sec4 : Sec4` (`bridge-s4/BridgeS4/Main.lean:14`)
  - `S56.sec6 BridgeS4.sec1Kernels BridgeS4.sec3 : Sec6` (`s5-s6/S56/Sec6.lean:14`)
  - `S78.sec7 BridgeS4.sec1Kernels BridgeS4.sec3 BridgeS4.sec4 : Sec7` (`s7-s8/S78/Main.lean:26`)
  - `S78.sec8 BridgeS4.sec1Kernels BridgeS4.sec4 : Sec8` (`s7-s8/S78/Dense.lean:105`)
  - `S9.sec9 BridgeS4.sec1Series (S56.sec5 BridgeS4.sec1Kernels) : Sec9` (`s9/S9/Main.lean:45`)
  into `AIM397.Assembly.theorem_M_of_sections`, then derives `theorem_N` and `theorem_N_not_target`.
- Graph check on all 68 local modules in `Final.lean`'s transitive import closure:
  - Topological order in `final/check.sh` has zero inversions among listed modules, **except** `AIM397.Sanity` is missing (Section 1.1).
  - Zero modules in `Final.lean`'s import closure import `AIM397.Challenge`.

---

## 5. Trust-Escape & Forbidden-Construct Scan

A comment-stripped static scan was run across all **71** `.lean` files in `aim397-boundary/AIM397`, `foundations/AIM397`, `isospectral/AIM397`, `nonreal-zero/NonrealZero`, `kernels/Kernels`, `assembly/AIM397`, `bridge-s4/BridgeS4`, `s5-s6/S56`, `s7-s8/S78`, `s9/S9`, and `final/`, checking for `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, `extern`, `csimp`, `elab`, `elab_rules`, `macro`, `macro_rules`, `syntax`, `notation`, `infix*`, `prefix`, `postfix`, `set_option`, `debug`, `opaque`, `partial`, `run_cmd`, `initialize`, `builtin_initialize`, `ofReduceBool`, `trustCompiler`, `sorryAx`, `lcProof`, `Challenge`, `irreducible`/`reducible`/`semireducible`, `scoped`, `local`, `attribute`, `@[...]`, `#...`, and invisible/bidi Unicode characters.

- **Result:** Clean. Outside the 19 intentional `sorry`s in `aim397-boundary/AIM397/Challenge.lean` and the audit harness in `final/Match.lean`, the only hits in code are benign:
  - `assembly/AIM397/Assembly.lean:185` (`@[simp] lemma Yfun_mk`)
  - `s7-s8/S78/Ell.lean:107` (`@[simp] lemma line_re`)
  - `s7-s8/S78/Eval.lean:13`, `s7-s8/S78/Trans.lean:16` (`local notation "μ₀" => ...`)
  - `isospectral/AIM397/Isospectral.lean:19` (`local notation "𝓒" => ...`)
- Zero invisible/bidi Unicode characters found.

---

## 6. What I Did Not Check

1. **No Lean compilation, kernel execution, or Comparator run** was performed (forbidden by review instructions; lead is building). In particular, I did not verify whether any module outside `final/` triggers a `-DautoImplicit=false` error under `final/check.sh`, nor did I execute `final/Match.lean` or observe live `#print axioms` output for `AIM397.Final.*`.
2. **Line-by-line proof internals outside `s5-s6/`, `assembly/`, and `final/`:** I did not audit the internal proof bodies of `foundations/AIM397/Foundations.lean`, `isospectral/AIM397/Isospectral.lean`, `nonreal-zero/NonrealZero/*.lean` (beyond `Defs.lean`), `kernels/Kernels/*.lean`, `bridge-s4/BridgeS4/*.lean` (beyond `Main.lean` and exported declarations of `Bridge.lean`), `s7-s8/S78/*.lean` (beyond `Main.lean` and `Dense.lean`), or `s9/S9/*.lean` (beyond `Main.lean`), other than the codebase-wide trust-escape and import-graph scans.
3. **Upstream problem page & hand proof text:** I did not read upstream `MColbrook/AIM` `problems/397-can-one-dirichlet-spectrum-determine-a-caputo-potential.md` or `../aim397-existence-proof-20261227.md`, nor did I inspect any old AIM397 numerical stage folders or speed-up branches.
4. **Mathlib pin internals:** I did not inspect the Mathlib `0df444a360eaa60ab8c11dca51a86af692955474` library sources on disk.
