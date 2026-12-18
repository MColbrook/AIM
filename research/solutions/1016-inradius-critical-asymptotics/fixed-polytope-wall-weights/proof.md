# AIM 1016: contact weights and peak displacement for fixed polytopes

**Partial result, $`q=\infty`, $`p\to\infty` at fixed dimension and fixed domain.** In a bounded open convex polytope $`P\subset\mathbb R^N` of inradius 1, choose $`x_0` in the relative interior of the set of incenters. Let $`n_1,\ldots,n_k` be the distinct outward unit normals of the facets tangent to its unit ball, and $`V` their real span. Put $`m=N-1`, $`J_N=(4/e)^{m/2}`, and $`S(z)=\sum_i e^{n_i\cdot z}`. Then
```math
\lim_{p\to\infty}p^{m/2}\lambda_{p,\infty}(P)=J_N K,\qquad
K=\min_{z\in V} S(z)
  =\exp\max_{\substack{w_i\ge0,\ \sum_iw_i=1\\\sum_iw_i n_i=0}}
       \left(-\sum_i w_i\log w_i\right).
```
The minimum in $`V` is attained at a unique $`z_*`. For any tests of supremum norm one whose energies differ from $`\lambda_{p,\infty}(P)` by $`o(p^{-m/2})`, and any chosen point $`x_p` of absolute maximum, $`p\,\operatorname{proj}_{V}(x_p-x_0)\to z_*`. This makes no first-order assertion in the orthogonal directions. The result also holds for the zero-trace Sobolev minimizers by density and Morrey's embedding at each fixed $`p>N`.

