# A local-lattice parametrization of the determinant homaloidal equation

Kaiwen Jin, 3 December 2026.

This submission proposes a complete solution of the determinant specialization in AIM 530. It gives both the construction and the recovery of its parameters for every matrix size and rational degree in the frozen problem. [AIM 530 at the fixed revision](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/530-rational-gaussian-mle-classification.md)

Prescribed local column lattices impose determinant valuations along irreducible divisors. The homogeneous degree fixes the determinant up to its value at one point. For each parameter choice, a finite affine linear system then gives the polynomial matrices used in the solution formula. The completeness proof recovers the data by clearing the denominator of the logarithmic gradient and factoring the resulting determinant.

- [Manuscript](paper/paper.pdf) and [editable LaTeX](paper/paper.tex).
- [Comparison with the frozen target](TARGET_COMPARISON.md).
- [File manifest](PUBLIC_MANIFEST.json) and [SHA-256 checksums](SHA256SUMS).

## Rebuild

From the `paper/` directory in a standard LaTeX installation, run:

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error paper.tex
```

The four-page manuscript was compiled from the submitted LaTeX source and each page was visually checked. The proof is analytic.

## AI use and review

OpenAI Codex assisted with the proof, source checks, and manuscript. Two additional Codex contexts reviewed a frozen draft, one for readability and one as a mathematical referee. Their supplied mathematical input was the manuscript. The final revision incorporates their exposition and attribution corrections, which the authoring context checked against the cited sources. Independent mathematical review of the submitted argument is requested.
