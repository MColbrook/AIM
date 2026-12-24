# AIM 1016: planar point capacity and the sharp endpoint expansion

**Scope.** This is a partial result for AIM 1016, at $`N=2`$, $`q=\infty`$, as $`p\downarrow2`$. It refines [#224](https://github.com/MColbrook/AIM/pull/224) in the plane, rather than repeating its leading-order estimate. It is distinct from the critical $`p=2,\ q\to\infty`$ result in #183.

Let $`\delta=p-2\in(0,1/8]`$, $`a=\delta/(p-1)`$, and $`B=2\pi a^{p-1}`$. For a bounded simply connected plane domain $`\Omega`$ and $`x\in\Omega`$, let $`F:\mathbb D\to\Omega`$ be a Riemann map with $`F(0)=x`$, and put $`b=|F'(0)|`$. Define
```math
\mathop{\mathrm{cap}}_p(x;\Omega)=\inf_{\substack{u\in C_c^\infty(\Omega;\mathbb R)\\u(x)=1}}\int_\Omega|\nabla u|^p.
```
Then $`\mathop{\mathrm{cap}}_p(x;\Omega)=B b^{-\delta}(1+O(\delta^3))`$, with an absolute constant independent of $`\Omega,x`$. Consequently, for the sharp convex constant $`C_{\rm opt}(p)`$ in AIM 1016 with $`q=\infty`$,
```math
\frac{C_{\rm opt}(p)}{B}
=1-\delta\log(4/\pi)+\tfrac12\delta^2\log^2(4/\pi)+O(\delta^3).
```

## 1. An angular cancellation estimate

Write $`h(z)=\log(|F'(z)|/b)`$. This is harmonic, vanishes at the origin, and has mean zero on every centered circle. Koebe's derivative distortion bound gives $`|h(re^{i\theta})|\le4\log(1/(1-r))`$ (use $`1+r\le1/(1-r)`$). Let $`M_t(r)`$ be the angular mean of $`\exp(th)`$. Jensen's inequality and $`|e^s-1-s|\le s^2 e^{|s|}/2`$ imply
```math
0\le M_t(r)-1 \le 8 t^2\log^2(1-r)(1-r)^{-1/2}\qquad (|t|\le1/8).
```
Multiplying by $`a r^{a-1}`$ and integrating shows that
```math
1\le a\int_0^1 r^{a-1}M_t(r)\,dr\le 1+K a t^2,
\qquad
K=8\int_0^1\frac{\log^2(1-r)}{r\sqrt{1-r}}\,dr<\infty .
```
The integrability at zero follows from $`\log(1-r)=O(r)`$; the exponent $`-1/2`$ leaves an integrable logarithmic singularity at one.

## 2. Matching bounds for the point energy

In disk coordinates $`v=u\circ F`$, the energy is $`\int_{\mathbb D}|\nabla v|^p|F'|^{-\delta}`$. Each ray has $`v(0)=1`$ and $`v=0`$ near its outer end. Hölder gives
```math
\int_0^1 |\partial_r v|^p r |F'|^{-\delta}\,dr\ \ge\
\left(\int_0^1 r^{a-1}|F'|^a\,dr\right)^{-(p-1)},
```
since $`a-1=-1/(p-1)`$. After angular integration, apply Jensen to the convex function $`s\mapsto s^{-(p-1)}`$. The mean of the inner integral is at most $`b^a(1+Ka^3)/a`$ by the previous estimate with $`t=a`$. This proves the lower bound $`B b^{-\delta}(1+Ka^3)^{-(p-1)}`$.

For the upper bound take $`v_\rho(r)=(1-(r/\rho)^a)_+`$ for $`0<\rho<1`$. Transporting it into $`\Omega`$ gives a continuous compactly supported $`W^{1,p}`$ function; the integrability at zero follows from $`p(a-1)+1=a-1>-1`$. Mollifying with small enough support radii converges in $`W^{1,p}`$ and uniformly, so dividing by the values at $`x`$ gives admissible tests with converging energies. The energy before mollification is
```math
2\pi a^p b^{-\delta}\rho^{-ap}\int_0^\rho r^{a-1}M_{-\delta}(r)\,dr .
```
Letting $`\rho\uparrow1`$ gives the upper bound $`B b^{-\delta}(1+Ka\delta^2)`$. Since $`a\le\delta`$, both relative errors are $`O(\delta^3)`$.

## 3. Inradius normalization and a bounded sharpness family

The supremum-norm energy $`\lambda_{p,\infty}(\Omega)`$ equals $`\inf_x\mathop{\mathrm{cap}}_p(x;\Omega)`$: any nonzero test can be normalized at a point of absolute maximum, and any test with value 1 at $`x`$ has supremum norm at least 1. Scaling to inradius 1 therefore makes $`C_{\rm opt}`$ the infimum of the point capacities over such bounded convex domains and their points.

Minda's convex-domain estimate (Corollary, equation (13), p. 68) gives $`b\le(4/\pi)\sin(\pi\,\mathrm{dist}(x,\partial\Omega)/2)\le4/\pi`$ for these domains. For the opposite bound consider the width-two strip and its disk map $`F_*(z)=(4/\pi)\mathop{\mathrm{artanh}}z`$. For $`L\ge1`$, $`F_*(r\mathbb D)`$ lies in the bounded rectangle $`Q_L=(-L,L)\times(-1,1)`$ when $`r=\tanh(\pi L/4)`$: $`|\Re\mathop{\mathrm{artanh}}z|\le\mathop{\mathrm{artanh}}|z|`$ by bounding the modulus of $`(1+z)/(1-z)`$ and its reciprocal. Conformal radii are monotone under inclusion by Schwarz's lemma. It follows that $`b_{Q_L}(0)\ge(4/\pi)r`$, and each rectangle has inradius 1. Applying the uniform upper bound at its center and taking $`L\to\infty`$ gives $`C_{\rm opt}\le B(4/\pi)^{-\delta}(1+Ka\delta^2)`$. Together the estimates give $`C_{\rm opt}/B=(4/\pi)^{-\delta}(1+O(\delta^3))`$, and expanding only this normalized quantity gives the displayed formula. The strip itself is not an admissible domain. This does not identify $`C_{\rm opt}`$ or an optimizer for fixed $`p>2`$.

## References and provenance

- [AIM problem 1016](https://github.com/MColbrook/AIM/blob/main/problems/1016-the-sharp-inradius-bound-for-superhomogeneous-dirichlet-frequencies.md); earlier supercritical leading order in [#224](https://github.com/MColbrook/AIM/pull/224).
- P. L. Duren, [*Univalent Functions*](https://link.springer.com/book/9780387907956), Springer, 1983 (Koebe distortion theorem).
- C. D. Minda, [*Lower bounds for the hyperbolic metric in convex regions*](https://doi.org/10.1216/RMJ-1983-13-1-61), Rocky Mountain J. Math. **13** (1983), 61–69.

AI assistance was used to develop, audit and write this analytical proof. It is submitted for review, not represented as independently reviewed or Lean-verified. No catalogue status change is proposed.
