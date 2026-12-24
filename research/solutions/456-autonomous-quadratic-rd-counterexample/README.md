# Finite-time blow-up in a quadratic stochastic reaction–diffusion system with mass conservation

A proposed counterexample for [AIM Problem 456 at the frozen revision](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/456-quadratic-mass-controlled-rd-transport-noise.md).

The paper constructs an autonomous stochastic reaction–diffusion system on the eight-dimensional torus. It has equal diffusivities, constant divergence-free species transports, strict stochastic parabolicity and a quasipositive mass-conserving reaction. The maximal solution from smooth nonnegative data has positive probability of finite-time spatial-supremum explosion.

- [Paper](paper.pdf)
- [LaTeX source](paper.tex)
- [Comparison with the problem statement](TARGET_COMPARISON.md)
- [Package manifest](PUBLIC_MANIFEST.json) and [checksums](SHA256SUMS)

To compile the paper with a TeX Live installation, run the following inside this directory.

```sh
latexmk -pdf -halt-on-error -interaction=nonstopmode paper.tex
```

The construction and manuscript were developed with OpenAI Codex in Kaiwen Jin's research workflow.
