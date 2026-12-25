# AIM 1016: a radial-profile limit and peak displacement near a ball

Partial progress on [AIM 1016](../../../../problems/1016-the-sharp-inradius-bound-for-superhomogeneous-dirichlet-frequencies.md) in the fixed dimension, # AIM 1016: a radial-profile limit and peak displacement near a ball

Partial progress on [AIM 1016](../../../../problems/1016-the-sharp-inradius-bound-for-superhomogeneous-dirichlet-frequencies.md) in the q=\infty`$, # AIM 1016: a radial-profile limit and peak displacement near a ball

Partial progress on [AIM 1016](../../../../problems/1016-the-sharp-inradius-bound-for-superhomogeneous-dirichlet-frequencies.md) in the p\to\infty`$ setting. This treats domains approaching a ball at scale # AIM 1016: a radial-profile limit and peak displacement near a ball

Partial progress on [AIM 1016](../../../../problems/1016-the-sharp-inradius-bound-for-superhomogeneous-dirichlet-frequencies.md) in the fixed dimension, # AIM 1016: a radial-profile limit and peak displacement near a ball

Partial progress on [AIM 1016](../../../../problems/1016-the-sharp-inradius-bound-for-superhomogeneous-dirichlet-frequencies.md) in the q=\infty`$, # AIM 1016: a radial-profile limit and peak displacement near a ball

Partial progress on [AIM 1016](../../../../problems/1016-the-sharp-inradius-bound-for-superhomogeneous-dirichlet-frequencies.md) in the p\to\infty`$ setting. This treats domains approaching a ball 1/p`$, not the fixed-domain regime of [#235](../large-p-sharp/proof.md), the fixed-polytope contact entropy and peak displacement of [#237](../fixed-polytope-wall-weights/proof.md), the varying polygon scale of [#238](../regular-polygon-joint-scale/proof.md), or the fixed ellipses of [#279](https://github.com/MColbrook/AIM/pull/279).

Let $`n\ge2`$ be fixed, $`B`$ the unit ball and $`\langle \cdot\rangle`$ normalized spherical surface measure. For $`p>n`$, let $`\lambda_p=\lambda_{p,\infty}`$, using the original problem's quotient. Let $`\Omega_p`$ be the open star domain about 0 with positive continuous radial length $`R_p(\theta)`$. Suppose

```math
\sup_{\theta\in S^{n-1}}|p(R_p(\theta)-1)-h(\theta)|\longrightarrow0
```

for a continuous function $`h`$. Define the two finite-dimensional optimization problems

```math
F_h(v)=\langle e^{-h(\theta)+v\cdot\theta}\rangle,\qquad
\rho(h)=\max_{w\in\mathbb R^n}\min_{\theta\in S^{n-1}}(h(\theta)-w\cdot\theta).
```

**Theorem.** The first objective has a unique minimizer $`v_*`$. If $`r_p`$ is the inradius, then

```math
\frac{\lambda_p(\Omega_p)}{\lambda_p(B)}\to F_h(v_*),\qquad
p(r_p-1)\to\rho(h),\qquad
\frac{r_p^{p-n}\lambda_p(\Omega_p)}{\lambda_p(B)}
   \to e^{\rho(h)}F_h(v_*).
