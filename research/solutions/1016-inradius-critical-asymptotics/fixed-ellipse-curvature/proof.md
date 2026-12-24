# AIM 1016: the exact leading coefficient on a fixed ellipse

This is a partial result for [AIM 1016](../../../../problems/1016-the-sharp-inradius-bound-for-superhomogeneous-dirichlet-frequencies.md). It concerns a fixed smooth curved domain, rather than the fixed polytopes and universal coefficient of [PR #235](../large-p-sharp/proof.md) and [PR #237](../fixed-polytope-wall-weights/proof.md), or the simultaneous polygon limit of [PR #238](../regular-polygon-joint-scale/proof.md).

Let $`E_a=\{(x,y): x^2/a^2+y^2<1\}`$, with fixed $`a>1`$, and $`\kappa=a^{-2}\in(0,1)`$. Its inradius is one and its two contact points have curvature $`\kappa`$. Define $`c>0`$ uniquely by

```math
\int_0^1\frac{du}{\sqrt{\kappa^2-2c\log u}}=1,
\qquad
I=\int_0^1\frac{\log u\,du}{\sqrt{\kappa^2-2c\log u}}.
```

**Theorem.** With the normalization of AIM 1016,

```math
\lim_{p\to\infty}\sqrt p\,\lambda_{p,\infty}(E_a)
=C(\kappa)=2\sqrt{2\pi/c}\,e^I
=2\sqrt{2\pi/c}\exp\left(-\frac12-\frac{\kappa(1-\kappa)}{2c}\right).
```

The coefficient is strictly increasing in $`\kappa`$, has limit $`4/\sqrt e`$ as $`\kappa\downarrow0`$, and is asymptotic to $`2\sqrt{2\pi}/(e\sqrt{1-\kappa})`$ as $`\kappa\uparrow1`$. The limits in $`\kappa`$ are taken **after** the fixed-domain large-$`p`$ limit. For $`a=2`$, the exact enclosure below is $`2.66820<C(1/4)<2.66823`$. A fixed rectangle of dimensions $`4\times2`$ has the same incircle and contact count but coefficient $`4/\sqrt e`$. Thus two curved contacts do not have the same coefficient as two flat contacts. No fixed-$`p`$ optimizer or general smooth-domain formula is asserted.

## 1. Center and lower fan

Write $`h(x)=\sqrt{1-\kappa x^2}`$. For $`p>2`$, take a nonnegative normalized extremal with maximum 1; the compact Sobolev embedding gives existence, and [Hynd–Lindgren, Proposition 6.3](https://arxiv.org/abs/1609.08186) places its maximum at 0 because this planar domain is Steiner symmetric about both axes (one can also use uniqueness for convex domains and uniqueness of the maximum). The infimum over $`W^{1,p}_0`$ agrees with the smooth-test infimum by density and uniform convergence.

Fix $`M>0`$ and a smooth concave increasing $`w`$ on $`[0,1]`$ with $`w(0)=0,w'(0)>0,w(1)>0`$. The upper fan with $`|\xi|<M`$ and $`0<t<1`$ is
```math
X(t,\xi)=\left(p^{-1/2}w(t)\xi,\;t h(p^{-1/2}w(1)\xi)\right).
```
For sufficiently large $`p`$, all paths remain in the ellipse (the upper boundary height at their current horizontal coordinate is at least their final height) and end on the boundary. At fixed horizontal coordinate the vertical coordinate is strictly increasing in $`t`$, since $`w`$ increases and $`h`$ decreases with absolute horizontal coordinate; the fan is injective away from its common initial point. The reflection in the horizontal axis is disjoint from the open upper fan. The speed and positive Jacobian satisfy
```math
|X_t|^2=1+\frac{(w'(t)^2-\kappa w(1)^2)\xi^2}{p},\qquad
J=\frac{w(t)}{\sqrt p}\bigl(1+O_M(p^{-1})\bigr).
```
Indeed $`J=w h/\sqrt p -t w'\xi w(1)h'/p`$, evaluated at the terminal horizontal coordinate in $`h,h'`$; $`t w'/w`$ is bounded. The relative Jacobian estimate holds even as $`t\downarrow0`$.

Each curve drops by one. Weighted Hölder gives the energy along each parameter fiber at least $`(\int_0^1 |X_t|^{p/(p-1)}J^{-1/(p-1)}dt)^{1-p}`$. For smooth approximations of the extremal use the drop from the center, which converges to 1 for each fixed $`p`$, so the estimate passes to the extremal. Put $`\widetilde J=\sqrt p J`$. After multiplication by $`\sqrt p`$, the lower integrand is
```math
\left[\int_0^1\exp\left(\frac{-\log\widetilde J+(p/2)\log|X_t|^2}{p-1}\right)dt\right]^{1-p}.
```
The exponent numerator tends to $`-\log w+(w'^2-\kappa w(1)^2)\xi^2/2`$. Because $`w`$ is comparable to $`t`$, the difference quotient for the exponential is dominated by a fixed multiple of $`(1+|\log t|)t^{-1/2}`$ for large $`p`$. The logarithm expansion and dominated convergence in $`t`$, Fatou in $`\xi`$, and then $`M\to\infty`$ give
```math
\liminf_{p\to\infty}\sqrt p\,\lambda_{p,\infty}(E_a)\ \ge\
 2\sqrt{2\pi}\frac{\exp(\int_0^1\log w)}{\sqrt{\int_0^1 w'^2-\kappa w(1)^2}}.
```
The denominator is positive by Cauchy–Schwarz and $`\kappa<1`$.

## 2. Upper tube meeting the actual curved wall

Choose a fixed smooth positive $`V`$ on $`[0,1]`$ such that $`V'(1)/V(1)=\kappa`$ and $`K=-V''/V>0`$. Let $`B=V'/V`$, and set
```math
b(t)=\frac{B(t)-\kappa t}{1-t},\qquad
A(0)=0,\qquad A'(t)=-\frac12\left(\log K(t)-\int_0^1\log K\right).
```
Since $`B'=-K-B^2<0`$, $`b>0`$; it extends smoothly to 1 with value $`K(1)+\kappa^2+\kappa`$, and $`A(1)=0`$. Within a narrow vertical tube, put $`t=|y|/h(x)`$ and
```math
F_p(x,y)=(1-t+A(t)/p)\exp(-b(t)x^2/2).
```
For large $`p`$ the prefactor decreases from 1 to 0. The test is nonnegative, at most 1, equals 1 at the origin and vanishes on the curved wall. Reflection through $`y=0`$ gives a Lipschitz function.

For the gradient calculation use physical $`y\ge0`$ first; smooth extensions of $`A,b`$ past 1 are permitted in the Taylor expansion. At $`1/p=0`$,
```math
F_\infty(x,y)=1-y-\frac{x^2}{2}[\kappa y+(1-y)b(y)]+O(x^4)
=1-y-\frac{x^2}{2}B(y)+O(x^4).
```
Therefore the coefficient of $`x^2`$ in $`|\nabla F_\infty|^2`$ is $`B'+B^2=-K`$. On the axis the squared gradient is $`(1-A'/p)^2`$. Changing back to $`t=y/h(x)`$ changes the quadratic coefficient only by $`O(x^2)`$, since $`y=t+O(x^2)`$, and changes the axis derivative term by $`O(x^2/p)`$. Uniform Taylor estimates on the flattened interval $`0\le t\le1`$ consequently give
```math
p\log|\nabla F_p(\xi/\sqrt p,t h(\xi/\sqrt p))|
 \longrightarrow -A'(t)-K(t)\xi^2/2.
```
Also $`\log|\nabla F_p|\le C_1/p-\eta x^2`$, for some $`\eta>0`$, uniformly within a fixed small tube and on the entire flattened interval, by the positive minimum of $`K`$ and the Taylor remainder $`O(x^4+x^2/p+p^{-2})`$. The reflection seam is a null set. The area element in flattened variables is $`h(x)dx\,dt`$. Gaussian dominated convergence thus gives the core energy limit
```math
2\sqrt{2\pi}\int_0^1 e^{-A'(t)}K(t)^{-1/2}dt
=2\sqrt{2\pi}\exp\left(-\frac12\int_0^1\log K\right).
```

### Completing the test outside the core
It is important to keep the actual curved boundary, not substitute a flat rectangle. Fix a small radius $`r_0>0`$ so the gradient estimate holds on the larger tube $`|x|\le r_0/(1-\kappa)`$. Define the core on $`|x|\le r_0`$. From $`(r_0,y)`$, with $`|y|\le h(r_0)`$, choose a nearest boundary point in the same closed quadrant by the two reflection symmetries. It is not an equator point $`(a,0)`$: for small $`r_0`$, $`a-r_0>1`$, whereas a vertical boundary point is at distance at most 1. Writing it as $`(R,\pm h(R))`$, the normal relation is
```math
r_0=R(1-\kappa+\kappa |y|/h(R)),\qquad r_0\le R\le r_0/(1-\kappa).
```
The nearest-point displacement is along the outer normal, and $`|y|\le h(R)`$. The joining segment is inside the ellipse closure and lies entirely in the larger tube with $`|x|\ge r_0`$. Hence, for fixed $`r_0`$ and large $`p`$, its gradient bound is $`L<1`$ independent of $`p`$. In particular the side trace $`g_p(y)=F_p(r_0,y)`$ is $`L`$-Lipschitz in $`y`$ and $`g_p(y)\le L\,\mathrm{dist}((r_0,y),\partial E_a)`$.

Outside the core set $`F_p`$ to the minimum of $`L\,\mathrm{dist}((x,y),\partial E_a)`$ and
```math
\max\left(0,\sup_{|s|\le h(r_0)}[g_p(s)-L\sqrt{(|x|-r_0)^2+(y-s)^2}]\right).
```
The Lipschitz and distance bounds on the trace make this agree exactly on the side, and it is zero on the entire boundary. It is nonnegative and at most 1. Each of the exterior functions is $`L`$-Lipschitz, so its exterior gradient norm is at most $`L`$ almost everywhere; its energy multiplied by $`\sqrt p`$ tends to zero. The glued bounded Lipschitz zero-trace test is admissible by $`W^{1,p}_0`$ density and uniform convergence. The core limit is therefore a limsup bound.

## 3. Matching profiles

The defining integral for $`c`$ is continuous strictly decreasing from $`1/\kappa>1`$ to 0. Define $`U(t)`$ by
```math
t=\int_0^{U(t)}\frac{du}{\sqrt{\kappa^2-2c\log u}} .
```
Then $`U(0)=0,U(1)=1,U'(1)=\kappa,U''=-c/U`$. The latter identities on $`t>0`$ follow by differentiation. The second-order ODE is smooth at $`t=1`$. Since $`U U'\to0`$ at 0, integration by parts gives $`\int_0^1U'^2=\kappa+c`$, while $`\int_0^1\log U=I`$ and $`U'^2=\kappa^2-2c\log U`$. In particular the integrals are finite and $`I=-(c+\kappa(1-\kappa))/(2c)`$.

Use $`w_\epsilon(t)=U(\epsilon+(1-\epsilon)t)-U(\epsilon)`$ in the lower bound. Concavity gives $`w_\epsilon\ge (1-U(\epsilon))t`$ and $`w_\epsilon\le1`$; dominated convergence gives $`\int\log w_\epsilon\to I`$, and $`\int w_\epsilon'^2=(1-\epsilon)\int_\epsilon^1 U'^2\to\kappa+c`$. Thus the lower limit is at least $`2\sqrt{2\pi/c}e^I`$.

For the upper use $`V_\epsilon(t)=e^{\kappa\epsilon t}U(\epsilon+(1-\epsilon)t)`$, for which $`B_\epsilon(1)=\kappa`$. With $`U`$ evaluated at $`\epsilon+(1-\epsilon)t`$,
```math
K_\epsilon=(1-\epsilon)^2 c/U^2
 -2\kappa\epsilon(1-\epsilon)U'/U-\kappa^2\epsilon^2 .
```
The last two terms are uniformly $`O(\epsilon)`$ relative to the first because $`U U'`$ and $`U`$ are bounded. Hence $`K_\epsilon>0`$ for small $`\epsilon>0`$ and $`\int_0^1\log K_\epsilon\to\log c-2I`$, by change of variable and integrability of $`\log U`$. Apply the upper and lower estimates at each fixed $`\epsilon`$, removing it only after $`p\to\infty`$. They match.

For monotonicity, use the regularizations of the profile for $`\kappa_1`$ in the fan bound for $`\kappa_2>\kappa_1`$ (both less than 1). Passing to the limit gives $`C(\kappa_2)\ge C(\kappa_1)\sqrt{c_1/(c_1-(\kappa_2-\kappa_1))}>C(\kappa_1)`$; the denominator is positive since $`\int U_1'^2\ge1`$. The same argument covers $`\kappa_1=0`$ with the profile of #235. For $`\kappa\downarrow0`$, monotone bracketing of the normalization in $`c`$ gives $`c\to\pi/2`$, and the formula for $`I`$ gives $`I\to-1/2`$. For $`\kappa\uparrow1`$, $`c\to0`$. With $`u=e^{-s}`$, write the normalization as $`\int_0^\infty e^{-s}(\kappa^2+2cs)^{-1/2}ds=1`$. On $`\kappa\ge1/2,c\ge0`$ near $`(1,0)`$, the first derivatives are dominated by integrable multiples of $`(1+s)e^{-s}`$; the first-order expansion is $`1+(1-\kappa)-c+o(1-\kappa+c)=1`$. Thus $`c\sim1-\kappa,\ I\to-1`$. This proves the stated endpoint behavior.

## 4. Exact numerical comparison

At $`\kappa=1/4`$, substituting $`v=\sqrt{\kappa^2+2cs}`$ in the normalization shows that its residual has the sign of
```math
e^{\kappa^2/(2c)}\left[\sqrt{\pi c/2}-\int_0^\kappa e^{-v^2/(2c)}\,dv\right]-c.
```
The following standalone Python 3 code brackets this residual at two rational endpoints using alternating Taylor series, integer square roots, the Machin identity for $`\pi`$, and rational exponential bounds. $`C(c)=2\sqrt{2\pi/c}\exp(-1/2-\kappa(1-\kappa)/(2c))`$ decreases for $`c>\kappa(1-\kappa)`$; outward interval evaluation certifies the comparison. The only floats are printed for convenience after the exact assertions.

```python
from fractions import Fraction as Q
from math import factorial,isqrt
k=Q(1,4)
# Machin formula from alternating arctangent series
def atan_bounds(x,n):
    s=sum(((-1)**j*x**(2*j+1)/ (2*j+1) for j in range(n)),Q(0))
    t=s+(-1)**n*x**(2*n+1)/(2*n+1)
    return min(s,t),max(s,t)
a,b=atan_bounds(Q(1,5),16)
c,d=atan_bounds(Q(1,239),5)
pi0,pi1=16*a-4*d,16*b-4*c
P0,P1=Q('3.14159265358979'),Q('3.14159265358980')
assert P0<pi0<pi1<P1
def root(x):
    D=10**16
    n=isqrt(x.numerator*D*D//x.denominator)
    return Q(n,D),Q(n+1,D)
def exp_bounds(x):
    assert 0<=x<=1
    s=sum((x**j/factorial(j) for j in range(11)),Q(0))
    return s,s+2*x**11/factorial(11)
def residual(c):
    x=k*k/(2*c)
    a,b=exp_bounds(x)
    z0=root(P0*c/2)[0];z1=root(P1*c/2)[1]
    terms=[k*(-x)**j/(factorial(j)*(2*j+1)) for j in range(9)]
    J0=sum(terms[:8]);J1=sum(terms)
    assert z0>J1
    return a*(z0-J1)-c,b*(z1-J0)-c
c0,c1=Q('1.09416'),Q('1.09417')
assert residual(c0)[0]>0 and residual(c1)[1]<0
def C_bounds(c):
    r0=root(2*P0/c)[0];r1=root(2*P1/c)[1]
    a,b=exp_bounds(Q(1,2)+k*(1-k)/(2*c))
    return 2*r0/b,2*r1/a
assert c0>k*(1-k)
L=C_bounds(c1)[0];H=C_bounds(c0)[1]
assert Q('2.66820')<L<H<Q('2.66823')
print(float(L),float(H))
```

**Provenance.** Target AIM 1016 at base `29860350ae22fb3bd104cc0ba0c1051a9219b537`. The proof uses the merged flat-wall fan/tube method in #235 and credits Hynd–Lindgren for the centered maximum. AI-assisted analytical derivation and exact arithmetic replay; no independent human review or Lean verification is claimed. This does not change the catalogue status.
