# AIM 382 — Nonlinear Landau damping and scattering near a Maxwellian in ℝ³

**Solution claimed** pending independent verification for [AIM 382 at revision b2ec0fac559f532fc0ed04fce81deea0ce07c68b](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/382-maxwellian-whole-space-landau-damping.md).

Theorem 1 in the [Paper](https://github.com/yuiyuiui/AI4MResearch/blob/7c3bf44c54e144fb98768bf4962e4e08a30bb80e/papers/maxwellian-landau-damping-scattering/paper.pdf) gives an affirmative answer to the full question for the three-dimensional repulsive, unscreened Vlasov–Poisson system with the normalized Maxwellian background. For every fixed $\lambda>0$ it gives a common positive threshold for all real perturbations with $\mu+h_0\ge0$, zero total perturbation and $\varepsilon=\|h_0\|_{\mathcal A_\lambda}\le\varepsilon_\lambda$. The norm is exactly the specified analytic sum with spatial weight four and velocity weight six. No velocity cutoff, symmetry or additional moment assumption is imposed.

The global classical solution has the Coulomb field decaying at spatial infinity and satisfies $\|E(t)\|_\infty\le C_\lambda\varepsilon(1+t)^{-3/2}$. This implies the requested uniform decay in time. The same solution scatters under free transport at rate $C_\lambda\varepsilon(1+t)^{-1/2}$ in the supremum norm with weight $\langle v\rangle^6$ on all of phase space. The limiting forward and inverse particle maps in free coordinates are mutually inverse volume-preserving homeomorphisms. Their convergence rates are uniform in position on each bounded velocity ball. The theorem does not prescribe an arbitrary final profile.

Under the author's direction, OpenAI Codex developed the mathematical argument, drafted the paper and performed internal proof checks.

## Keywords

Nonlinear Landau damping, Maxwellian equilibrium, unscreened Vlasov–Poisson system, Coulomb field, whole space, free transport scattering, plasma waves

The AI4MResearch release is at commit `7c3bf44c54e144fb98768bf4962e4e08a30bb80e`.
