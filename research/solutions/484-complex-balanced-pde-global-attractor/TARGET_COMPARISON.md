# Original-target comparison for AIM 484

The target is [AIM 484, Global attraction for complex-balanced reaction–diffusion with boundary equilibria](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/484-complex-balanced-pde-global-attractor.md#L9-L31), at revision `b2ec0fac559f532fc0ed04fce81deea0ce07c68b`. See the [complete proof](paper/main.pdf). Section and theorem numbers refer to this PDF.

| Original requirement | Result and location in the paper | Coverage |
|---|---|---|
| Smooth bounded connected domain $`\Omega\subset\mathbb R^d`$, $`\lvert\Omega\rvert=1`$. | Section 2 uses the same domain and normalization. Connectedness also enters the heat kernel in Section 3 and the Poincaré inequality in Section 5. | Full |
| Finite network on $`\mathbb N_0^N`$ with $`k_r>0`$, vertex complex balance and the given stoichiometric span $`S`$. | Section 2 defines the same reaction polynomial and balance. Section 4 preserves the increments in the exact mean equation and obtains weak reversibility by summing the balanced fluxes over a cut. | Full |
| Classical homogeneous Neumann solution with smooth strictly positive compatible data, global existence and a finite uniform $`L^\infty`$ bound. | Equation (2) and Theorem 1 adopt these hypotheses. Section 3 uses the assumed upper bound and establishes positivity by a loss comparison. | Full |
| Each fixed $`d_i>0`$ is arbitrary. | Theorem 1 treats the diffusivities in equation (2). Lemma 2 composes scalar Neumann heat operators and bounds their total heat time by using $`\min_i d_i`$, with constants allowed to depend on those diffusivities. | Full |
| The initial affine class selects the unique positive $`c_\infty`$. | Section 4 gives $`a(t)-a(0)\in S`$. Section 5 constructs the positive reference by minimization and proves its uniqueness among positive equilibria by the dissipation identity and strict monotonicity of the logarithm. | Full |
| Convergence in $`L^1`$ along all times, including classes with boundary equilibria and with no assumed uniform positive floor. | Proposition 3 controls each species relative to its own mean. Proposition 5 and equation (5) give the space-time floor, which is then used in Section 5. The limiting entropy along the selected sequence is zero, and its monotonicity on the full time interval gives the strong $`L^1`$ conclusion of Theorem 1. | Full |
| Public source dependencies and attribution. | Section 3 applies Arendt–ter Elst–Glück, Theorem 4.5 and Corollary 3.3, to the scalar Neumann Laplacian. Section 5 uses Evans, §5.8.1, Theorem 1, on the same connected domain. Section 4 and Appendix A explain the affine construction from OpenAI's Lemma 2.1, Corollary 2.2 and §3, and establish the cut estimate for the actual bounded time-dependent rates. | Verified source coverage |

The paper's spatial comparison supplies the bounded-rate ODE representation. Its persistence and entropy arguments are for the stated bounded classical problem.
