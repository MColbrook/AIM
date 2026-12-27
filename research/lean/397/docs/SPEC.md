# AIM 397: formalisation specification (draft 1, source only)

> **Draft 2:** applies the four fixes of `SPEC-REVIEW-Gemini.md` (3dfd690) to the draft 1 text (7aa4b1c) that both reviews read. The changed text needs a fix check before anything is frozen.

> **AIM397 is NOT CERTIFIED.** This is a plan in ordinary mathematics. It contains no Lean code, nothing was built, and it proves nothing.
> AI-written (Claude Opus 5.6), 27 December 2026. The hand proof has the same AI author, so this document is not independent of it and is not one of the reviews AIM requires. No human has reviewed either text. Private; nothing was sent anywhere.

Labels: **[source]** = taken from the AIM page. **[hand proof]** = argued in the local note, with AI review only. **[new]** = first written here, reviewed by nobody. **[seen]** = I looked it up in Mathlib source.

---

## 1. Sources and pins

| Item | Value |
|---|---|
| Local base commit | `87b8d21` |
| Upstream | MColbrook/AIM, `main` at `29860350ae22fb3bd104cc0ba0c1051a9219b537` (24 Dec 2026) |
| Problem page | `problems/397-can-one-dirichlet-spectrum-determine-a-caputo-potential.md`, sha256 `bb4811796d1fa69c02deda15ecf95c9703b1ef6a0a3c5e2f4bcf042bec896232`, recomputed today, equal to our stored check. Status there: Open |
| Lean | `leanprover/lean4:v4.33.1` |
| Mathlib | `0df444a360eaa60ab8c11dca51a86af692955474` (`v4.33.1`) |
| LeanCert | `621a43d7cf21f87872392a01e874f2f1dbddc926` |
| Upstream documents read, sha256 | `lean-statements/README.md` `21f5cc28…`, `docs/lean/README.md` `1eb350e9…`, `docs/lean/REVIEW.md` `7f7c4570…`, `CONTRIBUTING.md` `522a4ef3…` |
| Hand proof | `../aim397-existence-proof-20261227.md`, sha256 `92acde679e42531e21cf4addf1ce4457f6ec29e1bdd2aef9582e33d653a827a7` |

**What was grepped.** The only built Mathlib found on this machine is **4.34.1** (`d13f23b723b8a846827a245b89c10fc7d3f11612`), which is *not* the pin. So I also read individual source files and the file list of the pinned commit from GitHub. "Pin" in Section 7 means seen at the pinned commit. "4.34.1 only" means not confirmed at the pin.

**Upstream rules that bind this work**
1. Preserve the canonical source with its revision and hash. Write an explicit specification covering every domain, quantifier, constant and endpoint.
2. Obtain **two independent specification reviews before any Lean definition**.
3. Write the definitions, freeze a separate copy with hashes and dependency pins, then obtain **two independent reviews of that exact Lean boundary**. Authors do not review their own work. AI reviews are disclosed as AI. Any mathematical change reopens review.
4. A complete proof lives in `research/lean/397/` with `NUMERICAL_TARGETS.md`, `Definitions`, `Proof`, a separate `Challenge` and `Solution`, `comparator.json` with no definition holes, `formalization.yaml`, `LICENSE`, `reviews/` and `verification/`. The solution never imports the challenge.
5. Only the axioms `propext`, `Classical.choice`, `Quot.sound`. No `sorry`, no `native_decide`, no custom axioms. Interval certificates use kernel trust.
6. The final formalisation needs at least two independent agents covering fidelity, proof correctness, and reuse/attribution. It also needs a logged Linux Comparator run. A green build alone is not "Lean verified".
7. A claim without independent review of the whole argument is "Solution claimed", not "Solved".

This file is only a candidate for step 1. Step 2 has not happened.

---

## 2. The objects

### 2.1 Order, potentials, equation

