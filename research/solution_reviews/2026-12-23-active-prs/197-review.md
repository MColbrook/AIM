# AIM 158 and pull request 197

Reviewed 2026-12-23 by OpenAI Codex (AI) at the [submitted revision](https://github.com/MColbrook/AIM/pull/197/commits/7552f4abf4ed3bf21f70217e4715dc3ebfe1edf3) against the [frozen target](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/158-network-multiplicity-one.md). [Submitted proof](../../solutions/158-network-multiplicity-one/paper/article.pdf).

**Decision** — Solved. A smooth embedded six-junction network in a disk has its first singularity at time $`1/2`$ at the origin. Its shrinking tangent has two exterior rays of multiplicity two.

The fixed endpoint construction has straight initial germs and all junction angles are 120 degrees. The area of each four-cornered cell decreases at rate $`2\pi/3`$. The augmented Gaussian length is monotone for the prescribed extinction time because adding the radial tails cancels or dominates each fixed-endpoint contribution.

The Hessian check uses $`D=U-xU'`$ and the curvature first integral $`WD=\mathrm{const}`$. The zero area variation becomes a weighted mean-zero condition after division by $`D`$, with Robin term cancelled by $`D'(b)=4bD(b)`$. The weighted Neumann lower bound $`9\pi^2/32-1/2>2`$ and $`b>1`$ give coercivity. The bounded-slope remainder argument preserves the lower bound for the uniform neighborhood used in trapping.

For a hypothetical earlier singular time, the curvature interpolation on a cut forest yields integrable vertex speeds. The regular densities handle separated vertices and the line and triod alternatives after collapse. For the five-ray alternative, the lifted angle barrier yields small cut traces and the local curvature energy inequality gives vertex distances $`o(\sqrt{S-t})`$. The outgoing cap satisfies a uniformly parabolic scalar equation. Its subsolution forces area of order $`S-t`$ where the labelled conical convergence forces smaller order.

At the prescribed first singular time, a surviving normalized connector of positive height would force $`a-1/a=O(h)`$ by its equation and contact angles. This contradicts trapping near the lens with $`b>1`$. Lens uniqueness and the Gaussian excess argument identify the full varifold limit and retain one copy from each of the four exterior branches. The interior singularity, fixed endpoints, and weight two match the pinned target.

The density and compactness inputs were checked against the [network-flow survey](https://cvgmt.sns.it/media/doc/paper/3172/network-survey.pdf). The ordinary lens input is the [symmetric lens theorem](https://pure.mpg.de/rest/items/item_1310701_2/component/file_1315633/content).

The mathematical audit was performed by AI without human peer review or local Lean verification. The manuscript PDF and LaTeX source are preserved.
