# AIM 314 theorem-to-target comparison

Theorem 1 answers the question of strict inequality between the global and
local contact-process thresholds for every fixed Cayley graph in the
problem statement. [Original problem at the submitted target revision](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/314-contact-process-nonamenable-weak-survival.md#problem-statement)

| Requirement | Where the paper addresses it | Coverage |
| --- | --- | --- |
| Infinite finitely generated group and arbitrary fixed finite symmetric generating set excluding the identity | Theorem 1 fixes $`\Gamma`$ and $`S`$ with edges $`\{x,xs\}`$ for $`s\in S`$. Sections 2 and 5 use the adjacency of that graph. | The full class of graphs in the problem. |
| Positive edge Cheeger constant with each boundary edge counted once | Theorem 1 gives the edge-boundary definition. Section 2 derives a strict norm gap for the lazy walk from $`h>0`$. | Every positive value of $`h`$, with estimates for the given graph. |
| The ordinary continuous-time process from the singleton identity | Theorem 1 and Section 2 use rate-one recovery at each infected site and independent rate-$`\lambda`$ arrows in both directions of every edge. | The prescribed initial condition and rates. |
| Thresholds defined by survival at all times and infection of the root at arbitrarily late real times | Theorem 1 gives both definitions. Section 5.1 relates integer observations to the continuous Green operator. Section 5.3 bounds first-hit probabilities in overlapping continuous-time intervals. | Both thresholds retain the original continuous-time events. |
| Strict separation for the given generating set | Section 5.2 bounds the critical Green operator. Equations (5.1) and (5.2) and Section 5.3 use the original adjacency to obtain local extinction at $`\lambda_g+\varepsilon`$ for some $`\varepsilon>0`$. | $`\lambda_g<\lambda_l`$ on the same graph. The gap may depend on that graph. |
| Weak survival between the thresholds | At each intervening rate, Section 5.3 proves positive global survival and almost-sure eventual clearance of any fixed finite set. | The entire open interval. |

[Final manuscript](paper/main.pdf)

## Mathematical inputs

- Section 2 uses Swart for critical extinction and subcritical exponential
  decay after rescaling to the same fixed symmetric transmission support
  at recovery rate $`1/\lambda`$. The growth exponent at criticality is
  deduced there from continuity, extinction and the implications of
  positive growth. [Swart, Theorem 1.2 and Corollary 1.3](https://arxiv.org/abs/math/0507578v5),
  [Swart, Theorem 1](https://arxiv.org/abs/1603.09142v2)
- The critical-field bound in Section 2 is Aizenman–Jung's Theorem 1.5(ii),
  equation (1.15) of the journal version. The symmetric graphical process
  identifies its backward cone volume with the forward volume from a
  singleton. [Journal article](https://alea.impa.br/articles/v3/03-12.pdf)
- Section 4.3 applies van den Berg and Kesten's finite product inequality
  to the arrow presence and recovery absence indicators of a finite
  time mesh. Disjoint graphical branches have disjoint certificates in
  the fine-mesh limit. [Theorem (3.3), inequality (3.4)](https://sites.math.northwestern.edu/~auffing/papers/vBK.pdf)
- The endpoint maps and pivotal deformation credit a method for static
  bond percolation. Sections 3–5 give the continuous-time estimates for
  directed paths with recovery marks. [Static percolation preprint, Sections 4 and 7](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Nonuniqueness-of-percolation-on-nonamenable-quasi-transitive-graphs-September-24-2026/paper.pdf)
