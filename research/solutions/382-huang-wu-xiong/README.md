# AIM 382 — Nonlinear Landau damping near a Maxwellian in ℝ³

**Solution claimed, pending independent review.** We report an affirmative answer to [Problem 382 at AIM revision 29860350ae](https://github.com/MColbrook/AIM/blob/29860350ae22fb3bd104cc0ba0c1051a9219b537/problems/382-maxwellian-whole-space-landau-damping.md).

Feimin Huang, Jingpeng Wu and Hang Xiong, *Nonlinear Landau damping near a Maxwellian for the Vlasov–Poisson system in ℝ³*, [arXiv:2612.46605v1](https://arxiv.org/abs/2612.46605v1), submitted 29 December 2026. See Theorem 1.1 and Remark 1.3 on pp. 3–4.

## How Theorem 1.1 applies

In (1.1)–(1.3), $`F=\mu+f`$ is the full distribution and $`f`$ is the perturbation. Thus the initial perturbation $`h_0`$ in Problem 382 is $`f_0`$ in the paper. Both formulations use the same normalized Maxwellian and the repulsive Coulomb field in three dimensions. The positivity and neutrality assumptions coincide.

Fix $`\lambda>0`$ and take $`N_*=5`$ in Theorem 1.1. The two norms use the same weight $`\langle x\rangle^4\langle v\rangle^6`$. For $`m=|\alpha|+|\beta|\le 5`$, we have $`\alpha!\beta!\le m!`$. Comparing (1.7) term by term with the analytic norm in Problem 382 gives

```math
\|h_0\|_{X_5}\le C_\lambda\|h_0\|_{\mathcal A_\lambda},
\qquad C_\lambda=\max_{0\le m\le 5}m!\lambda^{-m}.
```

Choose $`\varepsilon_\lambda=\varepsilon_0(5)/C_\lambda`$, where $`\varepsilon_0(5)`$ is the threshold in Theorem 1.1. Every admissible perturbation with $`\|h_0\|_{\mathcal A_\lambda}\le\varepsilon_\lambda`$ then yields a unique global classical solution. For each fixed time, $`E(t)\in H^5(\mathbb R^3)\subset C_0(\mathbb R^3)`$, so the field vanishes at spatial infinity. By (1.8),

```math
\|E(t)\|_{L^\infty_x}
\le C_5\|h_0\|_{X_5}(1+t)^{-3/2}
\longrightarrow 0.
```

This proves the requested decay for every fixed analytic radius. No nonvanishing moment assumption is needed.

## Review and AI assistance

The paper discloses substantial assistance from generative AI tools on p. 128. ChatGPT performed internal checks of the proof and compared Theorem 1.1 with the full statement of Problem 382. We request independent review of the complete argument.

## References cited in the problem

- Y. Wang, M. Xiao and H. Xiong, [Nonlinear Landau damping for the two-species screened Vlasov–Poisson system with large initial distributions](https://arxiv.org/abs/2603.16767v3), §1.1.
- A. D. Ionescu, B. Pausader, X. Wang and K. Widmayer, [Nonlinear Landau damping for the Vlasov–Poisson system in ℝ³: the Poisson equilibrium](https://arxiv.org/abs/2205.04540).
