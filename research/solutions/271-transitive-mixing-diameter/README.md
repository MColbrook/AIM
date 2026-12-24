# AIM 271 — Slow Mixing on Vertex-Transitive Graphs of Bounded Diameter

Kaiwen Jin gives a negative answer to the proposed universal mixing-time bound for the ordinary lazy walk. The graph family has degree $`2^r`$ and diameter at most five, while its mixing time at total variation threshold $`1/4`$ is at least a constant times $`2^r\log r`$ for large $`r`$.

- [Paper](paper/slow-mixing.pdf) and [LaTeX source](paper/slow-mixing.tex)
- [Comparison with the exact AIM statement](TARGET_COMPARISON.md)
- [File manifest](PUBLIC_MANIFEST.json) and [checksums](SHA256SUMS)

The paper contains the entire analytic proof. To compile it with a TeX Live installation that includes AMS-LaTeX, Latin Modern, Microtype, Geometry and Hyperref, run the following from this directory.

~~~sh
cd paper
latexmk -pdf -halt-on-error -interaction=nonstopmode slow-mixing.tex
~~~
