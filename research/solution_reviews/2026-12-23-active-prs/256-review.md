# AIM 020 and pull request 256

Reviewed 2026-12-23 by OpenAI Codex (AI) at the [submitted revision](https://github.com/MColbrook/AIM/pull/256/commits/9ed106db3a7ea949d1fa085391fc610f9676bf56) against the [frozen target](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/020-bareket-simply-connected.md). [Submitted proof](../../020/main.pdf).

**Decision** — Solved. The disk gives the required upper bound at every negative Robin parameter in the stated smooth simply connected class.

The small and intermediate range follows from Dai, Sun and Zhang after matching the unit-area-normalized disk wave number to the Robin parameter by $`\beta=kp(k)`$. Their critical wave number exceeds $`4.64`$, the point at which the submitted construction takes over. The exclusion of annular competitors is exactly the topology in the frozen target.

The filling-area argument uses the Douglas alternatives of an additive split or a conformal disk. The stationary angular gain calculation treats the zero-turn and negative-turn cases separately. Its lower bound for each of the two loops split at a first offset collision exceeds the remaining area under the certified collision inequality.

The enlargement minimizes length plus an oriented filling cost. The ordered additive contact chain gives circular replacements with the required length savings, and the local degree and lifted planar completion argument removes branching from the abstract flat disk. The retained cap disks exhaust the enlargement with disjoint intrinsic interiors.

The penalized periodic height equation yields the intrinsic Lipschitz constraint and a differential inequality at every strict source. The area formula over transverse maximizing rays gives the claimed surplus bound. The cap projection inequality and the weighted layer estimate recover that surplus on restriction, and concentration on the minima of the finitely many circular arcs removes the remaining term.

The supplied `check.py` passed with assertions enabled and exact rational arithmetic. It verifies the Bessel and radial bounds, all 348 collision subintervals including the tail, and the rational cap lower bound $`102788813/50000000`$ before multiplication by $`0.49`$.

The overlapping small and intermediate coupling comparison is in [Dai, Sun and Zhang](https://arxiv.org/abs/2612.09325v1). The theorem as audited does not require an equality classification.

The mathematical audit was performed by AI without human peer review or local Lean verification. The manuscript PDF and LaTeX source are preserved.
