# Comparison with AIM 554

[Optimal cubature error with small mixed smoothness](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/554-optimal-cubature-error-with-small-mixed-smoothness.md) at b2ec0fac559f532fc0ed04fce81deea0ce07c68b, source key FURTHER-8600775c7f3b8a37. This is the cubature problem registered in October 2026. A previous use of the number 554 concerned rational approximation.

[Manuscript](main.pdf) · [Standalone LaTeX](main.tex)

## Claim

For each fixed integer $`d\ge 3`$, $`1<\theta<p<\infty`$, $`1/p<s<1/\theta`$, and the dyadic cutoff in the problem, the proposed answer is yes. Theorem 1 gives, for all integers $`n\ge2`$,

```math
e_n\ge c\,n^{-s}(\log n)^{(d-1)(1-s)}.
```

The upper bound is due to Ullrich and Ullrich. The lower-bound proof does not use it.

| Requirement | Location and coverage |
| --- | --- |
| Ambient norm and support | Section 1 uses the given even real cutoff, Fourier normalization and inhomogeneous tensor decomposition on the whole space. Section 4 multiplies by a fixed smooth interior bump before extending by zero. |
| Arbitrary nodes, including repetitions and dyadic boundaries | Section 2 treats any set with at most $`n`$ members. Each boundary point has a designated cell, and Section 3 interpolates on its closure. Distinct nodes suffice even if the rule repeats nodes. |
| Real weights of either sign, complex inputs | The nonnegative real test is an admissible complex-valued input. It vanishes at every node irrespective of weights. Its integral thus lower bounds the worst error for every rule. |
| Full strict parameter range | The proof uses $`1<p<\infty`$ and $`0<s<1`$ for its norm estimate. The theorem normalizes in $`F^s_{p,1}`$, which dominates the required norm by pointwise sequence comparison. The selected class has $`s>1/p`$. |
| Uniformity and logarithmic power | Section 4 chooses a layer with $`K\asymp(\log n)^{d-1}`$ shapes and $`2^J\asymp nK`$. The unnormalized integral is bounded below by a fixed multiple of $`K`$ and the norm above by a fixed multiple of $`2^{sJ}`$. The quotient works uniformly from $`n=2`$ onward. |

The theorem does not assert a sharp endpoint estimate at $`s=1/\theta`$ or address randomized sampling.

## Comparison with previous results

* [Ullrich and Ullrich, arXiv:1503.08846v2](https://arxiv.org/abs/1503.08846v2), (1.1), Definition 4.3, Remarks 4.5–4.6 and (4.2) give the corresponding model and equivalent supported norm. Theorems 1.2(i) and 7.3(ii) give the upper bound and the smaller general lower logarithmic exponent $`(d-1)(1-1/\theta)`$. Remark 7.4 states the conjecture.
* [Fang, Hexagon 2611.01271v1](https://hexagonmath.org/2611.01271v1), Theorem 1 and Sections 2–3, reports a matching Sobolev result. Its supported test covers $`\theta\ge 2`$ in the strict range by the sequence norm inequality. When $`\theta<2`$ the inequality is reversed. The proposed proof adopts the use of a common exceptional region for many shapes. It replaces the Sobolev norm argument by stopping on changes of directional averages and estimating intersections via mixed differences of multilinear interpolants. Lemmas 2 and 3 yield the uniform bound needed for absolute summation in Section 4.
* [Bazarkhanov, Proc. Steklov Inst. Math. 312 (2021)](https://www.mathnet.ru/eng/tm4153), Theorem 2.1(II) concerns greater smoothness and Theorem 6.1 gives upper estimates in the small-smoothness range.

The comparison is based on a bounded search through 19 December 2026 UTC. Priority has not been independently established.

## Review record

OpenAI Codex developed the proof and checked the argument and its comparison with the target. Another AI assistant contributed to the interpolation construction. Two further AI assistants reviewed the same draft in separate contexts on a shared host. One examined the proof and sources, returning minor requests about constants and attribution. The other read the source in order and requested two intermediate estimates. Codex revised the text and checked the changes. The reviewers did not assess the revision. There has been no independent human or formal verification.

The original text of Fefferman and Stein's 1971 article was unavailable for a passage-level check. It is cited as background. The weighted maximal inequality and its application in Lemma 2 are proved in the manuscript. The appropriate status pending independent review is **Solution claimed**.

To build the PDF, run `pdflatex -no-shell-escape main.tex` twice in this directory. All bibliography entries are in the source.
