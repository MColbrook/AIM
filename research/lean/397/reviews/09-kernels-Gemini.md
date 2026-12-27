# Independent Source-Only Review of `kernels/` (Gemini)

**Verdict: PASS**

Reviewed commit: `323515a04d49c6e4c537a471d9296b62950d9ec2`
Target: `research/batch3/work/aim397-proofs/kernels/` against Sections 1 and 3 of `research/batch3/work/aim397-existence-proof-20261227.md`.
Method: Independent source-only review of all files in `kernels/` (plus read-only inspection of imported definitions/signatures in `AIM397/Definitions.lean`, `AIM397/Foundations.lean`, `NonrealZero/Defs.lean`, and `NonrealZero/Contour.lean`). No builds were run.

---

## 1. Definitions Check (Paper Sections 1 & 3 vs. Lean)

All definitions in `Kernels/Defs.lean`, `Kernels/Conv.lean`, `Kernels/Simplex.lean`, and `Kernels/Series.lean` match the paper formulas without junk-value leaks:

- **`beta`, `ML`, `eK`, `wK`** (`Kernels/Defs.lean`): `beta = alpha - 1 = 4/5`, `ML a b z = ∑' k, z^k / Γ(ak + b)`, `eK α lam x = x^{α-1} E_{α,α}(-λ x^α)`, `wK α lam x = x E_{α,2}(-λ x^α)`. For `1 < α`, `1 ≤ b`, `Γ(αk + b) > 0` for all `k : ℕ`, and `eK`/`wK` are only evaluated on `x ≥ 0` (where real `rpow` has no negative-base junk values).
- **`a`, `A`, `B`, `N_A`, `T_A`, `T_B`, `H0`, `H1`, `K`** (`Kernels/Defs.lean`, with `alpha`, `G`, `c`, `d`, `b`, `N_B` from `NonrealZero.Defs`): Match the paper's formulas verbatim on `r > 0`, `x ≥ 0`, `y > 0`, `v > 0`.
- **Bochner integral 0-on-divergence**: Handled honestly throughout. Absolute convergence (`IntegrableOn`) is proved separately for `A`, `B` (`x ≥ 0`: `A_integrable`, `B_integrable`), `N_A`, `N_B` (`Re s > -4/5`: `N_A_integrable`, `N_B_integrable'`), `T_A t^{s-1}`, `T_B t^{s-1}` (`Re s > -4/5`, `v > 0`: `T_A_cpow_integrable`, `T_B_cpow_integrable`), and the Laplace forms (1.4) (`N_A_laplace`, `N_B_laplace'`). Identities like `T_A_cpow`, `T_B_cpow`, `N_A_real`, `N_B_real`, `N_A_conj`, `N_B_conj` hold for all `s` (trivially `0 = 0` where divergent), and are paired with the convergence theorems on `Re s > -4/5`.
- **`K = N_A / N_B`**: Every theorem using `K` (`corollary_3_2`, `gamma_line`) includes the hypothesis `∀ P, P.re = γ → N_B P ≠ 0`, so division-by-zero junk values never occur on the line.
- **`cv` and `simplexMeasure` and `fN`** (`Kernels/Conv.lean`, `Kernels/Simplex.lean`, `Kernels/Series.lean`):
  - `cv f g x = ∫ t in Ioo 0 x, f (x - t) * g t` matches `(f * g)(x) = ∫_0^x f(x - t) g(t) dt` for `x ≥ 0`.
  - `simplexMeasure n = (volume.restrict (reg n 1)).map fullv` lives on `Σ_n = {l_i ≥ 0, ∑ l_i = 1}` (`simplexMeasure_mem`), has total mass `1 / n!` (`simplexMeasure_mass`), and pushes forward to `volume.restrict (reg n 1)` under `drop i` for every `i : Fin (n + 1)` (`simplexMeasure_drop`), matching the paper's coordinate-independence claim.
  - `fN α q n lam`: `L i.castSucc` ranges over `l_0, ..., l_{n-1}`, `L (Fin.last n)` is `l_n`, and `∑ j ∈ Finset.Ici h.succ, L j` for `h : Fin n` ranges over `x_1 = l_1 + ... + l_n` through `x_n = l_n`. Integrability for general `IsPotential q` is guaranteed via `JJ_congr` and `gI_integrable`, so `fN` is never a 0-by-divergence junk value. At `n = 0`, `fN α q 0 lam = wK α lam 1`.

---

## 2. Theorem Statements Check (Quantifiers, Ranges, Vacuity, Hypotheses)

