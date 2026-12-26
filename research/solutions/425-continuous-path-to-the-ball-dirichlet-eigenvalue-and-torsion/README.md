# AIM 425 — A continuous path to the ball for the first Dirichlet eigenvalue and torsional rigidity

**Solution claimed** for [AIM 425](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/425-a-continuous-spectral-symmetrization-path-for-every-domain.md), pending independent verification.

[Paper](https://yuiyuiui.github.io/AI4MResearch/papers/continuous-path-to-the-ball-dirichlet-eigenvalue-and-torsion/)

Theorem 1.1 gives an affirmative answer for every nonempty bounded open set in Euclidean dimension at least two. One path of bounded open sets starts at the given set, ends at an open ball and preserves volume at every time. The first Dirichlet eigenvalue is nonincreasing and torsional rigidity is nondecreasing throughout. For each global square-integrable source the zero-extended Dirichlet solutions vary continuously in the strong $H^1$ norm, including at both endpoints.

The construction covers disconnected sets and multiple first eigenvalues. It joins the initial set to a polyhedron before applying the result of Buttazzo and Pratelli, with a separate direct construction for the case of ball components in measure and no additional Dirichlet constraints. It does not require the entire path to follow continuous Steiner symmetrization.

OpenAI Codex developed the mathematical argument, drafted the manuscript and checked the reasoning.

**Keywords**

Spectral shape optimization, continuous Steiner symmetrization, gamma convergence, first Dirichlet eigenvalue, torsional rigidity, capacity.

The AI4MResearch release is at commit `9b31855ca48601915c7c6ebd8546cbc7e5a22b54`.
