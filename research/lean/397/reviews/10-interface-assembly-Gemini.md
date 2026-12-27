# Independent Source-Only Review: `AIM397/Interface.lean` and `AIM397/Assembly.lean`

- **Reviewer:** Gemini (independent source-only review; no Lean builds run)
- **Files reviewed:**
  - `research/batch3/work/aim397-proofs/assembly/AIM397/Interface.lean`
  - `research/batch3/work/aim397-proofs/assembly/AIM397/Assembly.lean`
  - `research/batch3/work/aim397-proofs/assembly/AIM397/Sanity.lean`
  - `research/batch3/work/aim397-proofs/assembly/Match.lean`
  - `research/batch3/work/aim397-proofs/assembly/README.md`
  - `research/batch3/work/aim397-proofs/assembly/MATCH.out`
  - Referenced definitions in `research/batch3/work/aim397-boundary/AIM397/Definitions.lean`, `research/batch3/work/aim397-boundary/AIM397/Challenge.lean`, `research/batch3/work/aim397-proofs/nonreal-zero/NonrealZero/Defs.lean`, and `Mathlib/Analysis/Normed/Operator/Fredholm/Basic.lean`
- **Paper reference:** `research/batch3/work/aim397-existence-proof-20261227.md`

## Verdict: PASS WITH FIXES

**Bottom line:** Every one of the nine open statements (`Sec1Series`, `Sec1Kernels`, `Sec3`–`Sec9`) is **mathematically true as written**, free of junk-value traps (non-integrable Bochner integrals, divergent `tsum` defaulting to `0`, `1/0`, `0^neg`, `⊤.toReal`, or infinite-dimensional `finrank = 0`), free of quantifier-order errors, and non-vacuous/satisfiable. The definitions match the paper faithfully, and `AIM397/Assembly.lean` soundly derives `StatementM` (matching the frozen `AIM397.theorem_M`) and `NegTarget397` / `¬ Target397` from `Sec3`, `Sec4`, `Sec6`, `Sec7`, `Sec8`, `Sec9`.

The verdict is **PASS WITH FIXES** solely because of **one interface-strength mismatch** (and accompanying `README.md` dependency notes):

1. **`Sec6` is too weak relative to Corollary 6.5 and Section 9.2 Step 3 of the paper:** `Sec6` asserts only *pointwise* absolute summability of `∑ m, PhiTerm (toFun δ x) m v` at each `v ∈ (0, 1)`, not uniform convergence (or convergence in `Y`). Pointwise absolute summability alone does not justify termwise integration on `[0, 1)` as cited in Section 9.2 Step 3 (even though `Sec9` can bypass `Sec6` by deriving `L¹` domination directly from `Sec5`). Adding a uniform dominating series to `Sec6` fixes this cleanly.
2. **Minor non-blocking notes:** `Sec5` guarantees `(P - N)({0}) = 0` rather than `P {0} = 0 ∧ N {0} = 0` individually (sufficient for `Sec9`, optional to tighten); `README.md`'s "Needed by" column slightly overstates what `Sec7` can consume from `Sec6` as a black-box `Prop` (since `Sec6` existentially hides formula (6.1) for `A₀`) and omits that `Sec6`/`Sec7` need Lemma 4.1 (`X ≃ ℝ × H¹(0, ∞)`), which `Sec4` does not export as a `Prop`.

---

## 1. Review of Definitions

### `NonrealZero.Defs` and `AIM397.Definitions`
- `alpha = 9/5`, `G = 2 cos(π/5)`, `c = sin(π/5)/π`, `d(r) = r^{2α} - G r^α + 1 > 0` (for `r ≥ 0`), `b(r) = r^{α-2}/d(r)`, and `N_B(s) = ∫ r in Ioi 0, (b r : ℂ) * (1 + (r : ℂ)) ^ (-s)` match the paper. Since `1 + r > 1` on `Ioi 0`, `Complex.cpow` is the principal branch with no branch-cut issues. The single-point junk value `b 0 = 0` is outside `Ioi 0` and harmless.
- `StatementM` in `Interface.lean` matches `AIM397.Challenge.theorem_M` (verified by `Match.lean` in `MATCH.out`).