All exported statements in `Kernels/Main.lean` and `Audit.lean` match Sections 1 and 3 of the paper:

- **Lemma 1.1 (`lemma_1_1`, `lemma_1_1_equiv`, `lemma_1_1_unique`, `fN_bound`, `char_zero`, `eK_resolvent`, `wK_eq_sub`)**:
  - Range `1 < α < 2` and `IsPotential q` matches Section 0 and Lemma 1.1 (with `lemma_1_1_equiv`, `fN_bound`, `char_zero`, `fN_entire` needing only `1 < α`).
  - `lemma_1_1` proves equivalence of `(0.1)` and `u = w + e * (q u)` for continuous `u` on `[0,1]`, existence and uniqueness on `[0,1]` (ensuring `IsCharFun α q D` is non-vacuous), `HasSum (fun n => fN α q n lam) (D lam)`, `Differentiable ℂ D`, `Differentiable ℂ (fN α q n)`, and `fN α q 0 lam = wK α lam 1`.
  - `fN_bound` has the exact quantifier order `∃ Q ≥ 0, ∀ Λ, ∃ E ≥ 0, ∀ n lam, ‖lam‖ ≤ Λ → ‖fN α q n lam‖ ≤ E^(n+1) * Q^n / n!`, so `Q` is independent of `Λ` and `E` is independent of `n, lam`.
- **Lemma 1.2, `integral_a`, `integral_b`, `(1.2)` (`lemma_1_2`, `integral_a`, `integral_b`, `eq_1_2`)**:
  - Exact match for `α = 9/5`, `x ≥ 0` (and `ρ > 0, y ≥ 0` for `(1.2)`).
- **Section 1.3 & Lemma 1.3 (`N_A_integrable`, `N_B_integrable'`, `N_A_analytic`, `N_B_analytic`, `N_A_real`, `N_B_real`, `N_A_conj`, `N_B_conj`, `lemma_1_3`, `T_A_cpow`, `T_B_cpow`, `N_A_laplace`, `N_B_laplace'`)**:
  - Exact match on `Re s > -4/5` (and real `s > 0` for Lemma 1.3, `v > 0` for `(1.3)`).
- **Lemma 3.1 (`lemma_3_1`)**:
  - `∃ C ≥ 0, ∀ P, 1 ≤ P.re → ‖N_B P - Γ(β) P^{-β}‖ ≤ C * ‖P‖^{-β-1} ∧ ‖N_A P‖ ≤ C * ‖P‖^{-β-2}`. Since `1 ≤ P.re`, `P` is bounded away from `0` and the negative real axis, so `P^{-β}` is the principal power with no branch-cut ambiguity.
- **Finiteness of zeros, choice of `γ`, Corollary 3.2 (`N_B_zeros_finite`, `exists_line`, `corollary_3_2`, `gamma_line`)**:
  - `N_B_zeros_finite` proves `{P | 1 ≤ P.re ∧ N_B P = 0}.Finite`.
  - `exists_line` gives `δ ∈ (0, 1/2)` with no zero of `N_B` on `Re P = 3/2 - δ`.
  - `corollary_3_2` and `gamma_line` require `0 < C` (preventing vacuous `C = 0` with `C⁻¹ = 0`) and give `C⁻¹ ‖P‖^{-β} ≤ ‖N_B P‖` and `‖K P‖ ≤ C ‖P‖^{-2}` on `Re P = γ`.

---

## 3. Review of the Three Changed Proof Routes (`README.md`)

1. **Lemma 1.2 (`Kernels/Stieltjes.lean`, `Kernels/Mittag.lean`, `Kernels/NegAxis.lean`)**:
   - **Sound.** Instead of inverting the Laplace transform by contour integration, `Stieltjes.lean` integrates `GG m p z = exp(m z) / ((exp((9/5)z) - 1)(exp z - p))` (`m = 1` for `a`, `m = 4/5` for `b`, `p > 1`) around `[-T, T] × [-π, π]`. The only poles in the closed strip `|Im z| ≤ π` are simple poles at `z = 0` and `z = log p` (`den_ne_zero`); vertical sides decay exponentially (`GG_right`, `GG_left`); the jump across `Im z = ±π` under `r = e^x` gives the Stieltjes transforms `stieltjes_a` and `stieltjes_b`.
   - `NegAxis.lean` computes the Laplace transforms of `A`, `B` via Fubini (`lap_laplace`) and of `x^{b-1} E_{9/5,b}(x^{9/5})` termwise (`sk_laplace`), establishes exponential growth `≤ C e^{(3/2)x}` (`sk_growth`), and concludes via `laplace_unique` (mapping `t = e^{-x}` to `g(t) = t^2 f(-log t) ∈ C([0,1])` with vanishing moments and applying Weierstrass approximation). No gaps or hidden hypotheses.