This extends the equal-weight fixed-polytope statement of [AIM #235](https://github.com/MColbrook/AIM/pull/235/files), not its universal shape optimization. [Hynd–Lindgren](https://arxiv.org/abs/1609.08186) proved fixed-domain uniqueness up to scale of Morrey extremals on bounded convex domains and uniqueness of their peak. [Ercole–Pereira](https://arxiv.org/abs/2004.08481) studied the pointwise distance limit after taking the $`p`-th root. The prefactor and projected peak displacement below are separate statements, and we do not determine the exact capacity or peak at fixed $`p`.

## Persistent facets and a finite-dimensional minimum

Write the facet inequalities as $`n\cdot X<h_n`. The closed set of incenters is the intersection of $`n\cdot X\le h_n-1`. A nonnegative affine slack vanishing at its relative-interior point is identically zero on the set, so precisely the chosen facets are active everywhere on that set. If some direction $`v` satisfied $`n_i\cdot v\le0` for all $`i`, with a strict inequality for one, a small step $`x_0+tv` would still be an incenter (all other facets have a strict margin) contradicting persistence. Therefore $`0` lies in the relative interior of the convex hull of the $`n_i`. Indeed failure of this property provides such a separating direction, and the affine hull contains 0 in the boundary case. It follows that $`\max_i n_i\cdot z\ge\beta|z|` for some $`\beta>0` and all $`z\in V`, by compactness of its unit sphere. The Hessian of $`S` is positive definite on $`V`, and coercivity gives the unique minimizer $`z_*`. Its stationarity is $`\sum_i e^{n_i\cdot z_*}n_i=0`.

Adopt $`0\log0=0`. For any balanced $`w`, the weighted AM–GM inequality applied on its positive support gives
```math
S(z)\ \ge\ \prod_{i:w_i>0}(e^{n_i\cdot z}/w_i)^{w_i}
       =\exp(-\sum_i w_i\log w_i).
```
At $`z_*`, take $`w_i^*=e^{n_i\cdot z_*}/S(z_*)`; stationarity makes it balanced, and AM–GM is an equality. This proves the dual formula with positive optimal weights.

## The single-wall estimates (included for independent review)

We recall the needed arguments from #235 so the proof does not require acceptance of that PR. For a plane at distance $`a>0` from a point with test value 1, extend the test by zero. With $`n` the plane's normal use the fan $`x+a(tn+p^{-1/2}w(t)\xi)`, $`0<t<1`, $`\xi\perp n`, $`|\xi|<M`. Here the smooth profile $`w` vanishes at 0 and is comparable to $`t`. Its Jacobian is $`a^N p^{-m/2}w^m`, and the speed is $`a(1+w'^2|\xi|^2/p)^{1/2}`. The weighted Hölder estimate on the change from 1 to 0 gives energy in the fan at least $`a^{N-p} p^{-m/2} b_p`, where
```math
b_p=\int_{|\xi|<M}\left(\int_0^1 w^{-m/(p-1)}
             (1+w'^2|\xi|^2/p)^{p/[2(p-1)]}\,dt\right)^{1-p}d\xi .
```
For fixed $`\xi`, expand the inner integral at 1 to first order in $`1/(p-1)`: the scaled difference is dominated by $`C(1+|\log t|)t^{-1/2}` for large $`p`, by the mean value theorem for the exponential. The limit of the outer integrand is $`\exp(m\int\log w-|\xi|^2\int w'^2/2)`. Fatou followed by $`M\to\infty` gives lower coefficient $`(2\pi)^{m/2}\exp(m\int\log w)/(\int w'^2)^{m/2}`. The fan opening is at most $`\arctan(M\sup(w/t)/\sqrt p)`, independently of $`a`, so finitely many fans with distinct fixed normals are disjoint at large $`p`.

For the matching upper estimate at $`a=1`, let $`F_p=(1-t+A(t)/p)\exp(-b(t)r^2/2)` in a small tube $`r=|X'|\le r_0,\ 0\le t\le1`, where $`X'\perp n`. Take a smooth positive profile $`U_\varepsilon` with $`U_\varepsilon'>0` before 1, $`U_\varepsilon'(1)=0`, $`L=-U_\varepsilon''/U_\varepsilon>0`, and set $`B=U_\varepsilon'/U_\varepsilon`, $`b=B/(1-t)` (smooth at 1). Let $`A(0)=0` and $`A'=-(m/2)(\log L-\int_0^1\log L)`, so $`A(1)=0`. The squared gradient's $`r^2` coefficient at $`1/p=0` is $`B'+B^2=-L`, and on axis it equals $`(1-A'/p)^2`. This gives the Gaussian majorant $`\log|\nabla F_p|\le C/p-\kappa r^2` for small $`r_0`, with $`\kappa>0`, and under $`r=|\xi|/\sqrt p` gives $`p\log|\nabla F_p|\to-A'(t)-L(t)|\xi|^2/2`. The rescaled energy tends to $`(2\pi)^{m/2}\exp(-(m/2)\int\log L)` by dominated convergence.

On the cylindrical side reflect the trace to $`[-1,1]` and denote it by $`g_p`. The tube bound gives this trace a common Lipschitz constant $`\ell<1` for large $`p`. Extend it for $`r\ge r_0` by $`\max(0,\sup_{|s|\le1}[g_p(s)-\ell\sqrt{(r-r_0)^2+(t-s)^2}])`. It agrees on the side, is supported at $`r\le r_0+1/\ell`, vanishes on the end planes by $`g_p(s)\le\ell(1-|s|)`, and has slope at most $`\ell` there. Keep the positive half and use that same half at $`-t/2` for $`-2\le t<0`, zero farther back. On this stretched half the vertical slope is at most $`(1+O(p^{-1})+O(r_0^2))/2` in the tube and the horizontal slope is $`O(r_0)`; outside the tube stretching does not increase the slope bound $`\ell`. It contributes $`o(p^{-m/2})` for sufficiently small fixed $`r_0`. The resulting nonnegative branch has value 1 at 0, stays at most 1, and vanishes on the outward plane. Dilation by $`a` in all coordinates multiplies its energy by $`a^{N-p}`.

For both estimates let $`U` be given by $`t=\int_0^{U(t)}du/\sqrt{-\pi\log u}`. The integral equals 1 at $`U=1`; $`U'(1)=0`, $`U''=-(\pi/2)/U`, $`\int_0^1\log U=-1/2`, and $`\int_0^1 U'^2=\pi/2` by substituting $`-\log u`. Use $`U_\varepsilon(t)=U(\varepsilon+(1-\varepsilon)t)` and $`w=U_\varepsilon-U_\varepsilon(0)`. Smoothness at 1 follows by the regular second-order ODE with terminal data $`(1,0)`. The integrals for $`w` converge by concavity ($`w(t)\ge(1-U(\varepsilon))t`) and $`\int w'^2=(1-\varepsilon)\int_\varepsilon^1U'^2`. For $`L`, $`\int\log L\to\log(\pi/2)+1` by $`L=(1-\varepsilon)^2(\pi/2)/U_\varepsilon^2`. Hence both coefficients tend to $`J_N`, removing aperture and regularization after taking $`p` large. In particular the lower fan factors can be made to have liminf arbitrarily close to $`J_N`, and the upper branch factors to have limsup at most $`J_N` plus an arbitrarily small error.

## The local capacity and the minimizing peak

Let $`\operatorname{cap}_p(x;P)` be the infimum of the $`p`-energy under the prescribed value $`f(x)=1` with zero boundary values. For $`x=x_0+z/p` and $`z` in a fixed compact set, the persistent wall distances are $`a_i=1-n_i\cdot z/p`; all other facet distances are uniformly at least $`1+\delta` for large $`p`, for a $`\delta>0`. The lower fans are disjoint and give the lower comparison by their sum. For the upper comparison rotate each one-wall branch toward its facet, translate its peak to $`x`, and dilate by $`a_i`. For each other facet with distance $`d`, use the nonnegative clipped ramp $`\max(0,1-(n\cdot(X-x))_+/d)`, of slope at most $`1/d`. Take the minimum on $`P` of all branches. It equals 1 at $`x`, lies in $`[0,1]`, and vanishes on every face. At almost every point its gradient agrees with that of an active branch, so the energy is bounded by the sum, with nonpersistent contribution at most $`|P|` times the number of nonpersistent facets times $`(1+\delta)^{-p}`. Extend by zero, dilate the support inward about $`x`, and mollify there for each fixed $`p`; normalizing the value at $`x` back to 1 preserves the bound in the approximation limit. The same construction normalizes the supremum to 1 for the unprescribed problem (alternatively divide by the supremum, at least the value at $`x`).

On compact displacement sets $`a_i^{N-p}\to e^{n_i\cdot z}` uniformly. Taking $`p` large first, then removing profile regularizations and aperture, proves the local uniform limit
```math
p^{m/2}\operatorname{cap}_p(x_0+z/p;P)\longrightarrow J_N S(z).
```
Here $`x_0` is fixed in the relative interior; an upper estimate with just the persistent facets need not hold at an endpoint of the incenter set. For the global upper bound on $`\lambda_{p,\infty}`, it is enough to test at $`x_0+z_*/p`.

For the global lower bound, select nearly minimizing tests with additive error $`o(p^{-m/2})`. The upper construction bounds their rescaled energies. At any peak $`x_p`, the disjoint lower fans for the persistent planes still apply, with $`a_i=1-n_i\cdot(x_p-x_0)>0`; use any fixed aperture and profile giving a liminf factor strictly positive. Thus each $`a_i^{N-p}` stays bounded above, implying $`a_i\ge 1-O(1/p)`. For $`z_p=p\,\operatorname{proj}_V(x_p-x_0)`, all $`n_i\cdot z_p` are therefore bounded above. The inequality with $`\beta` implies $`z_p` is bounded. Along any convergent subsequence $`z_p\to z`, use the same global fan lower bound and then remove the profile parameters to obtain liminf at least $`J_N S(z)`. This lower bound never uses any margin to nonpersistent walls. The upper bound at $`z_*` forces every such subsequential limit to equal $`z_*` by strict convexity. It proves both the prefactor and the asserted projected displacement.

## Exact examples in the plane

* An equilateral triangle has equal weights, so $`K=3` and $`z_*=0`. For the $`3`-$`4`-$`5` triangle with vertices $`(0,0),(4,0),(0,3)`, the incenter is $`(1,1)`; the normals $`(-1,0),(0,-1),(3/5,4/5)` have unique balance $`w=(3,4,5)/12`. Thus $`K=12/(3^3 4^4 5^5)^{1/12}\approx2.93749`, and $`z_*=(\log(4/K),\log(3/K))`. The energy prefactors are respectively $`6/\sqrt e` and $`2K/\sqrt e`.
* The quadrilateral given by the four inequalities $`n\cdot X<1` with $`n=(\pm\sqrt{323}/18,-1/18),(\pm\sqrt3/2,1/2)` is bounded with unique incenter at 0 (the normals span and admit strictly positive balance). Each inequality is a genuine contact facet since its unit tangency point strictly satisfies every other inequality. Reflection gives $`z_{*,1}=0`, and minimizing $`2e^{-t/18}+2e^{t/2}` gives $`t=-(9/5)\log9`, $`K=20/9^{9/10}<3` (equivalently $`20^{10}<3^{10}9^9`). Four walls can therefore have a smaller leading energy than three.

**Provenance.** [AIM 1016](../../../../problems/1016-the-sharp-inradius-bound-for-superhomogeneous-dirichlet-frequencies.md), at base b2ec0fac559f532fc0ed04fce81deea0ce07c68b. The proof and evaluation checks are AI-assisted analytical work, with no independent human review or Lean verification claimed. The problem's catalogue status is unchanged.