### `AIM397/Interface.lean` Definitions
- **`beta`, `a`, `N_A`:** Exact match to `β = 4/5`, `a(r) = r^α/d(r)`, and (1.3).
- **`ML`, `eKer`, `wKer`:** Exact match to `E_{a,b}(z)` and (1.1). Used only with `a = 9/5` and `b ∈ {9/5, 2}`, where `a*k + b > 0` so `Real.Gamma (a*k + b) > 0` (no `1/0`) and the `tsum` converges absolutely on all of `ℂ`. At `x = 0`, `0 ^ (4/5) = 0` and `0 * ML ... = 0`, matching the continuous values `e(0) = w(0) = 0`.
- **`Afun`, `Bfun`, `TA`, `TB`, `J`, `Lfun`:** Exact match to (1.2), (1.3), and (5.2). For `f` continuous on `Icc 0 1` and `v ∈ Icc 0 1`, `v / (1 + r) ∈ [0, 1]` and `1 - v / (1 + r) ∈ (0, 1]` on `Ioi 0`; since `a(r)/(1+r), b(r)/(1+r) ∈ L¹(Ioi 0)`, `TA f`, `TB f`, `TA (J f)`, and `Lfun f` are genuinely integrable and continuous on `Icc 0 1` (including the endpoints `0` and `1`, where `TB f 0 = f 0 * (N_B 1).re` and `TA (J f) 0 = f 1 * (N_A 1).re`).
- **`simplex`:** Correct Lebesgue measure on `{x ≥ 0, ∑_{i ∈ S} x_i = 1, x_i = 0 for i ∉ S}` with mass `1 / (|S| - 1)!` (Dirac mass `1` when `|S| = 1`, verified by `Sanity.simplex_singleton`; `0` when `S = ∅`, never used). The affine pushforward map `Function.update x (S.min' h) (1 - ∑ ...)` is continuous (hence measurable), and switching the omitted coordinate has Jacobian `±1`, so the measure is independent of choosing `S.min' h`.
- **`tail`, `fTerm`:** Indexing verified: `h : Fin n` maps via `h.succ` to `{h+1, ..., n}` inside `Fin (n + 1)`, so `tail l h = l_{h+1} + ... + l_n = x_{h+1}`; `i : Fin n` via `i.castSucc` covers `l_0, ..., l_{n-1}`; `Fin.last n` is `l_n`. At `n = 0`, `fTerm p 0 lam = wKer lam 1 = Δ_0(lam)`. For `ContinuousOn p (Icc 0 1)`, the integrand is continuous and bounded on the compact full-measure simplex support, so the Bochner integral is genuinely integrable even if `p` is non-measurable outside `Icc 0 1`.
- **`X`, `toFun`, `Admissible`, `RepTB`, `Y`, `Yfun`, `RepL`:**
  - `X = ℝ × Lp ℝ 2 (volume.restrict (Ioo 0 1))` uses the product `max` norm, equivalent to the paper's `|p(0)| + ‖t^δ p'‖_2`. `Assembly.mem_X_iff` proves `toFun δ` identifies `X` with `AC[0, 1]` functions having `t^δ p' ∈ L²(0, 1)` for `δ < 1/2`.
  - `toFun δ x` on `Icc 0 1` is independent of the `Lp` representative of `x.2` (since `Ioc 0 t ⊆ Ioo 0 1 ∪ {1}`).
  - `Y T = X ⧸ T.ker` with `isClosed_ker` gives the quotient Banach space `X / ker T_B` of Section 4.3, and `Yfun` recovers the function `T_B s` on `Icc 0 1`.
  - Both `RepTB` and `RepL` require `EqOn ... (Icc 0 1)`, which is satisfiable at endpoints `0` and `1` by dominated convergence / continuity of `TB p`, `TA (J p)`, and `toFun δ`.
- **`cutKer`, `cutMeasure`, `Lam`, `cutLen`, `Dens`, `E`:**
  - Checked against (5.3)–(5.4) for `n = 1, 2, 3` and general `k = |S|, j = |Sᶜ| = n + 1 - k`.
  - All three factors of `(simplex S).prod ((simplex Sᶜ).prod (cutMeasure S))` are finite measures; tuple projections `z.1` (`θ`), `z.2.1` (`φ`), `z.2.2` (`r`) match the product order.
  - `E` restricts to `S.Nonempty ∧ S ≠ Finset.univ`, so `S.card ≥ 1` and `Sᶜ.card ≥ 1` (no `ℕ`-subtraction underflow in `S.card - 1` or `Sᶜ.card - 1`).
  - For `v ∈ Ioo 0 1`, on the full-measure support we have `0 < Lam S θ r < 1`, `0 < 1 - v * Lam S θ r < 1`, `cutLen ... ≥ 0`, and `∑ l_i(v) = 1`, so `tail (cutLen ...) h ∈ Icc 0 1`. For `ContinuousOn p (Icc 0 1)`, the integrand of `Dens` is bounded and `AEStronglyMeasurable` (no junk integral).
  - `Sanity.E_one` already verifies `E 1 p v = Lfun p v` unconditionally.