```

Any peak $`x_p`$ of the absolute value of a normalized extremal satisfies $`p x_p\to v_*`$. Any limit of the scaled incenters belongs to the maximizers defining $`\rho(h)`$; in particular if that maximizer is unique the scaled incenters converge to it. The normalized energy limit is at most one, strictly less than one unless $`h`$ is the restriction of an affine function. The theorem applies in particular to the convex families in AIM 1016; no conjecture about the minimizing shape at fixed $`p,q`$ is made.

## 1. Point energy estimates along rays

For a bounded open set $`D`$ and $`x\in D`$ use the infimum $`C_p(x;D)`$ of $`\int_D|\nabla u|^p`$ under $`u\in W^{1,p}_0(D),u(x)=1`$. Density and the Morrey embedding allow smooth approximations rescaled at $`x`$. Truncation to $`[0,1]`$ does not increase energy. Thus $`\lambda_p(D)=\inf_{x\in D}C_p(x;D)`$. Existence of a normalized nonnegative extremal follows by weak compactness, Poincare and compact embedding for the zero extensions into an enclosing ball. Any normalized extremal's peak gives equality $`C_p(x;D)=\lambda_p(D)`$ after a sign change at the peak. The point energy decreases when the domain is enlarged.

Put $`b=(p-n)/(p-1)`$. Suppose $`D`$ is smooth and star-shaped with radial length $`S(\theta)>0`$ about $`x`$, and write $`r=|X-x|`$. For each ray, weighted Holder and $`\int_0^S r^{-(n-1)/(p-1)}dr=S^b/b`$ give

```math
\int_0^S |\partial_r u|^p r^{n-1}dr
   \ge b^{p-1} S^{n-p}.
```

Integrate in direction; these bounds pass from smooth centered tests to the point capacity. As upper trial choose $`u=1-(r/S(\theta))^b`$. Its gradient magnitude is $`b r^{b-1} S^{-b}\sqrt{1+|\nabla_S\log S|^2}`$; here $`\nabla_S`$ denotes the spherical derivative. It has zero trace, belongs to $`W^{1,p}_0`$ (the integrable radial singularity can be approximated by a constant cap and smoothing), and attains its maximum 1 at $`x`$. Exact radial integration gives

```math
\langle S^{n-p}\rangle
 \le \frac{C_p(x;D)}{\lambda_p(B)}
 \le \langle S^{n-p}(1+|\nabla_S\log S|^2)^{p/2}\rangle .
