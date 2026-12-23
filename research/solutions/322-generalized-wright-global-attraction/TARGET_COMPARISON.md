# Comparison with AIM 322

[Original statement at commit `b2ec0fac559f532fc0ed04fce81deea0ce07c68b`](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/322-generalized-wright-global-attraction.md). The references below are to the [submitted manuscript](paper/manuscript.pdf).

| Original requirement | Correspondence in the manuscript | Scope |
| --- | --- | --- |
| Real unit-delay equation and every real continuous history on $`[-1,0]`$ | Theorem 1 and Section 2 construct solutions by steps, then use their complete limit trajectories. | Full |
| $`f\in C^3`$, $`f(0)=0`$, $`u f(u)<0`$ for every $`u\ne0`$, and a global lower bound | Theorem 1 and Section 2 use these hypotheses in the Schwarzian computation, the shape estimates and the boundedness proof. | Full |
| At most one critical point, a local extremum if present, with $`Sf<0`$ at noncritical points | Section 2 obtains the rational derivative bound on the increasing component of $`g=-f`$. Section 3 uses one-sided derivative bounds in the excursion comparison, including the possibly nonmonotone case. | Full |
| Every slope $`0<-f'(0)<\pi/2`$ | Section 2.1 treats the ordinary sector at the strict slope. Sections 4–5 use upper comparison rates to cover every possible depth of the nonzero-curvature limit set. | Full strict interval |
| Convergence to zero | Section 6 combines the ordinary-sector argument and exclusion of the nonzero limit set, then undoes the state changes. | Full |
| Proof-critical computation | Tables 1–2 and the derivations in Sections 4–5 identify the exact finite inequalities replayed by the [companion verifier](code/verify_aim322_certificate.py). | All depths in the comparison |

The sector argument applies Parseval's formulas to compactly supported cutoff functions. The earlier Wright-type stability results provide context in Section 1. The exact conclusion is pointwise convergence as time tends to infinity. [Parseval identity](https://dlmf.nist.gov/1.14.E7_5)
