# AIM 105 — Baur’s high-field disk conjecture for all higher eigenvalues

[Problem statement](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/105-baur-high-field-disk.md) at revision b2ec0fac559f532fc0ed04fce81deea0ce07c68b, checked 20 December 2026 (UTC+8).

**Proposed affirmative solution, awaiting independent verification.** See [Theorem 1 and proof](main.pdf) and the [self-contained LaTeX source](main.tex) by Kaiwen Jin. The source builds with `latexmk -pdf main.tex`.

## Target and coverage

Let $`\lambda_k(\Omega,B)`$ be the $`k`$th eigenvalue in nondecreasing order with multiplicity of the form $`\int_\Omega |(-i\nabla-A_B)u|^2\,dx`$ on $`H^1_0(\Omega;\mathbb C)`$, with $`A_B(x)=\frac{B}{2}(-x_2,x_1)`$. For every bounded simply connected planar domain $`\Omega`$, every integer $`k\ge2`$ and every $`B`$ with $`B|\Omega|\ge2\pi k`$, Theorem 1 asserts

```math
 \lambda_k(\Omega,B)\ge\lambda_k(D,B)
 \quad\text{for a disk }D\text{ with }|D|=|\Omega|.
```
| Requirement | Where it is used or proved |
|---|---|
| Same magnetic form, area and normalization | Introduction and Section 2. Dilations preserve the dimensionless flux. A gauge change acts by a unitary phase. |
| Sorted index with multiplicity | Section 2 constructs $`k`$ independent disk trials. Proposition 2 starts with any orthonormal choice of the first $`k`$ Dirichlet eigenfunctions under a strict violation. |
| Inclusive threshold | At flux $`B\lvert\Omega\rvert/(2\pi)=k`$ the comparison energy is $`3B`$. Equation (3.2) and the boundary winding suffice. Above threshold Section 4 proves (4.1) by level integration. |
| No smoothness assumption | The final proof exhausts the domain from within by regular conformal images, adjusts the field to preserve flux, and tests on compactly supported subspaces. |
| Conclusion | The non-strict inequality holds on the stated class. Neither uniqueness nor a comparison below the threshold is claimed. |

## Prior results and contribution

[Baur, Conjecture 4.2](https://arxiv.org/pdf/2412.06533v2#page=19) allows general bounded open sets. The manuscript addresses precisely the simply connected formulation of [Lotoreichik and Morin, Conjecture 1](https://doi.org/10.1007/s12220-026-02363-7) and AIM 105. Subtracting $`B`$ from both eigenvalues gives the convention in that paper. Its Theorem 1 controls the asymmetry of competing domains in the strong-field limit, leaving the finite-field inequality open in that source.

The [ground-state comparison](https://doi.org/10.1007/BF01254348), the [quantitative level-set approach](https://doi.org/10.4171/JST/482), the [disk branches](https://doi.org/10.1007/s13324-024-01008-8), and the [topology of bounded-degree Blaschke products](https://doi.org/10.1016/j.jat.2015.03.004) are existing results. The proposed argument uses the kernel of a formal adjoint and finite Fourier projection to obtain winding at least $`k`$ on the boundary. It then estimates the total circulation on sublevels and derives a sharp integral inequality from the radial factor of the differentiated disk mode.

## Review

OpenAI Codex agents developed the proof, checked the calculations, searched the literature and drafted the paper. Two further Codex agents reviewed the same preliminary draft in separate contexts on a shared host. One read the full source in order as a PDE reader. The other examined the proof, statement, citations and PDF text and recommended minor revisions. It reported no surviving major mathematical objection.

The drafting agent revised the exposition, including the profile description, the historical scope, the translation argument and the integration of the level-set bound, and checked the resulting text. For Baur's conjecture and the original level-set method of Erdős the locators refer to the accessible preprints. Full journal text for these passages was unavailable during review. The other cited works were checked in their journal versions.

The reviews were conducted on the pre-revision draft. No independent human review, second referee round or formal verification is claimed.
