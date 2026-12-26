# AIM 990 — Initial Wasserstein bounds do not ensure sharp propagation of chaos on path space

[AIM 990 at revision b2ec0fac559f532fc0ed04fce81deea0ce07c68b](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/990-sharp-propagation-of-chaos-from-transport-control-of-initial-correlations.md)

**Solution claimed** pending independent verification.

The paper proposes a negative answer to Lacker's question on path space. For unit time in dimension two, a fixed initial reference law satisfies the quadratic transport inequality and the exchangeable initial laws have squared Wasserstein cost at most $68(k/n)^2$ for all $n\ge 2$ and $1\le k\le n$. With zero one-body drift and the linear interaction $b(t,x,y)=(y_2(t),0)$, the one-particle squared path cost multiplied by $n^2$ is unbounded along a subsequence. This disproves the proposed uniform bound. The joint law of the first coordinate at times zero and one suffices. The example uses an unbounded interaction and yields no conclusion for bounded interactions or a single positive-time marginal.

[Paper](https://yuiyuiui.github.io/AI4MResearch/papers/initial-wasserstein-bounds-path-space/)

OpenAI Codex developed the counterexample, drafted the manuscript and checked the argument.

**Keywords**

Propagation of chaos, Wasserstein distance, mean field diffusions, path space, initial correlations, relative entropy, McKean–Vlasov equation, Lacker

The AI4MResearch release is at commit `5a37ac1a7f330e1419cc4501c73b1774f5dac72c`.
