# AIM 160. Sharp enstrophy-limited heat transport in two dimensions

**Solution claimed, pending independent verification.** The proposed answer is no. The [paper](main.pdf) contains the proof in Section 2. Its [LaTeX source](main.tex) includes the bibliography. Run `latexmk -pdf main.tex` with a TeX installation including New TX to rebuild.

## Problem and coverage

The [AIM statement](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/160-two-dimensional-wall-transport.md) at `b2ec0fac559f532fc0ed04fce81deea0ce07c68b` asks if the supremum of the steady heat flux is bounded below by a positive constant times $`\mathrm{Pe}^{2/3}`$ for every sufficiently large $`\mathrm{Pe}`$.

| AIM hypothesis or conclusion | Paper |
| --- | --- |
| Two-dimensional, unit horizontal period, height one | Set $`L=1`$ in Section 1. Then $`d\mu=dx\,dz`$. |
| All smooth steady divergence-free velocities, vanishing on both walls | Theorem 1 applies to the containing class of bounded $`H^1`$ fields with these constraints. Only the bottom value of the stream function is normalized. Horizontal mean flow is allowed. |
| Squared velocity gradient integral at most $`\mathrm{Pe}^2`$ | Identical budget for $`L=1`$, including fields that use less. |
| Steady unit-diffusivity advection–diffusion, wall temperatures one and zero | The weak problem agrees with the smooth one by uniqueness. The test in (1) has the same boundary values. No momentum equation is imposed. |
| Supremum of the temperature Dirichlet integral | This is the supremum of the Nusselt number at $`L=1`$ over the smooth subclass. No maximizing flow needs to exist. |

Theorem 1 gives the uniform estimate
```math
0\le \frac{M_2(\mathrm{Pe})}{\mathrm{Pe}^{2/3}}
\le \frac{C}{(\log\mathrm{Pe})^{4/3}}\longrightarrow 0 .
```
This rules out the proposed lower bound even on an unbounded sequence. The negative answer uses no lower construction. The upper estimate does not address time-dependent velocities or three-dimensional flows.

## Contribution and prior results

The new step we claim is the upper estimate. The proof combines tests localized by height and by stream function. Disjointness is used separately for each family of derivative terms. The remaining nested strips are controlled by the exact overlap calculation after (5).

The [Tobasco–Doering construction](https://doi.org/10.1103/PhysRevLett.118.264502) gives the matching planar lower rate. Section 3 uses [Doering–Tobasco v2](https://arxiv.org/pdf/1712.08945v2), Theorem 3.1, Lemma 5.1 and Corollary 5.1, to check the fixed period, smooth joins and amplitude. The integer depth directly enforces their (5.24) uniformly in the period. The upper bound constant is uniform in $`L`$. The threshold for the smooth examples can depend on $`L`$.

[Kumar v1](https://arxiv.org/pdf/2205.03367v1) obtains the uncorrected power in three dimensions and formulates the weak and strong planar conjectures in Conjectures 1.3 and 1.4. With $`P=\mathrm{Pe}^2`$ and a vertical translation the present result gives the conjectured two-sided order $`P^{1/3}(\log P)^{-4/3}`$ for each fixed period. The claim concerns order up to factors independent of $`P`$.

## Review record

OpenAI Codex agents supplied the mathematical argument, literature searches, manuscript preparation and checks. A separate Codex reader simulated a PDE researcher reading the draft in order. Another Codex agent examined the same draft for mathematical objections, correspondence with the target and reference accuracy. These were AI reviews in fresh contexts on a shared host. The referee reported minor revisions and no major objection to Section 2. The reader requested clearer explanations of the cutoff and the cited lower bound.

The drafting agent clarified the weighted primitive and supplied the explicit layer count, smooth cutoff normalization, cost estimate and velocity rescaling. That agent checked the revision, including the cited formulas, and rebuilt the PDF. The two draft reviewers did not review the revision again. No independent human review or formal verification is claimed. The literature check on 19 December 2026 UTC found no covering result in the sources searched. This is not a guarantee of priority.