2. **Lemma 3.1 (`Kernels/Asymptotic.lean`)**:
   - **Sound.** Uses conjugation symmetry (`N_A_conj`, `N_B_conj`, and `(conj P)^{-4/5} = conj(P^{-4/5})` for `Re P ≥ 1`) to reduce to `Im P ≥ 0`, then splits into `0 ≤ Im P ≤ Re P` and `1 ≤ Re P ≤ Im P` (`regimes`).
   - On `0 ≤ Im P ≤ Re P`, large `Re P` (`≥ 6` for `N_A`, `≥ 15` for `N_B`) is bounded directly on the real axis via `H1_bound` / `H0_bound` and `laplace_bound`; bounded `Re P` uses `sym_bdd` and `small_range`.
   - On `1 ≤ Re P ≤ Im P`, `N_A` uses the `0 → -iπ/2 → ∞ - iπ/2` contour (`N_A_contour`), picking up the simple pole at `y₁ = ℓ - iπ/18` whose residue is `O(e^{-π Im P / 18}) = O((Im P)^{-14/5})`. `N_B` reuses `NonrealZero.decomposition` (Lemma 2.2), bounding `M P - Γ(4/5) P^{-4/5}` by MVT on the convex half-plane `{z | Im P ≤ z.im}` (`M_shift`), `R P` by `O(e^{-π Im P / 18})` (`R_bound`), and the `1 / (P.re - 9/10)` term in `epsBar` by `≤ 10` since `P.re ≥ 1`. The resulting statement is identical to Lemma 3.1 of the paper.

3. **Lemma 1.1 (`Kernels/Conv.lean`, `Kernels/Simplex.lean`, `Kernels/Series.lean`)**:
   - **Sound.** `exists_repr` replaces any `IsPotential q` by a globally Borel-measurable, globally bounded representative `p` equal to `q` a.e. on `[0,1]`. `ae_ps` proves that for each `i`, the linear partial-sum map `l ↦ x - ps l i` pulls back null sets to null sets (via surjectivity + `ae_comp_linearMap_mem_iff`), so `JJ_congr` equates the simplex integrals for `q` and `p`.
   - `JJ_succ` peels off `l_0` using `volume_preserving_piFinSuccAbove ... 0` and `gI_cons` to establish the Volterra recursion `JJ (n+1) = e * (p * JJ n)`. `remainder_succ` and `remainder_bound` show the partial sums converge to `u(1) = D(λ)` with `O((E Q)^n / n!)` error; `entire_integral` proves each `f_n` is entire via Cauchy's derivative estimate on the unit circle, and `char_entire` concludes via locally uniform convergence from `fN_bound`.

---

## 4. Exact Fixes

None required.

### Non-blocking editorial / maintenance notes (optional)
1. `Kernels/Main.lean:4`: module docstring says `Lemma 1.1 at α = 9/5`, whereas `lemma_1_1` is proved for all `1 < α < 2`.
2. `README.md:40`: refers to `Section 2.2 (whose Lemma 2.2 is reused for N_B)`; in the paper, Lemma 2.2 is in Section 2.1.
3. `Kernels/Line.lean:66`: `Set.Infinite.diff` triggers a deprecation warning in `CHECK.out` (can be replaced by `Set.Infinite.sdiff`).

---

## 5. What I Did Not Check

- **No Lean build / compilation was run** (per source-only review instructions). I did not execute `check.sh`, `lean`, or `sha256sum -c FREEZE.sha256`; I relied on reading the source files, `CHECK.out`, and a `grep` check for forbidden tokens (`sorry|admit|axiom|native_decide|unsafe|implemented_by|partial`) in `kernels/Kernels/*.lean` and `kernels/Audit.lean` (none found in code).
- **Imported modules** (`AIM397/Foundations.lean`, `NonrealZero/*.lean`) were not reviewed in full; I only inspected definitions and relevant exported signatures (`Definitions.lean`, `NonrealZero/Defs.lean`, `theorem_A`/`theorem_Q` in `Foundations.lean`, and `epsBar`/`decomposition` in `NonrealZero/Contour.lean`).
- **Other sections of the paper** (Sections 2 and 4–10) were not reviewed, and no numerical stage folders were opened.
