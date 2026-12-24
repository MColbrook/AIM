# AIM 816 · Infinitely many fourfold nearest-point components

[Issue #228](https://github.com/MColbrook/AIM/issues/228) credits Albert Howard's AI-assisted four-site construction. No attachment was available on the public issue at review time. The proof below is an independently derived AI counterexample to the [exact AIM target](../../../problems/816-do-nearest-point-strata-of-finitely-many-convex-sites-have-finitely-many-components.md).

For $`0\le t\le1`$, put $`a(t)=2+t^2`$ and
```math
b(t)=a(t)+\frac{1}{128}f(t),\qquad
f(t)=
\begin{cases}
t^6\sin^2(\pi/t),&t>0,\\
0,&t=0.
\end{cases}
```
The first and second derivatives of the perturbation extend continuously by zero at the left endpoint. In fact
```math
f''(t)=30t^4\sin^2(\pi/t)-10\pi t^3\sin(2\pi/t)+2\pi^2t^2\cos(2\pi/t).
```
Thus $`|f''|<102`$ on the interval, and both $`a,b`$ are strictly convex and lie strictly between one and four. In coordinates $`(t,y,z)`$ define four sites by
```math
\begin{aligned}
A_+&=\{(t,y,z):0\le t\le1,\ a(t)\le y\le4,\ |z|\le1/2\},\\
B_+&=\{(t,y,z):0\le t\le1,\ b(t)\le z\le4,\ |y|\le1/2\},\\
A_-&=\{(t,-y,z):(t,y,z)\in A_+\},\\
B_-&=\{(t,y,-z):(t,y,z)\in B_+\}.
\end{aligned}
```
They are pairwise disjoint compact convex sets with nonempty interiors. Since each site has a unique projection, a fourfold nearest-point tie requires equal distances to all four sites.

If $`y>0`$, reflecting the nearest point in $`A_-`$ across $`y=0`$ gives a point of $`A_+`$ strictly closer to $`(x,y,z)`$. The difference of the squared distances is $`4y|y'|>0`$ where $`y'`$ is the nearest point's second coordinate. The same argument for the other sign and then for $`B_+,B_-`$ implies that a fourfold tie lies on the $`x`$-axis.

At $`(x,0,0)`$, the squared distances to the two pairs are the minima over $`[0,1]`$ of $`(x-t)^2+a(t)^2`$ and $`(x-t)^2+b(t)^2`$. These minima are equal exactly when the unique minimizing $`t=t_x`$ for the first function satisfies $`f(t_x)=0`$. Indeed the second function dominates the first pointwise, and equality of minima implies equality at a common minimizer. The first function is strictly convex in $`t`$, and its first-order condition gives $`x=5t_x+2t_x^3`$ in the interior. This function of $`t_x`$ is strictly increasing, with endpoint values zero and seven. The optimizer is zero for $`x\le0`$ and one for $`x\ge7`$.

The zero set of $`f`$ is $`\{0\}\cup\{1/n:n\ge1\}`$. Consequently
```math
X_4=
\left((-\infty,0]\ \cup\ \{5/n+2/n^3:n\ge2\}\ \cup\ [7,\infty)\right)\times\{(0,0)\}.
```
The infinitely many displayed points between zero and seven are isolated connected components of $`X_4`$.

Reviewed 2026-12-24.
