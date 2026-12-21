# Fixed-exponent triangles and the strip (AIM 1016, dimension two)

Let $`1<p<q`$ be in the admissible planar range of AIM 1016 (allowing $`q=\infty`$ for $`p>2`$), and set $`\beta=p-2+2p/q>0`$. Write $`\lambda(\Omega)=\lambda_{p,q}(\Omega)`$, $`S=\mathbb R\times(0,2)`$ and $`s=\lambda(S)>0`$, taking the same compactly supported test-function definition on $`S`$. Domain inclusion reverses the inequality for $`\lambda`$, and $`\lambda(r\Omega)=r^{-\beta}\lambda(\Omega)`$. All bounded shapes below are normalized to inradius one.

The planar convex infimum equals the infimum over triangles; the latter may be attained or may be approached by triangles tending to the strip. The fixed-exponent quantitative conclusions are:

- If $`L`$ is the longest side of a triangle $`T`$, then for all sufficiently large $`L`$,
```math
(1-2/L)^\beta\ \leq\ \lambda(T)/s\ \leq\ 1+C_{p,q}\log(L)/L.
```
- If $`\lambda(T)\le (1-\varepsilon)s`$, $`0<\varepsilon<1`$, set $`d=(1-\varepsilon)^{-1/\beta}-1`$. Then $`d\leq1/2`$ and $`L\leq (1+d)/(d\sqrt{1-d^2})`$. In particular a five-percent improvement for $`p=4,q=\infty`$ requires $`L<40`$.
- If the convex infimum is strictly below $`s`$, it is attained. Any bounded convex minimizer, including a possible minimizer with value $`s`$, is a triangle. A rational shape-cover estimate below reduces a fixed-accuracy comparison to finitely many parameter cells, but does not certify their energies.

## 1. Comparisons with strips

Put the longest side on $`[0,L]\times\{0\}`$, let the apex be $`(x,h)`$, and let the other two lengths be $`b,c`$. The angles adjacent to the longest side are acute. Area equals semiperimeter by the unit inradius, so
```math
h=1+(b+c)/L,\qquad 2\le h\le3.
```
Bounding each side length by its horizontal projection plus $`h`$ gives $`b+c\le L+2h`$, hence $`h\le 2/(1-2/L)`$ for $`L>2`$. Strip containment thus proves $`\lambda(T)\ge (2/h)^\beta s\ge(1-2/L)^\beta s`$.

For the upper bound, fix a nonnegative normalized extremal $`u`$ on $`S`$. The strip is Steiner symmetric with positive Poincaré constant (use vertical slices). Existence and exponential pointwise decay for the stated $`p,q`$ are supplied by Brasco–Briani–Prinari [2, Theorems 5.1, 5.2, 7.7]. In particular $`|u(x,y)|\le C e^{-a|x|}`$ for some $`a>0`$. Use a longitudinal cutoff $`\chi_R=1`$ for $`|x|\le R`$, zero for $`|x|\ge R+1`$, with derivative bounded by 2. Weighted convexity gives
```math
\int|\nabla(\chi_Ru)|^p \le (1+\eta)s+C_p\eta^{1-p}\int_{\{R<|x|<R+1\}}u^p
```
for $`0<\eta\le1`$; this follows from the convexity bound for $`|V+W|^p`$ with weights $`(1+\eta)^{-1/(p-1)}`$ and its complement. Taking $`\eta=e^{-aR}`$ gives $`s+O(e^{-aR})`$. For finite $`q`$ the removed mass is $`O(e^{-qaR})`$; for $`q=\infty`$ a maximum lies inside the unchanged region for large $`R`$ (continuity and decay). Consequently the cutoff quotient on the width-two, length-$`2(R+1)`$ rectangle is at most $`s(1+O(e^{-aR}))`$. The cutoff product has zero trace and is admissible by density, including in $`L^\infty`$ by the supercritical embedding in the endpoint case.

