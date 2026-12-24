# AIM 496 · Target comparison

The [frozen question](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/496-semilinear-galerkin-global-uniqueness.md) is **Global uniqueness of fine-mesh semilinear Galerkin solutions**, MColbrook/AIM revision `b2ec0fac559f532fc0ed04fce81deea0ce07c68b`. The outstanding part at that revision is the three-dimensional problem for general reactions.

The proof in [Global uniqueness for semilinear Galerkin equations in three dimensions](main.pdf) ([LaTeX](main.tex)) gives an affirmative answer to this remaining part. Theorem 1.1 gives an estimate independent of the nonnegative potential. Corollary 1.2 deduces existence and uniqueness among all discrete states.

## Hypotheses and conclusion

| Item | Comparison with the stated problem |
| --- | --- |
| Geometry | Section 1 uses a bounded convex polyhedron in three dimensions, any conforming, shape-regular, quasi-uniform family of tetrahedra, and the maximum element diameter tending to zero. There is no additional mesh angle restriction. |
| Space and integrals | The continuous piecewise affine subspace of the zero-trace Sobolev space is used without alteration, with exact reaction integrals. |
| Operator | Real Lipschitz diffusion coefficients with the stated uniform ellipticity, in the given derivative order, allow a nonsymmetric matrix. The drift belongs to Lᵖ with p ≥ 3 and its divergence belongs to L². The proof covers the endpoint p = 3. |
| Data | The forcing and reaction at zero belong to L². The reaction is measurable in space, continuous and nondecreasing in the state, with an L² Lipschitz bound on every bounded state interval. No global growth, separability, spatial positivity, or coercive domination assumption enters. |
| Quantifiers | A single positive threshold works for the whole fixed operator and mesh family. The proof permits every nonnegative L² potential, including a different one at each mesh. Each secant between two putative discrete states is admissible even if their amplitudes diverge along a sequence of meshes. |
| Existence | The same inequality makes the continuous discrete-state operator an embedding with closed image. Invariance of domain gives surjectivity onto the finite-dimensional dual. |
| Two dimensions | This is already covered by the [earlier AIM manuscript](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/research/solutions/496-galerkin-uniqueness-partial/main.pdf), Theorem 1.2 and Corollary 1.3. The accompanying note addresses dimension three. |

## Dependence on earlier work

[Casas, Mateos and Rösch](https://doi.org/10.1007/s00211-021-01222-7) prove uniqueness under a global envelope in Theorem 3.5. Theorem 3.7 under the local assumptions gives one solution within each sufficiently large fixed supremum-norm ball for sufficiently fine meshes. The previous AIM manuscript by M. J. Colbrook, which attributes its solutions to AI, gives the planar result and the three-dimensional restrictions (Theorems 1.8 and 1.10 and Corollary 1.9). We use its normalization, secant reduction and continuous comparison idea. Its planar cutoff proof does not give the three-dimensional estimate.

Section 2 builds sign-preserving tests on connected components of mixed tetrahedra. The main new estimate in Lemma 2.2 bounds the squared L² norm in a tube of radius proportional to r by the gradient energy times C r²(1 + log(r/h)). Harmonic weights over dyadic scales make the weighted cutoff error vanish on large components. Lemma 2.1 also controls small and intermediate components. Section 3 takes the limit against smooth multipliers and obtains superlevel tests by convolution. No discrete maximum principle, numerical evidence, or restriction to an a priori bounded branch is used.

## Review and attribution

The author line is Kaiwen Jin. OpenAI Codex developed the proof, searched for prior results, checked the mathematics and prepared the manuscript. Another AI session explored possible obstructions. Two separate AI contexts examined the same pre-revision draft. One traced the entire source in reading order and found no material comprehension issue. The other reviewed the proof, scope and cited sources and identified one broken optional link to Hatcher's book. The theorem and its applicability were checked. The authoring AI removed that link in the revision, clarified the assumptions and the domains of norms, updated the disclosure, and rechecked the revised proof and compiled text.

The readers used a shared computing environment. They did not independently certify the final manuscript. No human peer review or formal verification is claimed. **Solution claimed** is the appropriate status pending independent review.

## Reproduction

Run `pdflatex -interaction=nonstopmode -halt-on-error main.tex` in this folder three times. The bibliography is in the source. No figures, numerical code, external data or special local files are required.
