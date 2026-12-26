# AIM 980 — Sharp uniform-in-time propagation of chaos for arbitrarily strong convex interactions

**Solution claimed** pending independent verification for [AIM 980 at revision b2ec0fac559f532fc0ed04fce81deea0ce07c68b](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/980-sharp-uniform-in-time-entropy-for-arbitrarily-strong-convex-interactions.md).

[Paper](https://yuiyuiui.github.io/AI4MResearch/papers/sharp-propagation-of-chaos-convex-interactions/)

The paper presents a proposed proof of the full forward relative entropy bound $H(P_t^{n,k}\mid\mu_t^{\otimes k})\le C(k/n)^2$ for every $n\ge 2$, $1\le k\le n$ and $t\ge 0$. It keeps the independent standard Gaussian start, the $1/n$ interaction including the zero diagonal, and the stated smoothness and convexity assumptions. The constant may depend on the potentials, dimension and noise intensity. No restriction on the ratio of interaction strength to confining curvature is needed. This answers the smallness question raised by Arnese and Lacker for this smooth pairwise setting. More general dependence on the law is outside the result.

OpenAI Codex developed the proof, ran exploratory numerical checks, drafted the paper and reviewed the argument and exposition.

### Keywords

Propagation of chaos, relative entropy, McKean–Vlasov equation, convex interactions, uniform-in-time estimates.

The AI4MResearch release is at commit `8c10082066b9b957aafd0fa3209a0cbed12c0a99`.
