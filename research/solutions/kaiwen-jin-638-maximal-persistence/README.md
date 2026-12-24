# AIM 638 • A limit for maximal persistence

Kaiwen Jin, *The limit of maximal persistence in random clique complexes*

Theorem 1 proves that for every fixed $`k\ge1`$, the maximum positive rational bar ratio in the random clique filtration, divided by $`n^{1/[k(k+1)]}(\log n)^{1/(k+1)}`$, converges in probability to $`((k+1)/2)^{1/(k+1)}/C_k^{1/k}`$. The positive constant $`C_k`$ is given explicitly in the theorem. The resulting limiting distribution is a point mass at that limit.

- [Complete manuscript](paper/main.pdf)
- [Editable LaTeX source](paper/main.tex)
- [Comparison with the original target](TARGET_COMPARISON.md)
- [Original problem at the fixed revision](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/638-random-clique-maximal-persistence-law.md)

## Build and verify

A standard TeX Live installation with PDFLaTeX and Latexmk suffices. Build from the paper directory.

~~~sh
latexmk -pdf -bibtex- -interaction=nonstopmode -halt-on-error main.tex
~~~

From this package directory, run `shasum -a 256 -c SHA256SUMS` to verify the submitted files.

## Review

OpenAI Codex assisted with the proof and the manuscript. Two Codex reviewers worked from the same frozen draft in separate contexts, one as a simulated reader and one as a mathematical referee. The reader received guidance on which proof steps to prioritize. The manuscript was revised once after both reports and the revision was checked against them. Independent mathematical review of the proposed solution is requested.
