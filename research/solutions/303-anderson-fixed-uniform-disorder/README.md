# AIM 303 — Mean-square displacement in the three-dimensional Anderson model at fixed uniform disorder

**Solution claimed** pending independent verification for [AIM 303, Diffusive mean-square displacement at fixed disorder](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/303-anderson-fixed-disorder-diffusion.md).

[Paper](https://yuiyuiui.github.io/AI4MResearch/papers/anderson-fixed-uniform-disorder/)

On the infinite cubic lattice with positive unit hopping and independent static site variables uniform on $[-\sqrt3,\sqrt3]$, the paper proposes a proof that $M_\lambda(t)\le C_\lambda t$ for every fixed $\lambda>0$ and every $t>0$. This gives the positive-time upper bound in Simon's *Diffusive Bound on “Transport” in Random Potentials* for this model.

The lower bound uses Bassett's preprint, Appendix G, Theorem III, with coupling $\sqrt3\lambda$. Together the bounds give the full two-sided estimate in the question for every sufficiently small fixed positive coupling and all sufficiently late real times. The initial state is the unit vector at the origin and the only average is over disorder. There is no energy filter. For Simon's *Quantum diffusion* problem this gives the order of growth of the averaged mean-square displacement in dimension three at weak uniform disorder. It does not prove convergence of $M_\lambda(t)/t$ or a path limit.

OpenAI Codex developed the argument, drafted the manuscript and checked the mathematical reasoning.

## Keywords

Anderson model, fixed disorder, quantum diffusion, mean-square displacement, random Schrödinger operators, uniform site potentials

The AI4MResearch release is at commit `8316b5cc2070713ee70421aebbd536ab9cd8dc73`.
