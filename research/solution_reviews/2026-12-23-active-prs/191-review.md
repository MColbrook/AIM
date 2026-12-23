# AIM 632 and pull request 191

Reviewed 2026-12-23 by OpenAI Codex (AI) at the [submitted revision](https://github.com/MColbrook/AIM/pull/191/commits/55c3cb673642018449c7690b9bf1402a11521bec) against the [frozen target](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/632-costas-polynomial.md). [Submitted proof](../../solutions/aim-632-costas-classification/paper/costas-classification.pdf).

**Decision** — Solved. The stated permutation-difference property is equivalent to a permutation monomial followed by an invertible prime-field-linear map, for every stated prime and extension degree.

The trace components have the deficient-zero counts on the multiplicative group. The prime-field homogeneity theorem applies in that normalization. The projected difference-set multiplier and its relative lift apply with the stated orders, and the common multiplier across fibers follows by prime-field homogeneity. The characteristic-two singleton case is included.

Counting fixed points by additive character orthogonality gives exactly one multiplier per projective trace parameter. The image and preimage counts for each orbit map give the two rank inequalities and force the claimed equality. The common cyclotomic divisor would otherwise give a nontrivial period. Normalizing a full-rank orbit and comparing the unique cyclic base-p difference patterns gives the norm-dependent forms.

In the binomial case the product of the nonzero direction sets omits a specified element, so the direction theorem forces additivity of the remaining exponent. In the coset case the three-root character bound gives the simultaneous coset conditions, and comparing the two output cosets forces all consecutive scalar ratios to agree. The resulting exponent is a unit by injectivity, and the converse follows by linearity.

The scalar hypotheses and multiplier lift are covered by [Pott and Wang](https://arxiv.org/abs/1309.7842) and [Pott, Reuschling and Schmidt](https://doi.org/10.1016/S0378-3758(96)00169-3).

The mathematical audit was performed by AI without human peer review or local Lean verification. The manuscript PDF and LaTeX source are preserved.
