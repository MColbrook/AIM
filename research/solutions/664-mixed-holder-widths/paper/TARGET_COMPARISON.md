# AIM 664 — Sharp uniform approximation widths for small mixed Hölder smoothness

[Statement at b2ec0fac559f532fc0ed04fce81deea0ce07c68b](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/664-sharp-uniform-approximation-widths-for-small-mixed-holder-smoothness.md) · [Proof](main.pdf) · [LaTeX source](main.tex)

**Solution claimed.** Theorem 1 answers the question affirmatively. For every fixed integer $``d\ge3``$ and real $``0<r<1/2``$, there is a constant $``c(d,r)>0``$ such that
```math
 d_n(\mathcal H_d^r)\ge c(d,r)\, n^{-r}(\log n)^{d-1+r}
 \qquad(n\ge 2).
```
The same packing gives a lower bound of this order for dyadic entropy numbers. Both upper estimates are due to Temlyakov and Ullrich.

## Scope and proof

| Requirement | Where it is met |
| --- | --- |
| Continuous complex functions on the torus of period $``2\pi``$ | Section 1 gives the precise ball. The real-valued witnesses in Proposition 2 form a subset of it. The construction on a torus of period one is pulled back by $``x\mapsto x/(2\pi)``$. |
| Unit uniform bound and all nonempty subsets of first differences for signed steps in $``[-\pi,\pi]``$ | The mixed difference estimate in Proposition 2 acts on the rectangle averaging kernel. The empty subset bounds the uniform norm. One factor depending only on $``d,r``$ handles every subset, including the empty one. |
| One arbitrary complex linear space of dimension at most $``n``$, free coefficients | The proof of Theorem 1 compares the approximants in real dimension at most $``2n``$. No assumption is made on how an approximant is selected. |
| Full logarithmic power for all $``n\ge2``$ | Proposition 2 gives at least $``\exp(cqN)``$ functions at separation comparable to their norm $``A N^{-r}q^{d-1}``$, with $``N=2^{(d-1)q}``$. The last paragraph chooses $``q``$ and covers the finite initial range. |

Each function attains its maximum at a tuple of prescribed points. For a random tuple, the set on which the function is at least half its maximum typically has exponentially small volume in $``q``$. This follows by counting consecutive hits as two rectangle side lengths vary inversely. Closeness of another function forces every point in its tuple into the first function's set. The product of the volumes gives the packing size.

## Prior results

- [Temlyakov and Ullrich (2021), preprint version](https://arxiv.org/abs/2012.09925v1), Theorem 3.3, Theorem 4.1, the discussion of (5.3) and Open problem 2. The integration lower bound has logarithmic power $``d-1``$. The two-dimensional case was already sharp. The present assertion covers the specified uniform mixed Hölder instance. The endpoint $``r=1/2``$ is excluded.
- [Temlyakov and Ullrich (2022), preprint version](https://arxiv.org/abs/2012.11983v2), Definitions 2.1, 2.3 and 4.3 and Theorem 6.2. Section 1 explains the normalization, dimension convention and passage to continuous centers for these upper estimates.
- [Bilyk, Neumayer and Ullrich (2026)](https://arxiv.org/abs/2611.09495v1), Theorem 1.3(ii). Their small-smoothness entropy lower bound for the corresponding mixed Besov class has exponent $``(r+1/2)(d-1)+1/2``$, lower by $``(d-2)(1/2-r)``$ in this range. Their two-sided theorem concerns $``r>1/2``$.
- [Pozharska (2025)](https://www.imath.kiev.ua/~young/youngconf2025/abstracts/Pozharska.pdf), Theorem 2, concerns a stronger target norm. The lower bound in that metric alone does not imply the uniform lower bound.

The search through 19 December 2026 UTC located no prior result covering the whole statement. This is a bounded search, with no guarantee of priority.

## Review record

OpenAI Codex agents developed the construction and manuscript. The lead AI author checked the proof, applicability of the cited estimates and target coverage. Two further Codex agents in fresh contexts examined the same anonymized draft in one round. The reading assessment covered the entire source and requested local explanations of the source parameters and sample count. The mathematical assessment tested the proof, matched it to the pinned problem, checked all three references against the cited versions and reported no major objection. It suggested clarifying that the rectangular shapes form a selected family.

The lead AI author incorporated those clarifications, rechecked the argument and rebuilt the paper. The two reviewers did not re-review the revision. The contexts were separate, with no verified operating-system isolation. This review supplies no human endorsement or independent proof certification. No formalization or visual PDF review was performed.
