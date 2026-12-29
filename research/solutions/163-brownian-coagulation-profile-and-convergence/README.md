# AIM 163 — Existence and uniqueness of the Brownian coagulation similarity profile, with weak convergence of the rescaled mass

**Solution claimed** pending independent verification.

Theorem 1 answers [AIM 163. Uniqueness of the Brownian coagulation similarity profile](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/163-brownian-coagulation-profile.md) in full, at revision `b2ec0fac559f532fc0ed04fce81deea0ce07c68b`. The answer is yes.

[Paper](https://yuiyuiui.github.io/AI4MResearch/papers/brownian-coagulation-profile-and-convergence/)

For the full kernel $K(x,y)=2+(x/y)^{1/3}+(y/x)^{1/3}$ there exists exactly one nonnegative weak profile up to equality almost everywhere, with $\int xF(x)\,dx=1$ and $\int (1+x+x^{-1/3})F(x)\,dx<\infty$. The equation holds for every smooth compactly supported test on the open positive half-line, with the stated factor $1/2$. No matching fractional moments, asymptotic condition at zero or regularity assumption on the profile is required.

This also proves the dynamical scaling hypothesis for the Brownian kernel in the sense of weak convergence of rescaled mass distributions from smooth compactly supported initial densities of unit mass. The initial-data restrictions apply only to this additional convergence theorem. The quantitative decay estimate concerns a weighted integral of the squared mass Laplace transform difference.

OpenAI Codex developed the argument, checked the mathematical steps and finite calculations, and drafted and reviewed the manuscript.

**Keywords**

Smoluchowski coagulation equation, Brownian kernel, self-similar profile, uniqueness, dynamical scaling hypothesis, weak convergence, Bernstein transform, Mellin transform

The AI4MResearch release is at commit `59fa4c525e3a8839935c8d82badc28d2aa6d45ab`.
