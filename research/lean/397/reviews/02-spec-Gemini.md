# AIM 397 Specification Review (Independent, Source-Only — Gemini)

**Verdict: PASS WITH FIXES**

- **Target reviewed:** `research/batch3/work/aim397-spec/SPEC.md` at commit `7aa4b1c3af32348a429b631e41d7f433f0df8100` (verified unchanged at current HEAD).
- **Reviewer:** Independent AI review (Gemini, spec review 2 of 2; `SPEC-REVIEW-GPT.md` was not read).
- **Scope:** Source-only adversarial check against the public AIM 397 problem page (`MColbrook/AIM` `problems/397-can-one-dirichlet-spectrum-determine-a-caputo-potential.md`, freshly fetched and sha256-verified as `bb4811796d1fa69c02deda15ecf95c9703b1ef6a0a3c5e2f4bcf042bec896232`), `research/batch3/work/aim397-statement-verbatim-check-20261226.md`, and the normalised Volterra formulation. No Lean code, no builds, no proof verification.

---

## 1. Executive Summary

`SPEC.md` accurately captures the mathematical content of AIM 397: the open interval $\alpha \in (1,2)$, the normalised left-Caputo Volterra integral equation (V) without spurious operator-realisation claims, the full real bounded measurable / $L^\infty(0,1)$ potential class with no extra hypotheses, the complete complex zero multiset with multiplicities encoded via `analyticOrderAt`, almost-everywhere nonidentity on $(0,1)$, and the exact logical negation of the universal statement.

However, **four concrete specification fixes** are needed before freezing any Lean boundary definitions:
1. **Non-vacuity coupling with Comparator (§4, §5):** §5 inaccurately states that Theorem B is *"used in N"*, whereas proving `N` from `M` ($\Delta_p = \Delta_0$) via congruence on `analyticOrderAt` does not use B or C in its proof term. Theorems A, B, C, Q (and the integrability lemma) must therefore be explicitly required in the audited/exported theorem interface alongside `N` and `M`.
2. **Strict vs. $L^\infty$ potential class for a disproof (§2.1, §3, §4):** Widening the potential class from everywhere-bounded Borel-measurable functions to a.e.-measurable essentially-bounded functions syntactically weakens a negation; the spec should explicitly require `M'` to witness that $p$ belongs to the stricter class (automatic from continuity on $[0,1]$) and note that Theorem Q makes both formulations equivalent.
3. **Boundary precision and missing totalisation guards (§2.1, §2.2, §4, §5):** Add `Real.Gamma α > 0` (non-junk `1/Γ(α)`) to §5; tighten the §5 integrability lemma to quantify over $u$ *continuous on $[0,1]$* (matching `IsSolution`); state Theorems B, C, D universally over `IsCharFun α q D` and add Corollary A' (`∃! D, IsCharFun α q D`).
4. **Minor wording fixes (§6, §6.1):** Correct Stage 0's description of $(x-t)^{\alpha-1}$ (for $\alpha \in (1,2)$ it is continuous and bounded, not weakly singular) and add the missing hypothesis ($\ell$ nonconstant; boundary zeros excluded by $|N_B - \ell| < |\ell|$) to Replacement 1.

---

## 2. Fidelity Check Against Public AIM 397 Source and Verbatim Check

