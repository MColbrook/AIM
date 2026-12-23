# AIM 020 — Bareket's conjecture for simply connected planar domains

**Solution claimed. Independent verification is pending.**

[Problem statement and status review at b2ec0fac559f532fc0ed04fce81deea0ce07c68b](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/020-bareket-simply-connected.md) · [Manuscript](main.pdf) · [Main source](main.tex) · [Proof source](body.tex) · [Rational checks](check.py)

## Claim and coverage

Theorem 1.1 asserts that for every bounded simply connected planar domain $`\Omega`$ with smooth boundary, every $`\alpha<0`$ and every disk $`B`$ of area $`|\Omega|`$,

```math
\lambda_1^\alpha(\Omega)\leq \lambda_1^\alpha(B).
```
The Rayleigh quotient has boundary term $`+\alpha\int_{\partial\Omega}|u|^2\,ds`$. The constraint is area. The claim covers the full question, including nonconvex domains, without a curvature bound or a restriction on the magnitude of the parameter. It makes no assertion about uniqueness of the maximizer or a larger class of nonsmooth domains.

## Prior work and contribution

[Bareket's original abstract](https://doi.org/10.1137/0508020) assumes simple connectivity and a boundary made of finitely many regular arcs. [Antunes, Freitas and Krejčiřík, Conjecture 2](https://arxiv.org/pdf/1605.08161#page=24) restate the simply connected question. The [annular counterexamples of Freitas and Krejčiřík](https://arxiv.org/abs/1403.6666) concern the extension to domains with holes.

Put $`R=\sqrt{|\Omega|/\pi}`$. In the scaled problem the disk has radius one and its eigenvalue is $`-k^2`$, where $`-R\alpha=k I_1(k)/I_0(k)`$ and $`I_j`$ denotes a modified Bessel function of the first kind. The parameter $`k`$ runs through all positive values.

* For $`0<k\leq116/25`$, Section 2 invokes [Dai, Sun and Zhang, Theorem 1.1, Proposition 2.4 and (2.21)](https://arxiv.org/pdf/2612.09325v1). Their comparison for bounded planar Lipschitz domains holds up to a critical wave number above $`4.648`$. We rely on the preprint, including its computer-assisted estimates. Those interval computations have not been independently reproduced here.
* For $`k\geq116/25`$, Sections 2–7 and Appendix A give a separate argument. An inequality relating a change of direction along a loop to the area of a spanning disk controls inward offsets, including first contact. Circular caps replace strongly concave arcs on an auxiliary flat disk. Keeping different sheets separate preserves the disk topology. A boundary height tilts the rays along which one transports the radial trial function. A weighted length estimate controls its energy on restriction to the original domain. The estimates meet at $`k=116/25`$.

## Reproduction and review

With the four source and manuscript files in the same directory, run `latexmk -pdf main.tex` to build the article. Run `python3 -B check.py` with Python 3.10 or later and assertions enabled for the rational inequalities in Appendix A. The script uses the Python standard library. The reduction to these inequalities, the analytic estimates and the geometric arguments require mathematical review.

OpenAI Codex developed the proposed proof, searched the literature, wrote the paper and checks, and performed mathematical self-checks. Other AI agents explored subproblems. Two AI reviewers in separate contexts on a shared host read the same draft in one round. One traced the exposition. The other examined the proof, source attributions and computations. Both identified an interval omitted in the justification of a lower bound in Appendix A. The revised estimate uses a subinterval contained in every integration range at issue. The authoring AI checked the revision and reran the calculations. The reviewers did not review the revision. There has been no independent human verification or formal certification.
