# AIM 1019: the triangular torus uniquely minimizes the planar log-Sobolev ratio

**Scope.** This answers a shape-optimization question within AIM 1019: among two-dimensional flat tori the ratio $`\alpha/\lambda`$ is minimized uniquely up to similarity by the triangular torus. It does not determine the value of that minimum or classify the sharp constants of arbitrary lattices. The proof uses Colbrook's strict triangular bound in merged PR #183, not the numerical improvement in open PR #223. Repository base: b2ec0fac559f532fc0ed04fce81deea0ce07c68b.

## 1. A common coordinate system

Use AIM's conventions $`\alpha=\inf_{H(f)>0} E(f)/H(f)`$ for real $`H^1`$ functions, where $`H(f)=\mathop{\mathrm{Ent}}_{\mu}(f^2)`$, $`\mu`$ is volume normalized to probability, and $`\lambda`$ is the first positive Laplace eigenvalue.

Let $`L=\{k:k\cdot v\in2\pi\mathbb Z\text{ for every period }v\}`$ be the frequency lattice. A shortest nonzero $`a\in L`$ is primitive and extends to an integer basis $`(a,b)`$. Subtract a multiple of $`a`$ from $`b`$ and change the sign of $`b`$ as needed, so $`-|a|^2/2\le a\cdot b\le0`$; shortestness gives $`|b|\ge |a|`$. The coordinates $`x=a\cdot z,\ y=b\cdot z`$ modulo $`2\pi`$ identify the physical torus with the angular product torus. Its probability measure becomes $`dx\,dy/(2\pi)^2`$, and its energy becomes the gradient quadratic form of the Gram matrix of $`a,b`$. Its eigenvalues are $`|ma+nb|^2`$ for integer $`m,n`$.

Divide the Gram matrix by $`|a|^2`$. This divides both $`\alpha`$ and $`\lambda`$ by the same number and leaves the entropy unchanged. We obtain
```math
G=\begin{pmatrix}1&-c\\-c&1+d\end{pmatrix},\qquad
0\le c\le\tfrac12,\quad d\ge0,\quad \lambda(G)=1.
```
Conversely these parameters do have gap one: if $`|n|\ge2`$, completing the square gives at least $`(1+d-c^2)n^2\ge3`$; if $`|n|=1`$, the nearest integer to $`cn`$ can be taken to be zero, giving $`1+d`$; if $`n=0`$, the least positive weight is one. All energies below use the same space of test functions and the same entropy.

## 2. One inequality for all shapes

Let $`C=G(1/2,0)`$, $`I`$ be the identity, $`K=\left(\begin{smallmatrix}1&-1\\-1&2\end{smallmatrix}\right)`$, and $`e_2=(0,1)^{\mathsf T}`$. Let $`A=\alpha(C)`$. Colbrook proved $`A\le1296/2669<1/2`$ for this exact metric. The sharp circle inequality and product tensorization give $`\alpha(I)=1/2`$. The substitution $`v(x,y)=f(x,y-x)`$ is an invertible integer shear preserving the probability measure. By the chain rule $`E_I(v)=E_K(f)`$ and $`H(v)=H(f)`$, so $`\alpha(K)=1/2`$ too.

Set $`t=\min(c,d)`$. Direct multiplication gives
```math
G=(1-2c+t)I+2(c-t)C+tK+(d-t)e_2e_2^{\mathsf T}.
```
The first three coefficients are nonnegative and sum to one. For every $`f`$ with positive entropy, apply the corresponding inequalities for $`I,C,K`$ and drop the nonnegative $`e_2e_2^{\mathsf T}`$ contribution. Taking the infimum yields
```math
\frac{\alpha(G)}{\lambda(G)}
\ \ge\ A+\bigl[1-2c+2\min(c,d)\bigr]\, (1/2-A).
```
No attainment of a function-space infimum is required. The bracket vanishes only at $`c=1/2,d=0`$. That Gram matrix is triangular, and its inverse, after a sign change of one basis vector and a scalar rescaling, is triangular too. Thus the physical period lattice has the same similarity type. This proves uniqueness up to similarity. If desired, the increment has the explicit lower bound $`[1-2c+2\min(c,d)]\,77/5338`$.

As an immediate corollary, when $`d\ge c`$ the lower bound is $`1/2`$. The upper bound follows by testing $`f=1+\varepsilon\cos x`$: its energy is $`\varepsilon^2/2`$ and its entropy is $`\varepsilon^2+O(\varepsilon^3)`$. Thus the ratio equals $`1/2`$ there. This is a sufficient equality region, not a determination of the transition boundary.

## Sources and review status

- [AIM 1019](https://github.com/MColbrook/AIM/blob/main/problems/1019-the-sharp-logarithmic-sobolev-constant-of-a-flat-torus.md).
- Guan-Yu Chen, Wai-Wai Liu, and Laurent Saloff-Coste, [The logarithmic Sobolev constant of some finite Markov chains](https://doi.org/10.5802/afst.1183), §1.2, including the circle, product formula, and question (Q1).
- Matthew J. Colbrook, [A flat torus with logarithmic Sobolev constant below half its spectral gap](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/research/solutions/1019-flat-torus-log-sobolev/aim1019.tex).

AI assistance was used to develop, check, and write the proof. It is an analytical submission for maintainer review, not a Lean verification or independent human review. No catalogue status change is proposed.