- **`RL`, `PhiTerm`, `PhiFun`:**
  - `RL κ` matches `I^κ` for `κ > 0`. In `PhiTerm p m v = RL ((m + 1) * beta) (E (m + 2) p) v`, `κ = (m + 1) * (4/5) ≥ 4/5 > 0`, so `Real.Gamma κ > 0` and `(v - s) ^ (κ - 1)` is integrable on `Ioo 0 v` (exponent `≥ -1/5 > -1`). Index `m = n - 2` matches `I^{(n-1)β} E_n(p)` for `n ≥ 2`.

---

## 2. Per-`Prop` Findings

### `Sec1Series` (Lemma 1.1)
- **True as written?** **Yes.**
- **Matches paper?** **Yes** (intentionally restricted from `q ∈ L^∞(0, 1)` to `ContinuousOn p (Icc 0 1)`, which is all Section 9 uses; uniqueness and entirety of `Δ_p` are already in `Foundations`).
- **Checks:** Quantifiers (`∀ p, ContinuousOn → ∀ D, IsCharFun → ∀ lam`) are in the right order. Both `Summable (fun n => ‖fTerm p n lam‖)` and `HasSum (fun n => fTerm p n lam) (D lam)` are stated. No junk integrals (`fTerm` is integrable for every continuous `p`).
- **Fix needed:** None.

### `Sec1Kernels` (Lemma 1.2 / (1.2), (1.3), Lemma 1.3)
- **True as written?** **Yes.**
- **Matches paper?** **Yes** (intentionally restricted from `Re s > -4/5` to `0 ≤ s.re` for integrability and `0 < s.re` for analyticity, which suffices for all downstream sections where `Re s ≥ 1` or `s > 0`; conjugation symmetry `N(conj s) = conj (N s)` is omitted but elementary from the integral definition).
- **Checks:**
  - Integrability of `a` and `b` on `Ioi 0` is explicitly stated alongside `c * ∫ a = 1 / alpha` and `c * ∫ b = 1 / alpha`.
  - Formula (1.2) holds for all `ρ > 0` and `y ≥ 0`, including `y = 0` (where both sides equal `0` since `Afun 0 = Bfun 0 = 1/α`). Signs in `eKer (-ρ^α)` and `wKer (-ρ^α)` match `ML ... (+(ρ y)^α)`.
  - Integrability of the `N_A` and `N_B` integrands on `Ioi 0` is explicitly asserted for `0 ≤ s.re`, ruling out junk integrals.
  - Lemma 1.3 (`(N_A s).im = 0 ∧ (N_B s).im = 0 ∧ 0 < (N_A s).re ∧ (N_A s).re < (N_B s).re` for real `s > 0`) matches the paper.
- **Fix needed:** None.

### `Sec3` (Lemma 3.1, finiteness of zeros, admissible `δ`, Corollary 3.2)
- **True as written?** **Yes.**
- **Matches paper?** **Yes.**
- **Checks:**
  - On `1 ≤ P.re`, `‖P‖ ≥ 1`, so `P ^ (-(beta : ℂ))` is away from the branch cut and `‖P‖ ^ (-beta - 1)`, `‖P‖ ^ (-beta - 2)` have positive base (no `0^neg`). The quantifier `∃ C, ∀ P` correctly captures uniformity on `Re P ≥ 1`.
  - `{P : ℂ | 1 ≤ P.re ∧ N_B P = 0}.Finite` and `∃ δ, Admissible δ` match Section 3.
  - In Corollary 3.2, `∀ δ, Admissible δ → ∃ C > 0, ∀ P, P.re = 3/2 - δ → ...` puts `C` after `δ` (correct) and ensures `N_B P ≠ 0` (no `1/0` in `N_A P / N_B P`) and `‖P‖ ≥ 3/2 - δ > 1`.
- **Fix needed:** None.

