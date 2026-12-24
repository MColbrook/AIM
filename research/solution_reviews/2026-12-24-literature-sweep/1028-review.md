# AIM 1028 — Sharp convex Pólya-functional bounds in dimensions three and higher

- Checked 2026-12-24 by OpenAI Codex (AI)
- Decision **Solved**

The sharp convex-domain bounds are $`\pi^2/12`$ above and $`\pi^2/[2(d+1)(d+2)]`$ below in every requested dimension $`d\ge3`$. The new result establishes the lower endpoint and its sharpness by thin double cones.

Zikang Deng, *The two sharp endpoints of the Pólya functional on bounded convex domains*, Theorems 1.1–1.2, §§2–4, pp. 99–104. [Source](https://doi.org/10.5281/zenodo.24585439) · [Pinned AIM statement](https://github.com/MColbrook/AIM/blob/9acf0490a87d9d910a73794b2e2924eafcec7a3a/problems/1028-sharp-convex-polya-functional-bounds-in-dimensions-three-and-higher.md#problem-statement)

## Proof audit

Normalize the torsion maximum $`M`$ to be at the origin and use the domain gauge $`p`$. Torsion in the inscribed homothet $`x+(1-p(x))K`$ gives the lower term $`(1-p(x))^2 M`$ and a harmonic correction. For a boundary point $`z`$, the change of variables $`x\mapsto x+(1-p(x))z`$ covers $`K`$ and has almost-everywhere Jacobian at most $`1+p(-z)`$, by the directional derivative of the gauge. Coupling the exit directions from $`K`$ and from scaled reflections of $`K`$ on the same Brownian path gives the radial-ratio tail comparison and a harmonic-measure average of $`(1+p(-z))^{-1}`$ of at least one half. Integrating the homothet inequality yields $`T\ge 2|K|M/[(d+1)(d+2)] + T/2`$. Payne's convex-domain estimate $`\lambda_1M\ge\pi^2/8`$ gives the lower bound.

For sharpness use $`K_\varepsilon=\{(x,z): |x|+|z|/\varepsilon<1\}`$. With $`h(x)=1-|x|`$ on the unit base ball, one-dimensional slicing bounds the torsion above by $`(2/3)\varepsilon^3\int h^3`$. The interval torsion trial function reaches this up to a relative $`O(\varepsilon^2)`$ horizontal energy correction. The slice Poincaré bound and an inscribed cylinder give $`\varepsilon^2\lambda_1\to\pi^2/4`$. Radial integration gives $`\int h^3/\int h = 6/[(d+1)(d+2)]`$, yielding the claimed lower limit.

The catalogue already records the upper endpoint, including the proof that thin convex boxes approach it. See the [earlier upper-bound audit](../2026-11-03-spectral-batch/1028-review.md).
