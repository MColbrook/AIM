# A stationary isotropic gas of non-colliding disks

This package gives an affirmative solution claim for AIM problem 165 at revision `b2ec0fac559f532fc0ed04fce81deea0ce07c68b`. The proof constructs one probability law by selecting straight trajectories from an arithmetic lattice sampled on a compact quotient.

[Manuscript PDF](paper.pdf) · [LaTeX source](paper.tex) · [Comparison with the original problem](TARGET_COMPARISON.md)

The proof is analytic. To rebuild the PDF with a standard LaTeX distribution, run the following command from this directory.

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error paper.tex
```
