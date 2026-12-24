# Circle-fiber equality for skew flat tori (AIM 1019)

This note gives a sufficient criterion for a skew flat torus with one extra frequency direction to retain exactly the sharp logarithmic Sobolev constant of a given base torus. Applied to the gap-one triangular base, it proves equality of the normalized constants on a family of genuinely skew three-dimensional tori. It does not determine the triangular constant numerically, classify all skew equality cases, or compare the global minima in dimensions two and three.

## 1. The fiber estimate

Use angles of period $`2\pi`$ and normalized Haar measure. For a positive definite frequency Gram matrix $`G`$, let $`E_G(f)=\int (\nabla f)^{\mathsf T}G\nabla f`$, and let $`\alpha(G)`$ be the infimum of $`E_G(f)/\mathop{\mathrm{Ent}}(f^2)`$ over real $`H^1`$ functions of positive entropy, in the convention of AIM 1019. Write
```math
G=\begin{pmatrix}B&b\\ b^{\mathsf T}&w\end{pmatrix},
\quad A=\alpha(B),\quad s=B^{-1}b,\quad H=w-b^{\mathsf T}B^{-1}b.
```
Here $`H>0`$ is the squared length of the perpendicular part of the last frequency vector, and $`B`$ is the base Gram matrix. The base constant is positive, for example by matrix comparison with the identity and the product circle inequality. Then
```math
\min(A,H/2)\le \alpha(G)\le A.
```
In particular, if $`H\ge 2A`$, then $`\alpha(G)=A`$. For $`H>2A`$, any equality function is independent of the last angle.

**Proof.** Write $`x`$ for the base angles and $`z`$ for the last angle. Completion of the square gives
```math
E_G(f)=\int |D f|_B^2+H\int |\partial_z f|^2,\qquad
Df=\nabla_x f+s\partial_z f,\qquad |v|_B^2=v^{\mathsf T}Bv.
```
For smooth real $`f`$, set $`g(x)^2=\int f(x,z)^2\,dz`$, where the angle measure is normalized. For $`g_\epsilon=(g^2+\epsilon^2)^{1/2}`$, periodicity gives
```math
g_\epsilon\nabla_xg_\epsilon=\int f Df\,dz,
\qquad \int f\partial_z f\,dz=\tfrac12\int\partial_z(f^2)\,dz=0.
```
Cauchy–Schwarz for $`|\cdot|_B`$ yields $`|\nabla g_\epsilon|_B^2\le\int |Df|_B^2\,dz`$. Applying the base inequality and passing to $`\epsilon\downarrow0`$ on its entropy side gives $`A\mathop{\mathrm{Ent}}_x(g^2)\le\int|Df|_B^2`$. The chain rule for entropy, with zero-mass fibers assigned entropy zero, says
```math
\mathop{\mathrm{Ent}}(f^2)
=\mathop{\mathrm{Ent}}_x(g^2)+\int \mathop{\mathrm{Ent}}_z(f(x,\cdot)^2)\,dx.
```
The sharp circle inequality [1] bounds the last integral by $`2\int|\partial_z f|^2`$. With $`C=\min(A,H/2)`$ we get
```math
E_G(f)-C\mathop{\mathrm{Ent}}(f^2)\ \ge\ (H-2C)\int|\partial_z f|^2 .
```
This extends to real $`H^1`$ by smooth approximation: both energy terms converge strongly, and entropy is lower semicontinuous by Fatou on a subsequence converging almost everywhere (the mass term converges and $`t\log t\ge-1/e`$). For the upper bound, pull back a minimizing sequence of base functions that do not depend on $`z`$. Both their energy and entropy are unchanged. If $`H>2A`$, the displayed remainder forces $`\partial_z f=0`$ for any equality function. No existence of a minimizing function is needed. The entropy decomposition is the usual conditional-entropy step [2]; here the constant off-diagonal derivative cancels in the marginal by periodicity.

## 2. A gap-one family with a 30-degree tilt

Take unit frequency vectors $`a=(1,0)`$, $`b_0=(1/2,\sqrt3/2)`$ in the base plane and let $`p=(a+b_0)/3`$ be the centroid of the triangle with vertices $`0,a,b_0`$. In the third direction use
```math
v(t)=\big(t p,\sqrt{(4-t^2)/3}\big),\qquad 0\le t\le1.
```
Its length is $`2/\sqrt3`$ throughout and the squared height is $`H=(4-t^2)/3\ge 1`$. This base is the frequency lattice in [3], after reflecting one basis coordinate to change the sign of the off-diagonal entry. The merged upper bound $`A\le1296/2669<1/2`$ gives $`H>2A`$. The gap stays one: planar frequencies have minimum nonzero squared length one, while any nonzero coefficient of $`v(t)`$ gives squared vertical length at least one. Consequently $`\alpha/\lambda=A`$ along this entire family, and equality functions (if nonconstant ones occur) use only the base angles.

At $`t=1`$ the vector tilts $`30^\circ`$ from vertical, because its horizontal length is $`1/\sqrt3`$. The shapes are not just reparametrizations: the frequency Gram determinant is $`(4-t^2)/4`$ and the gap stays one. In fact for $`t>0`$ they cannot be orthogonal products with a circle. The only unit frequencies are the six planar ones: if an out-of-plane unit frequency existed, one would need $`t=1`$, third coefficient $`\pm1`$, and a planar lattice vector canceling $`\pm p`$, which is impossible. In a product, a unit vector in the circle factor would be perpendicular to all other unit directions, whereas none of the three planar unit directions has this property. Thus the product's plane would be the span of $`a,b_0`$. The projection of $`v(t)`$ onto that plane would then belong to its frequency lattice, which $`t p`$ does not.

For another explicit application, put the last vector's total length at one and give it planar projection $`(1/7,1/(7\sqrt3))`$. Then $`H=143/147>2(1296/2669)`$, with margin exactly $`643/392343`$. The planar projection has norm less than $`1/2`$, so no planar lattice shift reduces its norm; the two layers with last coefficient $`\pm1`$ have shortest squared length one, and larger coefficients give squared length at least $`4H>1`$. Again the gap is one and the exact ratio is $`A`$.

## References and scope

1. M. Émery and J. E. Yukich, [A simple proof of the logarithmic Sobolev inequality on the circle](https://www.numdam.org/item/SPS_1987__21__173_0/), 1987. In the period-$`2\pi`$ convention used here the sharp circle ratio is $`1/2`$.
2. N. Grunewald, F. Otto, C. Villani and M. G. Westdickenberg, [A two-scale approach to logarithmic Sobolev inequalities and the hydrodynamic limit](https://www.numdam.org/articles/10.1214/07-AIHP200/), 2009. Background on marginal and conditional entropies, not a priority claim for this particular application.
3. M. J. Colbrook, [A flat torus with logarithmic Sobolev constant below half its spectral gap](../aim1019.tex), including the merged triangular trial calculation. See the [upstream audit](../../../solution_reviews/2026-11-03-spectral-batch/1019-review.md) for the normalization.

This is an AI-assisted analytical contribution for review, not a Lean formalization or a proposed catalogue-status change.
