# AIM397 independent source review, 27 December 2026

**PASS WITH FIXES** at `eaa3b3afb8fb17a4122b49b326bca42b30639d42`. The 15 frozen statements and Proposition 2.1 pass this review. One fix concerns future checksum failures. No Lean change requested. **Theorem M remains unproved. AIM397 is not certified.**

## Fix the two check scripts

In `foundations/check.sh` line 14 and `isospectral/check.sh` line 15, replace the checksum line with

```sh
(cd "$B" && sha256sum --quiet -c FREEZE.sha256) || exit 1
echo "frozen files unchanged"
```

The current checksum is the left side of an AND list. Even with `set -e`, a failure there can leave the script compiling and comparing against a changed boundary. I reproduced the control flow with `sh -ec '(false) && echo ok; echo continued'`, which printed `continued`. This does not affect the present comparison. I ran `sha256sum -c FREEZE.sha256` from the boundary and all five entries passed. Both stored match reports also record successful verification.

## Frozen results

I independently compared the text between each theorem name and its proof assignment, collapsing whitespace. All 15 matched, including binder types and hypotheses.

- Foundations covers `gamma_pos`, `integrand_integrable`, `theorem_A`, `theorem_A'`, `theorem_Q`, `sanity_series`, `sanity_shift`, `sanity_strictMono` and `sanity_constants`.
- Isospectral covers `theorem_B`, `theorem_C`, `theorem_C_orders`, `theorem_D`, `target_iff_strict` and `target_iff_Linfty`.

Both Match loops look up distinct fully qualified names under AIM397 and the proof namespace, require a theorem on the proof side, and throw on missing names or unequal Lean types or universe parameter lists. The logs cover every listed name. Only these audits import Challenge with its intentional placeholders. Foundations imports Definitions, which imports Mathlib. Isospectral imports Definitions and Foundations. The separate NonrealZero chain bottoms out in Mathlib imports in Defs.

The guards establish positive Gamma and integrability for arbitrary continuous input on the required interval. A supplies solutions for every parameter and uniqueness on [0,1]. A′ supplies a characteristic function for every admissible potential, including constants by `isPotential_const`. Thus the sanity checks and B–D have actual instances. C's bound can always be met by taking the absolute value of an essential bound plus one. B and C exclude nonanalytic and identically zero cases in the order argument. Q transfers characteristic functions along almost everywhere equality, including the clipped representative and L∞ constructions. The two equivalences leave the truth of the target open.

## Proposition 2.1

The definitions agree with the conventions and §§1.2–1.3, 2.1. In particular α = 9/5, d uses the minus sign before G, b has exponent α−2, and N_B integrates b(r)(1+r)^(−s) over positive real r with Lebesgue measure and no factor c. The positive base fixes the principal branch. Zero is excluded and d ≥ 1/3. The bounds by 3r^(−1/5) near zero and 3r^(−19/5) at infinity give an integrable majorant for Re s ≥ 0. Differentiability is proved for Re s > 1. Even the larger closed disc of radius 7/10 lies there. Neither a divergent integral's default zero nor a default derivative can supply the result. The wider half-plane in §1.3 is outside this proof.

`num_real` and `N_B_laplace` include the exponential substitution's Jacobian and integrability. The model integral uses Re(P−9/10) > 0. The strip lemmas keep y and exp(y)−1 off the branch cut away from the corner, isolate the simple pole at y₁ and control the argument sum in `DD_factor`. The subtracted integrand's value at zero is justified by a limit. The clockwise residue gives R with the paper's sign. The documented variant of Lemma 2.2 replaces 1/τ in the exponential tail by 1/(σ−9/10). It does not establish the paper's literal error bound.

`existsUnique_zero` is unconditional and uses the exact open disc centered at 19/10 + (73/10)i with radius 3/10. The fixed point map has nonzero divisor, maps the closed disc strictly inside, and contracts with factor 0.63. Its fixed points are exactly zeros. This replaces Rouché. `deriv_ne_zero` gives simplicity throughout the disc at any zero. `exists_nonreal_zero` extracts the witness with strict real and imaginary bounds and explicit integrability. This proves the proposition without assuming a zero or any later paper claim.

## Evidence and limits

The stored reports identify Lean 4.33.1 and Mathlib `0df444a360eaa60ab8c11dca51a86af692955474`. All 15 matched proofs and the five NonrealZero audit entries report only propext, Classical.choice and Quot.sound. I scanned all three trees' Lean sources for placeholders, extra axioms, native evaluation, unsafe or external implementations, and custom elaboration or trust bypasses. None found. The two audit-only run_cmd blocks perform the comparisons above.

Read in full the frozen Definitions and Challenge, paper §§0–2, both Match files, all three proof check scripts and stored reports, NonrealZero's README and Audit, and Defs, Kernel and Main. I read all 15 public theorem statements and bodies, selected supporting passages in Foundations, Isospectral, Phi, Strip, Rect and Contour, and inspected declarations in GammaLaplace and Numerics. I did not read every helper proof, the remaining paper, earlier reviews, broader specification or Mathlib in full. No rebuild, independent numerical work or stage data inspection. The axiom evidence comes from the stored reports.
