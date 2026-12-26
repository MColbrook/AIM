# AIM 888 — The sharp uniform Monte Carlo rate for the extended ensemble Kalman–Bucy filter

[AIM 888 at the stated revision](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/888-a-uniform-monte-carlo-rate-for-the-extended-ensemble-kalmanbucy-filter.md) · [Paper](https://yuiyuiui.github.io/AI4MResearch/papers/extended-ensemble-kalman-bucy-rate/)

**Solution claimed** pending independent verification.

The paper gives an affirmative answer for both unconditional Wasserstein distances in AIM 888. It proves the optimal-rate conjecture of Del Moral, Kurtzmann and Tugaut in the stated case of Gaussian initialization, a bounded Lipschitz Jacobian, isotropic observation information and the quantitative dissipativity and moment assumptions with $\delta\ge 4$. The argument uses the prescribed linearization at the sample mean, perturbed observations and sample covariance with divisor $N-1$.

For all sufficiently large ensembles the joint mean and covariance error in $W_\delta$ and the tagged particle error in $W_2$ are both bounded by $C/\sqrt N$ uniformly over deterministic times. The bound holds for any fixed positive definite initial covariance. The initial mean error makes the power sharp for the maximum. The comparison is with the extended filter and its comparison diffusion. The general conjecture outside this setting remains beyond the claim.

OpenAI Codex developed the argument, drafted the manuscript and checked the mathematical reasoning.

**Keywords**

Extended ensemble Kalman–Bucy filter, En-EKF, uniform propagation of chaos, Monte Carlo rate, Wasserstein distance.

The AI4MResearch release is at commit `2f3fe438954e1939dcf732a0092570de2b3baec7`.
