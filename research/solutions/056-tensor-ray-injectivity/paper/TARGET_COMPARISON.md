# AIM 056 — Solenoidal injectivity of the geodesic ray transform on 2-tensors

**Solution claimed. Independent mathematical verification is pending.**

The target is the [full problem at revision b2ec0fac559f532fc0ed04fce81deea0ce07c68b](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/056-tensor-ray-injectivity.md). The proposed answer is yes. See [the manuscript](main.pdf), Theorem 1.1 on page 2 and its proof in Sections 2–5, or the [LaTeX source](main.tex).

## Scope

| Requirement | How the manuscript addresses it |
| --- | --- |
| Every smooth compact simple Riemannian manifold of dimension at least three | Section 1 uses strict boundary convexity and unique geodesics depending smoothly on their endpoints. Section 2 derives the nontrapping and nonconjugacy properties used in the proof. |
| Smooth symmetric covariant two-tensors, data on all maximal unit speed boundary chords | The transform in Section 1 has exactly the specified integrand and parametrization. Section 2 constructs the zero-boundary primitive using the full data. |
| Entire kernel consists of symmetrized covariant derivatives | Lemma 2.1 isolates a possible point where the primitive fails to be linear in velocity. Propositions 3.1 and 4.1 exclude that point by local angular regularity and continuation from an angular neighborhood. Section 5 obtains the one-form and restores the initial boundary correction. |
| Smooth one-form zero at the boundary, with symmetrization factor one half | Theorem 1.1 requires zero as a full covector. Sections 2 and 5 preserve that trace. The derivative is defined in Section 1 with the stated factor. |
| Reverse implication | Section 5 integrates the total derivative on each chord. |

The proposed argument uses a curvature bound on arbitrarily short segments, with the segment length chosen after the metric is fixed. It imposes no global curvature threshold, convex foliation, genericity or analytic metric assumption. The theorem is about the linearized boundary distance problem.

## Relation to earlier results

[Paternain, Salo and Uhlmann](https://arxiv.org/abs/1109.0505v3) prove the surface result in Theorem 1.1. Their Proposition 2.5 gives the smoothness of the zero-data primitive used here in arbitrary dimension. Their [survey, Section 11, item 2](https://arxiv.org/abs/1303.6114v1) states the higher-dimensional question. [Stefanov and Uhlmann](https://arxiv.org/abs/math/0408075v1) prove injectivity for analytic and generic simple metrics. [Paternain, Salo and Uhlmann, Theorem 1.6](https://arxiv.org/abs/1404.7009v2) use a quantitative hypothesis on the modified Jacobi equation. [Stefanov, Uhlmann and Vasy](https://arxiv.org/abs/1410.5145v1) obtain local recovery and extend it along strictly convex levels. None of these statements by itself treats every smooth simple metric in the question.

## Review record

OpenAI Codex developed the argument, consulted the literature and AI-assisted research notes, performed an author self-check and drafted the text. Two further AI sessions received identical copies of the draft in separate contexts on a shared host. One read for comprehension and terminology. The other examined the proof for mathematical objections and checked the directly invoked regularity proposition against its source. It reported no major objection in that scope. The author session revised the exposition once, checked the mathematical changes and references, and compiled the revised source. The two feedback sessions did not review that revision. No independent human audit or formal verification is claimed.