Horizontal sections of $`T`$ are nested, and the section at height $`h_0`$ has length $`L(1-h_0/h)`$. If $`h_0=2(1-2(R+1)/L)>0`$, this gives an open inscribed rectangle of height $`h_0`$ and length at least $`2(R+1)`$. Dilation of the cutoff rectangle by $`h_0/2`$ and translation give an admissible trial with quotient at most $`s(2/h_0)^\beta(1+O(e^{-aR}))`$. Use $`R=(\log L)/a`$. The rate constants depend on the fixed exponents, not on the triangle.

## 2. Enclosure and attainment

The classical enclosing geometry is that a planar convex body admits a circumscribed strip or triangle of the same inradius [1]. One way to obtain it is to use outward normals to supports tangent to a maximal unit disk. Their convex hull contains zero: otherwise a direction having strictly negative pairing with every active unit normal allows a small displacement of the disk center and an increase in radius, using compactness of the sphere and slack away from the active normals. At most three such normals suffice. Either two are opposite and give a width-two strip, or three positively balance with zero in the interior of their convex hull, giving a bounded triangle. The positive balance of tangent normals excludes any larger disk in the enclosure. Thus enclosure gives $`C_{\mathrm{opt}}\ge\min(s,\inf_T\lambda(T))`$; the reverse inequality follows from admissible triangles and exhaustion by inradius-one rectangles. Long inradius-one triangles exist (for example balanced ones with base $`L`$ and height $`2+8/(L^2-4)`$ for sufficiently large $`L`$); the comparison in Section 1 gives $`\inf_T\lambda(T)\le s`$.

If the infimum is strictly below $`s`$, a minimizing sequence of triangles has bounded $`L`$ by Section 1. After alignment and passage to a subsequence its vertices converge; the inradius-one area $`Lh/2`$ does not tend to zero (a unit disk fits). Thus the affine maps from the limiting triangle converge to the identity, their Jacobian and gradient factors give continuity of $`\lambda`$ (also for $`q=\infty`$), and the limiting triangle of inradius one attains the infimum.

For the claim on all bounded convex minimizers, a nonnegative normalized minimizer on such a domain exists by the bounded subcritical embedding, or Morrey compactness when $`q=\infty`$. If the domain is a proper subset of its enclosing open triangle or strip, the complement contains an open subset of the enclosure: a full-dimensional open convex set is the interior of its closure. Equality in the domain-inclusion comparison would make its zero extension a nonnegative extremal on the larger domain. At finite $`q`$ the Euler equation and the strong minimum principle exclude this open zero set. At $`q=\infty`$, choose a point of maximum and use the Euler equation for point capacity (or Appendix A of [2]): the extended extremal minimizes energy at fixed value at that point, hence is $`p`$-harmonic outside it. The larger planar domain minus that point is connected and the same principle excludes an open zero set. For a convex global minimizer equality in the comparison is forced: an enclosing triangle is admissible and $`s\ge C_{\mathrm{opt}}`$. Therefore the minimizer must be the enclosing triangle itself.

## 3. A sharper length cutoff

Because $`b,c\le L`$, the apex foot $`x`$ lies in $`[L-\sqrt{L^2-h^2},\sqrt{L^2-h^2}]`$, so $`h\le\sqrt3 L/2`$. Put $`u=\sin(\tfrac12\arcsin(h/L))\in(0,1/2]`$. The sum of the two side lengths is a convex function of $`x`$. At either endpoint of its feasible interval the sum equals $`L+\sqrt{2L(L-\sqrt{L^2-h^2})}=L+2Lu`$. It follows that $`h\le 2+2u`$. A relative $`\varepsilon`$ improvement gives $`h\ge2(1-\varepsilon)^{-1/\beta}=2+2d`$ from the strip lower bound. Thus $`d\le u\le 1/2`$, and
```math
L=\frac{h}{2u\sqrt{1-u^2}}\le F(u)\le F(d), \qquad
F(u)=\frac{1+u}{u\sqrt{1-u^2}}.
```
Indeed $`(\log F^2)'=2/(1-u^2)-2/u<0`$ on $`(0,1/2]`$. At $`p=4,q=\infty,\varepsilon=1/20`$, $`\beta=2`$ and $`d=\sqrt{20/19}-1>259/10000`$, since $`19\cdot10259^2=1999694539<2000000000`$. Also $`F(259/10000)<40`$ by squaring and comparing $`10524708100000000<10725760223102400`$.