| Item | AIM 397 Public Source (`bb481179…`) | `SPEC.md` at `7aa4b1c` | Assessment |
|---|---|---|---|
| Problem hash & status | sha256 `bb481179…`, OPEN (checked 2026-10-30) | Matches hash and status (§1); matches `aim397-statement-verbatim-check-20261226.md` | **Pass** |
| Order $\alpha$ | $\alpha \in (1,2)$ strict; $\alpha = 2$ excluded | $1 < \alpha < 2$ strict; $\alpha = 2$ excluded (§2.1, §5) | **Pass** |
| Normalised Volterra equation (V) | $u_q(x,\lambda) = x + \frac{1}{\Gamma(\alpha)} \int_0^x (x-t)^{\alpha-1}(q(t)-\lambda)u_q(t,\lambda)\,dt$; unique continuous solution; no equivalence with other operator realisations claimed | Exact match (§2.1); $u : \mathbb{R} \to \mathbb{C}$ continuous on $[0,1]$, (V) for every $x \in [0,1]$, integral over $0 < t < x$, real quantities embedded in $\mathbb{C}$, free term $x$ encodes $u(0)=0, u'(0)=1$ | **Pass** (see Fix 3 for `1/Γ(α)` and `ContinuousOn`) |
| Potential class | Setup: real $q \in L^\infty(0,1)$; Question: real bounded measurable potentials $q_1, q_2$; no simplicity, symmetry, or half-interval assumptions | Real-valued $q : \mathbb{R} \to \mathbb{R}$, a.e. measurable on $(0,1)$ and essentially bounded; forbids continuity/symmetry/sign/smallness/mean-zero in target (§2.1) | **Pass with fix** (see Fix 2) |
| Spectral data | $\Delta_q(\lambda) = u_q(1,\lambda)$; $\mathcal{S}_\alpha(q)$ complete complex zero multiset with order, including both conjugates | `IsCharFun α q D` relation; order function $\operatorname{ord}_D : \mathbb{C} \to \mathbb{N}_\infty$ via `analyticOrderAt`, compared at every $\lambda \in \mathbb{C}$ (§2.2, §2.3) | **Pass with fix** (see Fixes 1, 3) |
| Conclusion / a.e. nonidentity | $q_1 = q_2$ a.e. on $(0,1)$ | Negation asserts $\neg(q_1 = q_2\text{ a.e. on }(0,1))$, proved from continuity and $p(t_0) \ne 0$ via M' (§2.4, §3, §4) | **Pass** |
| Exact negation of universal statement | "For every $\alpha \in (1,2)$ and every pair..." | Existential in $\alpha \in (1,2)$, $q_1, q_2$, $D_1, D_2$; explicit disclaimer that $\alpha \ne 9/5$ is not addressed (§3) | **Pass** |

---

## 3. Required Fixes (Before Freezing Lean Definitions)

### Fix 1 (Major): Non-vacuity and non-junkness must be exported/verified alongside `N`
- **Where:** §4 (Theorems A–D, Q, N) and §5 (Vacuity table, rows "Order of a non-analytic function", "$\Delta$ identically zero", "Existence or uniqueness of $u$ assumed").
- **Problem:**
  1. §5 states *"B is proved for every potential and used in N"*. This is inaccurate: in §4, `N` is deduced from `M` ($\Delta_{9/5,p} = \Delta_{9/5,0}$ as functions) via *"equal functions have equal orders at every point"*. In Lean, `D₁ = D₂ → ∀ λ, analyticOrderAt D₁ λ = analyticOrderAt D₂ λ` holds by congruence **even for non-analytic or identically-zero functions**, so `N`'s proof term will not invoke B or C at all.
  2. Under the relational definition `IsCharFun α q D`, a bug in `IsSolution` that allowed *non-unique* solutions (with multiple values of $u(1)$) could make `¬P397` provable for a junk/non-analytic $D$ where `analyticOrderAt` returns `0` everywhere.
