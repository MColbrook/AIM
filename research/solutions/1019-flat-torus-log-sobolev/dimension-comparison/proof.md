# AIM 1019: a quantitative dimension-dependent gap comparison

**Scope.** For a flat torus use the normalizations in [AIM 1019](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/1019-the-sharp-logarithmic-sobolev-constant-of-a-flat-torus.md) (base commit `b2ec0fac559f532fc0ed04fce81deea0ce07c68b`). Let $`m_n=\inf_T\alpha(T)/\lambda(T)`$`, the infimum over all `$`n`$-dimensional flat tori. We give an explicit two-sided bound and strict comparisons across some dimensions. In particular the dimension-free log-Sobolev comparison clause of Saloff-Coste's Problem 11 has a negative answer. We do not address its mixing-time clause or determine the sharp constant on individual nonrectangular tori.

```math
\frac{2n}{(n+1)^2}\ \le\ m_n
\ \le\ \frac{e^2}{4\pi}\left(\frac{v_n}{2}\right)^{2/n}
\ \le\ \frac{e^3}{2n}\,2^{-2/n},
\qquad v_n=|B_1(0)\subset\mathbb R^n|,\quad n\ge 2.
```

## A wrapped Gaussian gives a dimension-free upper bound for the numerator

Scaling does not affect the ratio, so normalize the lattice covolume to one. On $`T=\mathbb R^n/\Lambda`$` the normalized Haar measure is ordinary Lebesgue measure on a fundamental cell. For `$`s>0`$` take the Euclidean normal density `$`g_s(x)=(2\pi s)^{-n/2}\exp(-|x|^2/(2s))`$` and put `$`h_s(x)=\sum_{v\in\Lambda}g_s(x+v)`$`. Gaussian decay gives locally uniform convergence of the series and its derivatives. Periodization and integration over the translates show `$`\int_T h_s=1`$.

Every summand $`g_s(x+v)`$` is strictly smaller than the positive sum `$`h_s(x)`$. Multiplying the resulting logarithm inequalities by the summands, integrating, and unfolding yields
```math
\mathop{\mathrm{Ent}}(h_s)=\int_T h_s\log h_s
   > \int_{\mathbb R^n}g_s\log g_s
   =-\frac n2\log(2\pi e s).
```
Here $`\log h_s`$` is bounded on the torus, and `$`g_s\log g_s`$ is absolutely integrable in Euclidean space. The weighted vector Cauchy–Schwarz inequality, first for finite sums and then by convergence, gives
```math
|\nabla h_s|^2\le h_s\sum_{v\in\Lambda}\frac{|\nabla g_s(x+v)|^2}{g_s(x+v)}.
```
Consequently $`f=\sqrt{h_s}`$` has energy at most `$`\frac14\int_{\mathbb R^n}|\nabla g_s|^2/g_s=n/(4s)`$`. With `$`s=(2\pi e^2)^{-1}`$` its entropy is strictly above `$`n/2`$`, so `$`\alpha(T)<\pi e^2`$.

## Large spectral gaps from the frequency lattice

For a determinant-one frequency lattice $`M`$`, use the physical lattice `$`\Lambda=M^*`$`. The Fourier characters `$`e^{2\pi i k\cdot x}`$` give `$`\lambda=4\pi^2\min_{k\in M\setminus\{0\}} |k|^2`$`. By [Siegel's mean value theorem](https://www.jstor.org/stable/1969027), the expected number of nonzero lattice points in a centered open ball of radius `$`r`$` is `$`v_nr^n`$`. This count is even by sign symmetry, so when `$`v_nr^n<2`$` some lattice has no nonzero point there. Its spectral gap is at least `$`4\pi^2r^2`$`. Apply the Gaussian test and let `$`r\uparrow(2/v_n)^{1/n}`$` in the infimum; no choice at the endpoint is needed. Finally, integrating `$`e^{-n|x|^2/2}`$`, which is at least `$`e^{-n/2}`$` in the unit ball, gives `$`v_n\le(2\pi e/n)^{n/2}`$.

For the lower estimate apply Rothaus's nonnegative-Ricci inequality, as stated in [Ledoux, equation (7.11)](https://www.math.univ-toulouse.fr/~ledoux/Berlin.pdf#page=88): his entropy coefficient is $`2/\rho_0`$`, so `$`\rho_0=2\alpha`$` and `$`\rho_0/\lambda\ge4n/(n+1)^2`$` on a flat torus. This proves the two-sided estimate and `$`m_n=\Theta(1/n)`$.

## Fixed-dimension consequences

The left column below gives an upper certificate from one frequency lattice; the right column applies to **every** torus of the stated lower dimension.

| Frequency lattice (covolume one) | Upper ceiling for its ratio | Lower floor in lower dimension |
| --- | ---: | ---: |
| $`2^{-1/4}D_4`$` | `$`e^2/(4\pi\sqrt 2)<0.416`$` | `$`m_2\ge4/9`$ |
| $`E_8`$` | `$`e^2/(8\pi)<0.295`$` | `$`m_4\ge8/25`$ |
| Leech lattice | $`e^2/(16\pi)<0.148`$` | `$`m_8\ge16/81`$ |

Indeed, the even-coordinate-sum integer lattice $`D_4`$` has index two and shortest squared length two (e.g., `$`(1,1,0,0)`$`). After scaling the shortest squared length is `$`\sqrt 2`$`. The lattice `$`E_8=D_8\cup(D_8+(1/2,\dots,1/2))`$` has covolume one since it is an index-two extension of `$`D_8`$`. Integer vectors have shortest squared length two and each half-integer coordinate contributes at least `$`1/4`$`, so the minimum is two. The [Leech lattice](https://annals.math.princeton.edu/2017/185-3/p08) is unimodular and has shortest squared length four. The strict chain `$`m_{24}<m_8<m_4<m_2`$` follows. In fact `$`m_{24}<m_j`$` for `$`2\le j\le11`$`, since the lower floor decreases for `$`j\ge 1`$` and `$`11/72>0.148`$`. For an exact check of the cross-dimension inequalities, even `$`e<11/4,\ \pi>31/10,\ \sqrt2>7/5`$` suffice. The named lattices are witnesses, not asserted minimizers of the ratio. The sequence `$`m_n`$ is nonincreasing by appending a circle with the same gap and testing only functions independent of that coordinate.

## Attribution and remaining target

[Saloff-Coste, Problem 11 and Remark 3.8](https://www.impan.pl/shop/en/publication/transaction/download/product/87707#page=14) separates the dimension-free lower comparison from the mixing-time question. The high-gap lattice construction is classical; see also [Milman, Sections 1.4 and 4](https://arxiv.org/html/2608.13052). At the qualitative level one can already combine that construction with [Ledoux, Corollary 7.5](https://www.math.univ-toulouse.fr/~ledoux/Berlin.pdf#page=90): $`\rho_0\le Cn/D^2`$` and `$`1\le v_n D^n`$ imply a uniform upper bound for volume-one flat tori. No priority claim is made for that qualitative conclusion. The contribution here is a short explicit Gaussian bound and the resulting cross-dimension comparisons. The [merged counterexample](https://github.com/MColbrook/AIM/pull/183) extends a fixed strict ratio by products; the examples here instead give ratios going to zero. The sharp per-lattice question, including the exact triangular value, is not addressed. Checked the target and related AIM pull requests on 13 December 2026. This is an analytical proof developed and checked with AI assistance, not a Lean certificate or an independently reviewed determination.
