# AIM 1016: joint large-p and many-sided limits of regular polygons

**Partial result at N=2 and q=∞.** Let P_m be the open regular m-gon circumscribed about the unit disk D, m≥3. Write E_p(Ω)=λ_{p,∞}(Ω) in the convention of [AIM 1016](../../../../problems/1016-the-sharp-inradius-bound-for-superhomogeneous-dirichlet-frequencies.md), and R(p,m)=E_p(P_m)/E_p(D). Put a=(p−2)/(p−1). The known [disk formula (Remark 5.10)](https://arxiv.org/pdf/2301.13026#page=33) is E_p(D)=2πa^(p−1), for p>2.

1. If p→∞ and m=o(√p), then E_p(P_m) ∼ 2m/√(ep).
2. For p≥3 and ε=p/m² sufficiently small, uniformly in p and m,
```math
R(p,m)=1-\frac{(p-2)\pi^2}{6m^2}+O(\varepsilon^{3/2}).
```
In particular, with p→∞ and m/√p→∞, the unscaled energy tends to 2π/e.
3. If p→∞ with m/√p→ρ∈(0,∞), the liminf and limsup of R are bounded below and above, respectively, by
```math
L(\rho)=\frac1\pi\int_0^\pi e^{-x^2/(2\rho^2)}dx,\qquad
V_2(\rho)=\frac1\pi\int_0^\pi\int_0^1 e^{-x^2(y-y^2/2)/\rho^2}\,dy\,dx<1.
```
For ρ=1 the liminf exceeds 0.39 and the limsup is below 0.53. Existence and value of an intermediate-scale limit are not asserted. At finite parameters 0.955<R(100,60)<0.97.

These results address varying shapes, unlike the fixed-polytope asymptotics in [#237](https://github.com/MColbrook/AIM/pull/237/files), and are different from the universal optimal coefficient in [#235](https://github.com/MColbrook/AIM/pull/235/files). The fixed-domain p-th-root limit (Brasco–Prinari–Zagati, Corollary 6.1) does not distinguish these regimes.

## 1. Ray lower bound from any peak

Measure angles from rays with origin at any absolute peak x_* of a smooth, supremum-one test, extended by zero. The directions corresponding to the m outward normals split the full angle into disjoint sectors of half-width π/m. The supporting line of side i is at distance d_i=1−n_i·x_* and is reached at radius d_i/\cos θ along a ray with signed offset θ. The change in the function's value between the endpoints has absolute value one. Weighted Hölder with radial area weight r gives lower radial energy a^(p−1)(d_i/\cos θ)^(2−p), using \int_0^b r^{-1/(p-1)}dr=b^a/a. Since the d_i have arithmetic mean one and t↦t^(2−p) is convex, their powered sum is at least m. Integration and disk inclusion give
```math
\frac{m}{\pi}\int_0^{\pi/m}\cos^{p-2}\theta\,d\theta\ \le R(p,m)\le 1.
```
Uniform expansion of (p−2) log cos θ and then of its exponential gives the dense lower estimate 1−(p−2)π²/(6m²)+O(ε²). With m/√p→ρ the substitution x=mθ and uniform convergence instead give L(ρ). For p≥3, Bernoulli and 1−cos θ≤θ²/2 give the finite lower bound 1−(p−2)π²/(6m²).

## 2. One family of upper tests for dense and intermediate regimes

Use polar coordinates about the polygon center, so the wall radius in a sector is sec θ. Set s=r^a, S=sec(θ)^a, y=s/S. For an integer k≥2 the test on each sector is u=1−s+(S−1)y^k for 0≤s≤S, zero outside. It agrees at all sector seams. It decreases radially from 1 to 0 provided k(1−S^{-1})<1, true for both choices below for sufficiently small ε or sufficiently large m. The gradient's singularity at 0 is integrable because p(a−1)+2=a>0. The zero extension is in W^{1,p}; dilating the support inward about 0 and mollifying at each fixed p,m yields smooth tests with supremum tending to 1 and energy tending to its energy.

In the radial derivative divided by a r^(a−1), the factor is −(1−A) with A=k(1−S^{-1})y^(k−1); the normalized angular derivative is B=(1−k(1−S^{-1})) tan θ·y^(k−1), obtained using S'=a S tan θ. Since a^p r^{p(a−1)+1}dr=a^(p−1)ds, its energy divided by disk energy is the angular average of
```math
S\int_0^1 [(1-A)^2+B^2]^{p/2}\,dy .
```

**Dense regime.** Choose k=⌊ε^(−1/2)⌋ (so k≥2 for small ε). Uniformly in p≥3, S−1=O(m^(−2)), pA=O(kε y^(k−1)) and pB²=O(ε y^(2k−2)). Expanding (1−A)^p times (1+B²/(1−A)²)^(p/2) gives 1−pA+O(p²A²+pB²), uniformly, since both exponent corrections are small and A≤1/2. After integration the error is O(kε²+ε/k)=O(ε^(3/2)), since \int_0^1 y^(2k−2)dy=1/(2k−1). The integrated linear part is S−p(S−1)=1−(p−1)(S−1). Use S−1=aθ²/2+O(θ⁴) uniformly, and the angular average of θ², namely π²/(3m²). This proves the matching upper expansion. All constants are absolute, including the Taylor constants because 1/2≤a<1.

**Intermediate regime.** Use k=2. With x=mθ, uniformly in x,y, S→1, pA→x²y/ρ² and pB²→x²y²/ρ², while p(A²+B⁴)→0. The logarithm of the bracket to the p/2 power converges to −x²(y−y²/2)/ρ². This gives V₂ by integrating the uniform limit. It is strictly below one for finite positive ρ because the integrand is strictly below one whenever x,y>0.

## 3. Sparse regime: a self-contained recap of the one-wall estimates

The thin-fan and local branch arguments of #235 are included here in the planar form needed for uniformity in m. For a plane at distance d from a peak use paths x_*+d(tn+p^{-1/2}w(t)\xi), where n is the outward normal, \xi is a signed scalar in the tangent direction with |\xi|<M, and 0<t<1. Choose a fixed smooth w comparable to t with w(0)=0. The Jacobian is d²p^(−1/2)w(t), and path speed is d(1+w'^2\xi²/p)^(1/2). Weighted Hölder along the unit change gives energy at least d^(2−p)p^(−1/2)J_p(w,M), where
```math
J_p=\int_{-M}^M\left[\int_0^1 w^{-1/(p-1)}
 (1+w'^2\xi^2/p)^{p/(2(p-1))}\,dt\right]^{1-p}d\xi .
```
Expansion of the inner integral at 1 using dominated convergence (the first-order difference is bounded by C(1+|\log t|)t^(−1/2)) gives outer integrand limit \exp(\int\log w−\xi²\int w'^2/2). Fatou and M→∞ give coefficient J(w)=√(2π)exp(\int\log w)/√(\int w'^2). The fan angles are at most arctan(M sup(w/t)/√p), independently of d, so all m fans are disjoint for large p along any sequence m=o(√p), with profiles and M fixed. Jensen on the distances gives total ≥mp^(−1/2)J_p.

For the matching bound, pick a smooth positive U_ε, increasing up to t=1 with U_ε'(1)=0 and C(t)=−U_ε''/U_ε>0. Put B_0=U_ε'/U_ε, b=B_0/(1−t) smooth positive, and A_0(0)=0, A_0'=−(\log C−\int_0^1\log C)/2, whence A_0(1)=0. Inside a fixed narrow tube |X|≤r_0 for t∈[0,1], use F_p=(1−t+A_0(t)/p)e^(−b(t)X²/2). It has value one at the origin and is between zero and one for large p. At 1/p=0 the squared gradient's X² coefficient is B_0'+B_0²=−C; on the axis its square is (1−A_0'/p)². Consequently \log|\nabla F_p|≤O(1/p)−c X² for small fixed r_0, c>0, and p\log|\nabla F_p(\xi/√p,t)|→−A_0'(t)−C(t)\xi²/2. Dominated convergence gives the positive half-tube coefficient √(2π)exp(−\int\log C/2). To extend, reflect the side trace g_p to |t|≤1. The bound at r_0 makes it Lipschitz with a common constant ℓ<1 for large p and g_p(t)≤ℓ(1−|t|). Outside the tube take the positive part of the supremum over |v|≤1 of g_p(v)−ℓ√((|X|−r_0)²+(t−v)²). This matches the trace, is zero on the caps, is supported in |X|≤r_0+1/ℓ, and has slope ≤ℓ. Retain the positive half and on [−2,0] reflect it at half vertical speed, extending by zero below. With r_0 small the stretched half has slope <1 uniformly for large p: its vertical slope in the tube is at most (1+O(r_0²)+O(1/p))/2 and horizontal slope is O(r_0). All extra energy is negligible at scale p^(−1/2). This gives an outward branch with value 1 at the center and zero at its unit-distance supporting line. The minimum of the m rotated branches vanishes on the boundary, and its energy is at most m times one branch energy because almost everywhere its gradient agrees with an active branch. Inward dilation and smoothing work for each p,m. Thus the upper estimate is uniform after division by m.

For the matching profiles define t=\int_0^{U(t)}du/\sqrt{-\pi\log u}. Substituting −log u gives U(1)=1, \int\log U=−1/2 and \int U'^2=π/2. Also U'(1)=0 and U''=−π/(2U), which extends it smoothly at 1 by the ODE. Use U_ε(t)=U(η+(1−η)t) for η>0, and w=U_ε−U_ε(0). Concavity gives w≥(1−U(η))t, and \int w'^2=(1−η)\int_{η}^1 U'^2. Thus J(w)→2/√e. The upper coefficient has the same limit since C=(1−η)²π/(2U_ε²) and \int\log C→\log(π/2)+1. First take p large after division by m/√p, then remove aperture and profile regularization. This proves the sparse asymptotic.

## 4. Reproducible bounds

**Finite p=100, m=60.** Take k=6 in §2. For |\theta|≤π/60 use 1−cos θ≥0.49θ², concavity to get 1−cos^a θ≥a(1−cos θ), and 1−cos^a θ≤θ²/2, tan²θ≤1.01θ², S≤1+0.51θ². These last estimates follow from cos θ≥1−θ²/2 and θ²<10/3600; the lower estimate follows by bounding the fourth Taylor term. Then A≤0.009 and
```math
50\log((1-A)^2+B^2)\le-100A+\frac{50B^2}{(1-A)^2}
\le-239\theta^2 y^5,
```
using 6·0.49·98/99−1.01/(2·0.991²)>2.39 and y^10≤y^5. In multiplying by S, first use the integrand's bound by 1 for the contribution from S−1. On the remaining integral use e^(−z)≤1−z+z²/2. Averaging gives upper ratio at most 1−(239/6−0.51)π²/(3·60²)+239²π⁴/(110·60⁴)<0.969. The lower ratio from §1 exceeds 0.955, using π²<9.9.

**At ρ=1.** Rescale x=πt in L and V₂. Both integrands are monotone in each integration variable; use a right Riemann sum for L with π²<9.87, and a left sum for V₂ with 9.86<π². The even Taylor polynomial for e^(−z) is an upper bound for z≥0, the odd polynomial a lower bound, by Taylor's remainder. Integer interval rounding of its terms gives the following certificate (Python standard library only).

```python
scale = 10**18

def polynomial(n, d, degree, upper):
    lo = hi = ans = scale
    for k in range(1, degree + 1):
        lo = lo*n // (d*k)
        hi = (hi*n + d*k - 1) // (d*k)
        if k % 2:
            ans -= lo if upper else hi
        else:
            ans += hi if upper else lo
    return ans

q = 512
low = sum(polynomial(987*i*i, 200*q*q, 25, False)
          for i in range(1, q+1))
n = 128
up = sum(polynomial(493*i*i*(2*n*j-j*j), 100*n**4, 24, True)
         for i in range(n) for j in range(n))
assert 100*low > 39*q*scale
assert 100*up < 53*n*n*scale
```

No numerical optimizer is used. The convex-domain uniqueness theorem of [Hynd–Lindgren](https://arxiv.org/abs/1609.08186) may be used to locate the actual peak at the center by symmetry, but these bounds do not require that theorem.

**Provenance.** AIM 1016 at b2ec0fac559f532fc0ed04fce81deea0ce07c68b. AI-assisted analytical derivation and integer arithmetic checks; not independently human-reviewed or verified in Lean. No catalogue status change.
