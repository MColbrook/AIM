# Target of the AIM 397 formalisation

> **Written after the proofs** (27 December 2026) and first reviewed then (review 15). Reviews 19 and 20 covered the numerical table; row (i) was corrected from < to ≤ at their request. It restates [docs/SPEC.md](docs/SPEC.md), which was reviewed and frozen before them. If the two differ, `SPEC.md` and the Lean files decide.
> **NOT CERTIFIED. No human review.**

## Source

| Item | Value |
|---|---|
| Problem | AIM 397, `problems/397-can-one-dirichlet-spectrum-determine-a-caputo-potential.md` |
| Repository and commit | MColbrook/AIM, `29860350ae22fb3bd104cc0ba0c1051a9219b537` |
| SHA-256 of the page | `bb4811796d1fa69c02deda15ecf95c9703b1ef6a0a3c5e2f4bcf042bec896232` |
| Written proof | [docs/PROOF.md](docs/PROOF.md), SHA-256 `b0694540a14f6199a8d35403f90a009ef800e86c49e46e46e6b2b745bc7533dc`, AI-written; aligned with the Lean proof on 27 December 2026, read in reviews 19 and 20, then corrected; the corrections are not rechecked |
| Earlier written proof | SHA-256 `92acde679e42531e21cf4addf1ce4457f6ec29e1bdd2aef9582e33d653a827a7`; the version `SPEC.md`, reviews 06 and 07 and the Comparator record refer to |

AIM numbers are reused. The page path and commit identify the problem, not the number alone.

## The question

For **every** α in (1,2) and all real potentials q₁, q₂ in L^∞(0,1): if the characteristic functions Δ have the same complex zeros with the same multiplicities, is q₁ = q₂ almost everywhere on (0,1)?

Lean name: `AIM397.Target397`. Its written-out negation is `AIM397.NegTarget397`.

## Every choice, and where it is

| Item | Exact form | Lean |
|---|---|---|
| Order | real α with 1 < α < 2, both strict; α = 2 is excluded | `Target397` |
| Potential | ℝ → ℝ, a.e. measurable and essentially bounded on (0,1) | `IsPotential` |
| Equality of potentials | a.e. on (0,1), Lebesgue measure | `PotentialEq` |
| Equation | u(x) = x + (1/Γ(α)) ∫₀ˣ (x−t)^(α−1) (q(t)−λ) u(t) dt for every x in [0,1], u continuous on [0,1] | `IsSolution` |
| Integration range | 0 < t < x, so the base x−t is positive | `volterraIntegrand` |
| Normalisation | the free term x, read as u(0) = 0, u′(0) = 1; no one of the 19 theorems states the derivative separately | `IsSolution` |
| Parameter | every complex λ | `IsCharFun` |
| Characteristic function | Δ(λ) = u(1); proved to exist and be unique | `IsCharFun`, `theorem_A'` |
| Spectrum | order of vanishing of Δ at every complex point, so nonreal zeros and multiplicities count | `ord` |

## Constants in the result

| Constant | Value | Role |
|---|---|---|
| α | 9/5 exactly | the only order treated by the counterexample |
| q₂ | 0 | the comparison potential |
| q₁ = p | real, continuous on [0,1], nonzero somewhere there | shown to exist, not computed |

The proof uses explicit numerical bounds to locate one nonreal zero of a comparison function. They are proved in `NonrealZero/Numerics.lean` and `NonrealZero/Main.lean` with ordinary Mathlib proofs. There is no `native_decide`, interval certificate or external computation. LeanCert is not used.

## Numerical targets of SPEC §8

Added after the package review (15). These list what [docs/SPEC.md](docs/SPEC.md) §8 names, and the Lean lemma that carries each. Lean files are in `NonrealZero/`. This mapping was made from source text; see reviews 19 and 20. [docs/PROOF.md](docs/PROOF.md) §2.2 now states the Lean bounds, so it no longer differs from Lean. The last column records where the earlier written proof, and with it SPEC §8, differs.

