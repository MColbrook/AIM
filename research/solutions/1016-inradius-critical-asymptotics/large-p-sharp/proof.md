# AIM 1016: the sharp large-$`p`$ coefficient at $`q=\infty`$

This is a partial result for [AIM 1016](../../../../problems/1016-the-sharp-inradius-bound-for-superhomogeneous-dirichlet-frequencies.md), with $`N\ge2`$ fixed. Put $`m=N-1`$, $`J_N=(4/e)^{m/2}`$. Then

```math
\lim_{p\to\infty}p^{m/2} C_{\mathrm{opt}}(N,p,\infty)=2J_N.
```

Moreover, if a fixed bounded convex polytope of inradius one has $`k`$ distinct contact facets at an incenter and their outward unit normals sum to zero, then $`p^{m/2}\lambda_{p,\infty}(\Omega)\to kJ_N`$. In dimension two this gives factors $`2,3,4`$ times $`2/\sqrt e`$ for a $`4\times2`$ rectangle, an inradius-one equilateral triangle, and a $`2\times2`$ square, respectively. The fixed rectangle realizes the sharp leading coefficient; no claim is made about an optimizer or the exact value at fixed $`p`$.

The normalization below is the one in the problem: inradius one, with $`\lambda_{p,\infty}`$ the infimum of $`\int |\nabla f|^p`$ over smooth compactly supported real tests of supremum norm one. For context, [Colbrook's (S2) and (S3)](../aim1016.tex) give an explicit lower bound and the balanced support-plane setup. The large-$`p`$ coefficient from (S2) alone is $`2e^{-m}(2\pi)^{m/2}`$. [Brasco's original question](https://mathematicalanalysis.unibo.it/article/view/8945) concerns the sharp constant, and [Brasco–Prinari–Zagati, Corollary 6.1](https://arxiv.org/pdf/2301.13026#page=33) determines the $`p`$-th root limit on each fixed domain, not the prefactor.

## 1. Lower estimate from one contact plane

Extend the test by zero and let $`x_*`$ be a point where it is 1, changing its sign if needed. A supporting plane with unit outer normal $`n`$ is at distance $`a>0`$ from $`x_*`$. Identify $`n^\perp`$ with $`\mathbb R^m`$. Fix $`M>0`$ and a smooth profile $`w`$ on $`[0,1]`$, with $`w(0)=0`$, $`w(t)>0`$ for $`t>0`$, and $`w(t)`$ comparable to $`t`$. Use the fan
```math
x(t,\xi)=x_*+a\bigl(tn+p^{-1/2}w(t)\xi\bigr),\qquad
0<t<1,\quad |\xi|<M.
```
The rays need not be straight. The Jacobian is $`a^N p^{-m/2}w^m`$ (the normal coordinate determines $`t`$), and the speed is $`a(1+w'^2|\xi|^2/p)^{1/2}`$. Each curve starts at 1 and ends at zero for the extended test, even if it exits the domain earlier. Weighted Hölder along the curve, then integration in $`\xi`$, gives the energy on this fan at least $`a^{N-p}p^{-m/2}J_p(w,M)`$, with
```math
J_p(w,M)=\int_{|\xi|<M}
 \left[\int_0^1 w(t)^{-m/(p-1)}
       (1+w'(t)^2|\xi|^2/p)^{p/(2(p-1))}\,dt\right]^{1-p}d\xi .
```
For fixed $`\xi`$, write the inner integral as $`\int e^{z_p/(p-1)}`$, where $`z_p=-m\log w+(p/2)\log(1+w'^2|\xi|^2/p)`$. Subtract 1 and multiply by $`p-1`$; the mean value theorem bounds the resulting integrand by a constant times $`(1+|\log t|)t^{-1/2}`$ for large $`p`$. Dominated convergence and the logarithm expansion give pointwise convergence of the outer integrand to $`\exp(m\int_0^1\log w-|\xi|^2\int_0^1w'^2/2)`$. Fatou and then $`M\to\infty`$ give the coefficient per fan
```math
J(w)=(2\pi)^{m/2}
       \frac{\exp(m\int_0^1\log w)}{(\int_0^1w'^2)^{m/2}} .
```

## 2. Enough fans, uniformly over convex shapes

At an incenter, taken as 0, there are at most $`N+1`$ unit contact normals $`n_i`$ with nonnegative weights of sum one and weighted sum zero, as in (S3). Indeed the support function $`h(n)`$ on the unit sphere satisfies $`h\ge1`$ and the unit contact normals have $`h=1`$. If their convex hull did not contain zero, strict separation gives a direction that increases all contact distances at once; compactness and continuity keep a positive margin away from those normals, contradicting maximality of the unit ball. Use Carathéodory's theorem. The contact distances $`a_i=1-n_i\cdot x_*`$ therefore have weighted average one.

For the universal lower limit take a sequence $`p_j\to\infty`$ realizing the liminf and select nearly infimizing domains and tests with additive error $`o(p_j^{-m/2})`$. The number of normals can be held fixed along a subsequence; pass to a subsequence where normals and weights all converge. Group by identical limiting normals. For each group $`g`$ let $`W_{g,j}`$ be its total weight and use the plane of smallest distance $`a_{g,j}`$. The selected fans of distinct groups are disjoint for large $`j`$: their angular deviations from the selected normals have tangent bounded by $`M\sup(w(t)/t)/\sqrt{p_j}`$, whereas the limiting directions are separated. In the limit each group has weight at most $`1/2`$, by balance and the triangle inequality on the vectors from the other groups. The weighted average of $`a_{g,j}`$ is at most one. Convexity and monotone decrease of $`a^{N-p_j}`$ therefore give
```math
\sum_g a_{g,j}^{N-p_j}\ge
  \frac{\sum_g W_{g,j}a_{g,j}^{N-p_j}}{\max_g W_{g,j}}
  \ge \frac{1}{\max_g W_{g,j}} .
```
Together with zero extension, this proves the universal lower coefficient $`2J(w)`$ after the aperture limit. On a fixed polytope with $`k`$ distinct equal-weight contact normals, take all $`k`$ fans, already separated for large $`p`$; the unweighted sum is at least $`k`$ by Jensen. This gives $`kJ(w)`$ there.

## 3. An upper test for a single contact

Choose a smooth positive increasing $`V`$ on $`[0,1]`$, with $`V'(1)=0`$, $`V'>0`$ on $`[0,1)`$, and $`K=-V''/V>0`$ everywhere. Write $`B=V'/V`$ and $`b=B/(1-t)`$ with its smooth limit $`b(1)=K(1)`$. Let $`A(0)=0`$ and $`A'=-(m/2)(\log K-\int_0^1\log K)`$; thus $`A(1)=0`$. For $`r=|x|\le r_0`$, $`0\le t\le1`$, set
```math
F_p(x,t)=(1-t+A(t)/p)\exp(-b(t)r^2/2).
```
For large $`p`$ the axial prefactor is decreasing from 1 to 0, hence this trial is nonnegative and at most 1. With $`x=\xi/\sqrt p`$,
```math
p\log|\nabla F_p(\xi/\sqrt p,t)|\longrightarrow -A'(t)-K(t)|\xi|^2/2.
```
In fact the squared gradient at $`1/p=0`$ has constant term 1 and $`r^2`$ coefficient $`-b+(1-t)b'+B^2=B'+B^2=-K`$. The squared gradient on axis is $`(1-A'/p)^2`$. The uniform expansion in $`r^2`$ and $`1/p`$ gives $`\log|\nabla F_p|\le C/p-\kappa r^2`$ for a sufficiently small fixed $`r_0`$, with $`\kappa>0`$. The rescaled energy of this positive half-tube tends, by Gaussian dominated convergence, to $`(2\pi)^{m/2}\exp(-(m/2)\int_0^1\log K)`$; the choice of $`A'`$ makes the integral of $`e^{-A'}K^{-m/2}`$ equal to $`\exp(-(m/2)\int_0^1\log K)`$.

For a transverse cutoff, first reflect the half-tube at $`t=0`$, giving the side trace $`g_p(y)=F_p(r_0,|y|)`$ for $`|y|\le1`$. The gradient bound at the side gives a Lipschitz bound $`L<1`$ for this trace, independent of sufficiently large $`p`$; in particular $`g_p(y)\le L(1-|y|)`$. For $`r\ge r_0`$ extend by
```math
\max\left(0,\ \sup_{s\in[-1,1]}
     [g_p(s)-L\sqrt{(r-r_0)^2+(y-s)^2}]\right).
```
It matches the trace, vanishes at $`y=\pm1`$, vanishes for $`r\ge r_0+1/L`$, and has gradient norm at most $`L`$ almost everywhere outside the tube. These facts follow from the trace bound and the Lipschitz property of the distance in $`(r,y)`$, with $`x\mapsto |x|`$ 1-Lipschitz. Retain the upper half on $`0\le t\le1`$. On $`-2\le t<0`$ use this same upper half at $`-t/2`$, and put it equal to zero for $`t\le-2`$. This matches at $`t=0`$ and $`-2`$. In the stretched tube the vertical derivative is at most $`(1+O(p^{-1})+O(r_0^2))/2`$ in magnitude and the horizontal derivative is $`O(r_0)`$; outside the tube stretching does not increase $`L`$. Reduce $`r_0`$ if necessary, fixing it before taking $`p`$ large. The entire stretched half consequently has negligible rescaled energy. We have obtained a nonnegative Lipschitz branch, equal to 1 at the origin and zero on the unit-distance outward plane, whose rescaled energy up to that plane tends to the single half-tube coefficient.

For a fixed polytope as in the result, rotate one branch toward each contact facet. For each noncontact facet at distance $`d>1`$ with outward unit normal $`n`$, use $`\max(0,1-(n\cdot X)_+/d)`$ on the polytope, with $`X`$ measured from the incenter. Take the pointwise minimum of all branches. It is 1 at the incenter and vanishes on the entire boundary. Its almost-everywhere gradient is the gradient of an active branch (at differentiability points the minimum and any touching differentiable branch have the same derivative). The energy is bounded by the sum of the contact branch energies and $`|\Omega|\sum_{\rm noncontact}d^{-p}`$. For each fixed $`p`$, extend by zero, dilate the support inward about the incenter by a factor tending to one, and mollify there. This approximates both the energy and the supremum norm by admissible smooth tests. Thus the fixed polytope has upper coefficient at most $`k(2\pi)^{m/2}\exp(-(m/2)\int_0^1\log K)`$.

## 4. Matching the profiles and the geometric examples

Let $`U`$ increase from 0 to 1 via
```math
t=\int_0^{U(t)}\frac{du}{\sqrt{-\pi\log u}}.
```
The integral at 1 is 1. The change of variable $`s=-\log u`$ gives $`\int_0^1\log U=-1/2`$; also $`U'^2=-\pi\log U`$, so $`\int_0^1U'^2=\pi/2`$. On $`0<t<1`$ one has $`U''=-(\pi/2)/U`$. The endpoint at 1 is smooth: the derivative tends to zero and the regular second-order ODE with data $`U(1)=1,U'(1)=0`$ extends the profile there.

In the lower estimate use $`w(t)=U(\varepsilon+(1-\varepsilon)t)-U(\varepsilon)`$. It is comparable to $`t`$ for each fixed $`\varepsilon>0`$; concavity gives $`w(t)\ge (1-U(\varepsilon))t`$. Dominated convergence for $`\log w`$, and the exact identity $`\int w'^2=(1-\varepsilon)\int_\varepsilon^1 U'^2`$, give $`J(w)\to J_N`$ as $`\varepsilon\downarrow0`$. In the upper estimate choose $`V(t)=U(\varepsilon+(1-\varepsilon)t)`$. Here $`K=(1-\varepsilon)^2(\pi/2)/V^2`$, so $`\int\log K\to \log(\pi/2)+1`$ and its single-branch coefficient also tends to $`J_N`$. In both cases $`\varepsilon`$ is removed only after $`p\to\infty`$.

The fixed polytope formula follows. For the universal upper bound use the fixed box $`(-2,2)^{N-1}\times(-1,1)`$, whose only two contact faces at 0 have opposite normals. This matches the universal lower bound in §2. In the plane the equilateral triangle has three normals at $`120^\circ`$; the square has two opposite pairs. All three planar shapes have inradius one and the stated coefficients follow.

**Provenance.** Target: AIM 1016 at base commit b2ec0fac559f532fc0ed04fce81deea0ce07c68b. This is an AI-assisted analytical proof with checks of the derivation, not a human review or a Lean verification. It does not change the problem status.
