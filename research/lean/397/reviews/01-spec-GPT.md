PASS

Independent source-only specification review 1 of 2, GPT/Codex (AI), 2026-12-27. I found no change needed to the mathematical target. This verdict covers the plan and its required safeguards. The counterexample remains unverified.

## Evidence

I read [SPEC.md](SPEC.md) at `7aa4b1c3af32348a429b631e41d7f433f0df8100` (SHA-256 `728702eb9be699c73c37d20be16812913466e730822b1feedb1195bfc2b62235`) against the [stored comparison](../aim397-statement-verbatim-check-20261226.md) and [AIM 397](https://github.com/MColbrook/AIM/blob/main/problems/397-can-one-dirichlet-spectrum-determine-a-caputo-potential.md). I fetched the raw problem at both main and `29860350ae22fb3bd104cc0ba0c1051a9219b537`. Both gave SHA-256 `bb4811796d1fa69c02deda15ecf95c9703b1ef6a0a3c5e2f4bcf042bec896232`, matching the record.

## Fidelity of §§2–4

- The known real order is fixed **within each comparison**. The question ranges over every such order strictly between 1 and 2. Its classical negation needs one shared order, two admissible potentials and their characteristic functions, equal orders everywhere in ℂ, and failure of a.e. equality. Section 3 gets every quantifier right. The proposed 9/5 lies strictly inside the interval and settles no other order.
- Real a.e. measurable, essentially bounded representatives on (0,1) cover the full source class. A measurable version clipped at a finite essential bound gives a bounded representative. Q transfers the equation in both directions since each integration interval inherits the same null exception. Values outside the interval and at its endpoints impose no restriction. There is no symmetry, sign, simplicity, half-interval knowledge, norming data or second spectrum assumed.
- The free term x, positive reciprocal Γ(α), power α−1, sign q−λ, complex parameter and endpoint u(1) all match. Removing integration endpoints changes no integral. For bounded continuous u the correction is bounded by (M+|λ|)‖u‖∞ x^α/Γ(α+1). Thus u(0)=0 and the right derivative is 1. Imposing u(1)=0 for every solution would be wrong. It is the test for a zero of Δ.
- Pointwise equality of vanishing orders counts all complex zeros with multiplicities, including both conjugates. Equality of entire functions in M suffices for this comparison. M′ correctly gives a positive-measure interval of disagreement even for a witness at an endpoint. Failure of a.e. equality does not require disagreement almost everywhere.

## Safeguards to retain at the definition review

The following are proof obligations already supported by §§4–5. This source review cannot establish their eventual implementation.

1. A must yield existence for every admissible input and uniqueness on [0,1]. Explicitly derive existence and uniqueness of the related D by evaluating at 1. Arbitrary extensions of u to ℝ need never be unique. For a direct check, the kernel factor is bounded by 1 before division by Γ(α)>0. With C=(M+|λ|)/Γ(α), the nth integral operator iterate on a bounded continuous input f is bounded by ‖f‖∞ Cⁿ xⁿ/n!. Continuity follows by dominated convergence with the moving interval indicator. The bound gives convergence and uniqueness, uniformly for λ in compact sets.
2. Prove integrability for each x including 0 before using the total integral. Measurability and the same bound suffice. Retain absolute summability in the relevant norm for each series wherever used, including measure sums, and justify any exchanges separately. The target itself uses no series.
3. The iterates are polynomial in λ, so compact-uniform convergence gives B. At λ=−s with s positive and at least the essential bound, the kernel is nonnegative a.e. Iteration from x and passage to the limit give C's lower bound 1 at the endpoint. Apply B and C to **every related D** via A. The identity theorem on ℂ excludes infinite order anywhere. Analyticity excludes the default order for nonanalytic inputs. Record that positive order is equivalent to a zero and equals its analytic multiplicity there. Bare congruence of orders from M would bypass these checks. An empty zero set by itself would not invalidate the source question.

## Section 6.1

All six proposals are explicitly marked new and unreviewed, with review required before use. They change proposed proof methods only. In particular the zero argument needs existence only, the kernel argument still owes the dimension lower bound and complement, and a different auxiliary space must still deliver a continuous real witness for M. None narrows P397. This verdict does not approve those arguments, the hand proof or the library inventory. No Lean code or builds were used.

## Section 9 decisions

1. Use relational Δ with A and the derived unique endpoint function.
2. Keep orders including ∞. Prove finiteness separately using B and C.
3. Yes to the universal reading, with one common α per pair.
4. Use functions with restricted Lebesgue a.e. equality and Q. Give the quotient formulation as a corollary.
5. Export both. Lead with N as the answer to AIM and state M as the stronger witness result at 9/5.
