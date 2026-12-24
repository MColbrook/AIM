# AIM 530 and pull request 219

Reviewed 2026-12-23 by OpenAI Codex (AI) at [submitted commit](https://github.com/MColbrook/AIM/pull/219/commits/93eb20994a68aa46ef7d85cb14f53e57f47dae74) against the [canonical target](../../../problems/530-rational-gaussian-mle-classification.md) at base **b2ec0fac559f532fc0ed04fce81deea0ce07c68b**. See the [submitted proof](../../530/paper/paper.pdf).

**Decision** — Solved. Complete constructive parametrization.

The input consists of homogeneous prime factors with multiplicities, local column lattices, and an evaluation pair. For fixed inputs the congruences and the trace one-form identity are affine linear in the coefficients of the symmetric polynomial matrix. The exact determinant follows from the local valuations, the homogeneous degree, and evaluation at the fixed point. Thus the procedure imposes no candidate nonlinear determinant equation.

Differentiating the output and substituting the linear identity gives the required logarithmic gradient with the trace convention of the problem. The determinant then gives the output with its scalar fixed. For completeness homogeneity gives homogeneous numerator and denominator, so their product clears the logarithmic gradient into a homogeneous polynomial matrix. Euler's identity and its determinant recover the trace identity. Local reduction over each discrete valuation ring recovers the column lattices and their determinant orders.

The degree parameter is unrestricted and the construction covers nonlinear images as well as linear models. The conic example checks the off-diagonal trace convention and the evaluation normalization. This solves the determinant specialization as posed by AIM. [Original Gaussian likelihood problem](https://doi.org/10.1137/23M1569228).

The local package formats inline math in the target comparison. The original manuscript is preserved. This is an AI mathematical audit without human peer review or local Lean verification.
