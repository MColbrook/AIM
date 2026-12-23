# AIM 1016: sharp asymptotics on the supercritical supremum-norm edge

**Scope.** This is a partial result for [AIM 1016](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/1016-the-sharp-inradius-bound-for-superhomogeneous-dirichlet-frequencies.md). It concerns $`q=\infty`$ as $`p\downarrow N`$ from above, not $`p=N`$ as $`q\to\infty`$. It leaves the exact shape-optimized constant at fixed $`p>N`$ open.

## Result

Fix $`N\ge2`$. Put $`a=(p-N)/(p-1)`$, $`S=|\mathbb S^{N-1}|`$, and $`C(p)=C_{\rm opt}(N,p,\infty)`$, using the ordinary Euclidean inradius and the energy $`\int |\nabla u|^p`$. There is a dimension-only constant $`K_N<\infty`$ such that for $`N<p\le N+1`$,
```math
(1+K_N a)^{-(p-1)}
\le \frac{C(p)}{S a^{p-1}} \le 1.
```
In particular, the relative error in using $`S a^{p-1}`$ is $`O_N(p-N)`$, and
```math
\lim_{p\downarrow N}\frac{C(p)}{(p-N)^{N-1}}
=\frac{S}{(N-1)^{N-1}}.
```
For example, for $`N=2`$ the limit after division by $`p-2`$ is $`2\pi`$.

## Lower bound: separate the energy near the maximum from the exterior energy

By scaling, take $`R_\Omega=1`$. Fix $`u\in C_c^\infty(\Omega)\setminus\{0\}`$ and extend it by zero. Translate a point where $`|u|`$ is maximal to the origin and choose the sign so $`u(0)=\|u\|_\infty`$ (or a constant phase if complex-valued). A nearest boundary point is at distance $`d\le1`$. A supporting plane to the convex set at that point is also tangent to the ball $`B_d(0)\subset\Omega`$; its distance from the origin is therefore $`d`$. Rotate so that $`u=0`$ on $`\{x_N\ge1\}`$, which lies outside the half-space containing $`\Omega`$.

Write $`m(r)=S^{-1}\int_{\mathbb S^{N-1}}u(r\omega)\,d\omega`$, $`E_0=\int_{B_2}|\nabla u|^p`$ and $`E_1=\int_A|\nabla u|^p`$, where $`A=\{2<|x|<3\}`$. All balls in this argument are centered at the origin. The two energies are disjoint.

**Inner estimate.** Integrate the radial derivative from $`0`$ to $`2`$ and apply Hölder with the polar weight $`r^{N-1}`$. With $`p'=p/(p-1)`$, this gives
```math
|u(0)-m(2)|\le A_p E_0^{1/p},\qquad
A_p=S^{-1/p}\left(\int_0^2 r^{-(N-1)/(p-1)}\,dr\right)^{1/p'}
    =S^{-1/p}(2^a/a)^{1/p'}.
```

**Outer estimate.** The annulus $`A`$ is connected for $`N\ge2`$. The set $`Z=A\cap\{x_N>1\}`$ has positive volume depending only on $`N`$, and $`u=0`$ there. The ordinary $`L^1`$ Poincaré inequality on $`A`$, with mean $`u_A`$, yields
```math
\int_A|u|\le(1+|A|/|Z|)\int_A|u-u_A|
\le P_N\int_A|\nabla u|,
```
where the first inequality uses $`|Z||u_A|\le\int_A|u-u_A|`$. For each unit direction ω, integrate
```math
|u(2\omega)|\le |u(r\omega)|+\int_2^3|\nabla u(t\omega)|\,dt
```
over $`2<r<3`$ and over directions. Since $`r^{N-1}\ge 2^{N-1}`$ in the annulus, this gives $`|m(2)|\le D_N\int_A|\nabla u|`$, where $`D_N=(1+P_N)/(S2^{N-1})`$. Hence $`|m(2)|\le B_p E_1^{1/p}`$ with $`B_p=D_N|A|^{1/p'}`$. In particular, $`B_p^{p'}`$ stays bounded as $`p\downarrow N`$.

**Combine without double-counting.** Hölder on the two terms implies
```math
\|u\|_\infty\le (A_p^{p'}+B_p^{p'})^{1/p'}(E_0+E_1)^{1/p}.
```
Since $`E_0+E_1\le\int_\Omega|\nabla u|^p`$, it follows that
```math
\lambda_{p,\infty}(\Omega)\ge
S a^{p-1}\big(2^a+aS^{1/(p-1)}B_p^{p'}\big)^{-(p-1)}.
```
This bound is valid for every $`p>N`$, with $`R_\Omega=1`$. For $`N<p\le N+1`$, $`2^a\le1+a`$ by convexity on $`0\le a\le1`$, and the other coefficient of $`a`$ is bounded in terms of $`N`$ alone. The claimed lower bound survives the infimum over all convex domains.

## Matching upper bound

Take the unit ball and the radial trial function $`v(x)=1-|x|^a`$. Its maximum is $`1`$ and the energy is
```math
S a^p\int_0^1 r^{N-1+p(a-1)}\,dr
=S a^p\int_0^1 r^{a-1}\,dr=S a^{p-1}.
```
The continuous profile belongs to $`W^{1,p}_0(B_1)`$: its gradient is integrable to the (p)-th power by the displayed computation and its boundary trace is zero. Approximation by smooth compactly supported functions in $`W^{1,p}(B_1)`$ is also uniform by Morrey embedding for each fixed $`p>N`$. Thus it is admissible for the upper bound in the stated smooth-test-function formulation. Finally, $`(p-N)^{p-N}\to1`$, which converts the ratio bound into the stated limit.

## Relation to earlier results

- [Brasco's original question](https://mathematicalanalysis.unibo.it/article/view/8945) and the AIM formulation concern the sharp constant across a larger range. The repository's [existing manuscript](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/research/solutions/1016-inradius-critical-asymptotics/aim1016.tex) determines the different critical limit $`p=N, q\to\infty`$ and gives a supremum-norm lower bound for $`p\ge N+1`$.
- [Hynd–Larson–Lindgren, Corollary 5.5](https://arxiv.org/abs/2401.05781) treats the distance-weighted Hardy–Morrey problem and uses the supporting half-space comparison. The lower-bound argument above uses the same elementary geometry, but estimates the unweighted frequency with a sharp leading coefficient as $`p\downarrow N`$.
- [Brasco–Prinari–Sk, §1.3](https://arxiv.org/html/2309.06058#S1.SS3) discuss the critical decay order in the related whole-space Morrey problem and use the same standard radial profile. Here the coefficient and relative estimate are for the inradius-normalized unweighted frequency, uniformly over the bounded convex class.

AI assistance was used to develop, check and write the argument. This is an analytical proof for review, not a Lean verification or a claim to close the full problem.