- **Order.** α is real with 1 < α < 2, both strict.
- **Potential.** A function q from ℝ to ℝ that is a.e. measurable for Lebesgue measure on (0,1) and essentially bounded there: some M has |q(t)| ≤ M for almost every t in (0,1). Values outside (0,1) are irrelevant. This is the full class in the question. Continuity, symmetry, sign, smallness and mean zero must **not** appear in the target.
- **Equation [source].** For λ ∈ ℂ, a *solution* is a function u : ℝ → ℂ, continuous on [0,1], such that for **every** x ∈ [0,1]

  u(x) = x + (1/Γ(α)) ∫₀ˣ (x−t)^{α−1} (q(t) − λ) u(t) dt.  (V)

  The integral is over 0 < t < x, where x−t > 0 and the real power is the usual one. Real quantities are embedded in ℂ. The normalisation u(0)=0 and u′(0)=1 is encoded by the free term x and is not a further hypothesis.

(V) is the *definition*. No Caputo derivative is defined in the target. The source states that this equation specifies the problem and claims no equivalence with other operator realisations.

### 2.2 Characteristic function

**Boundary form (recommended): a relation.** A function D : ℂ → ℂ *is the characteristic function of* (α,q) if, for every λ, some solution u of (V) has u(1) = D(λ).

By Theorem A and Corollary A′ below, exactly one such D exists. It is written Δ_{α,q}. The relational form lets the frozen definitions stand without any proof inside them. The alternative, a function defined by choosing the unique solution, is acceptable only with Theorem A proved in the same file and used to define it.

### 2.3 Zero multiset

The zero multiset may be infinite, so Mathlib's finite `Multiset` is the wrong type. Encode it as the **order function**

 ord_D : ℂ → {0,1,2,…,∞},  ord_D(λ) = order of vanishing of D at λ.

It is 0 where D(λ) ≠ 0, and ∞ only if D vanishes identically near λ. Two spectra are equal when ord_{D₁}(λ) = ord_{D₂}(λ) for **every λ ∈ ℂ**. This includes nonreal zeros, both members of each conjugate pair, and multiplicities. It is not equality of zero *sets* and not equality of lists of real zeros.

### 2.4 Potentials up to a.e. equality

"q₁ = q₂" means equality a.e. for Lebesgue measure restricted to (0,1).

Theorem Q (Section 4) shows that solutions, and hence Δ, depend only on the a.e. class. So the target is a statement about the quotient L^∞((0,1);ℝ). Every class has an everywhere-bounded Borel representative. So by Theorem Q, P397 over everywhere-bounded Borel functions and P397 over a.e. measurable, essentially bounded functions are logically equivalent. This matters for a disproof, since the wider class alone would give a formally weaker negation; M′ also puts the counterexample in the stricter class. Recommendation: state the target with functions and prove the L^∞-quotient version as a corollary.

---

## 3. The target and its exact negation

**Target P397 [source].** For **every** α ∈ (1,2), for all potentials q₁, q₂, and for all D₁, D₂ that are characteristic functions of (α,q₁) and (α,q₂):

 (ord_{D₁}(λ) = ord_{D₂}(λ) for every λ ∈ ℂ) ⟹ q₁ = q₂ a.e. on (0,1).

**Exact negation.** There **exist** α ∈ (1,2), potentials q₁, q₂, and characteristic functions D₁ of (α,q₁), D₂ of (α,q₂), such that ord_{D₁} = ord_{D₂} at every point of ℂ and it is **not** the case that q₁ = q₂ a.e. on (0,1).

- α is quantified *inside* the question, so one α refutes it. The candidate uses α = 9/5, q₁ = p, q₂ = 0.
- The negation says nothing about other α. In particular it does not say that uniqueness fails for each α. If the maintainers intended a separate question for each fixed α, only α = 9/5 is addressed. The words "for every α ∈ (1,2)" support the single universal reading.
- "Not a.e. equal" is stronger than "not equal as functions". Changing q at one point gives q₁ ≠ q₂ but no counterexample.

---

## 4. Intended theorems

Theorems A–D and Q are for **every** α ∈ (1,2) and every potential. Theorems M and N carry the claim.