### `Sec4` (Section 4.2, Lemma 4.2, Lemma 4.3)
- **True as written?** **Yes.**
- **Matches paper?** **Mostly yes.** All four clauses are true and match Section 4:
  - `T_B : X → X` bounded (`∃ T, RepTB δ T`).
  - `FiniteDimensional ℝ T.ker ∧ 2 ≤ Module.finrank ℝ T.ker` holds for every `Admissible δ` (because Proposition 2.1 gives a nonreal zero `z` with `Re z > 8/5 > 3/2 > 3/2 - δ`, and `FiniteDimensional` prevents `finrank` from returning junk `0`).
  - Powers `Re t^{P-1}, Im t^{P-1} ∈ X` for `P.re > 3/2 - δ`. Checked at `t = 0`: since `δ < 1/2`, `P.re > 1`, so `P - 1 ≠ 0` and Mathlib's `Complex.zero_cpow` gives `(0 : ℂ) ^ (P - 1) = 0`, matching `lim_{t → 0+} t^{P-1} = 0`. Note `t^β ∈ X` (also stated in Lemma 4.2) is an immediate special case with `P = 9/5`.
  - Density of real polynomials in `X`.
  - *Note (non-blocking):* Lemma 4.1 (`X ≃ ℝ × H¹(0, ∞)`) is not part of `Sec4`, though `Sec6` and `Sec7` workers will need it internally.
- **Fix needed:** None.

### `Sec5` (Section 5.1, (5.1), (5.2), Lemma 5.1, `E_1(p) = Lp`)
- **True as written?** **Yes.**
- **Matches paper?** **Yes** (for continuous `p`).
- **Checks:**
  - `∀ t ∈ Icc 0 1, |p t| ≤ M` forces `0 ≤ M` (evaluating at `t = 0`), so `2^(n+1) * M^n / n! ≥ 0` and handles `M = 0` cleanly (`P = N = 0`).
  - `P univ + N univ ≤ ENNReal.ofReal (2^(n+1) * M^n / n.factorial)` guarantees `P` and `N` are finite measures (no `⊤.toReal = 0` junk in `(P s).toReal - (N s).toReal`), and together with `P (Iio 0) = 0 ∧ N (Iio 0) = 0` and `0 < ρ` guarantees `0 < exp(-(ρ * v)) ≤ 1` a.e., so both Laplace integrals are genuinely integrable.
  - Quantifiers: `∃ P N` is outside `∀ ρ, 0 < ρ → ...` (essential and correct).
  - Signs, factorials, and powers of `ρ` and `α` were independently re-derived and verified at `n = 1` and `n = 2` (and general `n ≥ 1`):
    - `n(1 - α) - 1 + α = -(n - 1)β`; since `1 ≤ n`, `(n - 1 : ℝ)` is non-negative and exact.
    - `S = ∅` term `(∫ t in Ioo 0 1, p t) ^ n / (n.factorial * alpha ^ (n + 1))` matches `α^{-(n+1)} m^n / n!`.
    - `-(c / alpha) * E n p v` recovers `∑_{S nonempty proper} (-1)^{|S|} α^{-|Sᶜ|} Dens p n S v`, matching the density of `μ_n` on `(0, 1)`.
  - `E 1 p v = Lfun p v` is already proved in `Sanity.E_one` (harmless redundancy).
  - *Minor observation (non-blocking):* Taking `s = {0} ⊆ Ico 0 1` yields `(P {0}).toReal - (N {0}).toReal = 0` (i.e. `μ_n = P - N` has no atom at `0`), which does not force `P {0} = 0` and `N {0} = 0` separately. This is already sufficient for `Sec9` (any equal atoms cancel in `R_κ * P - R_κ * N`), though adding `P {0} = 0 ∧ N {0} = 0` is true for the Jordan decomposition and would make `P` and `N` individually atomless at `0`.
- **Fix needed:** None required (optional tightening: add `P {0} = 0 ∧ N {0} = 0`, or equivalently `P (Iic 0) = 0 ∧ N (Iic 0) = 0`).

