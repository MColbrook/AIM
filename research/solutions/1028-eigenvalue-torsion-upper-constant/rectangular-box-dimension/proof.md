# The Pólya functional on rectangular boxes (AIM 1028)

For a bounded open set let $`F=\lambda_1 T/|\Omega|`$, with $`T=\int w`$ for the zero-boundary solution of $`-\Delta w=1`$. This note concerns boxes $`B=\prod_{i=1}^d(0,\ell_i)`$, $`d\ge2`$. Among boxes the cube uniquely minimizes $`F`$, up to similarity. The supremum $`\pi^2/12`$ is approached only as one squared inverse side dominates the others. Moreover
```math
F(B)>\frac{\pi^3 d}{8(d+1)(d+2)},\qquad
\lim_{d\to\infty} d\,F((0,1)^d)=\frac{\pi^3}{8}.
```
In particular no box in dimension $`d\ge3`$ approaches the proposed all-convex lower constant at that fixed dimension: the displayed lower bound is $`\pi d/4`$ times that conjectured value. The all-convex upper constant and the slab construction are already established in the merged AIM contribution [2]. The planar rectangle minimum and monotonicity are prior results of Bañuelos and Mariano [3].

## 1. Spectral expectation and strict shape comparison

Let $`w_i=\ell_i^{-2}/\sum_j\ell_j^{-2}`$ (these are weights, not the torsion function). On each interval the normalized sine basis has squared integral divided by interval length equal to $`8/(\pi^2 n^2)`$ for positive odd $`n`$, zero otherwise. Parseval makes these nonnegative coefficients sum to 1. The product sine basis diagonalizes the Dirichlet Laplacian; the normalized integral of its inverse applied to the constant function is the sum of products of these coefficients divided by the eigenvalue. The first eigenvalue is $`\pi^2\sum_i\ell_i^{-2}`$. Hence if $`N_i`$ are independent with $`\mathbb P(N_i=n)=8/(\pi^2n^2)`$ for positive odd $`n`$,
```math
F(B)=f(w)=\mathbb E\left[\frac{1}{\sum_i w_i N_i^2}\right].
```
This defines a continuous function on the closed simplex since its integrand is bounded by 1. It is symmetric and strictly convex: reciprocal is strictly convex on the positive half-line, and for any different weights $`w,w'`$ choose a coordinate $`j`$ on which they differ. On the atom $`N_j=3,\ N_i=1`$ for $`i\ne j`$ the denominator is $`1+8w_j`$ and differs for the two weights. That atom has positive probability, so strictness survives averaging. Averaging all permutations of weights proves that the unique minimum is at $`w_i=1/d`$; averaging any two unequal entries also strictly lowers the value. Cubes correspond exactly to equal weights.

A convex combination of vertices has value at most the same combination of vertex values, strictly less when at least two components are positive. Every vertex value equals $`(8/\pi^2)\sum_{n>0,\ n\ {\rm odd}}1/n^4=\pi^2/12`$. By continuity, positive weights can approach the vertices, and compactness implies that the distance to the vertex set tends to zero for every maximizing sequence (after a permutation the smallest side is asymptotically negligible relative to every other side). This is the box-specific rigidity statement, not a new all-convex upper estimate.

## 2. Dimension dependence

Set $`\phi(t)=\mathbb E[e^{-tN^2}]`$. At the cube the expectation and Tonelli give $`F_{\rm cube}(d)=d\int_0^\infty\phi(t)^d\,dt`$. Gaussian Poisson summation on the odd integers, with Fourier convention $`\widehat g(\xi)=\int g(x)e^{-2\pi i\xi x}dx`$, yields for $`t>0`$
```math
-\phi'(t)=\frac{8}{\pi^2}\sum_{n>0,\ n\ {\rm odd}}e^{-tn^2}
=\frac{2}{\pi^{3/2}\sqrt t}\left(1+2\sum_{m\ge1}(-1)^m e^{-\pi^2m^2/(4t)}\right).
```
Indeed the two-sided lattice is $`2\mathbb Z+1`$; its reciprocal spacing is $`1/2`$ and translation produces $`(-1)^m`$, then the positive half contributes half the sum. The alternating correction is strictly negative for every positive $`t`$, and exponentially small at zero. With $`A=4/\pi^{3/2}`$, continuity at zero and integration give $`\phi(t)>1-A\sqrt t`$ for $`t>0`$ and $`1-\phi(t)\sim A\sqrt t`$ at zero. Integrating just where the comparison is positive gives
```math
F_{\rm cube}(d)>d\int_0^{A^{-2}}(1-A\sqrt t)^d\,dt
=\frac{2d}{A^2(d+1)(d+2)}.
```
This is the asserted strict dimension-dependent bound for all boxes. To find its leading-order scale, write $`dF_{\rm cube}(d)=\int_0^\infty\phi(u/d^2)^d du`$. The pointwise limit is $`\exp(-A\sqrt u)`$. For some $`c>0`$, $`\phi(t)\le e^{-c\sqrt t}`$ for all $`t\ge0`$: this follows near zero from the asymptotic, on a compact intermediate interval by continuity and strict inequality to 1, and for $`t\ge1`$ from $`N\ge1`$. Thus the integrands have a common integrable majorant $`e^{-c\sqrt u}`$. Dominated convergence gives the limit $`2/A^2=\pi^3/8`$. The conjectured thin-cone constant has order $`d^{-2}`$, while the best box has order $`d^{-1}`$.