- **A (well-posed).** For every λ ∈ ℂ, (V) has a solution, and any two solutions agree on [0,1].
- **A′ (unique characteristic function).** For every potential q there is exactly one D that is the characteristic function of (α,q).
- **Q (quotient).** If q = q̃ a.e. on (0,1), then (V) has the same solutions for q and q̃. So Δ is defined on L^∞((0,1);ℝ).
- **B (entire).** Every characteristic function D of (α,q) is complex differentiable on all of ℂ.
- **C (not identically zero) [new].** If D is a characteristic function of (α,q), s > 0 and s ≥ ‖q‖_∞, then D(−s) is real and ≥ 1. *Reason:* q + s ≥ 0 a.e., so every iterate of (V) starting from x is real and ≥ x. With B, every order ord_D(λ) is finite and zeros are isolated.
- **D (conjugation).** For every characteristic function D of (α,q), D(λ̄) is the conjugate of D(λ).

In the frozen boundary B, C and D are stated in this form (∀ D characteristic for (α,q)), so no chosen function is needed there.
- **M (main, α = 9/5) [hand proof].** There is a real function p, continuous on [0,1], with p(t₀) ≠ 0 for some t₀ ∈ [0,1], such that Δ_{9/5,p}(λ) = Δ_{9/5,0}(λ) for every λ ∈ ℂ.
- **M′ (bridge).** Such a p is continuous on [0,1], hence everywhere bounded and Borel measurable on (0,1), so it is a potential in the strict sense too; and it is not a.e. zero on (0,1). *Reason:* by continuity {p ≠ 0} contains a nonempty open subinterval of (0,1), even if t₀ is an endpoint.
- **N (headline).** The exact negation in Section 3 holds, so P397 is false. *Reason:* equal functions have equal orders at every point; use M and M′.

M is stronger than N needs, because it gives equal *functions*. Both should be exported. **A, A′, B, C, Q and the integrability lemma of Section 5 must also be in the exported, Comparator-checked `Challenge` interface, not only in `Solution`:** the proof of N from M does not use B or C (equal functions have equal orders even if the orders are junk), so only the exported statements certify that the spectra compared are meaningful. The final claim is N with the full definitions of Section 2, never M alone.

---

## 5. Avoiding vacuity and false success

| Risk | How it would cheat | Guard |
|---|---|---|
| Existence or uniqueness of u assumed | P397 becomes true for empty reasons, or Δ is arbitrary | A is a theorem, never a hypothesis or structure field |
| Non-measurable q | Lean's integral of a non-integrable function is 0. Then u(x)=x "solves" (V), Δ ≡ 1, the spectrum is empty, and a fake counterexample appears | Measurability is in the definition of potential. Prove, as a named lemma, that the integrand in (V) is integrable for every x ∈ [0,1] and every u continuous on [0,1] (as in the definition of solution) |
| Division by Γ(α) | A junk value of 1/Γ(α) | Prove Γ(α) > 0 for α ∈ (1,2) |
| Unbounded q | Same integral trap | Essential bound is in the definition |
| Negative base in (x−t)^{α−1} | Real powers of negative numbers have a conventional value in Lean | Integrate over 0 < t < x only, and only for x ∈ [0,1] |
| Infinite sums | Lean's infinite sum of a non-summable family is 0 | Every series identity (Volterra, Mittag-Leffler, Φ, the measure sum) comes with an absolute-summability proof. The target itself contains no series |
| Order of a non-analytic function | Mathlib assigns order 0 at a point where a function is not analytic [seen, pin]. Two bad functions would then share the "empty" spectrum | B is proved for every potential and exported (the proof of N does not use it) |
| Δ identically zero | All orders ∞, spectra trivially equal | C, for every potential, exported |
| Only a zero set compared | Loses multiplicity | Use orders, compared at every λ ∈ ℂ |
| Real λ only, or real zeros only | Loses the complex spectrum | λ ranges over ℂ in (V) and in the comparison |
| p equal to 0 a.e. | Trivial "counterexample" | The conclusion is "not a.e. equal", proved through M′ |
| p complex-valued | Wrong class | p has real values by type |
| Different α, q or normalisation on the two sides | Fake isospectrality | One α and one relation used for both |
| Hidden hypothesis in a structure | Main theorem is conditional | M and N have no hypotheses. Audit the axioms and the full statement |