### `Sec6` (Lemma 6.1 and Corollary 6.5) — **FIX RECOMMENDED**
- **True as written?** **Yes.**
- **Matches paper?** **Partially (too weak on convergence mode compared to Corollary 6.5).**
  - Lemma 6.1 clause (`∃ A₀, ...`) is true and matches Lemma 6.1's statement. (`EqOn ... (Icc 0 1)` holds at `0` and `1` by continuity.)
  - Corollary 6.5 clause gives `r₀ > 0`, `Φ : X → Y T`, `ContDiffOn ℝ 1 Φ (Metric.ball 0 r₀)`, `Φ 0 = 0`, `HasFDerivAt Φ L 0`, and **pointwise** absolute summability `∀ v ∈ Ioo 0 1, Summable (fun m => |PhiTerm (toFun δ x) m v|) ∧ Yfun δ T (Φ x) v = PhiFun (toFun δ x) v`.
  - **Issue (too weak for paper's Section 9.2 Step 3):** Corollary 6.5 of the paper states that the series (5.5) *"converges in `Y`, uniformly for `‖p‖_X ≤ r_0`"*, hence uniformly on `(0, 1)`, and Section 9.2 Step 3 uses that uniform convergence to integrate `∑ I^{(n-1)β} E_n(p)` term-by-term over `[0, 1)`. Pointwise absolute summability alone does **not** justify interchanging `∫` and `∑'`.
  - *Context:* This does **not** break `Assembly.lean` (which only needs `Φ x = 0 → ∀ v ∈ Ioo 0 1, PhiFun (toFun δ x) v = 0`), and `Sec9` is not blocked mathematically because `Sec5` alone yields `∫_0^1 |E_n(p)| ≤ (α/c) · 2^{n+1} M^n / n!`, whence Tonelli's theorem on `RL` gives `∑_m ∫_0^1 |PhiTerm p m v| dv < ∞` directly without using `Sec6`. However, strengthening `Sec6` brings it into line with Corollary 6.5 and makes the `Sec6 → Sec9` dependency advertised in `README.md` directly usable as in the paper.
- **Exact fix:** Add a uniform dominating series on `Ioo 0 1` (immediately implied by Corollary 6.5's geometric `Y`-norm bound `C' (C ‖x‖)^{m+2}`):
  ```lean
  def Sec6 : Prop :=
    ∀ (δ : ℝ) (T : X →L[ℝ] X), Admissible δ → RepTB δ T →
      (∃ A₀ : X →L[ℝ] X, ∀ x : X,
        EqOn (toFun δ (T (A₀ x))) (TA (J (toFun δ x))) (Icc 0 1)) ∧
      ∀ L : X →L[ℝ] Y T, RepL δ T L →
        ∃ (r₀ : ℝ) (Φ : X → Y T), 0 < r₀ ∧
          (∀ x : X, ‖x‖ < r₀ →
            (∃ B : ℕ → ℝ, Summable B ∧
              ∀ m : ℕ, ∀ v ∈ Ioo (0 : ℝ) 1, |PhiTerm (toFun δ x) m v| ≤ B m) ∧
            ∀ v ∈ Ioo (0 : ℝ) 1,
              Summable (fun m => |PhiTerm (toFun δ x) m v|) ∧
                Yfun δ T (Φ x) v = PhiFun (toFun δ x) v) ∧
          ContDiffOn ℝ 1 Φ (Metric.ball 0 r₀) ∧ Φ 0 = 0 ∧ HasFDerivAt Φ L 0
  ```
  (Note: the inner `Summable (fun m => |PhiTerm ...|)` is then redundant with `B`, or can be kept so the single lookup in `Assembly.lean:272` only changes `(hΦ x ... v hv).2` to `((hΦ x ...).2 v hv).2`—or place the `∃ B` conjunct as a separate top-level conjunct inside `∃ r₀ Φ` to leave `hΦ`'s type unchanged.)

### `Sec7` (Corollary 7.2)
- **True as written?** **Yes.**
- **Matches paper?** **Yes.**
- **Checks:**
  - Verified against Mathlib's `ContinuousLinearMap.IsFredholm` (`Mathlib/Analysis/Normed/Operator/Fredholm/Basic.lean`): `IsFredholm L` requires `isStrictMap`, `isClosed_range`, `finite_ker`, `finite_coker` (`L.range.CoFG`), and `closedComplemented_ker`. All five hold for `L : X →L[ℝ] Y T` between the Banach spaces `X` and `Y T` (by the Open Mapping Theorem for `isStrictMap`, and finite-dimensionality of `L.ker` over `ℝ` for `closedComplemented_ker`).
  - Index formula `(Module.finrank ℝ L.ker : ℤ) - Module.finrank ℝ (Y T ⧸ L.range) = Module.finrank ℝ T.ker`: all three spaces are finite-dimensional (`L.ker` and `Y T ⧸ L.range` from `L.IsFredholm`, `T.ker` from `Sec4`), so no `finrank` is a junk `0`.
  - *Note on `README.md`:* `README.md` says `Sec6` is "Needed by: ... Sec7", but `Sec6` only gives an existential `A₀` without formula (6.1), so the `Sec7` proof must construct (6.1) (or import it from `Sec6`'s implementation) rather than consuming the `Prop` `Sec6` as a black box.
- **Fix needed:** None in `Interface.lean` (optional clarification in `README.md`).

### `Sec8` (Lemma 8.1)
- **True as written?** **Yes.**
- **Matches paper?** **Yes.**
- **Checks:** `DenseRange L` means `Dense (Set.range L)` in `Y T` (matching `Assembly.prop_8_2`, which combines it with `hF.isClosed_range` from `Sec7` to get `L.range = ⊤`). Follows from Lemma 1.3 (`Sec1Kernels`) and polynomial density (`Sec4`) for every `Admissible δ`.
- **Fix needed:** None.

### `Sec9` (Proposition 9.1)
- **True as written?** **Yes.**
- **Matches paper?** **Yes.**
- **Checks:**
  - Quantifier order `∀ δ, Admissible δ → ∃ ε₀ > 0, ∀ x, ‖x‖ < ε₀ → ... → ∀ D, ...` is correct (`ε₀` depends on `δ` via the `X → C[0, 1]` embedding constant, and not on `x` or `D`).
  - No junk `tsum` in `PhiFun (toFun δ x) v`: for every `p` continuous on `Icc 0 1` with `|p| ≤ M`, direct estimation of `Dens` gives `|E n p v| ≤ (α/c) · 4^n M^n / (n-1)!`, so `∑ m, |PhiTerm p m v|` converges uniformly on `(0, 1)` for all `x : X` (not even needing `‖x‖ < r₀`).
  - Concluding `IsCharFun (9/5) (toFun δ x) D` from `IsCharFun (9/5) (fun _ => 0) D` matches `Δ_p ≡ Δ_0`.
- **Fix needed:** None.

---

## 3. Review of `AIM397/Assembly.lean`, `Sanity.lean`, and `Match.lean`

- **`theorem_M'`**, **`theorem_N_of_M`**, **`theorem_N_not_target_of_M`**: Clean and sound; `Match.lean` checks exact expression equality with the frozen statements in `AIM397/Challenge.lean`.
- **`mem_X_iff`**, **`toFun_injective`**, **`Yfun_injective`**, **`RepTB.unique`**, **`RepL.unique`**, **`exists_L`**: Sound; properly link the coordinate model `X` and quotient `Y T` to functions on `Icc 0 1`.
- **`prop_8_2`**, **`exists_small_zero`**, **`theorem_M_of_sections`**, **`theorem_N_of_sections`**: Sound implementation of Section 10. In `theorem_M_of_sections`, `ContDiffOn ℝ 1 Φ (Metric.ball 0 r₀)` + `HasFDerivAt Φ L 0` gives `HasStrictFDerivAt Φ L 0`, `L.IsFredholm.closedComplemented_ker` supplies the complemented kernel hypothesis for `implicitFunctionOfComplemented`, `2 ≤ finrank ℝ L.ker` gives `Nontrivial L.ker`, `lt_min hr hε` ensures the nonzero solution `x` satisfies both `‖x‖ < r₀` (so `PhiFun (toFun δ x) = 0` on `Ioo 0 1`) and `‖x‖ < ε₀` (so `Sec9` yields `IsCharFun (9/5) (toFun δ x) D`).
- **`Sanity.lean`**: `E_one` proves `E 1 p v = Lfun p v` unconditionally, giving a strong mechanical check on `simplex`, `cutMeasure`, `cutLen`, `Lam`, `tail`, `Dens`, and `E` at `n = 1`.

---

## 4. What Was Not Checked

- **No Lean compilation was run** (source-only review per instructions). Compilation and axiom checks (`[propext, Classical.choice, Quot.sound]`) were taken from the existing `MATCH.out` log, not re-executed.
- **Frozen `aim397-boundary/` proofs/specs and `foundations/` proofs** were not audited (in particular `Foundations.theorem_A'` and `Foundations.isPotential_const`, imported by `Assembly.lean`, were only checked at their call sites).
- **The proofs inside `nonreal-zero/` and `isospectral/`** (including Section 2's numerical bounds in the paper) were not reviewed; only `NonrealZero/Defs.lean` was read to verify definitions.
- **Line-by-line verification of every proof step in the paper** (`aim397-existence-proof-20261227.md`, e.g., Section 2.2 arithmetic or all contour/Stirling estimates in Sections 3, 6, 7, 9) was not performed beyond checking that each `Sec…` statement is mathematically true and matches the paper's claimed theorem and formulas.
- **No old AIM397 numerical stage folders** were opened or inspected.
