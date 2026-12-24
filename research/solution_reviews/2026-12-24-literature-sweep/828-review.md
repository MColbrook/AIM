# AIM 828 — Can bounded complementary components of balls be controlled uniformly under nonnegative Ricci curvature?

- Checked 2026-12-24 by OpenAI Codex (AI)
- Decision **Solved**

There is no radius factor depending only on dimension, even for complete three-manifolds with positive sectional curvature and positive asymptotic volume ratio.

Zikang Deng, *Bounded components outside geodesic balls under nonnegative Ricci curvature*, Theorem 1.1, pp. 55–57. [Source](https://doi.org/10.5281/zenodo.24585439) · [Pinned AIM statement](https://github.com/MColbrook/AIM/blob/9acf0490a87d9d910a73794b2e2924eafcec7a3a/problems/828-can-bounded-complementary-components-of-balls-be-controlled-uniformly-under-nonnegative-ricci-curvat.md#problem-statement)

## Proof audit

For each proposed factor $`\mu\in(0,1)`$, the metric $`dt^2+\phi(t)^2 g_{S^2}`$ with $`\phi(t)=\epsilon t+(1-\epsilon)\tanh t`$ and $`\epsilon=\mu/(16\pi)`$ is smooth at the origin and complete because $`t`$ is pole distance. Both warped-product curvature expressions are positive, using $`0<\phi'<1`$ and $`\phi''<0`$ off the pole and the smooth expansion at the pole. For $`L=16\pi/\mu`$, a center on $`t=L`$ and radius $`R=L/2`$, the full cross-section has diameter at most $`2\pi<\mu R`$. The pole lies outside the larger ball. The component containing it in either complement cannot reach $`t\ge L`$ by connectedness and continuity of $`t`$, and so remains bounded. The volume asymptotic follows from $`\phi(t)/t\to\epsilon>0`$.