**Sanity checks to prove beside the definitions, before the main argument**
1. Δ_{α,0}(λ) = Σ_k (−λ)^k/Γ(αk+2), and Δ_{α,0}(0) = 1.
2. **Shift [new].** For a constant potential c, Δ_{α,c}(λ) = Δ_{α,0}(λ−c). Since s ↦ Δ_{α,0}(−s) is strictly increasing for s ≥ 0, distinct constants give distinct Δ. The definitions therefore do see the potential.
3. Changing q on a null set changes nothing.
4. Optional: Δ_{α,0} has at least one zero, so the shared spectrum is not empty. The theorem does not need this, but it answers an obvious question.

The definitions never include α = 2. The classical nonuniqueness there must not be usable.

---

## 6. The hand argument, in stages

Notation is that of the hand proof: α = 9/5, β = 4/5, c = sin(π/5)/π, G = 2cos(π/5), γ = 3/2 − δ.

Difficulty: **S** routine, **M** solid work on existing tools, **L** needs a new small library, **XL** the hardest. These are guesses from reading, not measurements.

| Stage | Content (hand proof §) | Genuine prerequisites | Size | Needs |
|---|---|---|---|---|
| 0 | Definitions; Theorems A, Q, B, C, D; sanity checks (§1.1) | Volterra iteration (the kernel (x−t)^{α−1} is continuous and bounded for α ∈ (1,2)), factorial bounds, locally uniform limits of analytic functions | M | – |
| 1 | Resolvent form u = w + e*(qu); simplex series (1.1) (§1.1) | Convolution powers of x^{α−1}, beta integral, iterated integrals on a simplex | M–L | 0 |
| 2 | Lemma 1.2: e and w at λ = −ρ^α as an exponential minus a Laplace integral (§1.2) | Laplace inversion or uniqueness, one keyhole contour, one residue | L | 1 |
| 3 | N_A, N_B; 0 < N_A < N_B on s > 0; dilation identities (§1.3) | Parameter integrals; sign argument | S–M | 2 |
| 4 | A nonreal zero z of N_B with Re z > 3/2 (§2) | Rectangle contour with one pole, gamma integral on a rotated ray, explicit constants, zero counting | L | 3 |
| 5 | Decay on the line: \|N_B\| ≥ C⁻¹\|P\|^{−β}, N_A = O(\|P\|^{−β−2}); choice of γ (§3) | Asymptotics of Laplace integrals; isolated zeros | M–L | 3 |
| 6 | Space X, logarithmic coordinates, polynomial density, Y = X/ker T_B (§4) | Weighted L², half-line H¹ or a substitute, L² Fourier multipliers, quotient norms | L | 5 |
| 7 | Cut measures: formula (5.3), support, no atom at 0, definition of Φ (§5) | Pushforward of signed measures, change of variables on simplices | **XL** | 1, 2 |
| 8 | E1, E2, Lemma 6.3, E3; Φ is C¹ with derivative L at 0 (§6) | Fourier multipliers, multilinear bounds uniform in n, absolutely continuous functions, power series in Banach spaces | **XL** | 5, 6, 7 |
| 9 | I + A₀ Fredholm of index 0; L onto; dim ker L ≥ 2 (§§7, 8) | Compactness of an integral operator, Riesz theory, finite-dimensional counting | L | 4, 6, 8 (E1) |
| 10 | Small solutions of Φ(p)=0 satisfy Δ_p = Δ_0 (§9) | Mittag-Leffler estimates **uniform in n**, convolution of signed measures, Phragmén–Lindelöf, Liouville | **XL** | 2, 7, 8 |
| 11 | Implicit function theorem; Theorem M (§10) | Implicit function theorem with complemented kernel | S–M | 8, 9, 10 |
| 12 | M′, N, export and axiom audit | Orders of equal functions; a.e. facts | S | 0, 11 |

**Suggested order.** Stage 0 first: it fixes the meaning and is useful whatever happens to the proof. Then the places where the *mathematics* is most likely to fail: the finite-n core of 7, then 10, then the estimate E3 in 8. Stages 4 and 9 are more contained. Building 2–6 first would delay finding a fatal error.