## 4. Rational shape cover

The two segments from the unit incircle's touch point on the longest side to its endpoints have lengths $`a,b`$; let $`c`$ be the equal tangent length from the apex. Then Heron's formula gives $`abc=a+b+c`$. With $`w=ab-1`$ the base length and the apex are
```math
L=a+b,\qquad c=(a+b)/w,\qquad x=a+(a-b)/w,\qquad h=2+2/w.
```
Conversely these arise from the side lengths $`a+b,a+c,b+c`$, which satisfy strict triangle inequalities and give unit inradius. The feasible region is $`a,b>0`$, $`w>0`$, $`c\le\min(a,b)`$. Its last two comparisons are $`a^2b\ge2a+b`$, $`ab^2\ge a+2b`$; in particular $`a,b>1`$, and adding $`a(w-1)\ge b`$ and $`b(w-1)\ge a`$ gives $`w\ge2`$. Both inequality slacks are increasing in both variables there, so rounding upward to a rational mesh of spacing $`\delta`$ preserves feasibility and increases $`L`$ by at most $`2\delta`$.

For two feasible pairs within $`\delta<1/6`$ coordinatewise, the segment between them keeps $`a,b\ge1`$, $`ab\ge3`$ by log-concavity of the product on the positive orthant. The formulas above give $`|\Delta L|\le2\delta,\ |\Delta h|\le3\delta,\ |\Delta x|\le17\delta/4`$. In fact $`w\ge2ab/3`$, $`(a+b)/(ab)\le2`$, and $`|a^2-b^2|/(a^2b^2)\le1`$ bound the sums of absolute partial derivatives by 3 for $`h`$ and $`1+2/w+9/4\le17/4`$ for $`x`$. The affine map sending the base of $`T`$ to that of $`T'`$ and apex to apex has diagonal entries $`L'/L,h'/h`$ and upper off-diagonal entry $`(x'-(L'/L)x)/h`$. The entrywise sum of deviations from the identity is at most $`45\delta/8<6\delta`$, using $`L,h\ge2`$ and $`0\le x\le L`$. All singular values are in $`[1-6\delta,1+6\delta]`$. The affine image quotient has Jacobian factor $`|\det|^{1-p/q}`$ and inverse-gradient stretch bounded by the reciprocals of these singular values. Taking infima gives
```math
\frac{(1-6\delta)^{2(1-p/q)}}{(1+6\delta)^p}
\le \frac{\lambda(T')}{\lambda(T)}
\le \frac{(1+6\delta)^{2(1-p/q)}}{(1-6\delta)^p}.
```
At $`p=4,q=\infty,\delta=1/10000`$ these factors lie strictly between $`0.9963`$ and $`1.0037`$ by integer comparison with $`4997/5000`$ and $`5003/5000`$. Together with a longest-side limit this is a finite shape coverage bound, not an energy computation. To exclude an improvement one would still need certified lower bounds for the cell energies and a strip upper bound; an upper trial value alone cannot do this.

## References and scope

1. T. Carroll, [Old and new on the Bass note](https://www.irishmathsoc.org/bull47/S4701.pdf#page=21), §6, p. 61 (same-inradius strip or triangle, credited to Szegő); I. Lucardesi and D. Zucco, [Three quantitative versions of the Pál inequality](https://arxiv.org/abs/2405.18294), Lemma 2.1 and §3.
2. L. Brasco, L. Briani and F. Prinari, [Extremals for Poincaré–Sobolev sharp constants in Steiner symmetric sets](https://arxiv.org/abs/2505.11084), §§5, 7 and Appendix A (strip extremals, decay and the supremum-norm endpoint).
3. [AIM 1016](../../../../problems/1016-the-sharp-inradius-bound-for-superhomogeneous-dirichlet-frequencies.md), original statement and references.

These are fixed-parameter planar comparisons, not a determination of the sharp constant or a claim that the strip is optimal. The geometric enclosure is classical. This AI-assisted proof was algebraically and analytically checked by AI; it is not human-reviewed or Lean-verified. No catalogue-status change is proposed.
