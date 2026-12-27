# AIM 397 Specification Fix Check (Source-Only — Gemini)

**Verdict: PASS**

- **Target checked:** `research/batch3/work/aim397-spec/SPEC.md` diff from `7aa4b1c` (draft 1) to `e7bba95` (draft 2, `1 file changed, 18 insertions(+), 12 deletions(-)` across 7 hunks).
- **Basis:** Narrow source-only fix check against the four required fixes in `SPEC-REVIEW-Gemini.md` (`3dfd690`) and consistency with `SPEC-REVIEW-GPT.md`. Full review was not repeated; no Lean code, builds, or proof verification were performed.

---

## 1. Check of the Four Requested Fixes

| Fix (`SPEC-REVIEW-Gemini.md`) | Applied in `e7bba95` | Assessment |
|---|---|---|
| **Fix 1 (Major):** Remove inaccurate *"used in N"* claim in §5; mandate exporting A, A′, B, C, Q, and the §5 integrability lemma in the Comparator-checked `Challenge` interface. | Added **A′** (`∃! D` characteristic for `(α,q)`) in §4; explicitly required **A, A′, B, C, Q, and the §5 integrability lemma** in the exported, Comparator-checked `Challenge` interface in §4; updated §5 rows for B (*"exported (the proof of N does not use it)"*) and C (*"exported"*). | **Pass** |
| **Fix 2 (Moderate):** State equivalence of everywhere-bounded Borel vs. a.e.-measurable essentially-bounded `P397` via Theorem Q (§2.4); require `M′` to establish that `p` is continuous on `[0,1]`, hence everywhere bounded and Borel measurable on `(0,1)`. | Updated §2.4 to state the logical equivalence via Theorem Q and why it matters for a disproof; updated `M′` in §4 to witness that `p` is continuous on `[0,1]`, hence everywhere bounded and Borel measurable on `(0,1)` (a potential in the strict sense too). | **Pass** |
| **Fix 3 (Moderate):** Add `Γ(α) > 0` for `α ∈ (1,2)` to §5; tighten §5 integrability lemma from *"continuous u"* to *"u continuous on [0,1]"*; state B, C, D universally over characteristic functions `D` of `(α,q)` (avoiding `Classical.choose` in the frozen boundary) and reference A′ in §2.2. | Added the `Division by Γ(α)` row (`Prove Γ(α) > 0 for α ∈ (1,2)`) to §5; changed the §5 integrability guard to *"every u continuous on [0,1] (as in the definition of solution)"*; updated §2.2 to cite Corollary A′; rewrote B, C, D in §4 as universal statements over characteristic functions `D` of `(α,q)` with an explicit frozen-boundary note. | **Pass** |
| **Fix 4 (Minor):** Correct Stage 0 description of `(x−t)^{α−1}` for `α ∈ (1,2)` (continuous and bounded, not weakly singular); add nonconstant `ℓ` and boundary-zero exclusion to §6.1 Replacement 1. | Updated Stage 0 in §6 to *"Volterra iteration (the kernel (x−t)^{α−1} is continuous and bounded for α ∈ (1,2))"*; updated §6.1 Replacement 1 to specify *"nonconstant linear comparison function"* and *"The strict inequality rules out zeros of N_B on the circle."* (The optional note on Sanity Check 2 was not required.) | **Pass** |

---

## 2. Line-by-Line Diff & Non-Regression Check

All 7 hunks in `git diff 7aa4b1c..e7bba95 -- research/batch3/work/aim397-spec/SPEC.md` were checked:

1. **Header (lines 3–4):** Adds the Draft 2 provenance note referencing `SPEC-REVIEW-Gemini.md` (`3dfd690`) and draft 1 (`7aa4b1c`). Accurate. (The top heading still reads `(draft 1, source only)` immediately above the Draft 2 callout—purely cosmetic, non-blocking.)
2. **§2.2 (line 58):** Adds *"and Corollary A′"*. Accurate.
3. **§2.4 (line 72):** Clarifies logical equivalence via Theorem Q and strict-class membership of the counterexample via `M′`. Mathematically sound.
4. **§4 (lines 95–106):** Adds `A′`, converts B/C/D to relational universal form (`∀ D` characteristic for `(α,q)`), tightens `M′`, and mandates exporting `A, A′, B, C, Q`, and the §5 integrability lemma in `Challenge`. Mathematically sound.
5. **§5 (lines 115–121):** Tightens integrability lemma hypothesis to `u` continuous on `[0,1]`, adds `Γ(α) > 0` guard, removes *"used in N"*, and marks B and C as exported. Mathematically sound.
6. **§6 Stage 0 (line 147):** Corrects kernel regularity for `α ∈ (1,2)` (`α − 1 ∈ (0,1)`). Mathematically sound.
7. **§6.1 Replacement 1 (line 172):** Adds nonconstant `ℓ` and notes that `|N_B − ℓ| < |ℓ|` rules out zeros of `N_B` on the circle. Mathematically sound.

### Target Preservation & GPT Review Consistency

- **Unchanged target:** §§2.1, 2.3, and 3 (order `1 < α < 2`, potential class, Volterra equation (V), order function `ord_D`, Target `P397`, and Exact negation) are byte-for-byte unchanged between `7aa4b1c` and `e7bba95`. No quantifier, domain, or potential class was altered.
- **Consistency with `SPEC-REVIEW-GPT.md`:** Every edit is strictly consistent with—and directly implements—the safeguards and Section 9 decisions recorded in `SPEC-REVIEW-GPT.md` (existence/uniqueness of the related `D`, `Γ(α) > 0`, bounded kernel, integrability before total integral, applying B and C to every related `D` rather than relying on bare congruence from M, equivalence of bounded measurable and `L^∞` representatives via Q, and exporting both N and M).