```

Here $`\lambda_p(B)=|S^{n-1}|b^{p-1}`$ from [Hynd–Lindgren, Example 2.5](https://arxiv.org/abs/1609.08186). The equality is for the centered radial minimizer, and the ray bound applies to any specified point of a ball.

## 2. Localizing the peak uniformly

Choose a fixed $`M>0`$ with $`(1-M/p)B\subset\Omega_p\subset(1+M/p)B`$ for large $`p`$. By scaling and inclusion,

```math
\lambda_p(\Omega_p)/\lambda_p(B)\le (1-M/p)^{n-p}.
```

For a peak $`x`$, set $`s=|x|>0`$. In all directions with $`\theta\cdot x\ge s/2`$, exit from the outer ball occurs by length $`1+M/p-s/2`$: at exit the projection on $`\theta`$ cannot exceed the outer radius. These directions occupy a fraction $`m_n>0`$ independent of $`x`$. Inclusion and the ray lower bound on the outer ball give

```math
\frac{\lambda_p(\Omega_p)}{\lambda_p(B)}
=\frac{C_p(x;\Omega_p)}{\lambda_p(B)}
\ge m_n(1+M/p-s/2)^{n-p}.
```

Since $`p>n`$, the upper bound in this section forces $`1+M/p-s/2\ge 1-O(1/p)`$, by taking logarithms; hence $`s=O(1/p)`$, also true when $`s=0`$. Separately the inradius $`r_p`$ lies between $`1-M/p`$ and $`1+M/p`$. An inball center lies within $`2M/p`$ of 0 by containment in the outer ball. The maximum distance to the complement on the compact closure supplies an incenter.

## 3. The limiting point energy for bounded scaled shifts

First take $`h`$ smooth and $`R_p=1+h/p`$ exactly. This is a strictly convex domain for sufficiently large $`p`$: the squared gauge $`G(X)=|X|^2/(1+h(X/|X|)/p)^2`$ has Hessian uniformly $`2I+O(1/p)`$ off 0 and is continuously differentiable at 0, so is strictly convex on each line. For bounded $`v`$ and $`x=v/p`$, let $`S_{p,v}(\theta)`$ be the radial length about $`x`$. It is determined by the equation

```math
|v/p+S_{p,v}\theta|=1+\frac{h((v/p+S_{p,v}\theta)/|v/p+S_{p,v}\theta|)}{p}.
```

The derivative in $`S_{p,v}`$ of the left minus right is uniformly near 1 on $`S`$ near 1, the direction parameter is smooth, and the implicit equation or its first derivative in $`\theta`$ gives, uniformly for bounded $`v`$,

```math
S_{p,v}=1+\frac{h-v\cdot\theta}{p}+O(p^{-2})\quad\text{in } C^1(S^{n-1}).
```

Consequently $`S_{p,v}^{n-p}\to e^{-h+v\cdot\theta}`$ uniformly, and $`(1+|\nabla_S\log S_{p,v}|^2)^{p/2}=1+O(1/p)`$. The ray estimates prove the convergence $`C_p(v/p;\Omega_p)/\lambda_p(B)\to F_h(v)`$, uniform on bounded $`v`$.

For continuous $`h`$ and the stated uniform radial approximation, take smooth $`h_-,h_+`$ satisfying $`h-\epsilon<h_-<h<h_+<h+\epsilon`$, with a strictly positive uniform margin. The corresponding smooth domains sandwich $`\Omega_p`$ for large $`p`$; they contain all $`v/p`$ in each bounded range. Monotonicity sandwiches the point energy between their ratios. Since $`F_{h_+}\ge e^{-\epsilon}F_h`$ and $`F_{h_-}\le e^\epsilon F_h`$, sending $`\epsilon\downarrow0`$ gives the same uniform convergence without derivative control of the original radial profile.

The Hessian of $`F_h`$ in the direction $`w\ne0`$ equals $`\langle (w\cdot\theta)^2 e^{-h+v\cdot\theta}\rangle>0`$. A fixed cone along $`v`$ yields $`F_h(v)\ge m_n e^{-\|h\|_\infty+|v|/2}`$; hence $`F_h`$ is strictly convex, coercive, and has a unique minimizer. The peak localization in section 2 and uniform convergence imply each subsequential limit of $`p x_p`$ minimizes $`F_h`$ (test the point $`v_*/p`$ for the upper bound). This proves both energy convergence and peak convergence.

## 4. Inradius normalization and shape effect

For the smooth comparison domains, the largest ball centered at $`v/p`$ has radius $`\min_\theta S_{p,v}(\theta)`$. Its first-order increment is $`\min_\theta(h-v\cdot\theta)`$ uniformly on bounded $`v`$. Sandwiching with the smooth profiles as before gives the same statement for $`\Omega_p`$ by inclusion of balls. The function $`w\mapsto\min_\theta(h-w\cdot\theta)`$ is continuous, bounded above by $`\|h\|_\infty-|w|`$, and attains its maximum. The scaled incenters are bounded by section 2, so maximize the uniform limit (compare with each fixed candidate $`w/p`$). This proves $`p(r_p-1)\to\rho(h)`$, along with the assertion on the scaled centers. Since $`r_p^{p-n}\to e^{\rho(h)}`$, this is exactly the stated normalized limit.

For an optimizing $`w`$, put $`g(\theta)=h(\theta)-w\cdot\theta-\rho(h)\ge0`$; the normalized limit is $`\min_z\langle e^{-g+z\cdot\theta}\rangle`$. Taking $`z=0`$ gives the upper bound one, strict when $`g`$ is nonzero on an open subset. If $`h`$ is affine on the sphere, $`g=0`$ for a suitable $`w`$ and Jensen gives equality. In particular the result is unchanged by adding a constant or linear function of direction to $`h`$ after normalization. A useful comparison at a prescribed average extra thickness $`m=\langle g\rangle`$ and $`H=\max g>0`$ is

```math
 e^{-m}\le\min_z\langle e^{-g+z\cdot\theta}\rangle
 \le 1-\frac{1-e^{-H}}{H}m .
