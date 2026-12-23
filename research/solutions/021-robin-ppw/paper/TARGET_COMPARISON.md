# AIM 021. The Robin eigenvalue ratio at fixed volume

**Proposed status — Solution claimed. Independent review pending.**

[Target at b2ec0fac559f532fc0ed04fce81deea0ce07c68b](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/021-robin-ppw.md) · [Proof](main.pdf) · [Editable source](main.tex)

## Coverage

The question asks for an upper bound by the equal-volume ball for the second to first Robin eigenvalue ratio, for every dimension at least two, bounded smooth convex domain and positive Robin coefficient. Theorem 1.1 gives a strict violation in every sufficiently large dimension. A single such violation disproves the universal assertion. The argument gives no practical dimension threshold and makes no claim about the plane.

| Target condition | Where it is met |
| --- | --- |
| Positive coefficient common to both domains | Sections 2–3 use the physical coefficient $`aN`$, with $`0<a<1/2`$. The transformed unit ball has coefficient $`aN R_N`$ by dilation. |
| Equal volumes | Equations (2.2)–(2.3) determine the comparison radius. Section 5 adjusts the comparison ball for each smooth approximation. |
| First and second eigenvalues, including all competing modes | Section 3 separates angular and radial levels. Section 4 controls all reflection sectors of the auxiliary operator. |
| Strictly reversed ratio | Proposition 2.1 compares relative gaps, Lemma 4.1 supplies the auxiliary domain, and the convexity calculation in Section 5 gives a strict sign. |
| Bounded smooth convex input | The auxiliary cut and the physical intersections are convex. The final polynomial sublevel sets in Section 5 are bounded, convex and smooth. Convergence includes the Robin boundary term. |

## Relation to earlier work

The precise convex statement of Laugesen's question appears in [Tang, Wang and Zhu, (1.3)](https://arxiv.org/pdf/2612.22317). Their Theorem 1.1 compares domains at equal first eigenvalue. The smaller comparison ball can have a larger ratio, as explained using [Dai and Sun, Theorem 1.3](https://arxiv.org/pdf/2511.20988v4). The conditional estimates in [Dai and Shi, Corollary 1.3](https://arxiv.org/pdf/1402.2338) and [Dai and Sun, Theorem 1.1](https://arxiv.org/pdf/2511.20988v4) have an extra superlevel condition. The latter paper also constructs examples without convexity. [Gao, Wang and Zhu, Theorem 1.1](https://arxiv.org/pdf/2612.22316) concerns large dimensionless parameters in the plane. The argument here uses a high-dimensional convex construction, a concentration limit and many transverse Dirichlet constraints in the auxiliary problem. It does not require any of these comparison results.

## Proof and review scope

The manuscript lists Kaiwen Jin. OpenAI Codex developed the argument, carried out the literature search and exploratory tests, and wrote the paper. The tests are outside the proof. One fresh AI context read the whole draft for mathematical objections and checked the cited preprints. It reported a minor ambiguity about which limit makes the excluded volume small. Another fresh AI context read the same source for comprehension. The writing session incorporated both reports, checked the proof, and rebuilt the revised manuscript. The AI contexts shared a host. The final revision has not undergone a separate complete audit, human peer review or formal verification.

For the historical background, the original authors' [Euclidean inequality (1.1)](https://arxiv.org/pdf/math/0008088) and [Corollary 3.10 and Conjecture G](https://arxiv.org/pdf/1905.07658) were checked in publicly available texts. Full inspection of both original journal articles is not claimed.

The proof requires no code or data. Build with `latexmk -pdf main.tex` in the directory containing the source.