- **Required change:**
  - Correct §5 to remove the inaccurate claim *"used in N"*.
  - Explicitly mandate that **Theorems A (plus Corollary A': `∃! D, IsCharFun α q D`), B, C, Q, and the integrand integrability lemma** are exported in the `Challenge` / Comparator-checked theorem interface (not merely proved as internal lemmas in `Solution`), so that the audited boundary certifies for *every* $\alpha \in (1,2)$ and *every* potential $q$ that: (i) `IsCharFun α q` picks out a unique function, (ii) that function is entire (so `analyticOrderAt` is never junk `0` from non-analyticity), and (iii) that function is not identically zero (so `analyticOrderAt` is always finite).

### Fix 2 (Moderate): Seal the "bounded measurable" vs. "$L^\infty$" potential-class gap for a disproof
- **Where:** §2.1, §2.4, §3, §4 (Theorem M').
- **Problem:** The AIM Question says *"real bounded measurable potentials $q_1, q_2$"*, while the Problem statement says *"a real potential $q \in L^\infty(0,1)$"*. `SPEC.md` §2.1 uses a.e. measurable + essentially bounded functions ($L^\infty$ representatives), which is strictly larger than everywhere-bounded Borel-measurable functions. For a **counterexample** (`¬P397`), enlarging the domain of `q` syntactically weakens the negation unless we also know either (a) the two formulations of `P397` are equivalent (true by Theorem Q, since every $L^\infty$ class has an everywhere-bounded Borel representative), or (b) the exhibited counterexample lies in the stricter class (also true here, since $p$ is continuous on $[0,1]$ and $q_2 = 0$).
- **Required change:**
  - Explicitly note in §2.1/§2.4 that `P397` over everywhere-bounded Borel-measurable functions and `P397` over a.e.-measurable essentially-bounded functions are logically equivalent via Theorem Q.
  - Require `M'` to establish that $p$ is continuous on $[0,1]$ (hence everywhere bounded on $(0,1)$ and Borel-measurable), so the counterexample simultaneously refutes the stricter reading without needing any a.e. modification.

### Fix 3 (Moderate): Tighten totalisation guards and align theorem signatures with relational `IsCharFun`
- **Where:** §2.1, §2.2, §4, §5.
- **Required changes:**
  1. **Division by $\Gamma(\alpha)$:** Add `Real.Gamma α > 0` (hence `≠ 0`) for $\alpha \in (1,2)$ to the §5 guard table so `1 / Γ(α)` is explicitly certified non-junk.
  2. **Integrability lemma hypothesis:** §5 says *"integrable for every $x \in [0,1]$ and every continuous $u$"*. Change *"continuous $u$"* to ***$u$ continuous on $[0,1]$*** (`ContinuousOn u (Set.Icc 0 1)`), matching `IsSolution` in §2.1 (since $u$ is not required to be continuous outside $[0,1]$).
  3. **Relational signatures for B, C, D:** §2.2 recommends the relational form `IsCharFun α q D`, while §4 writes B, C, D in terms of a function $\Delta_{\alpha,q}$. Specify that in the frozen/audited interface, B, C, D are stated universally as `∀ D, IsCharFun α q D → ...` (and A includes `∃! D, IsCharFun α q D`), avoiding `Classical.choose` in the boundary.

### Fix 4 (Minor): Accuracy notes in §6 and §6.1
- **Stage 0 (§6):** For $\alpha \in (1,2)$, we have $\alpha - 1 \in (0,1)$, so $(x-t)^{\alpha-1}$ is **continuous and bounded** on $0 \le t \le x \le 1$, not weakly singular. Update the wording in Stage 0 (this actually simplifies Stage 0).
- **Replacement 1 (§6.1):** The mean-value proof without Rouché is mathematically sound ($|w - 1| < 1 \implies |w|^2 < 2\operatorname{Re} w \implies \operatorname{Re}(1/w) > 1/2$), but should state explicitly that $\ell$ is nonconstant (so $\ell \ne 0$ on the circle) and that $|N_B - \ell| < |\ell|$ automatically rules out boundary zeros (giving `DiffContOnCl` on the closed disc).
- **Sanity Check 2 (§5):** Proves distinct constants give distinct $\Delta$, showing $\Delta$ sees $q$. Optionally note that combining it with Sanity Check 4 (and non-periodicity / half-axis positivity of $\Delta_{\alpha,0}$) would also verify that $\operatorname{ord}_\Delta$ itself is nontrivial.

---

## 4. Assessment of Other Parts of `SPEC.md`

- **Theorem C proof sketch (§4):** Sound. For $s \ge \|q\|_\infty$ (e.g. $s = \|q\|_\infty + 1 > 0$), $q + s \ge 0$ a.e., so the Volterra operator preserves real nonnegative functions on $[0,1]$, all Neumann iterates starting from $x$ are real and $\ge 0$, and $\Delta_{\alpha,q}(-s) \ge 1 > 0$. Clean and elementary.
- **Theorem D (§4) and Sanity Check 1 (§5):** Sound. Conjugation symmetry follows directly from real $q$ and uniqueness (A); the $q = 0$ Neumann series gives $\Delta_{\alpha,0}(\lambda) = \sum_{k=0}^\infty (-\lambda)^k / \Gamma(\alpha k + 2)$ with $\Delta_{\alpha,0}(0) = 1$.
- **Unreviewed shortcuts (§6.1):**
  - **Replacements 1, 2, 3, and 6** are mathematically sound as stated (with the minor closed-disc/nonconstant note on Replacement 1, and noting that Replacement 2 still requires proving $\dim \ker(I+K) = \operatorname{codim} \operatorname{ran}(I+K)$ for compact $K$ if not in Mathlib, and Replacement 3 requires defining $Y = X / \ker T_B$ with the quotient norm so $T_B : X \to Y$ is an open quotient map).
  - **Replacements 4 and 5** are plausible sketches (`p(t) = p(0) + ∫₀ᵗ s^{-δ} g(s) ds` is well-defined and continuous for $\delta < 1/2$, $g \in L^2(0,1)$), appropriately marked as unreviewed and incomplete (E2 lift and line-estimate details still needed).

---

## 5. Answers to Section 9 Decisions

1. **Relational $\Delta$ (Section 2.2) or a chosen function?**
   - **Relational `IsCharFun α q D`** for the frozen boundary, paired with `∃! D, IsCharFun α q D` (Corollary A') and universal quantification `∀ D, IsCharFun α q D → ...` in Theorems B, C, D. This keeps the frozen definitions 100% proof-free and free of `Classical.choose` junk values. (A chosen $\Delta_{\alpha,q}$ can be defined inside `Proof` if convenient.)
2. **Orders in $\{0, 1, \dots, \infty\}$, or natural numbers with Theorem C built in?**
   - **`{0, 1, …, ∞}` (`ℕ∞` via `analyticOrderAt`), with Theorems B and C proved separately and exported.** Avoids `ENat.toNat` (which silently maps `⊤` to `0`, conflating an identically-zero function with a zero-free function) and keeps the boundary proof-free.
3. **Is the universal reading of "for every $\alpha$" agreed to be the target?**
   - **Yes, agreed**, retaining the explicit caveat in §3 that refuting the universal statement at $\alpha = 9/5$ says nothing about other $\alpha \in (1,2)$.
4. **Functions with a.e. equality, or $L^\infty$ classes, as the primary form?**
   - **Functions `q : ℝ → ℝ` with a.e. equality on `(0,1)` as the primary form**, with the $L^\infty((0,1);\mathbb{R})$ quotient version as a corollary (via Theorem Q) — and with `M'` explicitly noting that $p$ is continuous on $[0,1]$ (hence everywhere bounded and Borel-measurable; see Fix 2).
5. **Should N alone be the advertised result, or N together with M?**
   - **Both N and M**, together with **A, B, C, Q** exported as audited soundness theorems (see Fix 1). `N` is the exact negation of AIM 397; `M` is the stronger analytic-identity result; `A, B, C, Q` certify that the boundary definitions are non-vacuous and non-junk.

---

## 6. What I Did Not Check

To keep scope explicit and honest, the following were **not** checked in this review:
- **The hand proof** (`research/batch3/work/aim397-existence-proof-20261227.md`, sha256 `92acde67…`) and its numerical bounds (§2 of the hand proof / §8 of `SPEC.md`). No mathematical verification of Stages 1–11 or the counterexample's existence was performed.
- **Other reviews**, including `SPEC-REVIEW-GPT.md` (deliberately not read to preserve independence) and earlier proof reviews (`aim397-existence-proof-review-GPT-20261227.md`, `aim397-shortcut-review-Claude-20261227.md`).
- **Lean / Mathlib / LeanCert source files and pins:** Did not verify Mathlib `v4.33.1` (`0df444a3…`) or `v4.34.1` module locations, declaration signatures (`analyticOrderAt`, `implicitFunctionOfComplemented`, etc.), or `LeanCert` (`621a43d7…`). No Lean code was written or compiled.
- **Upstream AIM policy documents:** Did not fetch or re-hash `lean-statements/README.md`, `docs/lean/README.md`, `docs/lean/REVIEW.md`, or `CONTRIBUTING.md` from `MColbrook/AIM` at `29860350…`; the rules summary in §1 was taken at face value.
- **Prior-art / literature novelty:** Did not check whether AIM 397 or Jin–Rundell's conjecture has been resolved elsewhere.