Disc: centre P₀ = 19/10 + (73/10)i, radius 3/10.

| | Bound proved in Lean and stated in PROOF.md | Lean lemma | Earlier text and SPEC §8 |
|---|---|---|---|
| a | 0.9848 < cos 10° < 0.98481; 0.67782 < ℓ < 0.67785 | `cos10_bounds`, `ell_bounds` | |
| b | 2.9692 < 1/(αc) < 2.9694 | `ac_bounds` | |
| c | 0.2290 < \|R(P₀)\| < 0.2292 | `RP0_bounds` | |
| d | 1.1554 < Γ(4/5) < 1.1736 | `Gamma45_bounds` | |
| e | 0.2337 < \|M(P₀)\| < 0.2376 | `MP0_bounds` | |
| f | π/2 − 10/73 < arg(P₀ − 9/10) < π/2 − 0.136; \|θ\| ≤ 0.0221 | `argS_bounds` (with `ell_bounds`); θ only inside `FP0_bound` | 0.0216 < θ < 0.0220, **not proved in Lean** |
| g | \|F(P₀)\| < 0.0137 | `FP0_bound` | |
| h | \|F′(P₀)\| > 0.1453 | `FP0'_bound` | |
| i | \|F″\| ≤ 0.1461 on the disc; Taylor remainder ≤ 0.0066 | `FF''_bound`, `FF_taylor` (in `Main.lean`) | |
| j | \|ε\| ≤ 0.0185 on the larger disc of radius 7/10 | `eps_bound` (in `Main.lean`) | ε̄ < 0.0159 on radius 3/10, **not proved in Lean** |

Error bound (`epsBar`, `decomposition` in `Contour.lean`): \|ε(P)\| ≤ ε̄(σ,τ) for P = σ + iτ, σ ≥ 1, τ > 0, with last term (5/19 + 1/(σ − 9/10))e^(−πτ/2). The earlier text had 1/τ in place of 1/(σ − 9/10), under the same hypotheses.

Conclusion: some z has N_B(z) = 0, Re z > 8/5 and Im z > 7 (`exists_nonreal_zero`). The route, in Lean and now in PROOF.md, is a contraction map: `TT_maps` with 0.0185 + 0.0066 + 0.0137 = 0.0388 < 0.04359, and `TT_contract` with `deriv_close` ≤ 0.0901 < 0.1453. The earlier text used Rouché.

## The 19 checked theorems

All are in `Challenge.lean`, `Solution.lean` and `comparator.json`, under `AIM397.`

| Theorem | Content | Orders |
|---|---|---|
| `gamma_pos`, `integrand_integrable` | Γ(α) > 0; the integral in the equation is a genuine one | all α in (1,2) |
| `theorem_A`, `theorem_A'` | the solution and Δ exist and are unique | all |
| `theorem_Q` | changing q on a null set changes nothing | all |
| `theorem_B` | Δ is entire | all |
| `theorem_C`, `theorem_C_orders` | Δ is not identically zero; all orders are finite and zeros are isolated | all |
| `theorem_D` | Δ respects complex conjugation | all |
| `theorem_M` | some continuous p, not zero on [0,1], has Δ_p = Δ₀ | **9/5 only** |
| `theorem_M'` | every such p is an admissible potential and is not a.e. zero | no order |
| `theorem_N`, `theorem_N_not_target` | the negation of the target; the target is false | uses 9/5 |
| `target_iff_strict`, `target_iff_Linfty` | the target is unchanged for bounded Borel potentials and for L^∞ classes | all |
| `sanity_series`, `sanity_shift`, `sanity_strictMono`, `sanity_constants` | the definitions behave as expected | all |

## Subquestions

- Is the universal statement true? **The Lean theorem says no**, because one order fails.
- Does uniqueness fail at other orders in (1,2)? **Not addressed.**
- What is p, how large is it, how many are there? **Not addressed.**
- Can two different nonzero potentials share a spectrum? **Not addressed.**
- Do other formulations of the fractional operator behave the same way? **Not addressed.** The page fixes the integral equation above.
