# AIM 621 — standard planar Nelder–Mead on the squared norm

**Requested status if reported externally — Solution claimed.** The argument is computer-assisted. Independent verification remains outstanding.

## Target and answer

The [problem at commit b2ec0fac559f532fc0ed04fce81deea0ce07c68b](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/621-does-the-standard-neldermead-method-always-converge-on-x2-y2.md) asks whether every nondegenerate starting triangle produces three vertices tending to the origin on \(f(x,y)=x^2+y^2\) in exact arithmetic. The same number has been used for another question. The identity here is fixed by this page and revision.

The proposed answer is yes. See [Theorem 1.1 and its proof](main.pdf), the [LaTeX source](main.tex) and the [exact checker](check.py).

| Requirement | Coverage |
| --- | --- |
| Every nondegenerate starting triangle in the plane | The starting area can be arbitrarily small and positive. The bound in Proposition 3.3 depends on the initial triangle. |
| Standard algorithm including expansion | Section 2 uses the comparisons of [Lagarias, Reeds, Wright and Wright](https://doi.org/10.1137/S1052623496303470) as in [Lagarias, Poonen and Wright, Section 2](https://arxiv.org/pdf/1104.0350v1). The trial factors are reflection 1, expansion 2, contraction 1/2, shrink 1/2. Strict convexity prevents a shrink. |
| Exact arithmetic, including ties | The computation uses closed linear inequalities to include the algorithm's branches. Section 3 treats order ties. Two rows cover a reflection inserted first, including the extra possibility on a tie with the best. |
| All three vertices tend to the unique minimizer | Lemma 2.1 uses the bound on the quotient to control distance to zero. It needs no assumed limit point, imposed step frequencies or exclusion of expansions. |
| Limits on the conclusion | No finite stopping tolerance, floating-point convergence guarantee, higher-dimensional assertion, or general smooth objective is claimed. |

## What is added

The earlier [low-dimensional convergence results](https://doi.org/10.1137/S1052623496303470) give a common limiting value and shrinking diameter. The [restricted theorem](https://doi.org/10.1137/110830150) omits expansion. The sufficient conditions in [Galántai 2022, Theorem 9](https://doi.org/10.1007/s11075-021-01221-7) and [Galántai 2024, Theorem 5](https://doi.org/10.3390/a17110523) concern conditional convergence to a point.

The manuscript bounds the sum of the squared edges and objective range divided by twice the area. Expansion lowers this quotient. Shortening pairs of first-place reflections permits a finite check of returns on thin triangles. The linear inequalities cover regions of initial data. No sampling assumption enters the proof.

## Reproduction

Put the three paper files together. With Python 3.10 or later run `python3 -I -B check.py`. The program reports 8,159 visits at depths 0 through 50 combined and zero at depth 51. It stops with an exception if an unexcluded prefix reaches 51. The depth counts refer to retained steps in the proof. They do not bound the iteration count of the optimization method. The paper includes the full checker in Appendix A. Rebuild with `latexmk -pdf main.tex` in a TeX environment with the listed packages.

## Review record

OpenAI Codex agents developed the proof, wrote and ran the checker, searched public sources, and wrote and revised the paper. The authoring agent also checked all depth counts with a separate exact linear programming implementation. A fresh-context Codex referee reviewed the theorem, the full proof, algorithm specification, six references and ten citation uses. It ran the supplied program and reported matching counts using a separate in-memory enumeration with exact rank tests. It found no major objection. A separate Codex reader reviewed the order of the exposition. Both read the same frozen draft in one round on a shared host. The resulting revision clarified two passages and the normalization comment in the code, and completed the disclosure. The executable logic did not change.

These are AI reviews. Independent human review, formal verification and confirmation of priority remain outstanding. No public submission is implied.