```

The lower bound is Jensen, using the zero mean of $`z\cdot\theta`$; the upper takes $`z=0`$ and the chord above the exponential on $`[0,H]`$. For smooth convex profiles normalized by the inradius, polar integration shows volume excess relative to the ball is $`nm/p+o(p^{-1})`$; this is a comparison of limiting ratios at the same first-order volume, not a finite-$`p`$ bound.

## 5. The incenter and the optimal peak need not move together

In the plane use $`h(\theta)=\cos^2\theta(1+\tfrac12\cos\theta)`$, with exact radial length $`1+h/p`$, and let $`\theta`$ also denote the angle. The domain is convex for large $`p`$, contains the unit disk, and its two vertical contacts have horizontal supporting lines, so has exact inradius one. The function is zero at the two vertical directions, forcing $`\rho\le0`$, and $`w=0`$ attains zero. An optimizing $`w`$ must have vertical component zero, and then both signs of sufficiently small $`\cos\theta`$ show that its horizontal component is zero too.

By reflection symmetry and strict convexity, the limiting optimal shift has only a horizontal component $`v`$. With $`z=\cos\theta`$, write $`F(v)=\langle e^{vz-z^2-z^3/2}\rangle`$. The derivative at 0 is negative: pair $`z>0`$ with $`-z`$, obtaining $`z[e^{-z^2-z^3/2}-e^{-z^2+z^3/2}]<0`$. Thus the peak moves to the right to leading order though the incenter does not move. The exact certificate below gives

```math
0.339<v_*<0.341,\qquad
0.6473<F(v_*)<0.6475,\qquad
0.6617<F(0)<0.6618.
```

These are statements about the leading displacement in units of $`1/p`$ and limiting energy ratios, not finite-$`p`$ peak coordinates. The energy at the incenter is the point capacity there, by the pointwise convergence proved above.

## 6. Ellipses and ellipsoids as directly comparable examples

For a fixed dimension, take an ellipsoid with some axes stretched by factor $`a\ge1`$ and the rest of length one. Put $`\delta=1-a^{-2}`$, and let $`Q(\theta)`$ be the sum of squared direction components along the stretched axes. Then the radial length is $`(1-\delta Q)^{-1/2}`$. If $`p\delta\to\tau\ge0`$, its profile is $`h=\tau Q/2`$, even, with $`\rho=0,v_*=0`$, so the limiting ratio is $`\langle e^{-\tau Q/2}\rangle`$.

For finite $`p>n`$, the peak is centered by convexity and central symmetry: [Hynd–Lindgren Theorem 1.1 and Proposition 2.3](https://arxiv.org/abs/1609.08186) give the unique normalized positive extremal and its unique peak. In particular an ellipsoid with $`k`$ stretched axes and at least one unstretched axis has inradius one. The ray lower bound and the affine pullback of the ball radial test give
```math
\langle(1-\delta Q)^{(p-n)/2}\rangle
\le \lambda_p(\Omega)/\lambda_p(B)
\le (1-\delta)^{-k/2}\langle(1-\delta Q)^{p/2}\rangle .
```
Indeed the affine map from the ball has determinant $`a^k`$, and the pullback gradient norm has the ball gradient times $`\sqrt{1-\delta Q}`$. The upper can also be capped at 1 by inclusion. For the plane $`(a,1)`$, $`Q=\cos^2\theta`$; if $`\delta\to0`$ and $`p\delta\to\infty`$, the ratio is asymptotic to $`\sqrt{2/(\pi p\delta)}`$: the ratio of upper to lower bounds is at most $`(1-\delta)^{-1/2}`$, and $`-x/(1-\delta)\le\log(1-x)\le-x`$ reduces the angular averages to Gaussian scaling at the two zeros of cosine. This joint limit does not give the coefficient at fixed nonzero $`\delta`$.

For an exact finite-$`p`$ comparison take $`\delta=1/25`$, $`a=5/\sqrt{24}`$. At $`n=2,p=100,k=1`$ the ratio lies in (0.4678,0.4722). At $`n=3,p=102`$, a single stretched axis yields (0.5960,0.6037), while two stretched axes yield (0.3158,0.3230). Both 3D shapes have the same inradius and maximum radius. On the sphere in dimension three, the absolute value $`z`$ of a fixed coordinate is uniform on $`[0,1]`$, so $`Q=z^2`$ or $`1-z^2`$ has moments $`1/(2j+1)`$ or $`4^j(j!)^2/(2j+1)!`$. Replace the lower exponent 49.5 by 50 for a lower estimate. The finite comparison and asymmetric limit certificate are computed by the following Python 3 exact rational replay. For the exponential in section 5, use the degree-24 Taylor polynomial: $`|vz-z^2-z^3/2|<2`$ on the tested interval and the integral remainder in $`F`$ and $`F'`$ is bounded by $`8\,2^{25}/25!`$. The tangent inequality at $`v=.340`$ gives the lower estimate on the minimizing value after the derivative signs bracket it. All comparisons below are exact rational inequalities.

