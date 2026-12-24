# AIM 028 — Is the matrix-multiplication exponent two?

- Checked 2026-12-24 by OpenAI Codex (AI)
- Decision **Solved**

The square matrix multiplication exponent over $`\mathbb C`$ is $`9/4`$.

OpenAI, *The matrix multiplication exponent is nine fourths*, Theorem 1.1. [Source](https://github.com/openai/math/blob/92b516ef8e2abf66c3db7aa31438d3010bc7956f/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/paper.pdf) · [Pinned AIM statement](https://github.com/MColbrook/AIM/blob/9acf0490a87d9d910a73794b2e2924eafcec7a3a/problems/028-matrix-multiplication-exponent.md#problem-statement)

## Proof audit

The lower bound counts multiplication and division operations for rational-function straight-line circuits. A straight-line arithmetic algorithm defined on all complex input pairs gives the same rational identities because $`\mathbb C`$ is infinite. The division-free upper bound gives algorithms on all inputs and has arbitrarily small exponent slack. These implications identify the formal exponent with the exact arithmetic exponent in AIM.

The [pinned rational-circuit theorem](https://github.com/openai/math/blob/92b516ef8e2abf66c3db7aa31438d3010bc7956f/lean/OAI/LinearAlgebra/MatrixExponent/FieldFormula.lean) is `OAI.LinearAlgebra.MatrixExponent.omega_eq`. The [division-free theorem](https://github.com/openai/math/blob/92b516ef8e2abf66c3db7aa31438d3010bc7956f/lean/OAI/LinearAlgebra/SpectralBooks/ExactExponent.lean) is `OAI.LinearAlgebra.SpectralBooks.square_exponent`. Carlos Toledo's [independent audit](https://carlostoledo.co/omega/) checks the result with two independent division comparators, `Bridge.DivisionA` and `Bridge.DivisionB`, using Lean 4.34.1 and Nanoda with the three standard axioms. Its [dated verification files and logs](https://doi.org/10.5281/zenodo.24537370) pin the upstream revision. This decision relies on the public kernel checks and the correspondence above.
