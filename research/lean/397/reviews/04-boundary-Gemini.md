# AIM 397: Boundary Review 1 of 2 (Gemini, source-only)

**Verdict: PASS WITH FIXES**

- **Reviewer:** Gemini (AI, independent of the Claude Opus 5.6 author of the spec and Lean boundary).
- **Mode:** Adversarial source-only review (no compilation, no proofs written).
- **Target commit:** `7aa7624` (`research/batch3/work/aim397-boundary/`).
- **Frozen files verified against `FREEZE.sha256`:** `AIM397/Definitions.lean`, `AIM397/Challenge.lean`, `Audit.lean`, `check.sh`, `../aim397-spec/SPEC.md` (all 5 hashes match `sha256sum -c FREEZE.sha256`).
- **Reference sources checked:** `research/batch3/work/aim397-spec/SPEC.md` (draft 2, `f33abfe3…`), `research/batch3/work/aim397-statement-verbatim-check-20261226.md`, and the upstream public page `MColbrook/AIM` `problems/397-can-one-dirichlet-spectrum-determine-a-caputo-potential.md` at `29860350ae22fb3bd104cc0ba0c1051a9219b537` (treated as data; recomputed sha256 `bb4811796d1fa69c02deda15ecf95c9703b1ef6a0a3c5e2f4bcf042bec896232` matches).

---

## Summary of Verdict

The mathematical and Lean-level encoding in `AIM397/Definitions.lean` and `AIM397/Challenge.lean` is **faithful** to both `SPEC.md` draft 2 and the upstream AIM 397 problem statement, with no vacuity loopholes or unguarded junk values found.

The verdict is **PASS WITH FIXES** solely because of the **unverified toolchain/Mathlib pin**:

1. **[Blocking fix before boundary acceptance] Typecheck and audit at the required 4.33.1 pin.** `CHECK.out` and `check.sh` use **Lean 4.34.1** (`5045d005…`) and **Mathlib `d13f23b7…`** (from an external repo's `.lake/packages`), not the required **Lean 4.33.1** / **Mathlib `0df444a360eaa60ab8c11dca51a86af692955474`** pin specified in `SPEC.md` §1. As `README.md` itself notes, compatibility with the 4.33.1 pin is unverified. Until the boundary is typechecked and audited (`Audit.lean`) at the 4.33.1 pin (and re-frozen/re-checked if any API difference forces edits to `Definitions.lean` or `Challenge.lean`), the freeze cannot be accepted as final.

No mathematical or semantic edits to `Definitions.lean` or `Challenge.lean` are required unless the 4.33.1 pin typecheck surfaces an API incompatibility.

---

## 1. Faithfulness & Adversarial Audit of `AIM397/Definitions.lean`

Every definition was checked against `SPEC.md` §§2–3, the AIM 397 statement, and Mathlib source (read-only inspection of the local 4.34.1 Mathlib tree):

- **`IsPotential`** (L16–18): `AEMeasurable q (volume.restrict (Ioo (0 : ℝ) 1)) ∧ ∃ M : ℝ, ∀ᵐ t ∂(volume.restrict (Ioo (0 : ℝ) 1)), |q t| ≤ M`.
  - Real-valued by type (`ℝ → ℝ`), matching AIM 397 ("real potential `q ∈ L^∞(0,1)`").
  - Measure is Lebesgue restricted to `(0, 1)`; values outside `(0, 1)` are irrelevant.
  - No spurious hypotheses (continuity, symmetry, sign, smallness, mean zero are all absent).
  - Equivalent to `MemLp q ⊤ (volume.restrict (Ioo (0 : ℝ) 1))` since `ℝ` is second-countable Borel; any witnessing `M` automatically has `M ≥ 0` because `volume (Ioo 0 1) = 1 > 0`.
- **`IsStrictPotential`** (L22–23): `Measurable (fun t : Ioo (0 : ℝ) 1 => q t) ∧ ∃ M : ℝ, ∀ t ∈ Ioo (0 : ℝ) 1, |q t| ≤ M`.
  - Uses the subtype σ-algebra on `(0, 1)` (the Borel σ-algebra on `(0, 1)`) and pointwise boundedness on `(0, 1)`. Values outside `(0, 1)` remain irrelevant. Matches `SPEC.md` §2.4.
- **`PotentialEq`** (L26–27): `q₁ =ᵐ[volume.restrict (Ioo (0 : ℝ) 1)] q₂`.
  - Exact a.e. equality on `(0, 1)` for Lebesgue measure. Matches AIM 397 and `SPEC.md` §2.4.
- **`volterraIntegrand`** (L31–32): `(((x - t) ^ (α - 1) : ℝ) : ℂ) * ((q t : ℂ) - lam) * u t`.
  - Real power `Real.rpow` on `x - t : ℝ` with exponent `α - 1 : ℝ`, then coerced to `ℂ`.
  - Inside `IsSolution`, `x ∈ Icc (0 : ℝ) 1` and the integral is over `Ioo (0 : ℝ) x`, so `0 < t < x ≤ 1` holds strictly on the domain of integration (`x = 0` integrates over `∅`). Thus `x - t > 0` everywhere the integrand is integrated, avoiding negative-base `Real.rpow` junk values and endpoint issues at `t = 0` or `t = x`.
- **`IsSolution`** (L37–41): `ContinuousOn u (Icc (0 : ℝ) 1) ∧ ∀ x ∈ Icc (0 : ℝ) 1, u x = (x : ℂ) + ((1 / Real.Gamma α : ℝ) : ℂ) * ∫ t in Ioo (0 : ℝ) x, volterraIntegrand α q lam u x t`.
  - Matches the canonical Volterra integral equation `(V)` of AIM 397 (`u(0) = 0`, `u'(0) = 1` encoded by the free term `x`).
  - **Division junk value guard:** `1 / Real.Gamma α` is guarded by `gamma_pos` in `Challenge.lean`.
  - **Totalised integral junk value guard:** Mathlib's Bochner `integral` returns `0` for non-integrable functions; this is guarded by `integrand_integrable` in `Challenge.lean`, which uses the exact same function, set `Ioo (0 : ℝ) x`, and measure `volume` for every `x ∈ [0, 1]` and every continuous `u` on `[0, 1]`.
- **`IsCharFun`** (L45–46): `∀ lam : ℂ, ∃ u : ℝ → ℂ, IsSolution α q lam u ∧ u 1 = D lam`.
  - Clean relational definition with no explicit choice inside `Definitions.lean`.
  - Guarded against non-existence / non-uniqueness by `theorem_A` (uniqueness on `Icc (0 : ℝ) 1`, which contains `1`) and `theorem_A'` (`∃! D, IsCharFun α q D`) in `Challenge.lean`.
- **`ord`** (L51–52): `analyticOrderAt D lam : ℕ∞`.
  - Verified in Mathlib (`Analysis/Analytic/Order.lean`): returns `ℕ∞` (`WithTop ℕ`), equals `⊤` if `D` is identically zero near `lam`, equals the exact finite vanishing multiplicity `n : ℕ` if `D` is analytic and not locally identically zero, and returns junk value `0` if `D` is not analytic at `lam`.
  - Comparing `∀ lam : ℂ, ord D₁ lam = ord D₂ lam` captures the complete complex zero multiset (all complex zeros, both members of conjugate pairs, and exact multiplicities), matching AIM 397 and `SPEC.md` §2.3.
  - Guarded against the non-analytic junk value `0` by `theorem_B` (`Differentiable ℂ D`) and against `D ≡ 0` (`⊤`) by `theorem_C` and `theorem_C_orders` in `Challenge.lean`.
- **`Target397` and `NegTarget397`** (L56–67):
  - `Target397` faithfully formalises the literal universal AIM 397 question (`∀ α ∈ (1, 2)`, both endpoints strict, excluding `α = 2`).
  - `NegTarget397` is the **exact** classical logical negation of `Target397` (`∃ α, 1 < α ∧ α < 2 ∧ ∃ q₁ q₂, IsPotential q₁ ∧ IsPotential q₂ ∧ ∃ D₁ D₂, IsCharFun α q₁ D₁ ∧ IsCharFun α q₂ D₂ ∧ (∀ lam, ord D₁ lam = ord D₂ lam) ∧ ¬ PotentialEq q₁ q₂`).
  - No `sorryAx` appears in `Audit.lean`'s output for any definition (`CHECK.out` L27–35).

---

## 2. Audit of `AIM397/Challenge.lean` (All 19 Statements)

- **Guards:** `gamma_pos` and `integrand_integrable` match `SPEC.md` §5 and close the division-by-zero and totalised-integral loopholes.
- **Core structural theorems:** `theorem_A`, `theorem_A'`, `theorem_Q`, `theorem_B`, `theorem_C`, `theorem_C_orders`, `theorem_D` all match `SPEC.md` §4.
  - `theorem_A` correctly states uniqueness as `EqOn u v (Icc (0 : ℝ) 1)` (not global `u = v`, which would be false outside `[0, 1]`).
  - `theorem_C_orders` cleanly bundles `ord D lam ≠ ⊤`, `ord D lam = 0 ↔ D lam ≠ 0`, and isolated zeros (`∀ᶠ z in nhdsWithin lam {lam}ᶜ, D z ≠ 0`).
  - `theorem_D` uses `starRingEnd ℂ` (complex conjugation).
- **Main claim theorems:** `theorem_M`, `theorem_M'`, `theorem_N`, `theorem_N_not_target` all have no hidden hypotheses.
  - In `theorem_M`, `9 / 5` elaborates to `(9 / 5 : ℝ)` from `IsCharFun`'s parameter type (not `ℕ`/`ℤ` division).
  - `theorem_M'` establishes `IsPotential p`, `IsStrictPotential p`, and `¬ PotentialEq p (fun _ => 0)` for any continuous nonzero `p` on `[0, 1]` (including when `t₀` is an endpoint).
  - Because `theorem_N` follows from `theorem_M` + `theorem_M'` via `ord D lam = ord D lam` (`rfl`), exporting `gamma_pos`, `integrand_integrable`, `theorem_A`, `theorem_A'`, `theorem_Q`, `theorem_B`, `theorem_C`, and `theorem_C_orders` in `Challenge.lean` is essential and properly done here.
- **Equivalence theorems:** `target_iff_strict` and `target_iff_Linfty` match `SPEC.md` §2.4.
  - In `target_iff_Linfty`, `Lp ℝ ⊤ (volume.restrict (Ioo (0 : ℝ) 1))` coerces to `ℝ → ℝ` via `Lp.instCoeFun` (picking a representative); by `theorem_Q`, `IsCharFun` is invariant under representative choice, and `q₁ = q₂` in `Lp` is `PotentialEq`.
- **Sanity checks:** `sanity_series` (uses `HasSum` + `Summable (fun k => ‖...‖)`, avoiding totalised `tsum = 0`; `α * k + 2 ≥ 2 > 0` avoids `Γ` poles), `sanity_shift` (sign `D lam = D₀ (lam - c)` verified from `c - lam = 0 - (lam - c)`), `sanity_strictMono` (on `Ici 0`), and `sanity_constants` all match `SPEC.md` §5.

---

## 3. Review of Listed Deviations (`README.md`)

All 8 items in `README.md` ("Deviations and encoding choices") were checked:

- **Item 1 (4.34.1 instead of 4.33.1 pin):** Correctly disclosed; **blocking fix** required before final acceptance.
- **Item 2 (§5 items stated with `sorry` in `Challenge.lean`):** Acceptable for a statement-only boundary freeze; keeping them in `Challenge.lean` strengthens the Comparator interface.
- **Item 3 (optional sanity check 4 omitted):** Acceptable; `SPEC.md` §5 marks it optional.
- **Items 4–8 (encoding choices for `theorem_M`, `theorem_C`, `theorem_Q`/`theorem_C_orders`/`theorem_N_not_target`, `theorem_M'`, and `Classical.choice` from Mathlib):** All mathematically faithful and accurately documented. (Minor note: `hq' : IsPotential q'` in `theorem_Q` is technically redundant given `hq` and `PotentialEq q q'`, and `9 / 5` in `theorem_M` could be annotated `(9 / 5 : ℝ)` for human clarity, but neither is a defect.)

No unlisted semantic deviations were found.

---

## 4. What Was Not Checked

- **No Lean compilation or typechecking was performed** (source-only review per instructions). `CHECK.out` was read as reported output, not reproduced.
- **Lean 4.33.1 / Mathlib `0df444a3…` compatibility was not checked** (no 4.33.1 Mathlib build was inspected or run; read-only Mathlib definition checks used the local 4.34.1 tree).
- **No proofs were written or checked**, including the uncommitted scratch consistency check mentioned in `README.md` (which is not in the repository) and the mathematical validity of the hand proof of `theorem_M`.
- **Comparator / packaging setup** (`lakefile`, `lean-toolchain`, `comparator.json`) does not yet exist in `aim397-boundary/` and was not checked.