**What each stage must prove uniformly**
- 8: ‖E_n‖ ≤ Cⁿ, with C independent of n and of the cut set S. The delicate case is S not containing the last length n.
- 10: the constants in (9.1) and (9.2) do not depend on n. The restriction of the infinite measure sum to [0,1) equals the limit of the restrictions.
- 11: the ball in which Φ is C¹ and the ε₀ of Stage 10 are both positive and are chosen before ν.

### 6.1 Replacements that shrink the prerequisites **[new, unreviewed]**

I found these while listing prerequisites. They are not in the reviewed text, so each needs review before use. The hand proof does not depend on them.

1. **Stage 4, zero without Rouché.** Only existence of a zero is needed. Let ℓ be the nonconstant linear comparison function, with |N_B − ℓ| < |ℓ| on the circle and ℓ(P₀) = 0. The strict inequality rules out zeros of N_B on the circle. If N_B had no zero in the disc, h = ℓ/N_B would be analytic there with h(P₀) = 0. On the circle N_B/ℓ lies in |w−1| < 1, so Re h > 1/2. The mean value property then gives Re h(P₀) ≥ 1/2, a contradiction. The circle mean-value theorem is in Mathlib; Rouché's theorem was not found.
2. **Stage 9, no index homotopy.** The hand proof has A₀ = B₁ + C₀ with B₁² = 0 and C₀ compact. So (I+B₁)⁻¹ = I − B₁ and I + A₀ = (I+B₁)(I + (I−B₁)C₀), an invertible operator times identity-plus-compact. Index 0 is then plain Riesz theory. Neither Atkinson's theorem nor index stability is needed.
3. **Stage 9, no finiteness of ker T_B.** Let R = range(I+A₀), closed of finite codimension r = dim ker(I+A₀), and M = ker T_B.
   - R + M is closed, because it contains a closed subspace of finite codimension. So T_B(R) is closed in Y. It is dense by the polynomial argument, so L is onto and R + M = X.
   - Hence M/(M∩R) has dimension r, and dim ker L = r + dim(M∩R). This equals dim M if M is finite-dimensional and is infinite otherwise. Either way dim M ≥ 2 gives dim ker L ≥ 2.
   - X is isomorphic to a Hilbert space, so ker L is complemented even if infinite-dimensional.
   - This removes the Hardy-space and Paley–Wiener half of Lemma 4.3. A zero-free line then needs only that the zeros of N_B are countable.
4. **Stage 6, no Sobolev space.** Define X as pairs (p(0), g) in ℝ × L²(0,1), with p(t) = p(0) + ∫₀ᵗ s^{−δ}g(s)ds. This is visibly a Hilbert space up to an equivalent norm, and p is continuous by construction. In logarithmic coordinates the A₀ multiplier acting on g̃ becomes (1−P)K(P) = O(|P|⁻¹). Its kernel is in L², which should make the pieces of C₀ Hilbert–Schmidt without Rellich's theorem. The lift in E2 still needs its own treatment.
5. **Stage 5, fewer contours.** The line estimates should follow from subtracting the y^{−1/5} singularity and integrating by parts, once for N_B and twice for N_A.
6. **Stage 10, half-plane from quadrants.** Mathlib has quadrant versions for growth exponents below 2. Apply them to g(w²): w in a quadrant covers a half-plane, and the exponent 5/9 becomes 10/9 < 2.

---

## 7. Imports and missing infrastructure

### 7.1 Available

