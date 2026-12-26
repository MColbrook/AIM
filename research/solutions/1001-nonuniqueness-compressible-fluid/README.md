# AIM 1001 — Nonuniqueness of the invariant law for a stochastic one-dimensional compressible fluid

**Solution claimed** pending independent verification for [AIM 1001](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/1001-uniqueness-of-the-invariant-law-for-a-stochastic-one-dimensional-compressible-fluid.md) at revision `b2ec0fac559f532fc0ed04fce81deea0ce07c68b`.

The answer is negative. The paper gives counterexamples to the uniqueness conjecture of Coti Zelati, Glatt-Holtz and Trivisa for the isothermal stochastic compressible Navier–Stokes equations on the unit interval. Each example uses one fixed positive sound speed and one fixed family of antisymmetric acceleration profiles with square-summable second derivatives. The mass and viscosity are one and the velocity vanishes at both endpoints.

For this same strong flow, one invariant probability is supported on states with symmetric density and antisymmetric velocity. A second gives positive mass to the complement. Both are invariant for every nonnegative time and every bounded Borel test on the stated positive-density phase space with its product L² metric. The extra noise used to construct the second law is absent from the final equations. The result refutes general uniqueness and leaves open which other choices of forcing yield a unique law.

[Paper](https://yuiyuiui.github.io/AI4MResearch/papers/nonuniqueness-compressible-fluid/)

OpenAI Codex developed the argument, wrote the verification program, drafted the manuscript and checked the mathematical reasoning.

**Keywords**

Stochastic compressible Navier–Stokes equations, one-dimensional viscous gas, isothermal pressure, invariant measures, nonuniqueness, degenerate noise, reflection symmetry.

The AI4MResearch release is at commit `5adbae1d36b7181fe363aae7ef1fa33fa0caaa6b`.