## 3. Reproducible example intervals

For dimensions $`1\times1\times1,\ 1\times2\times2,\ 1\times4\times4`$, the following rational series enclosures hold, respectively:
$`0.597160<F<0.597171`$, $`0.613979<F<0.613995`$, $`0.663133<F<0.663174`$.
Use integer unnormalized weights $`a=(1,1,1),(4,1,1),(16,1,1)`$ with sum $`s`$, and truncate positive odd indices at $`K=63`$. The omitted expectation is at most
```math
\sum_i\mathbb E\big[1_{N_i>K}/(w_iN_i^2)\big]
\le \frac{8}{3\pi^2K^3}\sum_i \frac{1}{w_i}.
```
Here $`\sum_{n>K}n^{-4}\le\int_K^\infty x^{-4}\,dx`$. For the partial sum, round each rational summand down in units $`H^{-1}`$, $`H=10^{24}`$, prior to multiplying by $`(8/\pi^2)^3`$. The rounding error is at most $`32^3/H`$. The following Python code uses only integer arithmetic and standard rational fractions.

```python
from fractions import Fraction as Q
from itertools import product

def atan_bounds(b, even):
    low = sum((Q((-1)**j, (2*j+1)*b**(2*j+1))
               for j in range(even)), Q(0))
    return low, low + Q(1, (2*even+1)*b**(2*even+1))

a0, a1 = atan_bounds(5, 24)
b0, b1 = atan_bounds(239, 6)
p0 = Q(3141592653589793, 10**15)
p1 = Q(3141592653589794, 10**15)
assert p0 < 16*a0-4*b1 < 16*a1-4*b0 < p1  # Machin formula
H, K = 10**24, 63
for a, lo, hi in [((1,1,1),597160,597171),
                  ((4,1,1),613979,613995),
                  ((16,1,1),663133,663174)]:
    s = sum(a)
    total = sum(H*s//((i*j*k)**2 * (a[0]*i*i+a[1]*j*j+a[2]*k*k))
                for i,j,k in product(range(1,K+1,2),repeat=3))
    lower = Q(total,H)*(8/p1**2)**3
    upper = Q(total+32**3,H)*(8/p0**2)**3
    upper += 8/(3*p0**2*K**3)*sum(Q(s,i) for i in a)
    assert Q(lo,10**6) < lower < upper < Q(hi,10**6)
```

The examples corroborate the comparison but the proofs above do not depend on them.

## References and scope

1. M. van den Berg, G. Buttazzo, A. Pratelli, [On the relations between principal eigenvalue and torsional rigidity](https://arxiv.org/abs/1910.14593), Conjecture 4.2.
2. M. J. Colbrook, [The sharp upper constant for the eigenvalue–torsion product on convex domains](../aim1028.tex), including the slab construction and the remaining lower-constant question.
3. R. Bañuelos, P. Mariano, [On a conjecture of a Pólya functional for triangles and rectangles](https://arxiv.org/html/2406.01778v1#S7), §7.
4. [AIM 1028](../../../../problems/1028-sharp-convex-polya-functional-bounds-in-dimensions-three-and-higher.md).

The result concerns rectangular boxes and their sequences, not arbitrary convex domains. It neither proves the all-convex lower bound nor claims priority over established planar comparisons. AI-assisted analytical and arithmetic checks; no human review or Lean verification claimed. No catalogue-status change proposed.