```python
from fractions import Fraction as Q
from math import comb, factorial

# Angular average of z^k for z=cos(theta).
def moment(k):
    return Q(comb(k,k//2),2**k) if k%2==0 else Q(0)

def averages(v):
    # t=v*z-z*z-z*z*z/2; polynomial coefficients of t**j.
    a=[Q(1)]
    F=Q(0); dF=Q(0)
    for j in range(25):
        F+=sum(c*moment(k) for k,c in enumerate(a))/factorial(j)
        dF+=sum(c*moment(k+1) for k,c in enumerate(a))/factorial(j)
        b=[Q(0)]*(len(a)+3)
        for k,c in enumerate(a):
            b[k+1]+=v*c; b[k+2]-=c; b[k+3]-=c/2
        a=b
    return F,dF

# The exact polynomial integrals differ from F and F' by at most eps.
eps=Q(8*2**25,factorial(25))
assert eps<Q(1,10**15)
F0,_=averages(Q(0))
F1,d1=averages(Q(339,1000))
F2,d2=averages(Q(340,1000))
F3,d3=averages(Q(341,1000))
assert d1+eps<0<d3-eps
assert Q(6617,10000)<F0-eps<F0+eps<Q(6618,10000)
assert Q(6473,10000)<F2-eps-(abs(d2)+eps)/1000
assert F2+eps<Q(6475,10000)
print('asymmetric profile: certified displacement (0.339,0.341), free energy (0.6473,0.6475)')

# Finite-p ellipse / ellipsoid ray and affine-trial comparisons.
def angular(n,mode):
    # q=z^2 on a circle, z^2 on a sphere, or 1-z^2 on a sphere.
    def mu(j):
        if mode=='circle': return Q(comb(2*j,j),4**j)
        if mode=='one': return Q(1,2*j+1)
        return Q(4**j*factorial(j)**2,factorial(2*j+1))
    return sum(Q(comb(n,j)*(-1)**j,25**j)*mu(j) for j in range(n+1))
for mode,nlo,nhi,lo,hi,stretched in [
    ('circle',49,50,4678,4722,1),
    ('one',50,51,5960,6037,1),
    ('two',50,51,3158,3230,2)]:
    L=angular(nlo,mode); U=angular(nhi,mode)
    assert L>Q(lo,10000)
    assert U**2*Q(25,24)**stretched < Q(hi,10000)**2
    print(mode,'certified',lo/10000,hi/10000)
```

**Provenance.** Target AIM 1016, base `29860350ae22fb3bd104cc0ba0c1051a9219b537`. AI-assisted analytical proof with Python exact-rational examples replayed locally; no independent human review or Lean check is claimed. No change to catalogue status.
