# Comparison with AIM Problem 456

The target is the [statement at the frozen revision](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/456-quadratic-mass-controlled-rd-transport-noise.md), commit `b2ec0fac559f532fc0ed04fce81deea0ce07c68b`.

Theorem 1 of the [paper](paper.pdf) supplies one admissible counterexample to the universal continuation assertion.

| Requirement in AIM 456 | Result in the paper |
| --- | --- |
| $`d\ge2`$, $`N\ge2`$, positive diffusivities on the torus | Theorem 1 and Sections 2–4 give a finite system on $`\mathbb T^8`$ with $`\nu_i=1/2`$. |
| Finite shared Brownian noise and smooth divergence-free fields satisfying stochastic parabolicity | Sections 2 and 5 use eight common Brownian motions and constant fields. Each matrix of particle transport columns is $`h`$ times an orthogonal matrix, so the parabolicity margin in the density SPDE equals $`b=(1-h^2)/2>0`$. |
| Smooth globally Lipschitz zeroth-order noise that vanishes on the corresponding nonnegative zero face | Section 4.1 gives explicit smooth cutoffs of linear marker forms, with derivatives uniformly bounded and zero restriction to each required face. |
| Locally Lipschitz autonomous reaction, quasipositivity, mass control and the quadratic Lipschitz bound | Section 4.2 defines the rates through local state ratios and estimates all rate derivatives. The transfers and internal drift give exact pointwise $`\sum_i f_i=0`$ and the stated face condition. |
| Smooth nonnegative initial data and local parabolic strong solution | Sections 3, 4.1 and 5 give deterministic smooth nonnegative data, an integral Itô equation on compact pre-terminal intervals and uniqueness up to bounded-amplitude stops. |
| Almost-sure global continuation with finite supremum on every bounded horizon | Section 5 proves that with positive probability the maximal lifetime is a deterministic finite $`T`$ and the actual solution's spatial supremum diverges along $`t_n\uparrow T`$. |

The argument uses the permitted zeroth-order noise in its marker species. The elementary probability references supply the stochastic change of variables, maximal inequalities and weak convergence facts; the concentration and autonomous construction are proved in the paper.
