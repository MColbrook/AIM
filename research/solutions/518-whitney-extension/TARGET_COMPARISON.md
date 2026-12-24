# AIM 518 — Whitney extension

The claim is affirmative for the entire [problem at b2ec0fac559f532fc0ed04fce81deea0ce07c68b](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/518-whitney-extension-with-a-2-d-test-threshold-and-single-exponential-loss.md). The source blob is `eff5ff59fd0319ef8b241c4984995e27691b8060`. This is the Whitney extension question under the reused number 518. The earlier question on a time integrator is unrelated.

## Statement and proof

See [the paper](main.pdf) and its [self-contained LaTeX source](main.tex). Theorem 1 states the full implication. Proposition 2 proves a quantitative estimate for finite data, using Lemma 3 on decomposing a relation. The last proof in Section 3 applies the cited global theorem.

| Component | Coverage in the paper |
| --- | --- |
| Parameters | All integers $`m\ge2`$, $`n\ge1`$, with $`D=\binom{m+n-1}{n}`$ as in Section 1. |
| Space | Real functions on $`\mathbb R^n`$, with $`m-1`$ continuous derivatives and Lipschitz derivatives of order $`m-1`$. Equation (1) uses the Euclidean sum of squares once per multiindex, divided in norm by Euclidean distance. No lower derivative or function bound is imposed. |
| Data | Every subset $`E\subseteq\mathbb R^n`$ and arbitrary real data $`f`$ on it. Infinite, nonclosed and unbounded sets are included. |
| Tests | For every subset of cardinality at most $`2^D`$, one global interpolant of seminorm at most one. The choices need no mutual consistency. |
| Conclusion | A single extension agreeing on $`E`$ with seminorm at most $`\exp(\gamma D^p)`$, for absolute constants independent of all parameters and data. |
| Scope | No claim of the smallest test size, a linear choice or an efficient interpolation procedure. |

## Relation to earlier work

[Carruth, Frei-Pearson, Israel and Klartag](https://arxiv.org/pdf/1808.06658v2) formulate the conjecture after Lemma 1.3. The test size comes from [Bierstone and Milman](https://doi.org/10.1215/S0012-7094-07-13711-6) and [Shvartsman](https://arxiv.org/pdf/math/0601711). Cluster sums and support reduction by rescaling branches are part of the approach of Bierstone and Milman, as developed in [Jiang, Luli and O’Neill, Section 3](https://arxiv.org/pdf/2010.09827v2). Their weak finiteness statement allows the constant to depend on the number of input points.

The new estimate claimed here is Lemma 3's $`2N^2`$ bound on the expected sum of the costs of the cluster moments. The proof visits the child with more original leaves first. On opposite sides of the boundary between the visits, the expected cost of one child stays fixed. This confines the factor two in (4) to turns into the smaller child. The article applies the lemma to support functions of nested convex hulls of Taylor differences. Cutoffs give the finite bound $`(8DN)^{2m+3}`$.

[Carruth, Frei-Pearson and Israel, Theorems 1.2 and 1.3](https://par.nsf.gov/servlets/purl/10401568) provide the passage to arbitrary sets at a larger test size and pose the simultaneous question on p. 5. Taking $`K=\lceil\exp(aD^k)\rceil`$ from those theorems, the resulting bound is $`K(8DK)^{2m+3}\le\exp(\gamma D^{k+1})`$. No specific numerical value of $`k`$ is assumed.

## Review and status

**Solution claimed.** This comparison concerns the manuscript by Kaiwen Jin. OpenAI Codex developed and wrote the argument with contributions from two AI sessions studying finite interpolation and the tree argument. The drafting session checked the proof, references, theorem scope and final build. One separate Codex session read the frozen draft for comprehension. Another attacked the principal mathematical claims, including the application of Theorem 1.3 of Carruth, Frei-Pearson and Israel. The latter reported no major objection in that scope. The sessions shared a host and received separate copies. These were AI reviews, with no independent human audit, peer review or formal verification.

A single revision clarified the separation argument, the Taylor remainder and the source versions, and updated the AI disclosure. The reviewing sessions saw the earlier draft. The authoring session checked the changes. The last proof relies on the 2022 theorem. The 2020 article is cited for the conjecture, with the precise location taken from its authors' second arXiv version. The earlier threshold and method attributions were also checked through the published 2022 discussion and the 2020 preprint by Jiang, Luli and O’Neill. The full article by Bierstone and Milman was unavailable for direct comparison.

The public-source search on 19 December 2026 UTC found no covering claim in the sources checked. This does not certify priority. No publication or change to a public catalogue has been made.
