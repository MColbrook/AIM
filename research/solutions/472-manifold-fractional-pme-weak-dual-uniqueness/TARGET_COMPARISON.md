# Comparison with AIM Problem 472

Theorem 1 of the [manuscript](paper/main.pdf) addresses the uniqueness question at the problem revision below. The theorem compares any two members of the original class with the same initial datum. [Fixed problem statement](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/472-manifold-fractional-pme-weak-dual-uniqueness.md)

| Original requirement | Where the manuscript covers it |
| --- | --- |
| A complete, connected, noncompact Riemannian manifold of dimension $`N\ge2`$ with $`\mathrm{Ric}\ge-(N-1)k`$ and the uniform Faber–Krahn bound | Section 2 states these hypotheses, with arbitrary $`k\ge0`$ and any Faber–Krahn constant $`c>0`$. The geometric and Green bounds used throughout are recorded there. |
| The spectral fractional Laplace–Beltrami operator, $`m>1`$ and $`0<s<1`$ | Section 2 uses $`A=(-\Delta_M)^s`$ and its heat-kernel Green representation with the factor $`1/\Gamma(s)`$. |
| Every nonnegative datum with a uniform bound on the centered Green-weighted $`L^1`$ norms | Section 2 defines exactly the unit-ball and far Green weight. Section 3 derives the uniform time-dependent bound from the given datum and its potential. |
| Every nonnegative weak dual solution with the original weighted time continuity, local integrability of $`u^m`$, and the compact-test identity | Equation (1) and the preceding definition specify this class. Sections 3 and 4 derive bounded positive-time potentials and local positive-time $`L^{m+1}`$ integrability from these assumptions. |
| Equality of any two solutions with the same trace | Section 6 proves domination of each bounded-domain zero-exterior flow whose initial datum is dominated by the given trace. Section 7 exhausts the manifold and identifies the same limit for every given solution using its potential identity. The original continuity yields equality at every time. |

The bounded-domain flows serve as a common lower comparison family. The proof applies to a given weak dual solution before that family is constructed and concludes equality for that solution.
