# AIM 104 — Does an indicator Gabor basis force tiling and spectrality?

**The claimed answer is no.** [Proof (PDF)](main.pdf) · [LaTeX source](main.tex) · [Exact target](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/104-does-an-indicator-gabor-basis-force-tiling-and-spectrality.md)

Repository revision `MColbrook/AIM@b2ec0fac559f532fc0ed04fce81deea0ce07c68b`. Source identity `FURTHER-b4b5bc2210561991`. The page asks for a universal implication over $`d\ge1`$, measurable $`K\subset\mathbb R^d`$ of positive finite measure and countable $`\Lambda\subset\mathbb R^{2d}`$. The conclusion is the conjunction of two existence statements.

## Scope

| Requirement | Manuscript |
|---|---|
| Admissible window | Theorem 1 gives a bounded finite union of half-open unit cubes for every integer $`d\ge4`$. In dimension four the support is $`K=(D+[0,1)^2)\times(C+[0,1)^2)`$ from (5), with $`m=60\cdot97^2`$ cells in each planar factor and measure $`m^2`$. |
| Admissible time-frequency set | Formula (3) gives a countable family. In dimension four it is a finite union of cosets of a full-rank lattice. The second frequency depends on the first translation. |
| Exact premise | Proposition 2 proves orthogonality and completeness in complex $`L^2`$ of the whole space with coefficient $`1/m`$ and phase $`\exp(2\pi i b\cdot x)`$ on $`K+a`$. Formula (4) gives a pointwise orthonormal basis at each overlap. |
| Tiling | Impossible even for arbitrary real countable translations. Slicing and testing at a generic translate of the integer grid would tile $`\mathbb Z^2`$ by $`D`$. The boundary count in the proof of Theorem 1 would then tile the finite group by $`A`$, contradicting Lemma 3. |
| Spectrality | True for this example. Proposition 2 gives spectra for both factors. Tensoring with the unit cube preserves the properties in higher dimensions. |

One admissible counterexample with no translation tiling refutes the full implication. The result gives no counterexample to spectrality alone, no decision for $`d=1,2,3`$ and no decision for the restriction to a single lattice.

## Attribution and contribution

[Lai and Mayeli, Problem 1.2 and §7.3](https://arxiv.org/pdf/1711.10560v2) give the countable formulation and discuss spectral non-tiles as possible windows. See also [Chung and Lai, Problem 1.2](https://arxiv.org/pdf/1711.10569v5). The bounded product case in [Dutkay and Lai, Theorem 6.2](https://arxiv.org/pdf/1202.6028v1) and the one-dimensional compact-support lattice classification in [Liehr, Theorems 1.1–1.2](https://arxiv.org/pdf/2605.29984v1) have different restrictions.

The contribution is the product construction of Proposition 2. The columns of a finite Fourier matrix supply a spectrum. Its rows yield orthogonal directions for every family of intersecting translates, by modulation in an additional factor. [Tao, Theorem 3.1](https://arxiv.org/pdf/math/0306134v2) supplies a finite spectral non-tile sufficient for the general construction. The four-dimensional example uses [Tao Zhang, §4 and Corollary 4.5](https://arxiv.org/pdf/2607.15632v1) for the planar pair. The manuscript proves the properties it uses, including the tiling of the integer representatives of its spectrum. No computational certificate is needed.

## Review scope and status

OpenAI Codex developed the construction and proof, checked the cited passages and finite arithmetic, wrote the draft and made the final revision. A separate AI probe considered a finite-group example only. Two fresh-context Codex reviewers received identical frozen source in one round. One simulated a sequential mathematical reader. The other assessed the full argument against the pinned question, checked the six references and separately verified the 60-point orthogonality by integer arithmetic. The referee reported no major objection. The reader requested a local reminder of the residue calculation for the nonlattice assertion. The revision includes that calculation, clearer attribution of the countable formulation and the earlier suggestion, and a clarification of the boundary argument.

Both reviewers shared the host environment. Their feedback concerned the pre-revision manuscript. The drafting system checked the final text, compilation and references. There was no human review, formal verification or independent certification. The appropriate catalogue status pending independent review is **Solution claimed**.