| Need | Mathlib location | Seen at |
|---|---|---|
| Order of vanishing | `Analysis.Analytic.Order` (`analyticOrderAt`) | Pin |
| Locally uniform limits | `Analysis.Complex.LocallyUniformLimit` (`differentiableOn_tsum_of_summable_norm`) | Pin |
| Gamma, beta, 1/Γ entire | `Analysis.SpecialFunctions.Gamma.Beta` | Pin |
| Log-convexity of Γ | `Analysis.SpecialFunctions.Gamma.BohrMollerup` | Pin |
| Rectangle Cauchy theorem | `Analysis.Complex.CauchyIntegral` | Pin |
| Circle mean value | `Analysis.Complex.MeanValue` (`DiffContOnCl.circleAverage`) | Pin |
| Phragmén–Lindelöf, quadrants | `Analysis.Complex.PhragmenLindelof` | Pin |
| Liouville | `Analysis.Complex.Liouville` | Pin |
| L² Fourier isometry | `Analysis.Fourier.LpSpace` | Pin |
| Fourier multipliers and Sobolev on distributions, whole space only | `Analysis.Distribution.FourierMultiplier`, `.Sobolev` | Files at pin; contents in 4.34.1 |
| Weierstrass | `Topology.ContinuousMap.Weierstrass` | Pin |
| Absolutely continuous functions | `MeasureTheory.Function.AbsolutelyContinuous` | Pin |
| Compact operators, closed under limits | `Analysis.Normed.Operator.Compact.Basic` | Pin |
| Riesz dichotomy for compact operators | `Analysis.Normed.Operator.Compact.FredholmAlternative` | Pin |
| Fredholm operators and quasi-inverses | `Analysis.Normed.Operator.Fredholm.Basic` | Pin |
| Algebraic index | `Algebra.Module.LinearMap.Index` | Pin |
| Implicit function theorem: onto derivative, complemented kernel | `Analysis.Calculus.Implicit` (`implicitFunctionOfComplemented`) | Pin |
| Continuous functions equal a.e. are equal | `MeasureTheory.Measure.OpenPos` | Pin |

The implicit-function entry fits Stage 11 closely: it asks for exactly "L onto, ker L complemented".

**Version trap.** Openness of Fredholm operators and local constancy of the index are in 4.34.1 (`Fredholm/Open.lean`), but that file is **absent at the pin**. Replacement 2 in Section 6.1 avoids needing it.

### 7.2 Not found

A text search of 4.34.1 found nothing usable for the following. Absence from a text search is not proof of absence.

- Riemann–Liouville integral, Caputo derivative, a general Volterra integral equation theory.
- Mittag-Leffler function E_{α,b} and its asymptotics. (The hits for the name concern other topics.)
- Hankel's contour integral for 1/Γ.
- Rouché's theorem, the argument principle, a general residue theorem.
- Hardy spaces of a half-plane, Paley–Wiener.
- Hilbert–Schmidt operators; compactness of L²-kernel operators; Rellich's theorem.
- H¹ on a half-line; bounded-symbol multipliers packaged on L²(ℝ) for half-line use.
- Vertical-line asymptotics of Γ (Stirling for complex arguments).
- Index 0 for identity-plus-compact in the exact form Stage 9 needs.
- Laplace transform as a named theory.
- Convolution of *signed* measures in total variation. Convolution of positive measures exists.

### 7.3 Largest new pieces

1. A Mittag-Leffler module: series, Laplace form, and two-sided asymptotics uniform in the second parameter.
2. Simplex integrals with the cut change of variables. State this for fixed n and S as a finite-dimensional lemma, before any sum.
3. Forward convolution operators on L²(0,∞) and their symbols.
4. Compactness of L²-kernel operators.

---

## 8. Numerical inputs

Theorem N needs no table and no program. The only numerical input is §2 of the hand proof, a chain of rational inequalities ending in 0.0362 < 0.0435. A `NUMERICAL_TARGETS.md` for step 1 would list:

- centre P₀ = 19/10 + (73/10)i, radius 3/10;
- the enclosures (a)–(j) of §2.2 with their stated directions;
- the error bound ε̄(τ) with its hypotheses Re P ≥ 1, Im P > 0;
- the conclusion: some z with N_B(z) = 0, Re z > 8/5, Im z > 7.

Each is either elementary rational arithmetic or a kernel-checked interval certificate. Results of earlier numerical stages are not inputs and must not be cited as evidence.

---

## 9. Decisions for the specification reviewers

1. Relational Δ (Section 2.2) or a chosen function?
2. Orders in {0,1,…,∞}, or natural numbers with Theorem C built in? Recommended: with ∞, and C proved separately.
3. Is the universal reading of "for every α" agreed to be the target?
4. Functions with a.e. equality, or L^∞ classes, as the primary form?
5. Should N alone be the advertised result, or N together with M? Recommended: both.

## 10. What is not claimed

No certification, no novelty, no priority. There is no explicit p, no size for it, nothing about any α other than 9/5, and nothing about pairs far from 0. No part of the argument has been checked by Lean.
