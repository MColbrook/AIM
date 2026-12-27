# Independent Source-Only Adversarial Review: `bridge-s4` and `s9`

- **Reviewer:** Gemini (source-only; no Lean/builds run, no subagents).
- **Date:** 2026-12-27.
- **Scope:** `research/batch3/work/aim397-proofs/bridge-s4/` (claims `Sec1Series`, `Sec1Kernels`, `Sec3`, `Sec4`) and `research/batch3/work/aim397-proofs/s9/` (claims `Sec9` given `Sec1Series` and `Sec5`), checked against `research/batch3/work/aim397-boundary/` (frozen), `research/batch3/work/aim397-proofs/assembly/AIM397/Interface.lean`, and `research/batch3/work/aim397-existence-proof-20261227.md` ("the paper").

## Verdicts

| Module | Claimed Statements | Verdict |
|---|---|---|
| `bridge-s4` | `Sec1Series`, `Sec1Kernels`, `Sec3`, `Sec4` | **PASS** |
| `s9` | `Sec1Series → Sec5 → Sec9` | **PASS** |
| `assembly/AIM397/Interface.lean` (scoped clauses) | `Sec1Series`, `Sec1Kernels`, `Sec3`, `Sec4`, `Sec5`, `Sec9` | **PASS** |

No soundness bugs, vacuous hypotheses, junk-value exploitations, contradictory assumptions, or forbidden Lean escapes (`sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, `partial`, `extern`) were found in `bridge-s4/BridgeS4/*.lean` or `s9/S9/*.lean`.

---

## 1. Frozen Boundary and Interface Audit

### 1.1 Frozen boundary integrity
- `sha256sum -c FREEZE.sha256` in `research/batch3/work/aim397-boundary/` passes for all five frozen files (`AIM397/Definitions.lean`, `AIM397/Challenge.lean`, `Audit.lean`, `check.sh`, `../aim397-spec/SPEC.md`).
- `research/batch3/work/aim397-proofs/assembly/AIM397/Interface.lean` has SHA-256 `12adf8aec547fd7c849d844f433eebbfb3023025f454dc428b4972c32950cdc1` (matching `bridge-s4/README.md:6`).
- `StatementM` (`Interface.lean:24-26`) matches `theorem_M` (`Challenge.lean:87-90`) verbatim.

### 1.2 Interface `Prop`s vs. the paper
- **`Sec1Series` (`Interface.lean:164-166`)**: Matches Lemma 1.1 (paper §1.1, eq. (1.1)) restricted to `ContinuousOn p (Icc 0 1)`. Non-vacuous because `ContinuousOn` implies `IsPotential` and `Foundations.theorem_A'` gives `IsCharFun`. `fTerm` (`Interface.lean:87-90`) matches (1.1), including `n = 0` giving `wKer lam 1`.
- **`Sec1Kernels` (`Interface.lean:170-182`)**: Matches Lemma 1.2, eq. (1.2), eq. (1.3) (weakened to `Re s ≥ 0` for integrability and `Re s > 0` for differentiability, vs. `Re s > -4/5` in the paper—strictly weaker and sufficient), and Lemma 1.3.
- **`Sec3` (`Interface.lean:186-193`)**: Matches Lemma 3.1, finiteness of `{P | 1 ≤ P.re ∧ N_B P = 0}`, existence of an admissible `δ ∈ (0, 1/2)`, and Corollary 3.2. `N_B P ≠ 0` on `P.re = 3/2 - δ` prevents `1/0 = 0` junk in `N_A P / N_B P`. (Minor: the first clause omits `0 < C`, but `0 ≤ C` is forced by nonnegativity of the norm.)
- **`Sec4` (`Interface.lean:197-205`)**: Matches boundedness of `T_B : X → X`, `FiniteDimensional ℝ T.ker ∧ 2 ≤ Module.finrank ℝ T.ker` (Lemma 4.3, omitting the unused upper bound `≤ d_0`), powers in `X` (for `3/2 - δ < P.re`, so `P - 1 ≠ 0` and `(0 : ℂ) ^ (P - 1) = 0` with no junk value), and density of polynomials in `X` (Lemma 4.2). `RepTB δ T` uniquely determines `T` (`Assembly.lean:193-195`).
- **`Sec5` (`Interface.lean:206-222`)** — adversarial stress-test:
  - *Not contradictory or too strong:* `∀ t ∈ Icc 0 1, |p t| ≤ M` forces `0 ≤ M`. For `p ≡ 0, M = 0`, `P = N = 0` satisfies all clauses. For general `p`, the paper's signed measure `μ_n = Σ_{S ≠ ∅} (-1)^k α^{-(n+1-k)} μ_{n,S}` has total variation `≤ (2^{n+1} - 1) α^{-(n+1)} M^n / n! < 2^{n+1} M^n / n!` since `α = 9/5 > 1`. Moreover, `Sec5` does not require `P, N` to be mutually singular (any positive decomposition works), and `P univ + N univ ≤ ENNReal.ofReal (...) < ⊤` automatically makes `P, N` finite measures.
  - *Sign and constant match:* `E n p v` (`Interface.lean:150-152`) has prefactor `-(alpha / c)` and `Sec5` (`Interface.lean:215`) multiplies by `-(c / alpha)`, giving density `+Σ_{S ≠ ∅, S proper} (-1)^|S| α^{-|Sᶜ|} Dens p n S v`, matching (5.1) and (5.3)–(5.4) (and checked at `n = 1` by `Sanity.lean:105-146`). In the Laplace identity (`Interface.lean:217-221`), for `n ≥ 1`, `((n - 1 : ℝ) * beta)` matches `(n - 1)β` without natural subtraction underflow, and the power `ρ^{n(1-α)-1} · ρ^α = ρ^{-(n-1)β}` matches (5.1). For `s = {0} ⊆ Ico 0 1`, `∫ v in {0}, E n p v = 0`, consistent with Lemma 5.1(1) (no atom at `0`).
- **`Sec9` (`Interface.lean:260-263`)**: Matches Proposition 9.1.
  - *`tsum` junk-value check:* `Sec9` assumes `∀ v ∈ Ioo 0 1, PhiFun (toFun δ x) v = 0` without an explicit `Summable` clause. This is **not** a junk-value exploit: `S9/NegAxis.lean:152-177` (`sum_zero`) proves `Summable (fun m => ∫ v in Ioo 0 1, ‖exp (-(ρ*v)) * GF p (m+1) v‖)` from `Sec5` alone, which forces a.e. absolute convergence of `∑' m, PhiTerm p m v` on `(0,1)`; and `Assembly.lean:273` only invokes `Sec9` on points where `Sec6` also provides pointwise absolute summability.

---

## 2. Review of `bridge-s4/`

### 2.1 `Bridge.lean` (`Sec1Series`, `Sec1Kernels`, `Sec3`)
- `Bridge.lean:22-32`: Direct definitional equalities (`rfl`) between `Assembly` and `Kernels` (`alpha`, `eKer`, `wKer`, `a`, `Afun`, `Bfun`, `N_A`), plus `beta_eq` by `norm_num`.
- `Bridge.lean:45-118`: `simplex_univ` proves `Assembly.simplex Finset.univ = Kernels.simplexMeasure n` by showing both equal `(volume.restrict (Kernels.reg n 1)).map consv`, and `fTerm_eq` lifts this to `fTerm p n lam = Kernels.fN alpha p n lam`.
- `Bridge.lean:128-172`: `sec1Series`, `sec1Kernels`, `sec3` forward cleanly to `Kernels.lemma_1_1`, `Kernels.fN_bound`, `Kernels.eq_1_2`, `Kernels.lemma_1_3`, `Kernels.lemma_3_1`, `Kernels.N_B_zeros_finite`, `Kernels.exists_line`, and `Kernels.corollary_3_2`.

### 2.2 `Basics.lean`, `TBounded.lean`, `Powers.lean`
- `Basics.lean:22-112`: Copies basic `X`/`toFun` lemmas from `Assembly.lean` to keep imports minimal; adds `toFun_sub_bound` (`Basics.lean:117-159`), proving `|toFun δ x t - x.1| ≤ C t^{1/2 - δ}` via Hölder on `(0, t)`.
- `TBounded.lean:20-284`: Proves `exists_TB` directly in `(p(0), t^δ p')` coordinates without logarithmic coordinates. In `SS_sq` (`TBounded.lean:94-137`), weighted Cauchy-Schwarz (`lintegral_cs`) + Tonelli (`lintegral_lintegral_swap`) + dilation (`lintegral_dilate`) bound `‖S g‖₂ ≤ (∫ b) ‖g‖₂` using `(1+r)^{δ-2} ≤ 1` and `(1+r)^{δ-1} ≤ 1` for `δ < 1/2`. `SS_primitive` (`TBounded.lean:154-216`) verifies the Fubini swap on `Ioc 0 v × Ioi 0` with `integrable_prod_iff'`. `exists_TB` (`TBounded.lean:268-282`) constructs the `ContinuousLinearMap` with bound `bmass.toReal`. Completely sound.
- `Powers.lean:20-258`: Proves `powers_mem` (`Powers.lean:67-86`, using `integral_cpow` and `Re`/`Im` linear maps), `poly_dense` (`Powers.lean:105-182`, via `exists_boundedContinuous_eLpNorm_sub_le` + Weierstrass `exists_polynomial_near_of_continuousOn` + `exists_antideriv`), and `two_le_finrank` (`Powers.lean:212-256`, instantiating `NonrealZero.exists_nonreal_zero` and proving linear independence of `Re t^{z-1}, Im t^{z-1}` by evaluating at `t = 1` and `t = exp(-π / (2 z.im)) ∈ (0, 1]`). Completely sound.

### 2.3 The alternative finiteness argument (`Fourier.lean`, `Ell.lean`, `Finite.lean`, `Main.lean`)
This replaces the paper's Hardy space / Paley–Wiener / differential-equation argument (paper §4.3) with an Abel-regularized convolution equation + Plancherel + Hilbert–Schmidt Bessel bound. Every step holds up under scrutiny:
- **`Fourier.lean`**:
  - `fourier_toLp_ae` (`Fourier.lean:21-44`): Connects Mathlib's `L²` Fourier transform on `L¹ ∩ L²` to the integral transform via tempered distributions (`Lp.fourier_toTemperedDistribution_eq`) and `VectorFourier.integral_fourierIntegral_smul_eq_flip`.
  - `plancherel_le` (`Fourier.lean:60-72`): Clean consequence of `Lp.norm_fourier_eq` and `fourier_toLp_ae`.
  - `symb_lower` (`Fourier.lean:133-155`): Uses Riemann–Lebesgue (`Real.zero_at_infty_fourier`) to get `‖symb l0 m ξ‖ → |l0| > 0` at `cocompact ℝ`, hence a uniform positive lower bound `κ > 0` when `symb` has no real zeros.
  - `half_line` (`Fourier.lean:191-269`): For `H` with `ExpBd H` (zero on `(-∞, 0]`) solving `l0 H(x) + fwd m H x = 0` on `(0, ∞)`, `G = l0 H + (refl m) * H` vanishes on `(0, ∞)` and satisfies `G(-z) = hankel m H z` on `(0, ∞)` (`fwd_neg`, `Fourier.lean:172-188`). `𝓕 G = symb · 𝓕 F` (`Fourier.lean:231-247`), so `plancherel_le` yields `κ² ∫_0^∞ H² ≤ ∫_0^∞ (hankel m H)²`.
  - `card_le` (`Fourier.lean:274-349`): For an orthonormal family `e_i =ᵐ H_i` in `L²(0, ∞)`, `hankel m (H_i) z = ⟨e_i, M_z⟩` where `M_z(t) = m(t+z)`. Bessel's inequality (`hon.sum_inner_products_le`) bounds `∑_i (hankel m (H_i) z)² ≤ ‖M_z‖₂² ≤ (C²/(2ε)) e^{-2ε z}`, and integrating over `z > 0` gives `κ² n ≤ K`, hence `n ≤ ⌈K / κ²⌉₊`.
- **`Ell.lean`**:
  - Defines `ell y = ∫_0^1 (1-s)^{-4/5} s^{-1/5} e^{-y/5} / d(s(e^y - 1)) ds` (`Ell.lean:105`), proves `ell 0 > 0` (`ell_zero_pos`, `Ell.lean:216-226`), `|ell y| ≤ 3 wmass` (`Ell.lean:188-194`), `|deriv ell y| ≤ 1003 wmass` (`Ell.lean:196-202`), and `ell(y) → ell(0)` as `y → 0⁺` (`Ell.lean:204-214`).
  - `ell_eq_conv` (`Ell.lean:300-355`): Proves `ell u = ∫_0^u jk z * kk (u - z) dz` for `u > 0` via the bijection `φ(z) = (e^{-z} - e^{-u}) / (1 - e^{-u})` from `(0, u)` onto `(0, 1)`. Algebra and Jacobian checked (`e1`–`e5`).
  - `ell_pair` (`Ell.lean:358-392`) and `ell_parts` (`Ell.lean:395-441`): Fubini on `ℝ × ℝ` with `Ioi 0` indicators, followed by `integral_Ioi_mul_deriv_eq_deriv_mul` on `(0, ∞)`. Signs and boundary limits (`ell(0) Q0`, vanishing at `+∞`) are exact.
- **`Finite.lean`**:
  - `symbol_eq` (`Finite.lean:119-165`) and `symb_ne` (`Finite.lean:175-189`): Applies `ell_parts` to `Q(u) = e^{-su}` (`Re s > 0`) to get `ell(0) + ∫_0^∞ ell'(u) e^{-su} du = s · B(s+1, 1/5) · N_B(s+1)`. With `s = κ' - 2πiξ` (`κ' > 0`), all three factors are nonzero when `N_B ≠ 0` on `Re P = 1 + κ'`.
  - `good_of_ker` (`Finite.lean:369-380`): `x ∈ T.ker` gives `TB f 0 = 0`, hence `f(0) = 0` (`bdiv_pos`), hence `|f(t)| ≤ C t^{1/2 - δ}` (`toFun_sub_bound`).
  - `Q_eq`, `Hf_eq`, `Hf_inj` (`Finite.lean:245-343`): Transfers `TB f = 0` to `ell(0) H + fwd (mk κ') H = 0` for `H(x) = 1_{x>0} e^{κ' x} ∫_x^∞ f(e^{-u}) du`, with `0 < κ' < 1/2 - δ` chosen off the finite set `re '' {P | 1 ≤ P.re ∧ N_B P = 0}` (`Finite.lean:386-393`). `Hf_inj` recovers `f = 0` on `(0,1)` by continuity and differentiation of `Qf`.
  - `finite_of_orthonormal` (`Finite.lean:348-367`) + `ker_finite` (`Finite.lean:383-423`): Uses Gram–Schmidt on any `N+1` linearly independent elements to contradict `card_le`.
- **`Main.lean:15-18`**: Assembles `sec4 : Sec4`. Note that `ker_finite` only uses `δ < 1/2`, not zero-freeness on `Re P = 3/2 - δ`—this is valid and matches `bridge-s4/README.md:45`.

---

## 3. Review of `s9/`

All five departures from the paper's Section 9 (`s9/README.md:42-50`) were checked in detail:

1. **Analytic continuation of Lemma 1.2 for decay of `e` (`Decay.lean`)**:
   - Rotates the `r`-ray by `e^{-3τ/20}` on the strip `|Im τ| < hw = 0.57 π` (`Decay.lean:82, 130-132`).
   - Phase checks: `17/20 * 0.57 π = 0.4845 π < π/2` keeps `cos(17/20 * Im τ) > 0` (`cos_pos_strip`, `Decay.lean:144-148`), so the exponential factor has modulus `≤ 1`. Meanwhile `27/100 * 0.57 π = 0.1539 π < π/5`, so `del = cos(27/100 * hw) - cos(π/5) > 0` (`Decay.lean:84-89`), and `den_lower` (`Decay.lean:64-79`) gives `‖w² - G w + 1‖ ≥ del (1 + ‖w‖²)`.
   - `continued` (`Decay.lean:251-285`) continues Lemma 1.2 analytically from `{1/(n+1)}` to `strip`, and evaluating at `τ = i (5/9) π ∈ strip` (`e_decay`, `Decay.lean:293-423`) gives `‖eK alpha 1 t‖ ≤ C (1 + t²)⁻¹`, using `a r = r² b r` and `u² e^{-u} ≤ 2` for the `t²` bound. Completely sound.

2. **Weaker positive-axis limit `λ(Δ_p - Δ_0) → 0` via the Volterra equation (`Limits.lean`)**:
   - `e_total` (`Limits.lean:125-140`) proves `∫_0^∞ e_1 = 1` from the resolvent identity `eK_resolvent` and `e_at_one` (`e_{σ^α}(1) → 0`).
   - `e_delta` (`Limits.lean:142-145`) gives `σ^α ∫_0^1 g(t) e_{σ^α}(t) dt → g(0)` for continuous `g`; `w_uniform` (`Limits.lean:180-200`) gives `sup_{[0,1]} ‖w_{σ^α}‖ → 0`.
   - `char_limit` (`Limits.lean:231-283`) bounds `S = sup_{[0,1]} ‖u‖` directly from `u = w + e * (p u)`: for `σ^α ≥ 2 M L1`, `S ≤ 2 sup ‖w‖ → 0`, hence `σ^α ‖D(σ^α) - w(1)‖ ≤ M S L1 → 0`. Sound and strictly simpler than paper (9.8).

3. **Growth and four-quadrant Phragmén–Lindelöf (`Growth.lean`)**:
   - `char_growth` (`Growth.lean:62-123`) uses a weighted sup norm `S = max_{[0,1]} e^{-(σ + 2M) y} ‖u(y)‖` to get `S ≤ 2`, hence `‖D(lam)‖ ≤ 2 e^{2M} e^σ` for `‖lam‖ = σ^α, σ ≥ 1`.
   - `entire_const` (`Growth.lean:127-160`) applies `PhragmenLindelof.quadrant_{I,II,III,IV}` to `h(z) = g(z²)` (order `10/9 < 2`, bounded on `ℝ` and `iℝ` since `g` is bounded on `ℝ`), then Liouville and surjectivity of `z ↦ z²`. Sound.

4. **Function-level fractional Laplace bookkeeping (`RLaplace.lean`, `NegAxis.lean`)**:
   - `RL_laplace`, `RL_mass`, `RL_tail`, `RL_near` (`RLaplace.lean:38-183`) prove `|∫_0^1 e^{-ρv} I^κ f - ρ^{-κ} ∫_0^1 e^{-ρs} f| ≤ e^{1-ρ} ‖f‖₁` and `∫_0^1 |e^{-ρv} I^κ f| ≤ ‖f‖₁` for `κ > 0, ρ ≥ 1`, with no loss in `κ`.
   - `mu_L1` (`RLaplace.lean:205-251`) and `mu_laplace` (`RLaplace.lean:311-370`) extract `k ‖f‖₁ ≤ B` and `|∫ e^{-ρv} d(P-N) + k ∫_0^1 e^{-ρv} f| ≤ e^{-ρ} B` cleanly from `Sec5`'s hypotheses.
   - `term_bound`, `sum_zero`, `neg_axis` (`NegAxis.lean:64-219`) combine these with `Sec1Series` to prove (9.6) with error `C e^{-ρ}` for `ρ ≥ 1`. Notice `sum_zero` (`NegAxis.lean:152-177`) uses `hasSum_integral_of_summable_integral_norm` from `Sec5`'s `1/n!` bound rather than `Y`-convergence. Completely sound.

5. **Comparison with `G(λ) = ∫_0^1 K(u) e_λ(1-u) du` (`Compare.lean`, `Main.lean`)**:
   - `Kf_laplace` (`Compare.lean:113-163`) and `GG_neg` (`Compare.lean:212-292`) match the negative-axis expansion of `D - D₀` up to `O(ρ e^{-ρ})`. Dividing by `e^{-ρ} ρ^α` yields `O(ρ^{1-α}) = O(ρ^{-4/5}) → 0` (`Compare.lean:395-417`), which is sufficient for `g(-ρ^α) → 0` without needing the paper's `O(ρ^{-α})` rate.
   - `GG_limit` (`Compare.lean:199-208`) gives `pw σ * GG m (pw σ) → Kf m 1`.
   - `compare` (`Compare.lean:357-445`) deduces `g ≡ 0`, hence `Kf m 1 = 0`; `small_mean` (`Compare.lean:296-332`) forces `m = 0` for `|m| < min(1, c₀ / (α e))`, hence `GG 0 ≡ 0` and `D = D₀`.
   - `Main.lean:45-58` (`sec9`) converts `‖x‖ < η / C` to `|mean (toFun δ x)| < η` via `toFun_le` (`Main.lean:15-42`) and concludes `Sec9`. Completely sound.

---

## 4. Minor Non-Blocking Observations

1. `s9/check.sh:55` runs `Audit.lean` without programmatically rejecting unexpected axioms (unlike `bridge-s4/check.sh:55-56`), though `s9/CHECK.out:35-39` shows only `[propext, Classical.choice, Quot.sound]`.
2. `bridge-s4/check.sh` does not enforce an empty `build/` directory before running (unlike `s9/check.sh:18-20`).
3. `Interface.lean:187` (`Sec3`, first clause) omits `0 < C`, though `0 ≤ C` is automatic from nonnegativity of the norm.

---

## 5. What I Did Not Check

- **No Lean compilation or builds were run** (per instructions; the lead rebuilds). Kernel acceptance, typechecking, and `#print axioms` output were taken from `bridge-s4/CHECK.out` and `s9/CHECK.out`, supplemented by a source-level grep for forbidden keywords (`sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, `partial`, `extern`, `set_option`).
- **Upstream proof modules were not audited**: `foundations/`, `nonreal-zero/` (other than `NonrealZero/Defs.lean`), and `kernels/` were treated as already-reviewed dependencies.
- **Downstream / unrelated modules were not checked**: `Sec6`, `Sec7`, `Sec8`, `isospectral/`, `s7-s8/`, and any old AIM397 numerical stage folders or speed-up branches were not opened or inspected.
