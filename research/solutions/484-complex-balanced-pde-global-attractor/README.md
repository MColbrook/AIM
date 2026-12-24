# AIM 484 · Proposed affirmative resolution

**Author** Kaiwen Jin, [yui.ui.siki@gmail.com](mailto:yui.ui.siki@gmail.com)

Theorem 1 answers [AIM Problem 484 at its fixed source revision](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/484-complex-balanced-pde-global-attractor.md). Every bounded global classical Neumann solution in the problem converges in $``L^1``$ to the positive equilibrium selected by its initial mean. The result allows arbitrary positive diffusion coefficients and includes stoichiometric classes with boundary equilibria.

The proof compares each species with its own mean on successively shorter time intervals. The means satisfy an exact mass-action equation with bounded positive time-dependent rates. An affine invariant set keeps the means positive, and the same comparison supplies the positive lower bound used in the entropy argument. The paper credits the affine construction of OpenAI and states its relation to Craciun's bounded-trajectory variable-rate result.

- [Complete manuscript](paper/main.pdf)
- [Editable LaTeX source](paper/main.tex)
- [Original-target comparison](TARGET_COMPARISON.md)
- [File checksums](SHA256SUMS)

From this directory, compile the analytic note with TeX Live and latexmk.

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=build paper/main.tex
```

Verify the distributed bytes with `shasum -a 256 -c SHA256SUMS` on macOS or `sha256sum -c SHA256SUMS` on Linux.

OpenAI Codex assisted with proof development, verification of mathematical steps and sources, and manuscript preparation. A Codex reader and a Codex referee examined the same pre-revision draft in separate fresh conversations on a shared runtime with an inherited brief about the review focus. Their feedback informed one author revision. The package is a complete analytic solution claim submitted for external mathematical review.
