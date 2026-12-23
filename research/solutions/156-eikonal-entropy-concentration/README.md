# Concentration of entropy production for the planar eikonal equation

Kaiwen Jin · yui.ui.siki@gmail.com

The manuscript proposes an affirmative resolution of [AIM problem 156](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/156-eikonal-entropy-concentration.md). Theorem 1 establishes that the total variation of every $`C^{1,1}`$ entropy production is carried by the set of approximate jumps with distinct half-ball traces. The proof uses paired normal currents in the two angular endpoints of an arc to enclose the remaining kinetic mass on countably many spatial Lipschitz graphs.

- [Manuscript PDF](paper/main.pdf)
- [LaTeX source](paper/main.tex)
- [Comparison with the original problem](TARGET_COMPARISON.md)
- [Artifact manifest](PUBLIC_MANIFEST.json)

The paper uses an analytic proof. OpenAI Codex helped develop the argument and draft the manuscript. Two separate AI contexts gave reader and mathematical referee feedback on a frozen draft, which was revised and checked by the submitting workflow. This is a solution claim submitted for independent mathematical review.

To compile, run the following from the paper directory.

    latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
